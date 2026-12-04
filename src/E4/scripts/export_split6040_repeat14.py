#!/usr/bin/env python
"""Export the 60/40 repeat 14 PCA+MLP model, predictions and reconstruction examples."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.decomposition import PCA
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src" / "E4" / "scripts"))
import run_bspline_198 as rbs
import run_split_198 as rsplit

OUT = ROOT / "unarchived" / "20261125_E4_198_split7030_6040" / "model_6040_repeat14_pca_mlp"
SPLIT_ROOT = ROOT / "unarchived" / "20261125_E4_198_split7030_6040"
RATIO = "6040"
TEST_FRACTION = 0.4
REPEAT = 14
SPLIT_SEED = rsplit.split_seed(RATIO, REPEAT)
SEEDS = [20261125, 20261126, 20261127, 20261128, 20261129]
K = 8
MLP_ALPHA = 0.01
GROUPS = ["NEW_20261125", "E4_20261104", "SUN_20261120"]
GROUP_LABELS = {
    "NEW_20261125": "NEW119",
    "E4_20261104": "E4",
    "SUN_20261120": "SUN",
}

import warnings

warnings.filterwarnings("ignore")


def row_peak_normalize(values: np.ndarray) -> np.ndarray:
    values = np.clip(np.asarray(values, dtype=float), 0.0, None)
    peaks = np.max(values, axis=-1, keepdims=True)
    output = np.zeros_like(values)
    np.divide(values, peaks, out=output, where=peaks > rbs.EPS)
    return output


def ensure_dirs() -> None:
    for name in ["model", "predictions", "examples", "figures"]:
        (OUT / name).mkdir(parents=True, exist_ok=True)


def write_csv(rows: list[dict[str, object]], path: Path) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def verify_split(pairs: list[dict[str, object]], test_idx: np.ndarray) -> dict[str, object]:
    assignment_path = SPLIT_ROOT / "data" / "split_assignments.csv"
    with assignment_path.open(encoding="utf-8", newline="") as handle:
        rows = [
            row for row in csv.DictReader(handle)
            if row["ratio"] == RATIO and int(row["repeat"]) == REPEAT and row["split"] == "test"
        ]
    expected = {row["pair_id"] for row in rows}
    actual = {str(pairs[index]["pair_id"]) for index in test_idx}
    missing = sorted(expected - actual)
    extra = sorted(actual - expected)
    if missing or extra:
        raise RuntimeError(f"split mismatch: missing={missing[:5]} extra={extra[:5]}")
    return {"existing_assignment_rows": len(rows), "matched_pair_ids": len(expected)}


def fit_model(
    train_sensor: np.ndarray,
    train_truth: np.ndarray,
    test_sensor: np.ndarray,
    test_truth: np.ndarray,
) -> tuple[PCA, StandardScaler, StandardScaler, list[MLPRegressor], np.ndarray, dict[str, np.ndarray]]:
    pca = PCA(n_components=K, random_state=rbs.SEED).fit(train_truth)
    coefficients = pca.transform(train_truth)
    sensor_scaler = StandardScaler().fit(train_sensor)
    coefficient_scaler = StandardScaler().fit(coefficients)
    x_train = sensor_scaler.transform(train_sensor)
    y_train = coefficient_scaler.transform(coefficients)
    x_test = sensor_scaler.transform(test_sensor)
    models: list[MLPRegressor] = []
    predictions = []
    for seed in SEEDS:
        model = MLPRegressor(
            hidden_layer_sizes=(32, 16), alpha=MLP_ALPHA, max_iter=2000,
            random_state=seed, early_stopping=False,
        ).fit(x_train, y_train)
        models.append(model)
        predicted_coefficients = coefficient_scaler.inverse_transform(model.predict(x_test))
        spectrum = pca.inverse_transform(predicted_coefficients)
        predictions.append(spectrum)
    prediction_array = row_peak_normalize(np.asarray(predictions, dtype=float))
    mean_prediction = row_peak_normalize(np.mean(prediction_array, axis=0))
    if not np.all(np.isfinite(prediction_array)):
        raise RuntimeError("non-finite prediction")
    peaks = np.max(prediction_array, axis=2)
    if not np.all(np.isclose(peaks, 1.0, atol=1e-9) | (peaks == 0.0)):
        raise RuntimeError("prediction not peak-normalized")
    if test_truth.shape != prediction_array.shape[1:]:
        raise RuntimeError("test truth shape mismatch")
    return pca, sensor_scaler, coefficient_scaler, models, prediction_array, {"mean": mean_prediction}


def save_model(
    pca: PCA,
    sensor_scaler: StandardScaler,
    coefficient_scaler: StandardScaler,
    models: list[MLPRegressor],
) -> None:
    with (OUT / "model" / "scaler.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["channel", "mean", "scale"])
        for channel, mean, scale in zip(rbs.CHANNELS, sensor_scaler.mean_, sensor_scaler.scale_):
            writer.writerow([channel, f"{float(mean):.12g}", f"{float(scale):.12g}"])
    with (OUT / "model" / "pca_mean.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", "mean"])
        for wavelength, value in zip(rbs.GRID1, pca.mean_):
            writer.writerow([f"{float(wavelength):.1f}", f"{float(value):.12g}"])
    with (OUT / "model" / "pca_components.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", *[f"PC{i}" for i in range(1, K + 1)]])
        for index, wavelength in enumerate(rbs.GRID1):
            writer.writerow([
                f"{float(wavelength):.1f}",
                *[f"{float(pca.components_[j, index]):.12g}" for j in range(K)],
            ])
    for seed, model in zip(SEEDS, models):
        np.savez_compressed(
            OUT / "model" / f"mlp_seed_{seed}.npz",
            W0=model.coefs_[0], B0=model.intercepts_[0],
            W1=model.coefs_[1], B1=model.intercepts_[1],
            W2=model.coefs_[2], B2=model.intercepts_[2],
            y_mean=coefficient_scaler.mean_, y_scale=coefficient_scaler.scale_,
            x_mean=sensor_scaler.mean_, x_scale=sensor_scaler.scale_,
        )
    config = {
        "method": "PCA+MLP",
        "ratio": "60/40",
        "repeat": REPEAT,
        "split_seed": SPLIT_SEED,
        "k": K,
        "mlp_hidden": [32, 16],
        "mlp_alpha": MLP_ALPHA,
        "seeds": SEEDS,
        "channels": rbs.CHANNELS,
        "gain_formula": "raw / (gain * integration_ms)",
        "target": "HPCS peak-normalized 400-780 nm 1 nm",
    }
    (OUT / "model" / "config.json").write_text(json.dumps(config, indent=2, ensure_ascii=False), encoding="utf-8")


def build_predictions(
    pairs: list[dict[str, object]],
    test_idx: np.ndarray,
    test_truth: np.ndarray,
    predictions: np.ndarray,
    mean_prediction: np.ndarray,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    long_rows: list[dict[str, object]] = []
    metric_rows: list[dict[str, object]] = []
    for local_index, pair_index in enumerate(test_idx):
        pair = pairs[pair_index]
        seed_values = predictions[:, local_index, :]
        for wavelength_index, wavelength in enumerate(rbs.GRID1):
            row = {
                "pair_id": pair["pair_id"],
                "dataset": pair["dataset"],
                "batch": pair["batch"],
                "E_lx": pair["E_lx"],
                "CCT": pair["CCT"],
                "wavelength_nm": f"{float(wavelength):.1f}",
                "truth": f"{float(test_truth[local_index, wavelength_index]):.12g}",
                "pred_mean": f"{float(mean_prediction[local_index, wavelength_index]):.12g}",
            }
            for seed, values in zip(SEEDS, seed_values):
                row[f"pred_seed_{seed}"] = f"{float(values[wavelength_index]):.12g}"
            long_rows.append(row)
        raw_metrics = rbs.metrics(mean_prediction[local_index], test_truth[local_index])
        seed_metrics = [
            rbs.metrics(seed_values[seed_index], test_truth[local_index])
            for seed_index in range(len(SEEDS))
        ]
        seed_rel = np.asarray([item["rel_l2"] for item in seed_metrics])
        seed_sam = np.asarray([item["sam_deg"] for item in seed_metrics])
        metric_rows.append({
            "pair_id": pair["pair_id"],
            "dataset": pair["dataset"],
            "batch": pair["batch"],
            "label": pair["label"],
            "E_lx": pair["E_lx"],
            "CCT": pair["CCT"],
            "rel_l2_mean": raw_metrics["rel_l2"],
            "rel_l2_seed_mean": float(np.mean(seed_rel)),
            "rel_l2_seed_std": float(np.std(seed_rel)),
            "rel_l2_seed_min": float(np.min(seed_rel)),
            "rel_l2_seed_max": float(np.max(seed_rel)),
            "sam_deg_mean": raw_metrics["sam_deg"],
            "sam_deg_seed_mean": float(np.mean(seed_sam)),
            "sam_deg_seed_std": float(np.std(seed_sam)),
            "peak_truth_nm": raw_metrics["peak_truth_nm"],
            "peak_pred_nm": raw_metrics["peak_pred_nm"],
            "centroid_truth_nm": raw_metrics["centroid_truth_nm"],
            "centroid_pred_nm": raw_metrics["centroid_pred_nm"],
        })
    return long_rows, metric_rows


def select_examples(metric_rows: list[dict[str, object]]) -> list[dict[str, object]]:
    output: list[dict[str, object]] = []
    for group in GROUPS:
        rows = [row for row in metric_rows if row["dataset"] == group]
        rows.sort(key=lambda row: float(row["rel_l2_mean"]))
        indices = sorted(set([0, len(rows) // 2, len(rows) - 1]))
        labels = ["best", "median", "worst"]
        for label, index in zip(labels, indices):
            row = dict(rows[index])
            row["group"] = group
            row["selection"] = label
            output.append(row)
    return output


def save_examples(
    examples: list[dict[str, object]],
    test_idx: np.ndarray,
    pairs: list[dict[str, object]],
    test_truth: np.ndarray,
    predictions: np.ndarray,
    mean_prediction: np.ndarray,
) -> None:
    index_by_pair = {str(pairs[index]["pair_id"]): local for local, index in enumerate(test_idx)}
    rows = []
    for example in examples:
        local = index_by_pair[str(example["pair_id"])]
        rows.append({
            "group": example["group"],
            "selection": example["selection"],
            "pair_id": example["pair_id"],
            "dataset": example["dataset"],
            "batch": example["batch"],
            "E_lx": example["E_lx"],
            "CCT": example["CCT"],
            "rel_l2_mean": example["rel_l2_mean"],
            "rel_l2_seed_std": example["rel_l2_seed_std"],
            "sam_deg_mean": example["sam_deg_mean"],
        })
    write_csv(rows, OUT / "examples" / "examples.csv")
    for example in examples:
        local = index_by_pair[str(example["pair_id"])]
        path = OUT / "examples" / f"{example['group']}_{example['selection']}.csv"
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["wavelength_nm", "truth", "pred_mean", *[f"pred_seed_{seed}" for seed in SEEDS]])
            for wavelength_index, wavelength in enumerate(rbs.GRID1):
                writer.writerow([
                    f"{float(wavelength):.1f}",
                    f"{float(test_truth[local, wavelength_index]):.12g}",
                    f"{float(mean_prediction[local, wavelength_index]):.12g}",
                    *[f"{float(predictions[seed_index, local, wavelength_index]):.12g}" for seed_index in range(len(SEEDS))],
                ])


def plot_examples(
    examples: list[dict[str, object]],
    test_idx: np.ndarray,
    pairs: list[dict[str, object]],
    test_truth: np.ndarray,
    predictions: np.ndarray,
    mean_prediction: np.ndarray,
) -> None:
    index_by_pair = {str(pairs[index]["pair_id"]): local for local, index in enumerate(test_idx)}
    mapping = {(example["group"], example["selection"]): example for example in examples}
    fig, axes = plt.subplots(len(GROUPS), 3, figsize=(16, 11), squeeze=False)
    for row_index, group in enumerate(GROUPS):
        for column_index, selection in enumerate(["best", "median", "worst"]):
            axis = axes[row_index, column_index]
            example = mapping[(group, selection)]
            local = index_by_pair[str(example["pair_id"])]
            truth = test_truth[local]
            mean = mean_prediction[local]
            seed_values = predictions[:, local, :]
            low = np.min(seed_values, axis=0)
            high = np.max(seed_values, axis=0)
            axis.fill_between(rbs.GRID1, low, high, color="#1f77b4", alpha=0.18, linewidth=0)
            for seed_values_single in seed_values:
                axis.plot(rbs.GRID1, seed_values_single, color="#1f77b4", lw=0.5, alpha=0.35)
            axis.plot(rbs.GRID1, mean, color="#1f77b4", lw=1.8, label="PCA+MLP mean")
            axis.plot(rbs.GRID1, truth, color="black", lw=1.8, label="HPCS truth")
            axis.set_title(
                f"{GROUP_LABELS[group]} {selection}\n"
                f"rel-L2={float(example['rel_l2_mean']):.3f}, "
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
    fig.savefig(OUT / "figures" / "fig_recon_examples_6040_repeat14.png", dpi=180)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(12, 5))
    labels = [f"{GROUP_LABELS[example['group']]}\n{example['selection']}" for example in examples]
    positions = np.arange(len(examples))
    for seed_index, seed in enumerate(SEEDS):
        values = []
        for example in examples:
            local = index_by_pair[str(example["pair_id"])]
            values.append(rbs.metrics(predictions[seed_index, local], test_truth[local])["rel_l2"])
        axis.scatter(positions, values, s=18, label=f"seed {seed}", alpha=0.8)
    axis.set_xticks(positions)
    axis.set_xticklabels(labels, fontsize=7)
    axis.set_ylabel("rel-L2")
    axis.set_title("Seed spread on selected examples")
    axis.legend(fontsize=7, ncol=3)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_seed_spread_6040_repeat14.png", dpi=170)
    plt.close(fig)


def plot_errors(metric_rows: list[dict[str, object]]) -> None:
    fig, axis = plt.subplots(figsize=(8, 4.5))
    data = []
    labels = []
    for group in GROUPS:
        values = [float(row["rel_l2_seed_mean"]) for row in metric_rows if row["dataset"] == group]
        data.append(values)
        labels.append(f"{GROUP_LABELS[group]} (n={len(values)})")
    axis.boxplot(data, tick_labels=labels, showfliers=False)
    rng = np.random.default_rng(20261125)
    for index, values in enumerate(data, start=1):
        jitter = rng.uniform(-0.08, 0.08, size=len(values))
        axis.scatter(index + jitter, values, s=10, alpha=0.45)
    axis.set_ylabel("per-sample mean rel-L2")
    axis.set_title("60/40 repeat 14 PCA+MLP test errors")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_error_by_dataset_6040_repeat14.png", dpi=170)
    plt.close(fig)


def build_summary(
    pairs: list[dict[str, object]],
    test_idx: np.ndarray,
    metric_rows: list[dict[str, object]],
    examples: list[dict[str, object]],
) -> dict[str, object]:
    composition: dict[str, int] = defaultdict(int)
    for index in test_idx:
        composition[str(pairs[index]["dataset"])] += 1
    overall = np.asarray([float(row["rel_l2_seed_mean"]) for row in metric_rows])
    by_group = {}
    for group in GROUPS:
        rows = [row for row in metric_rows if row["dataset"] == group]
        values = np.asarray([float(row["rel_l2_seed_mean"]) for row in rows])
        by_group[group] = {
            "n": len(rows),
            "rel_l2_mean": float(np.mean(values)),
            "rel_l2_median": float(np.median(values)),
            "rel_l2_std": float(np.std(values)),
            "sam_deg_mean": float(np.mean([float(row["sam_deg_seed_mean"]) for row in rows])),
        }
    return {
        "method": "PCA+MLP",
        "ratio": "60/40",
        "repeat": REPEAT,
        "split_seed": SPLIT_SEED,
        "train": 118,
        "test": 80,
        "test_composition": dict(composition),
        "overall": {
            "rel_l2_mean": float(np.mean(overall)),
            "rel_l2_median": float(np.median(overall)),
            "rel_l2_std": float(np.std(overall)),
        },
        "by_group": by_group,
        "examples": [
            {
                "group": row["group"],
                "selection": row["selection"],
                "pair_id": row["pair_id"],
                "rel_l2_mean": float(row["rel_l2_mean"]),
                "rel_l2_seed_std": float(row["rel_l2_seed_std"]),
                "E_lx": row["E_lx"],
                "CCT": row["CCT"],
            }
            for row in examples
        ],
    }


def write_report(summary: dict[str, object], validation: dict[str, object]) -> None:
    composition = summary["test_composition"]
    lines = [
        "# 60/40 repeat 14: PCA+MLP model export",
        "",
        "Status: illustrative best-repeat model. Relative shape only.",
        "",
        "## Selection",
        "",
        "- Method: PCA+MLP.",
        "- Ratio: 60/40 train/test.",
        "- Repeat: `14` (0-based; 15th of 20).",
        f"- Split seed: `{SPLIT_SEED}`.",
        "- This repeat has the lowest test median rel-L2 among the 20 repeats; it is optimistic, not an unbiased estimate.",
        "",
        "## Split",
        "",
        f"- Train: {summary['train']}.",
        f"- Test: {summary['test']}.",
        f"- Test composition: {composition}.",
        "",
        "## Model",
        "",
        "- Sensor input: `raw / (gain * integration_ms)`, 13 channels.",
        "- Target: HPCS peak-normalized, 400-780 nm, 1 nm.",
        "- PCA: K=8.",
        "- MLP: 13 -> 32 -> 16 -> 8, ReLU, alpha=0.01.",
        f"- Seeds: {SEEDS}.",
        "",
        "## Test metrics",
        "",
        "| group | n | rel-L2 mean | rel-L2 median | rel-L2 std | SAM mean |",
        "|---|---:|---:|---:|---:|---:|",
        f"| overall | {summary['test']} | {summary['overall']['rel_l2_mean']:.4f} | {summary['overall']['rel_l2_median']:.4f} | {summary['overall']['rel_l2_std']:.4f} | - |",
    ]
    for group in GROUPS:
        item = summary["by_group"][group]
        lines.append(
            f"| {GROUP_LABELS[group]} | {item['n']} | {item['rel_l2_mean']:.4f} | "
            f"{item['rel_l2_median']:.4f} | {item['rel_l2_std']:.4f} | {item['sam_deg_mean']:.2f} |"
        )
    lines.extend([
        "",
        "## Examples",
        "",
        "| group | selection | pair_id | rel-L2 mean | seed std | Lux | CCT |",
        "|---|---|---|---:|---:|---:|---:|",
    ])
    for item in summary["examples"]:
        lines.append(
            f"| {GROUP_LABELS[item['group']]} | {item['selection']} | {item['pair_id']} | "
            f"{item['rel_l2_mean']:.4f} | {item['rel_l2_seed_std']:.4f} | {item['E_lx']} | {item['CCT']} |"
        )
    lines.extend([
        "",
        "## Validation",
        "",
        f"- Split match: {validation['split_match']}.",
        f"- Test samples: {validation['test_samples']}.",
        f"- Train samples: {validation['train_samples']}.",
        f"- Non-finite predictions: {validation['nonfinite_predictions']}.",
        f"- Zero prediction samples: {validation['zero_prediction_samples']}.",
        f"- Recomputed test median: {validation['recomputed_test_median']:.4f}.",
        f"- Existing repeat-14 reference median: {validation['existing_reference_median']:.4f}.",
        "",
        "## Caveats",
        "",
        "- This is the best repeat by test performance; selection bias applies.",
        "- 119 NEW119 samples are same-source; random split is in-domain.",
        "- No absolute SPD, Lux or CCT claim.",
        "- This is not a cross-source generalization result.",
        "- No commit.",
    ])
    (OUT / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    global OUT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    OUT = args.out.resolve()
    ensure_dirs()

    pairs = rsplit.load_pairs()
    sensor = rbs.sensor_matrix(pairs)
    truth = rbs.truth_matrix(pairs)
    train_idx, test_idx = rsplit.make_split(pairs, RATIO, TEST_FRACTION, REPEAT)
    split_check = verify_split(pairs, test_idx)
    if len(train_idx) != 118 or len(test_idx) != 80:
        raise RuntimeError(f"unexpected split sizes: {len(train_idx)} / {len(test_idx)}")

    train_sensor = sensor[train_idx]
    train_truth = truth[train_idx]
    test_sensor = sensor[test_idx]
    test_truth = truth[test_idx]

    pca, sensor_scaler, coefficient_scaler, models, predictions, mean_map = fit_model(
        train_sensor, train_truth, test_sensor, test_truth
    )
    mean_prediction = mean_map["mean"]
    save_model(pca, sensor_scaler, coefficient_scaler, models)
    long_rows, metric_rows = build_predictions(pairs, test_idx, test_truth, predictions, mean_prediction)
    write_csv(long_rows, OUT / "predictions" / "predictions_6040_repeat14.csv")
    write_csv(metric_rows, OUT / "predictions" / "sample_metrics.csv")
    examples = select_examples(metric_rows)
    save_examples(examples, test_idx, pairs, test_truth, predictions, mean_prediction)
    plot_examples(examples, test_idx, pairs, test_truth, predictions, mean_prediction)
    plot_errors(metric_rows)
    summary = build_summary(pairs, test_idx, metric_rows, examples)

    with (OUT / "model" / "train_pairs.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["pair_id", "dataset", "batch", "E_lx", "CCT"])
        for index in train_idx:
            pair = pairs[index]
            writer.writerow([pair["pair_id"], pair["dataset"], pair["batch"], pair["E_lx"], pair["CCT"]])
    with (OUT / "model" / "test_pairs.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["pair_id", "dataset", "batch", "E_lx", "CCT"])
        for index in test_idx:
            pair = pairs[index]
            writer.writerow([pair["pair_id"], pair["dataset"], pair["batch"], pair["E_lx"], pair["CCT"]])

    existing_path = SPLIT_ROOT / "data" / "per_repeat.csv"
    with existing_path.open(encoding="utf-8", newline="") as handle:
        existing = [
            float(row["rel_l2_median"]) for row in csv.DictReader(handle)
            if row["ratio"] == RATIO and int(row["repeat"]) == REPEAT and row["method"] == "PCA+MLP"
        ]
    existing_median = float(np.median(existing))
    recomputed_median = summary["overall"]["rel_l2_median"]
    validation = {
        "split_match": split_check["matched_pair_ids"] == len(test_idx),
        "test_samples": len(test_idx),
        "train_samples": len(train_idx),
        "test_composition": summary["test_composition"],
        "nonfinite_predictions": int((~np.isfinite(predictions)).sum()),
        "zero_prediction_samples": int((np.max(predictions, axis=2) == 0.0).any(axis=0).sum()),
        "recomputed_test_median": recomputed_median,
        "existing_reference_median": existing_median,
        "abs_median_difference": abs(recomputed_median - existing_median),
        "note": "repeat 14 is selected by test performance; illustrative only.",
    }
    if abs(recomputed_median - existing_median) > 0.01:
        raise RuntimeError(f"median mismatch: {recomputed_median} vs {existing_median}")
    (OUT / "validation.json").write_text(json.dumps(validation, indent=2, ensure_ascii=False), encoding="utf-8")
    (OUT / "metrics.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(summary, validation)
    print(json.dumps(validation, indent=2, ensure_ascii=False), flush=True)
    print(f"wrote {OUT}", flush=True)


if __name__ == "__main__":
    main()
