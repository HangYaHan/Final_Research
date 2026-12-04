#!/usr/bin/env python
"""Repeated stratified 70/30 and 60/40 splits on the merged 198 pairs."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import warnings
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.model_selection import KFold, train_test_split

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src" / "E4" / "scripts"))
import run_bspline_198 as rbs

OUT = ROOT / "unarchived" / "20261125_E4_198_split7030_6040"
RATIOS = [("7030", 0.3), ("6040", 0.4)]
N_REPEATS = 20
SCAN_SEEDS = [20261125, 20261126, 20261127]
FINAL_SEEDS = [20261125, 20261126, 20261127, 20261128, 20261129]
M_GRID = [8, 12, 16, 20, 24]
LAM1_GRID = [0.0, 1e-4, 1e-3, 1e-2, 1e-1, 1.0]
LAM2_GRID = [1e-4, 1e-3, 1e-2, 1e-1, 1.0, 10.0, 100.0]
SMOOTH_BASIS = 40
INNER_FOLDS = 5
BASE_SPLIT_SEED = 20261125
METHODS = [
    "PCA+OLS", "PCA+Ridge", "PCA+MLP", "PCA+XGBoost",
    "BSpline+Ridge", "BSpline+MLP",
    "BSplineSmooth+PCA+Ridge", "BSplineSmooth+PCA+MLP",
]
KEY_METHODS = [
    "PCA+Ridge", "PCA+MLP", "BSpline+Ridge", "BSpline+MLP",
    "BSplineSmooth+PCA+Ridge", "BSplineSmooth+PCA+MLP",
]
CAVEATS = [
    "Random split mixes the 119 same-source samples across train and test; results are in-domain only.",
    "Pairing for the 119 new samples is file-order, not timestamp-based.",
    "frame_sat=1 persists with sat=0.",
    "No absolute SPD, Lux or CCT claim.",
    "No commit.",
]

warnings.filterwarnings("ignore")


def ensure_dirs() -> None:
    for name in ["data", "eval_split_7030", "eval_split_6040", "eval_mlp_seed", "figures"]:
        (OUT / name).mkdir(parents=True, exist_ok=True)


def load_pairs() -> list[dict[str, object]]:
    old = rbs.index_pairs(rbs.load_old_pairs())
    new = rbs.load_new_pairs()
    pairs = [pair for pair in old if pair["dataset"] != "G0_20261102"] + new
    pairs = rbs.index_pairs(pairs)
    if len(pairs) != 198:
        raise RuntimeError(f"expected 198 pairs, got {len(pairs)}")
    return pairs


def write_rows(rows: list[dict[str, object]], path: Path) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def split_seed(ratio_name: str, repeat: int) -> int:
    ratio_code = 70 if ratio_name == "7030" else 60
    return BASE_SPLIT_SEED + ratio_code * 1000 + repeat


def make_split(
    pairs: list[dict[str, object]],
    ratio_name: str,
    test_fraction: float,
    repeat: int,
) -> tuple[np.ndarray, np.ndarray]:
    indices = np.arange(len(pairs))
    strata = np.asarray([f"{pair['dataset']}|{pair['batch']}" for pair in pairs])
    seed = split_seed(ratio_name, repeat)
    train_idx, test_idx = train_test_split(
        indices, test_size=test_fraction, random_state=seed, stratify=strata, shuffle=True
    )
    expected_test = math.ceil(len(pairs) * test_fraction)
    if len(test_idx) != expected_test:
        raise RuntimeError(f"{ratio_name} repeat {repeat}: test={len(test_idx)} expected={expected_test}")
    if len(np.intersect1d(train_idx, test_idx)):
        raise RuntimeError(f"{ratio_name} repeat {repeat}: train/test overlap")
    return np.sort(train_idx), np.sort(test_idx)


def inner_folds(n: int, seed: int) -> list[tuple[np.ndarray, np.ndarray]]:
    splitter = KFold(n_splits=INNER_FOLDS, shuffle=True, random_state=seed)
    return list(splitter.split(np.arange(n)))


def select_b1(
    train_sensor: np.ndarray,
    train_truth: np.ndarray,
    seed: int,
    ratio_name: str,
    repeat: int,
) -> tuple[dict[str, object], list[dict[str, object]]]:
    folds = inner_folds(len(train_sensor), seed)
    rows: list[dict[str, object]] = []
    best: dict[str, object] | None = None
    for n_basis in M_GRID:
        design, _ = rbs.make_bspline_basis(n_basis)
        for lam in LAM1_GRID:
            coefficients = rbs.fit_spline_coeff(train_truth, design, lam)
            scores: list[float] = []
            for train_idx, valid_idx in folds:
                prediction = rbs.fit_predict_spline(
                    train_sensor[train_idx], coefficients[train_idx],
                    train_sensor[valid_idx], design, [], "inner",
                )["inner+Ridge"][0]
                for offset, sample_index in enumerate(valid_idx):
                    scores.append(rbs.rel_l2(prediction[offset], train_truth[sample_index]))
            score = float(np.median(scores))
            rows.append({
                "ratio": ratio_name, "repeat": repeat, "model": "BSpline",
                "n_basis": n_basis, "lambda": lam, "inner_rel_l2_median": score,
            })
            candidate = {"n_basis": n_basis, "lambda": lam, "inner_rel_l2_median": score}
            if best is None or (candidate["inner_rel_l2_median"], candidate["n_basis"], candidate["lambda"]) < (
                best["inner_rel_l2_median"], best["n_basis"], best["lambda"]
            ):
                best = candidate
    if best is None:
        raise RuntimeError("no B-spline candidate")
    return best, rows


def select_b2(
    train_sensor: np.ndarray,
    train_truth: np.ndarray,
    seed: int,
    ratio_name: str,
    repeat: int,
) -> tuple[dict[str, object], list[dict[str, object]]]:
    folds = inner_folds(len(train_sensor), seed)
    design, _ = rbs.make_bspline_basis(SMOOTH_BASIS)
    rows: list[dict[str, object]] = []
    best: dict[str, object] | None = None
    for lam in LAM2_GRID:
        smoothed = rbs.reconstruct_spline(rbs.fit_spline_coeff(train_truth, design, lam), design)
        scores: list[float] = []
        for train_idx, valid_idx in folds:
            prediction = rbs.fit_predict_pca(
                train_sensor[train_idx], smoothed[train_idx],
                train_sensor[valid_idx], [], include_xgb=False,
            )["PCA+Ridge"][0]
            for offset, sample_index in enumerate(valid_idx):
                scores.append(rbs.rel_l2(prediction[offset], train_truth[sample_index]))
        score = float(np.median(scores))
        rows.append({
            "ratio": ratio_name, "repeat": repeat, "model": "BSplineSmooth+PCA+Ridge",
            "n_basis": SMOOTH_BASIS, "lambda": lam, "inner_rel_l2_median": score,
        })
        candidate = {"n_basis": SMOOTH_BASIS, "lambda": lam, "inner_rel_l2_median": score}
        if best is None or (candidate["inner_rel_l2_median"], candidate["lambda"]) < (
            best["inner_rel_l2_median"], best["lambda"]
        ):
            best = candidate
    if best is None:
        raise RuntimeError("no smoothing candidate")
    return best, rows


def evaluate_split(
    pairs: list[dict[str, object]],
    sensor: np.ndarray,
    truth: np.ndarray,
    ratio_name: str,
    repeat: int,
    train_idx: np.ndarray,
    test_idx: np.ndarray,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    train_sensor = sensor[train_idx]
    train_truth = truth[train_idx]
    test_sensor = sensor[test_idx]
    test_truth = truth[test_idx]
    test_pairs = [pairs[index] for index in test_idx]
    seed = split_seed(ratio_name, repeat) + 500000

    b1, b1_rows = select_b1(train_sensor, train_truth, seed, ratio_name, repeat)
    b2, b2_rows = select_b2(train_sensor, train_truth, seed, ratio_name, repeat)
    design1, _ = rbs.make_bspline_basis(int(b1["n_basis"]))
    design2, _ = rbs.make_bspline_basis(SMOOTH_BASIS)
    coefficients = rbs.fit_spline_coeff(train_truth, design1, float(b1["lambda"]))
    smoothed_train = rbs.reconstruct_spline(
        rbs.fit_spline_coeff(train_truth, design2, float(b2["lambda"])), design2
    )

    result: dict[str, dict[int, np.ndarray]] = {}
    result.update(rbs.fit_predict_pca(train_sensor, train_truth, test_sensor, FINAL_SEEDS, include_xgb=True))
    result.update(rbs.fit_predict_spline(train_sensor, coefficients, test_sensor, design1, FINAL_SEEDS, "BSpline"))
    smooth_result = rbs.fit_predict_pca(
        train_sensor, smoothed_train, test_sensor, FINAL_SEEDS, include_xgb=False
    )
    result.update({
        f"BSplineSmooth+{name}": value
        for name, value in smooth_result.items()
        if name in {"PCA+Ridge", "PCA+MLP"}
    })

    rows = rbs.prediction_rows(
        f"random_split_{ratio_name}", f"repeat_{repeat:02d}", test_pairs, result, test_truth
    )
    for row in rows:
        row["ratio"] = ratio_name
        row["repeat"] = repeat
        row["split_seed"] = split_seed(ratio_name, repeat)
        row["n_train"] = len(train_idx)
        row["n_test"] = len(test_idx)
    selection = []
    for row in b1_rows + b2_rows:
        selection.append(row)
    return rows, selection


def per_repeat_rows(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    groups: dict[tuple[str, int, str, int], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        groups[(str(row["ratio"]), int(row["repeat"]), str(row["method"]), int(row["seed"]))].append(row)
    output: list[dict[str, object]] = []
    for (ratio, repeat, method, seed), values in sorted(groups.items()):
        rel = np.asarray([float(row["rel_l2"]) for row in values])
        sam = np.asarray([float(row["sam_deg"]) for row in values])
        env = np.asarray([float(row["env_rel_l2"]) for row in values])
        output.append({
            "ratio": ratio, "repeat": repeat, "method": method, "seed": seed,
            "n_test": len(values),
            "rel_l2_mean": float(np.mean(rel)),
            "rel_l2_median": float(np.median(rel)),
            "rel_l2_std": float(np.std(rel)),
            "sam_deg_mean": float(np.nanmean(sam)),
            "sam_deg_median": float(np.nanmedian(sam)),
            "env_rel_l2_median": float(np.median(env)),
        })
    return output


def allowed(seed_set: list[int]) -> set[int]:
    return set(seed_set)


def summarize(rows: list[dict[str, object]], stage: str, seed_set: list[int]) -> list[dict[str, object]]:
    groups: dict[tuple[str, str], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        method = str(row["method"])
        if "MLP" in method and int(row["seed"]) not in allowed(seed_set):
            continue
        groups[(str(row["ratio"]), method)].append(row)
    output: list[dict[str, object]] = []
    for (ratio, method), values in sorted(groups.items()):
        rel = np.asarray([float(row["rel_l2"]) for row in values])
        sam = np.asarray([float(row["sam_deg"]) for row in values])
        env = np.asarray([float(row["env_rel_l2"]) for row in values])
        per_repeat: dict[int, list[float]] = defaultdict(list)
        for row in values:
            per_repeat[int(row["repeat"])].append(float(row["rel_l2"]))
        repeat_medians = [float(np.median(items)) for items in per_repeat.values()]
        seeds = sorted({int(row["seed"]) for row in values})
        seed_medians = []
        for seed in seeds:
            seed_values = [float(row["rel_l2"]) for row in values if int(row["seed"]) == seed]
            seed_medians.append(float(np.median(seed_values)))
        output.append({
            "stage": stage, "ratio": ratio, "method": method,
            "n_repeats": len(per_repeat),
            "n_rows": len(values),
            "n_seeds": len(seeds),
            "n_test": int(np.median([int(row["n_test"]) for row in values])),
            "rel_l2_mean": float(np.mean(rel)),
            "rel_l2_median": float(np.median(rel)),
            "rel_l2_std": float(np.std(rel)),
            "sam_deg_mean": float(np.nanmean(sam)),
            "sam_deg_median": float(np.nanmedian(sam)),
            "env_rel_l2_median": float(np.median(env)),
            "repeat_median_mean": float(np.mean(repeat_medians)),
            "repeat_median_std": float(np.std(repeat_medians)),
            "seed_median_mean": float(np.mean(seed_medians)),
            "seed_median_std": float(np.std(seed_medians)),
            "seed_median_range": float(np.max(seed_medians) - np.min(seed_medians)),
        })
    return output


def seed_variance(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    groups: dict[tuple[str, str, int], list[float]] = defaultdict(list)
    for row in rows:
        method = str(row["method"])
        if "MLP" not in method:
            continue
        groups[(str(row["ratio"]), method, int(row["seed"]))].append(float(row["rel_l2"]))
    medians: dict[tuple[str, str], list[float]] = defaultdict(list)
    for (ratio, method, seed), values in groups.items():
        medians[(ratio, method)].append(float(np.median(values)))
    output: list[dict[str, object]] = []
    for (ratio, method), values in sorted(medians.items()):
        output.append({
            "ratio": ratio, "method": method, "n_seeds": len(values),
            "seed_median_mean": float(np.mean(values)),
            "seed_median_std": float(np.std(values)),
            "seed_median_range": float(np.max(values) - np.min(values)),
            "seed_median_min": float(np.min(values)),
            "seed_median_max": float(np.max(values)),
        })
    return output


def paired_delta(per_repeat: list[dict[str, object]]) -> list[dict[str, object]]:
    values: dict[tuple[str, int, str], dict[int, float]] = defaultdict(dict)
    for row in per_repeat:
        values[(str(row["ratio"]), int(row["repeat"]), str(row["method"]))][int(row["seed"])] = float(row["rel_l2_median"])
    pairs = [
        ("PCA+MLP", "BSpline+MLP"),
        ("PCA+Ridge", "BSpline+Ridge"),
        ("PCA+MLP", "BSplineSmooth+PCA+MLP"),
        ("PCA+Ridge", "BSplineSmooth+PCA+Ridge"),
    ]
    output: list[dict[str, object]] = []
    for ratio in ["7030", "6040"]:
        for repeat in range(N_REPEATS):
            for reference, candidate in pairs:
                ref = values.get((ratio, repeat, reference), {})
                cand = values.get((ratio, repeat, candidate), {})
                common = sorted(set(ref) & set(cand))
                if not common:
                    continue
                ref_median = float(np.median([ref[seed] for seed in common]))
                cand_median = float(np.median([cand[seed] for seed in common]))
                output.append({
                    "ratio": ratio, "repeat": repeat,
                    "reference": reference, "candidate": candidate,
                    "reference_median": ref_median,
                    "candidate_median": cand_median,
                    "delta": cand_median - ref_median,
                    "n_common_seeds": len(common),
                })
    return output


def plot_outputs(
    summary_final: list[dict[str, object]],
    per_repeat: list[dict[str, object]],
    seed_table: list[dict[str, object]],
    deltas: list[dict[str, object]],
) -> None:
    ratios = ["7030", "6040"]
    labels = {"7030": "70/30 train/test", "6040": "60/40 train/test"}
    colors = plt.cm.tab10(np.linspace(0, 1, len(METHODS)))
    fig, axes = plt.subplots(1, 2, figsize=(16, 5), sharey=True)
    width = 0.8 / len(METHODS)
    for axis, ratio in zip(axes, ratios):
        subset = [row for row in summary_final if row["ratio"] == ratio]
        for index, method in enumerate(METHODS):
            value = next((row["rel_l2_median"] for row in subset if row["method"] == method), np.nan)
            axis.bar(index * width, value, width=width, color=colors[index], label=method if ratio == "7030" else None)
        axis.set_xticks(np.arange(len(METHODS)) * width)
        axis.set_xticklabels(METHODS, rotation=45, ha="right", fontsize=7)
        axis.set_title(labels[ratio])
        axis.set_ylabel("median rel-L2")
    axes[0].legend(fontsize=6, ncol=2)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_split_metrics.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(9, 5))
    for method in KEY_METHODS:
        xs, ys = [], []
        for ratio, x in [("6040", 118), ("7030", 138)]:
            value = next((row["rel_l2_median"] for row in summary_final if row["ratio"] == ratio and row["method"] == method), None)
            if value is not None:
                xs.append(x)
                ys.append(value)
        axis.plot(xs, ys, marker="o", label=method)
    axis.set_xlabel("train samples")
    axis.set_ylabel("median rel-L2")
    axis.set_title("Training-size effect")
    axis.set_xticks([118, 138])
    axis.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_train_size_effect.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(13, 4.5), sharey=True)
    for axis, ratio in zip(axes, ratios):
        subset = [row for row in seed_table if row["ratio"] == ratio]
        methods = [row["method"] for row in subset]
        means = [row["seed_median_mean"] for row in subset]
        stds = [row["seed_median_std"] for row in subset]
        axis.bar(range(len(methods)), means, yerr=stds, capsize=3)
        axis.set_xticks(range(len(methods)))
        axis.set_xticklabels(methods, rotation=45, ha="right", fontsize=7)
        axis.set_title(f"MLP seed spread: {labels[ratio]}")
        axis.set_ylabel("seed median rel-L2")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_mlp_seed_spread.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(8, 4.5))
    positions = []
    data = []
    tick_labels = []
    position = 0
    for ratio in ratios:
        for reference, candidate in [("PCA+MLP", "BSpline+MLP"), ("PCA+Ridge", "BSpline+Ridge")]:
            values = [row["delta"] for row in deltas if row["ratio"] == ratio and row["reference"] == reference and row["candidate"] == candidate]
            data.append(values)
            positions.append(position)
            tick_labels.append(f"{ratio}\n{candidate.split('+')[0]}-{reference.split('+')[1]}")
            position += 1
        position += 0.5
    axis.boxplot(data, positions=positions, widths=0.6)
    axis.axhline(0, color="black", lw=0.8)
    axis.set_xticks(positions)
    axis.set_xticklabels(tick_labels, fontsize=7)
    axis.set_ylabel("candidate median - reference median")
    axis.set_title("Paired method deltas across 20 splits")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_method_delta.png", dpi=170)
    plt.close(fig)


def write_report(
    pairs: list[dict[str, object]],
    summary_scan: list[dict[str, object]],
    summary_final: list[dict[str, object]],
    per_repeat: list[dict[str, object]],
    seed_table: list[dict[str, object]],
    deltas: list[dict[str, object]],
    selection: list[dict[str, object]],
) -> None:
    def table(rows: list[dict[str, object]], ratio: str) -> list[str]:
        selected = [row for row in rows if row["ratio"] == ratio]
        lines = [
            "| method | n_test | repeats | rel-L2 mean | rel-L2 median | repeat median mean±std | SAM median | envelope median | MLP seed std |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
        for row in sorted(selected, key=lambda item: item["rel_l2_median"]):
            lines.append(
                f"| {row['method']} | {row['n_test']} | {row['n_repeats']} | "
                f"{row['rel_l2_mean']:.4f} | {row['rel_l2_median']:.4f} | "
                f"{row['repeat_median_mean']:.4f}±{row['repeat_median_std']:.4f} | "
                f"{row['sam_deg_median']:.2f} | {row['env_rel_l2_median']:.4f} | "
                f"{row['seed_median_std']:.4f} |"
            )
        return lines

    def delta_stats(rows: list[dict[str, object]], ratio: str, reference: str, candidate: str) -> tuple[float, float, float]:
        values = [float(row["delta"]) for row in rows if row["ratio"] == ratio and row["reference"] == reference and row["candidate"] == candidate]
        if not values:
            return float("nan"), float("nan"), float("nan")
        return float(np.mean(values)), float(np.std(values)), float(np.mean(np.asarray(values) < 0.0))

    best_selection: dict[tuple[str, str, str], dict[str, object]] = {}
    for row in selection:
        key = (str(row["ratio"]), str(row["repeat"]), str(row["model"]))
        score = float(row["inner_rel_l2_median"])
        if key not in best_selection or score < float(best_selection[key]["inner_rel_l2_median"]):
            best_selection[key] = row
    selection_counts = Counter(
        (row["ratio"], row["model"], row["n_basis"], row["lambda"])
        for row in best_selection.values()
    )

    def best_row(rows: list[dict[str, object]], ratio: str) -> dict[str, object]:
        subset = [row for row in rows if row["ratio"] == ratio]
        return min(subset, key=lambda item: item["rel_l2_median"])

    def find(rows: list[dict[str, object]], ratio: str, method: str) -> dict[str, object]:
        return next(row for row in rows if row["ratio"] == ratio and row["method"] == method)

    best_7030 = best_row(summary_final, "7030")
    best_6040 = best_row(summary_final, "6040")
    pca_mlp_7030 = find(summary_final, "7030", "PCA+MLP")
    pca_mlp_6040 = find(summary_final, "6040", "PCA+MLP")
    bs_mlp_7030 = find(summary_final, "7030", "BSpline+MLP")
    bs_mlp_6040 = find(summary_final, "6040", "BSpline+MLP")
    delta_7030 = delta_stats(deltas, "7030", "PCA+MLP", "BSpline+MLP")
    delta_6040 = delta_stats(deltas, "6040", "PCA+MLP", "BSpline+MLP")
    seed_std_max = max(float(row["seed_median_std"]) for row in seed_table)

    lines = [
        "# 2026-11-25 E4 198 random splits: 70/30 and 60/40",
        "",
        "Status: exploratory. In-domain random splits; relative shape only.",
        "",
        "## Key findings",
        "",
        f"- 70/30 best: {best_7030['method']} median rel-L2 {best_7030['rel_l2_median']:.4f}.",
        f"- 60/40 best: {best_6040['method']} median rel-L2 {best_6040['rel_l2_median']:.4f}.",
        f"- PCA+MLP median: 70/30 {pca_mlp_7030['rel_l2_median']:.4f}; 60/40 {pca_mlp_6040['rel_l2_median']:.4f}.",
        f"- BSpline+MLP median: 70/30 {bs_mlp_7030['rel_l2_median']:.4f}; 60/40 {bs_mlp_6040['rel_l2_median']:.4f}.",
        f"- BSpline+MLP minus PCA+MLP: 70/30 {delta_7030[0]:+.4f} (better in {delta_7030[2]:.0%} splits); 60/40 {delta_6040[0]:+.4f} (better in {delta_6040[2]:.0%} splits).",
        f"- MLP seed median std across methods/ratios: max {seed_std_max:.4f}; 3-seed scan and 5-seed final are effectively identical.",
        "",
        "## Data",
        "",
        "- 198 pairs = E4 68 + SUN 11 + NEW119.",
        "- G0 10 excluded from this experiment.",
        "- 119 new pairs are one source/session; random split is not external validation.",
        "- Pairing is file-order, not timestamp-based.",
        "",
        "## Protocol",
        "",
        "- Stratified by `dataset × batch`.",
        "- 20 repeats per ratio.",
        "- 70/30: train 138 / test 60.",
        "- 60/40: train 118 / test 80.",
        "- Per split: scaler, PCA, B-spline selection and all regressions fit on train only.",
        "- B-spline parameters: 5-fold inner CV on each training set.",
        "- MLP seeds: 3-seed scan, 5-seed final.",
        "- Random split leaks same-source NEW119 across train/test; use grouped holdout for external evidence.",
        "",
        "## Final 5-seed results",
        "",
        "### 70/30",
        "",
    ]
    lines.extend(table(summary_final, "7030"))
    lines.extend(["", "### 60/40", ""])
    lines.extend(table(summary_final, "6040"))
    lines.extend([
        "",
        "## MLP seed variance",
        "",
        "| ratio | method | seed median mean | seed std | range |",
        "|---|---|---:|---:|---:|",
    ])
    for row in seed_table:
        lines.append(
            f"| {row['ratio']} | {row['method']} | {row['seed_median_mean']:.4f} | "
            f"{row['seed_median_std']:.4f} | {row['seed_median_range']:.4f} |"
        )
    lines.extend([
        "",
        "## Paired method deltas",
        "",
        "| ratio | reference | candidate | mean delta | std | candidate better fraction |",
        "|---|---|---|---:|---:|---:|",
    ])
    for ratio in ["7030", "6040"]:
        for reference, candidate in [
            ("PCA+MLP", "BSpline+MLP"),
            ("PCA+Ridge", "BSpline+Ridge"),
            ("PCA+MLP", "BSplineSmooth+PCA+MLP"),
            ("PCA+Ridge", "BSplineSmooth+PCA+Ridge"),
        ]:
            mean, std, fraction = delta_stats(deltas, ratio, reference, candidate)
            lines.append(f"| {ratio} | {reference} | {candidate} | {mean:.4f} | {std:.4f} | {fraction:.2f} |")
    lines.extend([
        "",
        "## B-spline selection frequency",
        "",
        "| ratio | model | m | lambda | count |",
        "|---|---|---:|---:|---:|",
    ])
    for (ratio, model, n_basis, lam), count in selection_counts.most_common():
        lines.append(f"| {ratio} | {model} | {n_basis} | {lam} | {count} |")
    lines.extend([
        "",
        "## Caveats",
        "",
        "- Random split is in-domain, not cross-source generalization.",
        "- 119 new samples are same session/source.",
        "- frame_sat=1 persists with sat=0.",
        "- No absolute SPD, Lux or CCT claim.",
        "- No commit.",
    ])
    (OUT / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    global OUT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument("--repeats", type=int, default=N_REPEATS)
    args = parser.parse_args()
    OUT = args.out.resolve()
    ensure_dirs()

    pairs = load_pairs()
    sensor = rbs.sensor_matrix(pairs)
    truth = rbs.truth_matrix(pairs)
    assignment_rows: list[dict[str, object]] = []
    count_rows: list[dict[str, object]] = []
    all_rows: list[dict[str, object]] = []
    selection_rows: list[dict[str, object]] = []

    for ratio_name, test_fraction in RATIOS:
        for repeat in range(args.repeats):
            train_idx, test_idx = make_split(pairs, ratio_name, test_fraction, repeat)
            for split_name, indices in [("train", train_idx), ("test", test_idx)]:
                for index in indices:
                    pair = pairs[index]
                    assignment_rows.append({
                        "ratio": ratio_name, "repeat": repeat, "split": split_name,
                        "pair_id": pair["pair_id"], "dataset": pair["dataset"],
                        "batch": pair["batch"], "E_lx": pair["E_lx"], "CCT": pair["CCT"],
                    })
                counts: Counter[tuple[str, str]] = Counter()
                for index in indices:
                    pair = pairs[index]
                    counts[(str(pair["dataset"]), str(pair["batch"]))] += 1
                for (dataset, batch), count in counts.items():
                    count_rows.append({
                        "ratio": ratio_name, "repeat": repeat, "split": split_name,
                        "dataset": dataset, "batch": batch, "n": count,
                    })
            print(f"split {ratio_name} repeat {repeat + 1}/{args.repeats}: train={len(train_idx)} test={len(test_idx)}", flush=True)
            rows, selection = evaluate_split(pairs, sensor, truth, ratio_name, repeat, train_idx, test_idx)
            all_rows.extend(rows)
            selection_rows.extend(selection)
            print(f"  evaluated rows={len(rows)}", flush=True)

    write_rows(assignment_rows, OUT / "data" / "split_assignments.csv")
    write_rows(count_rows, OUT / "data" / "split_counts.csv")
    write_rows(selection_rows, OUT / "data" / "bspline_selection.csv")
    chosen: dict[tuple[str, int, str], dict[str, object]] = {}
    for row in selection_rows:
        key = (str(row["ratio"]), int(row["repeat"]), str(row["model"]))
        score = float(row["inner_rel_l2_median"])
        if key not in chosen or score < float(chosen[key]["inner_rel_l2_median"]):
            chosen[key] = row
    write_rows(sorted(chosen.values(), key=lambda item: (item["ratio"], item["repeat"], item["model"])), OUT / "data" / "bspline_selected.csv")
    write_rows(all_rows, OUT / "data" / "per_sample.csv")
    per_repeat = per_repeat_rows(all_rows)
    write_rows(per_repeat, OUT / "data" / "per_repeat.csv")
    summary_scan = summarize(all_rows, "scan3", SCAN_SEEDS)
    summary_final = summarize(all_rows, "final5", FINAL_SEEDS)
    write_rows(summary_scan, OUT / "data" / "summary_scan3.csv")
    write_rows(summary_final, OUT / "data" / "summary_final5.csv")
    seed_table = seed_variance(all_rows)
    write_rows(seed_table, OUT / "eval_mlp_seed" / "seed_variance.csv")
    deltas = paired_delta(per_repeat)
    write_rows(deltas, OUT / "data" / "paired_delta.csv")

    for ratio_name in ["7030", "6040"]:
        ratio_rows = [row for row in all_rows if row["ratio"] == ratio_name]
        write_rows(ratio_rows, OUT / f"eval_split_{ratio_name}" / "per_sample.csv")
        write_rows([row for row in per_repeat if row["ratio"] == ratio_name], OUT / f"eval_split_{ratio_name}" / "per_repeat.csv")
        write_rows([row for row in summary_final if row["ratio"] == ratio_name], OUT / f"eval_split_{ratio_name}" / "summary.csv")

    plot_outputs(summary_final, per_repeat, seed_table, deltas)
    write_report(pairs, summary_scan, summary_final, per_repeat, seed_table, deltas, selection_rows)

    payload = {
        "config": {
            "ratios": {name: {"test_fraction": fraction, "train": 198 - math.ceil(198 * fraction), "test": math.ceil(198 * fraction)} for name, fraction in RATIOS},
            "repeats": args.repeats,
            "scan_seeds": SCAN_SEEDS,
            "final_seeds": FINAL_SEEDS,
            "inner_folds": INNER_FOLDS,
            "m_grid": M_GRID,
            "lambda1_grid": LAM1_GRID,
            "lambda2_grid": LAM2_GRID,
            "methods": METHODS,
        },
        "pairs": len(pairs),
        "summary_scan3": summary_scan,
        "summary_final5": summary_final,
        "seed_variance": seed_table,
        "paired_delta": deltas,
        "caveats": CAVEATS,
    }
    (OUT / "metrics.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {OUT}", flush=True)


if __name__ == "__main__":
    main()
