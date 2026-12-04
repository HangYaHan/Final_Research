#!/usr/bin/env python
"""Gaussian-smooth all 198 HPCS targets and run LOO198 with PCA and B-spline models."""

from __future__ import annotations

import argparse
import csv
import json
import sys
import warnings
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.ndimage import gaussian_filter1d

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src" / "E4" / "scripts"))
import run_bspline_198 as rbs
import run_split_198 as rsplit

OUT = ROOT / "unarchived" / "20261125_E4_198_gauss15_loo"
RAW_LOO = ROOT / "unarchived" / "20261125_E4_198_bspline" / "eval_loo198" / "per_sample.csv"
SIGMA_NM = 15.0
SEEDS = rsplit.FINAL_SEEDS
K = 8
M_GRID = [8, 12, 16, 20, 24]
LAM_GRID = [0.0, 1e-4, 1e-3, 1e-2, 1e-1, 1.0]
METHOD_ORDER = [
    "PCA+OLS", "PCA+Ridge", "PCA+MLP", "PCA+XGBoost",
    "BSpline+Ridge", "BSpline+MLP",
]
GROUPS = ["NEW_20261125", "E4_20261104", "SUN_20261120"]
GROUP_LABELS = {
    "NEW_20261125": "NEW119",
    "E4_20261104": "E4",
    "SUN_20261120": "SUN",
}
EPS = 1e-12
CAVEATS = [
    "All 198 HPCS targets are Gaussian-smoothed before training; this changes the task target.",
    "LOO198 produces 198 different models; example predictions come from different folds.",
    "NEW119 samples are one source/session; LOO for them is same-source and optimistic.",
    "119 new pairs are file-order paired, not timestamp-based.",
    "No absolute SPD, Lux or CCT claim.",
    "No commit.",
]

warnings.filterwarnings("ignore")


def ensure_dirs() -> None:
    for name in ["data", "eval_loo198_gauss15", "predictions", "examples", "figures"]:
        (OUT / name).mkdir(parents=True, exist_ok=True)


def row_peak_normalize(values: np.ndarray) -> np.ndarray:
    values = np.clip(np.asarray(values, dtype=float), 0.0, None)
    peaks = np.max(values, axis=-1, keepdims=True)
    output = np.zeros_like(values)
    np.divide(values, peaks, out=output, where=peaks > EPS)
    return output


def smooth_targets(raw: np.ndarray, sigma: float = SIGMA_NM) -> np.ndarray:
    return row_peak_normalize(gaussian_filter1d(raw, sigma=sigma, axis=1, mode="reflect"))


def write_rows(rows: list[dict[str, object]], path: Path) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def write_smoothed_targets(pairs: list[dict[str, object]], raw: np.ndarray, smooth: np.ndarray) -> None:
    with (OUT / "data" / "smoothed_targets_198.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["pair_id", "dataset", "batch", *[f"{float(w):.1f}" for w in rbs.GRID1]])
        for pair, values in zip(pairs, smooth):
            writer.writerow([
                pair["pair_id"], pair["dataset"], pair["batch"],
                *[f"{float(v):.12g}" for v in values],
            ])
    validation = {
        "sigma_nm": SIGMA_NM,
        "mode": "reflect",
        "n_pairs": len(pairs),
        "n_points": int(raw.shape[1]),
        "max_abs_smooth_recompute": float(np.max(np.abs(smooth - smooth_targets(raw)))),
        "target_peak_max_min": [float(np.max(smooth)), float(np.min(np.max(smooth, axis=1)))],
    }
    (OUT / "data" / "sigma_config.json").write_text(
        json.dumps(validation, indent=2, ensure_ascii=False), encoding="utf-8"
    )


def select_bspline(
    train_sensor: np.ndarray,
    train_target: np.ndarray,
) -> tuple[dict[str, object], list[dict[str, object]]]:
    n = len(train_sensor)
    rows: list[dict[str, object]] = []
    best: dict[str, object] | None = None
    for n_basis in M_GRID:
        design, _ = rbs.make_bspline_basis(n_basis)
        for lam in LAM_GRID:
            coefficients = rbs.fit_spline_coeff(train_target, design, lam)
            scores = []
            for index in range(n):
                train = np.arange(n) != index
                prediction = rbs.fit_predict_spline(
                    train_sensor[train], coefficients[train],
                    train_sensor[index:index + 1], design, [], "inner",
                )["inner+Ridge"][0]
                scores.append(rbs.rel_l2(prediction[0], train_target[index]))
            median = float(np.median(scores))
            rows.append({
                "n_basis": n_basis, "lambda": lam,
                "loo_rel_l2_median": median, "loo_rel_l2_mean": float(np.mean(scores)),
            })
            candidate = {"n_basis": n_basis, "lambda": lam, "loo_rel_l2_median": median}
            if best is None or (candidate["loo_rel_l2_median"], candidate["n_basis"], candidate["lambda"]) < (
                best["loo_rel_l2_median"], best["n_basis"], best["lambda"]
            ):
                best = candidate
    if best is None:
        raise RuntimeError("no B-spline candidate")
    return best, rows


def fit_predict(
    train_sensor: np.ndarray,
    train_target: np.ndarray,
    test_sensor: np.ndarray,
    design: np.ndarray,
    lam: float,
) -> dict[str, dict[int, np.ndarray]]:
    result: dict[str, dict[int, np.ndarray]] = {}
    result.update(rbs.fit_predict_pca(train_sensor, train_target, test_sensor, SEEDS, include_xgb=True))
    coefficients = rbs.fit_spline_coeff(train_target, design, float(lam))
    result.update(rbs.fit_predict_spline(train_sensor, coefficients, test_sensor, design, SEEDS, "BSpline"))
    for method, seed_map in result.items():
        for seed, values in seed_map.items():
            result[method][seed] = row_peak_normalize(values)
    return result


def evaluate_loo(
    pairs: list[dict[str, object]],
    sensor: np.ndarray,
    raw_truth: np.ndarray,
    smooth_truth: np.ndarray,
    design: np.ndarray,
    lam: float,
) -> tuple[list[dict[str, object]], dict[str, dict[int, np.ndarray]]]:
    n = len(pairs)
    rows: list[dict[str, object]] = []
    stored: dict[str, dict[int, list[np.ndarray]]] = defaultdict(lambda: defaultdict(list))
    for index in range(n):
        train = np.arange(n) != index
        predictions = fit_predict(
            sensor[train], smooth_truth[train], sensor[index:index + 1], design, lam
        )
        for method, seed_map in predictions.items():
            for seed, values in seed_map.items():
                prediction = values[0]
                primary = rbs.metrics(prediction, smooth_truth[index])
                secondary = rbs.metrics(prediction, raw_truth[index])
                rows.append({
                    "method": method,
                    "seed": int(seed),
                    "pair_id": pairs[index]["pair_id"],
                    "dataset": pairs[index]["dataset"],
                    "batch": pairs[index]["batch"],
                    "E_lx": pairs[index]["E_lx"],
                    "CCT": pairs[index]["CCT"],
                    "gauss_rel_l2": primary["rel_l2"],
                    "gauss_sam_deg": primary["sam_deg"],
                    "raw_rel_l2": secondary["rel_l2"],
                    "raw_sam_deg": secondary["sam_deg"],
                    "peak_truth_nm": primary["peak_truth_nm"],
                    "peak_pred_nm": primary["peak_pred_nm"],
                    "centroid_truth_nm": primary["centroid_truth_nm"],
                    "centroid_pred_nm": primary["centroid_pred_nm"],
                })
                stored[method][seed].append(prediction)
        if (index + 1) % 10 == 0 or index == n - 1:
            print(f"LOO {index + 1}/{n}", flush=True)
    return rows, stored


def summarize(rows: list[dict[str, object]], path: Path) -> list[dict[str, object]]:
    groups: dict[tuple[str, str], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        groups[(str(row["method"]), str(row["dataset"]))].append(row)
        groups[(str(row["method"]), "ALL")].append(row)
    output: list[dict[str, object]] = []
    for (method, group), values in sorted(groups.items()):
        gauss = np.asarray([float(row["gauss_rel_l2"]) for row in values])
        gauss_sam = np.asarray([float(row["gauss_sam_deg"]) for row in values])
        raw = np.asarray([float(row["raw_rel_l2"]) for row in values])
        raw_sam = np.asarray([float(row["raw_sam_deg"]) for row in values])
        seeds = sorted({int(row["seed"]) for row in values})
        seed_medians = [
            float(np.median([float(row["gauss_rel_l2"]) for row in values if int(row["seed"]) == seed]))
            for seed in seeds
        ]
        output.append({
            "method": method, "group": group,
            "n_samples": len({row["pair_id"] for row in values}),
            "n_rows": len(values), "n_seeds": len(seeds),
            "gauss_rel_l2_mean": float(np.mean(gauss)),
            "gauss_rel_l2_median": float(np.median(gauss)),
            "gauss_rel_l2_std": float(np.std(gauss)),
            "gauss_sam_deg_mean": float(np.mean(gauss_sam)),
            "gauss_sam_deg_median": float(np.median(gauss_sam)),
            "raw_rel_l2_mean": float(np.mean(raw)),
            "raw_rel_l2_median": float(np.median(raw)),
            "raw_sam_deg_mean": float(np.mean(raw_sam)),
            "raw_sam_deg_median": float(np.median(raw_sam)),
            "seed_median_mean": float(np.mean(seed_medians)),
            "seed_median_std": float(np.std(seed_medians)),
            "seed_median_range": float(np.max(seed_medians) - np.min(seed_medians)),
        })
    write_rows(output, path)
    return output


def per_seed_summary(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    groups: dict[tuple[str, int, str], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        groups[(str(row["method"]), int(row["seed"]), str(row["dataset"]))].append(row)
    output = []
    for (method, seed, group), values in sorted(groups.items()):
        gauss = np.asarray([float(row["gauss_rel_l2"]) for row in values])
        output.append({
            "method": method, "seed": seed, "group": group,
            "n": len(values),
            "gauss_rel_l2_mean": float(np.mean(gauss)),
            "gauss_rel_l2_median": float(np.median(gauss)),
        })
    return output


def raw_reference() -> dict[tuple[str, str], float]:
    if not RAW_LOO.exists():
        return {}
    groups: dict[tuple[str, str], list[float]] = defaultdict(list)
    with RAW_LOO.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["method"] not in METHOD_ORDER:
                continue
            groups[(row["method"], row["dataset"])].append(float(row["env_rel_l2"]))
            groups[(row["method"], "ALL")].append(float(row["env_rel_l2"]))
    return {key: float(np.median(values)) for key, values in groups.items()}


def build_predictions_store(
    stored: dict[str, dict[int, list[np.ndarray]]],
    pairs: list[dict[str, object]],
) -> dict[str, np.ndarray]:
    payload: dict[str, np.ndarray] = {}
    for method, seed_map in stored.items():
        seeds = sorted(seed_map)
        payload[method] = np.asarray([seed_map[seed] for seed in seeds], dtype=float)
        payload[f"{method}__seeds"] = np.asarray(seeds, dtype=int)
    np.savez_compressed(OUT / "predictions" / "predicted_spectra_loo198.npz", **payload)
    with (OUT / "predictions" / "prediction_index.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["sample_index", "pair_id", "dataset", "batch", "E_lx", "CCT"])
        for index, pair in enumerate(pairs):
            writer.writerow([index, pair["pair_id"], pair["dataset"], pair["batch"], pair["E_lx"], pair["CCT"]])
    return payload


def select_examples(rows: list[dict[str, object]], payload: dict[str, np.ndarray], pairs: list[dict[str, object]]) -> list[dict[str, object]]:
    seed_index = {int(seed): i for i, seed in enumerate(payload["PCA+MLP__seeds"])}
    mean_predictions = row_peak_normalize(np.mean(payload["PCA+MLP"], axis=0))
    output = []
    for group in GROUPS:
        candidates = []
        for index, pair in enumerate(pairs):
            if pair["dataset"] != group:
                continue
            primary = rbs.metrics(mean_predictions[index], smooth_targets_ref[index])
            secondary = rbs.metrics(mean_predictions[index], raw_truth_ref[index])
            candidates.append({
                "group": group, "pair_id": pair["pair_id"], "sample_index": index,
                "dataset": pair["dataset"], "batch": pair["batch"],
                "E_lx": pair["E_lx"], "CCT": pair["CCT"],
                "gauss_rel_l2": primary["rel_l2"], "gauss_sam_deg": primary["sam_deg"],
                "raw_rel_l2": secondary["rel_l2"], "raw_sam_deg": secondary["sam_deg"],
            })
        candidates.sort(key=lambda item: item["gauss_rel_l2"])
        indices = sorted(set([0, len(candidates) // 2, len(candidates) - 1]))
        for label, position in zip(["best", "median", "worst"], indices):
            row = dict(candidates[position])
            row["selection"] = label
            output.append(row)
    return output


def save_examples(
    examples: list[dict[str, object]],
    payload: dict[str, np.ndarray],
    raw_truth: np.ndarray,
    smooth_truth: np.ndarray,
) -> None:
    seeds = payload["PCA+MLP__seeds"]
    mean_predictions = row_peak_normalize(np.mean(payload["PCA+MLP"], axis=0))
    write_rows([{key: row[key] for key in [
        "group", "selection", "pair_id", "dataset", "batch", "E_lx", "CCT",
        "gauss_rel_l2", "gauss_sam_deg", "raw_rel_l2", "raw_sam_deg",
    ]} for row in examples], OUT / "examples" / "examples.csv")
    for example in examples:
        index = int(example["sample_index"])
        path = OUT / "examples" / f"{example['group']}_{example['selection']}.csv"
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["wavelength_nm", "raw_truth", "gauss_truth", "pred_mean", *[f"pred_seed_{seed}" for seed in seeds]])
            for wavelength_index, wavelength in enumerate(rbs.GRID1):
                writer.writerow([
                    f"{float(wavelength):.1f}",
                    f"{float(raw_truth[index, wavelength_index]):.12g}",
                    f"{float(smooth_truth[index, wavelength_index]):.12g}",
                    f"{float(mean_predictions[index, wavelength_index]):.12g}",
                    *[f"{float(payload['PCA+MLP'][seed_index, index, wavelength_index]):.12g}" for seed_index in range(len(seeds))],
                ])


def plot_outputs(
    summary: list[dict[str, object]],
    examples: list[dict[str, object]],
    payload: dict[str, np.ndarray],
    raw_truth: np.ndarray,
    smooth_truth: np.ndarray,
    reference: dict[tuple[str, str], float],
) -> None:
    seeds = payload["PCA+MLP__seeds"]
    mean_predictions = row_peak_normalize(np.mean(payload["PCA+MLP"], axis=0))
    mapping = {(row["group"], row["selection"]): row for row in examples}
    fig, axes = plt.subplots(3, 3, figsize=(16, 11), squeeze=False)
    for row_index, group in enumerate(GROUPS):
        for column_index, selection in enumerate(["best", "median", "worst"]):
            axis = axes[row_index, column_index]
            example = mapping[(group, selection)]
            index = int(example["sample_index"])
            values = payload["PCA+MLP"][:, index, :]
            axis.fill_between(rbs.GRID1, np.min(values, axis=0), np.max(values, axis=0), color="#1f77b4", alpha=0.18, linewidth=0)
            axis.plot(rbs.GRID1, raw_truth[index], color="black", lw=1.1, alpha=0.55, label="raw HPCS")
            axis.plot(rbs.GRID1, smooth_truth[index], color="gray", lw=1.8, label="Gaussian HPCS")
            axis.plot(rbs.GRID1, mean_predictions[index], color="#1f77b4", lw=1.8, label="Gaussian LOO pred")
            axis.set_title(
                f"{GROUP_LABELS[group]} {selection}\n"
                f"env rel-L2={float(example['gauss_rel_l2']):.3f}, raw={float(example['raw_rel_l2']):.3f}\n"
                f"Lux={example['E_lx']}, CCT={example['CCT']}",
                fontsize=8,
            )
            axis.set_xlim(400, 780)
            axis.set_ylim(0, 1.05)
            axis.set_xlabel("wavelength (nm)", fontsize=8)
            axis.set_ylabel("relative", fontsize=8)
            axis.tick_params(labelsize=7)
            if row_index == 0 and column_index == 0:
                axis.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_recon_examples_gauss15_loo.png", dpi=180)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(14, 5))
    labels = [f"{GROUP_LABELS[row['group']]}\n{row['selection']}" for row in examples]
    positions = np.arange(len(examples))
    for seed_index, seed in enumerate(seeds):
        vals = []
        for row in examples:
            index = int(row["sample_index"])
            vals.append(rbs.metrics(payload["PCA+MLP"][seed_index, index], smooth_truth[index])["rel_l2"])
        axis.scatter(positions, vals, s=18, alpha=0.8, label=f"seed {seed}")
    axis.set_xticks(positions)
    axis.set_xticklabels(labels, fontsize=7)
    axis.set_ylabel("Gaussian rel-L2")
    axis.set_title("PCA+MLP seed spread on selected LOO examples")
    axis.legend(fontsize=7, ncol=3)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_seed_spread_gauss15_loo.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(12, 5))
    methods = ["PCA+MLP", "PCA+Ridge", "BSpline+MLP"]
    groups = ["ALL", "NEW_20261125", "E4_20261104", "SUN_20261120"]
    colors = {"PCA+MLP": "#1f77b4", "PCA+Ridge": "#ff7f0e", "BSpline+MLP": "#2ca02c"}
    width = 0.8 / len(methods)
    for i, group in enumerate(groups):
        for j, method in enumerate(methods):
            gauss = next((row["gauss_rel_l2_median"] for row in summary if row["method"] == method and row["group"] == group), np.nan)
            axis.bar(i + j * width, gauss, width=width, color=colors[method], label=f"{method} Gaussian" if i == 0 else None)
        raw = reference.get((methods[0], group), np.nan)
        axis.scatter(i + width, raw, color="black", marker="x", s=40, label="PCA+MLP raw envelope" if i == 0 else None)
    axis.set_xticks(np.arange(len(groups)) + 0.4 - width / 2)
    axis.set_xticklabels(["ALL", "NEW119", "E4", "SUN"], fontsize=8)
    axis.set_ylabel("median rel-L2")
    axis.set_title("Gaussian-target LOO vs raw-model envelope")
    axis.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_raw_vs_gauss15.png", dpi=170)
    plt.close(fig)


def write_report(
    summary: list[dict[str, object]],
    examples: list[dict[str, object]],
    selected_bspline: dict[str, object],
    reference: dict[tuple[str, str], float],
    validation: dict[str, object],
) -> None:
    def table(group: str) -> list[str]:
        lines = [
            "| method | n | Gaussian rel-L2 mean | Gaussian rel-L2 median | Gaussian SAM median | raw rel-L2 median | seed std |",
            "|---|---:|---:|---:|---:|---:|---:|",
        ]
        for row in sorted([item for item in summary if item["group"] == group], key=lambda item: item["gauss_rel_l2_median"]):
            lines.append(
                f"| {row['method']} | {row['n_samples']} | {row['gauss_rel_l2_mean']:.4f} | "
                f"{row['gauss_rel_l2_median']:.4f} | {row['gauss_sam_deg_median']:.2f} | "
                f"{row['raw_rel_l2_median']:.4f} | {row['seed_median_std']:.4f} |"
            )
        return lines

    lines = [
        "# 2026-11-25 Gaussian-smoothed HPCS targets: LOO198",
        "",
        "Status: exploratory. All 198 HPCS targets were Gaussian-smoothed before training.",
        "",
        "## Target processing",
        "",
        "- Raw HPCS: peak-normalized, 400-780 nm, 1 nm.",
        f"- Gaussian: sigma = {SIGMA_NM} nm, mode = reflect, then peak-normalized again.",
        "- TCS sensor input unchanged: `raw / (gain * integration_ms)`.",
        "- LOO198: each sample tested once; training on the other 197 smoothed targets.",
        "- Example predictions come from different LOO folds, not one deployed model.",
        "",
        "## Methods",
        "",
        "- PCA+OLS, PCA+Ridge, PCA+MLP, PCA+XGBoost.",
        "- BSpline+Ridge, BSpline+MLP.",
        f"- PCA K=8. MLP 13-32-16-8, alpha=0.01, 5 seeds.",
        f"- B-spline selected on smoothed old79: m={selected_bspline['n_basis']}, lambda={selected_bspline['lambda']}.",
        "",
        "## Primary results: Gaussian prediction vs Gaussian truth",
        "",
        "### ALL",
        "",
    ]
    lines.extend(table("ALL"))
    for group in GROUPS:
        lines.extend(["", f"### {GROUP_LABELS[group]}", ""])
        lines.extend(table(group))
    lines.extend([
        "",
        "## Raw detail loss",
        "",
        "`raw rel-L2` above uses the same Gaussian prediction but compares against raw HPCS.",
        "It is not used for method ranking.",
        "",
        "## Raw model comparison",
        "",
        "| group | method | Gaussian target median | raw model envelope median | delta |",
        "|---|---|---:|---:|---:|",
    ])
    for group in ["ALL"] + GROUPS:
        for method in ["PCA+MLP", "PCA+Ridge", "BSpline+MLP"]:
            gauss = next((row["gauss_rel_l2_median"] for row in summary if row["method"] == method and row["group"] == group), None)
            raw_ref = reference.get((method, group), None)
            if gauss is not None and raw_ref is not None:
                lines.append(f"| {group} | {method} | {gauss:.4f} | {raw_ref:.4f} | {gauss - raw_ref:+.4f} |")
    lines.extend([
        "",
        "## Examples",
        "",
        "| group | selection | pair_id | Gaussian rel-L2 | raw rel-L2 | Lux | CCT |",
        "|---|---|---|---:|---:|---:|---:|",
    ])
    for row in examples:
        lines.append(
            f"| {GROUP_LABELS[row['group']]} | {row['selection']} | {row['pair_id']} | "
            f"{float(row['gauss_rel_l2']):.4f} | {float(row['raw_rel_l2']):.4f} | {row['E_lx']} | {row['CCT']} |"
        )
    lines.extend([
        "",
        "## Validation",
        "",
        f"- Pairs: {validation['n_pairs']}.",
        f"- LOO rows: {validation['n_rows']}.",
        f"- Non-finite rows: {validation['nonfinite_rows']}.",
        f"- Gaussian recompute max abs diff: {validation['smooth_recompute_max_abs_diff']:.3e}.",
        f"- Saved predictions: `predictions/predicted_spectra_loo198.npz`.",
        "",
        "## Caveats",
        "",
        *[f"- {item}" for item in CAVEATS],
    ])
    (OUT / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


raw_truth_ref: np.ndarray
smooth_targets_ref: np.ndarray


def main() -> None:
    global OUT, raw_truth_ref, smooth_targets_ref
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    OUT = args.out.resolve()
    ensure_dirs()

    pairs = rsplit.load_pairs()
    sensor = rbs.sensor_matrix(pairs)
    raw_truth_ref = rbs.truth_matrix(pairs)
    smooth_targets_ref = smooth_targets(raw_truth_ref)
    write_smoothed_targets(pairs, raw_truth_ref, smooth_targets_ref)

    old79_indices = np.asarray([index for index, pair in enumerate(pairs) if pair["dataset"] != "NEW_20261125"])
    selected_bspline, bspline_rows = select_bspline(sensor[old79_indices], smooth_targets_ref[old79_indices])
    write_rows(bspline_rows, OUT / "data" / "bspline_selection.csv")
    print(f"selected B-spline {selected_bspline}", flush=True)
    design, _ = rbs.make_bspline_basis(int(selected_bspline["n_basis"]))

    rows, stored = evaluate_loo(
        pairs, sensor, raw_truth_ref, smooth_targets_ref,
        design, float(selected_bspline["lambda"]),
    )
    write_rows(rows, OUT / "eval_loo198_gauss15" / "per_sample.csv")
    summary = summarize(rows, OUT / "eval_loo198_gauss15" / "summary.csv")
    write_rows(per_seed_summary(rows), OUT / "eval_loo198_gauss15" / "per_seed.csv")
    payload = build_predictions_store(stored, pairs)
    examples = select_examples(rows, payload, pairs)
    save_examples(examples, payload, raw_truth_ref, smooth_targets_ref)
    reference = raw_reference()
    plot_outputs(summary, examples, payload, raw_truth_ref, smooth_targets_ref, reference)

    nonfinite = int(sum(
        1 for row in rows
        for key in ["gauss_rel_l2", "gauss_sam_deg", "raw_rel_l2", "raw_sam_deg"]
        if not np.isfinite(float(row[key]))
    ))
    smooth_recompute = float(np.max(np.abs(smooth_targets_ref - smooth_targets(raw_truth_ref))))
    validation = {
        "n_pairs": len(pairs),
        "n_rows": len(rows),
        "n_samples_per_method": len({row["pair_id"] for row in rows if row["method"] == "PCA+MLP"}),
        "nonfinite_rows": nonfinite,
        "smooth_recompute_max_abs_diff": smooth_recompute,
        "sigma_nm": SIGMA_NM,
        "selected_bspline": selected_bspline,
        "methods": METHOD_ORDER,
        "seeds": SEEDS,
        "note": "LOO predictions come from per-fold models; examples are not one model.",
    }
    if nonfinite:
        raise RuntimeError(f"non-finite rows: {nonfinite}")
    if smooth_recompute > 1e-12:
        raise RuntimeError(f"smooth recompute mismatch: {smooth_recompute}")
    (OUT / "validation.json").write_text(json.dumps(validation, indent=2, ensure_ascii=False), encoding="utf-8")
    metrics = {
        "config": {
            "sigma_nm": SIGMA_NM,
            "mode": "reflect",
            "k": K,
            "seeds": SEEDS,
            "methods": METHOD_ORDER,
            "selected_bspline": selected_bspline,
        },
        "summary": summary,
        "raw_reference": {f"{method}|{group}": value for (method, group), value in reference.items()},
        "examples": examples,
        "validation": validation,
        "caveats": CAVEATS,
    }
    (OUT / "metrics.json").write_text(json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(summary, examples, selected_bspline, reference, validation)
    print(f"wrote {OUT}", flush=True)


if __name__ == "__main__":
    main()
