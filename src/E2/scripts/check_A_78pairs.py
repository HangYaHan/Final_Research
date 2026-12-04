from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src" / "E4" / "scripts"))
import pair78_common as common

OUT = ROOT / "src" / "E2" / "processed" / "20261118_E2_A_check_78pairs"
VARIANTS = ["R1", "R2", "R3"]
EPS = common.EPS
CHANNELS = common.CHANNELS
NON_NIR = common.NON_NIR
GRID = common.GRID


def vector_metrics(y: np.ndarray, yhat: np.ndarray) -> dict[str, float]:
    rel = float(np.linalg.norm(yhat - y) / max(np.linalg.norm(y), EPS))
    denominator = float(np.linalg.norm(yhat) * np.linalg.norm(y))
    if denominator <= EPS:
        cosine = float("nan")
        sam = float("nan")
    else:
        cosine = float(np.clip(np.dot(yhat, y) / denominator, -1.0, 1.0))
        sam = float(np.degrees(np.arccos(cosine)))
    return {"rel_l2": rel, "cosine": cosine, "sam_deg": sam}


def fit_scale(y: np.ndarray, predicted: np.ndarray) -> float:
    denominator = float(np.dot(predicted, predicted))
    if denominator <= EPS:
        return float("nan")
    return float(np.dot(y, predicted) / denominator)


def channel_residual(y: np.ndarray, yhat: np.ndarray) -> np.ndarray:
    denominator = np.maximum(np.abs(y), EPS)
    return np.abs(yhat - y) / denominator


def run_variant(pairs, sensor, truth, variant):
    wavelengths, A_full = common.load_A(variant)
    if not np.allclose(wavelengths, GRID):
        raise RuntimeError(f"{variant}: unexpected grid")
    A12 = A_full[NON_NIR]
    rows = []
    residuals = []
    for index, pair in enumerate(pairs):
        y_full = sensor[index]
        y12 = y_full[NON_NIR]
        x = truth[index]
        pred_full = A_full @ x
        pred12 = pred_full[NON_NIR]
        scale = fit_scale(y12, pred12)
        yhat12 = scale * pred12
        yhat_full = scale * pred_full
        no_nir = vector_metrics(y12, yhat12)
        all_channels = vector_metrics(y_full, yhat_full)

        mask475 = GRID >= 475.0
        pred_trunc = A_full[:, mask475] @ x[mask475]
        scale_trunc = fit_scale(y12, pred_trunc[NON_NIR])
        trunc_metrics = vector_metrics(y12, scale_trunc * pred_trunc[NON_NIR])

        pred_total = float(np.sum(pred_full))
        shortwave = float(np.sum(A_full[:, GRID < 475.0] @ x[GRID < 475.0]))
        shortwave_fraction = shortwave / pred_total if abs(pred_total) > EPS else float("nan")

        rows.append({
            "pair_index": pair["pair_index"],
            "pair_id": pair["pair_id"],
            "dataset": pair["dataset"],
            "batch": pair["batch"],
            "label": pair["label"],
            "a_variant": variant,
            "T_ms": float(pair["tcs"]["T_ms"]),
            "gain": pair["tcs"]["gain"],
            "sat": int(pair["tcs"]["sat"]),
            "scale_no_nir": scale,
            "scale_trunc475": scale_trunc,
            "rel_l2_no_nir": no_nir["rel_l2"],
            "cosine_no_nir": no_nir["cosine"],
            "sam_no_nir_deg": no_nir["sam_deg"],
            "rel_l2_all13": all_channels["rel_l2"],
            "cosine_all13": all_channels["cosine"],
            "sam_all13_deg": all_channels["sam_deg"],
            "rel_l2_trunc475": trunc_metrics["rel_l2"],
            "shortwave_pred_fraction": shortwave_fraction,
        })
        residual = channel_residual(y_full, yhat_full)
        residuals.append(residual)
    return pd.DataFrame(rows), np.asarray(residuals)


def run_null(pairs, sensor, truth, variant, permutations=100):
    wavelengths, A_full = common.load_A(variant)
    A12 = A_full[NON_NIR]
    rng = np.random.default_rng(20261118)
    rows = []
    for perm_index in range(permutations):
        order = rng.permutation(len(pairs))
        values = []
        for index in range(len(pairs)):
            predicted = A12 @ truth[order[index]]
            y12 = sensor[index][NON_NIR]
            scale = fit_scale(y12, predicted)
            values.append(vector_metrics(y12, scale * predicted)["rel_l2"])
        values = np.asarray(values, dtype=float)
        rows.append({
            "a_variant": variant,
            "permutation": perm_index,
            "rel_l2_no_nir_mean": float(np.mean(values)),
            "rel_l2_no_nir_median": float(np.median(values)),
            "rel_l2_no_nir_q05": float(np.quantile(values, 0.05)),
            "rel_l2_no_nir_q95": float(np.quantile(values, 0.95)),
        })
    return pd.DataFrame(rows)


def main() -> None:
    (OUT / "data").mkdir(parents=True, exist_ok=True)
    (OUT / "figures").mkdir(parents=True, exist_ok=True)
    for old_figure in (OUT / "figures").glob("*.png"):
        old_figure.unlink()
    pairs = common.load_pairs()
    common.write_pairs_csv(pairs, OUT / "data" / "pairs_78.csv")
    sensor = common.sensor_matrix(pairs)
    truth = common.truth_matrix(pairs)

    per_sample_frames = []
    residual_frames = []
    for variant in VARIANTS:
        sample_rows, residuals = run_variant(pairs, sensor, truth, variant)
        per_sample_frames.append(sample_rows)
        for row_index, row in sample_rows.iterrows():
            for channel_index, channel in enumerate(CHANNELS):
                residual_frames.append({
                    "pair_index": row["pair_index"],
                    "pair_id": row["pair_id"],
                    "dataset": row["dataset"],
                    "batch": row["batch"],
                    "a_variant": variant,
                    "channel": channel,
                    "relative_residual": float(residuals[row_index, channel_index]),
                })
    per_sample = pd.concat(per_sample_frames, ignore_index=True)
    per_channel = pd.DataFrame(residual_frames)
    per_sample.to_csv(OUT / "data" / "A_check_per_sample.csv", index=False)

    channel_summary = (
        per_channel.groupby(["a_variant", "channel"], as_index=False)
        .agg(
            n=("relative_residual", "size"),
            median_relative_residual=("relative_residual", "median"),
            mean_relative_residual=("relative_residual", "mean"),
        )
    )
    channel_summary.to_csv(OUT / "data" / "A_check_per_channel.csv", index=False)

    batch_summary = (
        per_sample.groupby(["a_variant", "dataset", "batch"], as_index=False)
        .agg(
            n=("pair_index", "size"),
            rel_l2_no_nir_median=("rel_l2_no_nir", "median"),
            rel_l2_no_nir_mean=("rel_l2_no_nir", "mean"),
            cosine_no_nir_median=("cosine_no_nir", "median"),
            sam_no_nir_median=("sam_no_nir_deg", "median"),
            rel_l2_all13_median=("rel_l2_all13", "median"),
        )
    )
    batch_summary.to_csv(OUT / "data" / "A_check_per_batch.csv", index=False)

    label_rows = per_sample[per_sample["dataset"] == "G0_20261102"].copy()
    label_summary = (
        label_rows.groupby(["a_variant", "label"], as_index=False)
        .agg(
            n=("pair_index", "size"),
            rel_l2_no_nir_median=("rel_l2_no_nir", "median"),
            cosine_no_nir_median=("cosine_no_nir", "median"),
            sam_no_nir_median=("sam_no_nir_deg", "median"),
        )
    )
    label_summary.to_csv(OUT / "data" / "A_check_by_label.csv", index=False)

    variant_summary = (
        per_sample.groupby("a_variant", as_index=False)
        .agg(
            n=("pair_index", "size"),
            rel_l2_no_nir_median=("rel_l2_no_nir", "median"),
            rel_l2_no_nir_mean=("rel_l2_no_nir", "mean"),
            cosine_no_nir_median=("cosine_no_nir", "median"),
            sam_no_nir_median=("sam_no_nir_deg", "median"),
            rel_l2_all13_median=("rel_l2_all13", "median"),
            rel_l2_trunc475_median=("rel_l2_trunc475", "median"),
        )
    )
    variant_summary.to_csv(OUT / "data" / "A_variants_summary.csv", index=False)

    null_frames = [run_null(pairs, sensor, truth, variant) for variant in VARIANTS]
    null_frame = pd.concat(null_frames, ignore_index=True)
    null_frame.to_csv(OUT / "data" / "A_check_null_shuffle.csv", index=False)

    for variant in VARIANTS:
        subset = per_channel[per_channel["a_variant"] == variant]
        matrix = np.zeros((len(pairs), len(CHANNELS)))
        for index, pair in enumerate(pairs):
            row = subset[subset["pair_index"] == pair["pair_index"]]
            matrix[index] = row.set_index("channel").loc[CHANNELS, "relative_residual"].to_numpy(dtype=float)
        fig, axis = plt.subplots(figsize=(10.5, 9.0))
        image = axis.imshow(np.clip(matrix, 0.0, 2.0), aspect="auto", cmap="magma", vmin=0.0, vmax=2.0)
        axis.set_xticks(range(len(CHANNELS)))
        axis.set_xticklabels(CHANNELS, rotation=45, fontsize=8)
        axis.set_yticks(np.arange(0, len(pairs), 5))
        axis.set_yticklabels([
            f"{pairs[i]['dataset']}:{pairs[i]['tcs_id']:05d}" for i in range(0, len(pairs), 5)
        ], fontsize=6)
        axis.set_ylabel("pair")
        axis.set_title(f"{variant}: per-channel relative residual after per-sample scale")
        fig.colorbar(image, ax=axis, label="relative residual (clipped at 2)")
        fig.tight_layout()
        fig.savefig(OUT / "figures" / f"fig_A_residual_heatmap_{variant}.png", dpi=170)
        plt.close(fig)

    fig, axes = plt.subplots(1, 3, figsize=(16, 5.2), sharey=True)
    for axis, variant in zip(axes, VARIANTS):
        values = [
            per_channel[(per_channel["a_variant"] == variant) & (per_channel["channel"] == channel)]["relative_residual"].to_numpy()
            for channel in CHANNELS
        ]
        axis.boxplot(values, tick_labels=CHANNELS, showfliers=False)
        axis.set_title(variant)
        axis.tick_params(axis="x", rotation=60, labelsize=7)
        axis.set_ylabel("relative residual")
        axis.grid(axis="y", alpha=0.25)
    fig.suptitle("A forward check: per-channel residual")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_A_per_channel.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.5))
    labels = [f"{row.dataset}\n{row.batch}" for row in batch_summary.itertuples()]
    for variant in VARIANTS:
        subset = batch_summary[batch_summary["a_variant"] == variant]
        axes[0].plot(range(len(subset)), subset["rel_l2_no_nir_median"], marker="o", label=variant)
        axes[1].plot(range(len(subset)), subset["sam_no_nir_median"], marker="o", label=variant)
    axes[0].set_xticks(range(len(labels)))
    axes[0].set_xticklabels(labels, rotation=30, ha="right", fontsize=7)
    axes[0].set_ylabel("median relative L2")
    axes[0].set_title("A check by batch")
    axes[1].set_xticks(range(len(labels)))
    axes[1].set_xticklabels(labels, rotation=30, ha="right", fontsize=7)
    axes[1].set_ylabel("median SAM (deg)")
    axes[1].set_title("A check by batch")
    for axis in axes:
        axis.grid(alpha=0.25)
        axis.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_A_by_batch.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.3))
    x_positions = np.arange(len(VARIANTS))
    axes[0].bar(x_positions, variant_summary["rel_l2_no_nir_median"], color="#1f77b4")
    axes[0].set_xticks(x_positions)
    axes[0].set_xticklabels(VARIANTS)
    axes[0].set_ylabel("median relative L2")
    axes[0].set_title("Forward residual: no NIR")
    axes[0].grid(axis="y", alpha=0.25)
    axes[1].bar(x_positions, variant_summary["sam_no_nir_median"], color="#ff7f0e")
    axes[1].set_xticks(x_positions)
    axes[1].set_xticklabels(VARIANTS)
    axes[1].set_ylabel("median SAM (deg)")
    axes[1].set_title("Forward angle: no NIR")
    axes[1].grid(axis="y", alpha=0.25)
    fig.suptitle("A variants: R1/R2/R3, 10 nm")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_A_variant_comparison.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(7.5, 6.0))
    r1_A = common.load_A("R1")[1]
    r1_rows = per_sample[per_sample["a_variant"] == "R1"].set_index("pair_index")
    for channel_index, channel in enumerate(CHANNELS):
        if channel == "nir":
            continue
        measured = []
        predicted = []
        for index, pair in enumerate(pairs):
            scale = float(r1_rows.loc[pair["pair_index"], "scale_no_nir"])
            predicted.append(scale * (r1_A @ truth[index])[channel_index])
            measured.append(sensor[index, channel_index])
        axis.scatter(measured, predicted, s=10, label=channel, alpha=0.65)
    axis.set_xscale("log")
    axis.set_yscale("log")
    axis.set_xlabel("measured channel response")
    axis.set_ylabel("predicted channel response, s*A*x")
    axis.set_title("R1 forward check: predicted vs measured")
    axis.grid(alpha=0.25, which="both")
    axis.legend(fontsize=6, ncol=2, frameon=False)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_A_pred_vs_meas.png", dpi=170)
    plt.close(fig)

    null_summary = (
        null_frame.groupby("a_variant", as_index=False)
        .agg(
            permutations=("permutation", "size"),
            rel_l2_no_nir_median_mean=("rel_l2_no_nir_median", "mean"),
            rel_l2_no_nir_median_min=("rel_l2_no_nir_median", "min"),
            rel_l2_no_nir_median_max=("rel_l2_no_nir_median", "max"),
        )
    )
    null_summary.to_csv(OUT / "data" / "A_check_null_summary.csv", index=False)

    readme = [
        "# E2 A check: 78 pairs",
        "",
        "Status: exploratory. Relative forward consistency only; no absolute SPD claim.",
        "",
        "## Inputs",
        "",
        "- 78 pairs: G0 10 + E4 68.",
        "- A variants: 20261117 R1, R2, R3, 10 nm grid.",
        "- Common grid: 400-780 nm, 10 nm.",
        "- TCS: raw/(gain*T_ms), no dark subtraction.",
        "- HPCS: per-sample peak-normalized.",
        "",
        "## Method",
        "",
        "- For each sample: s = argmin ||s*A*x - y||; yhat = s*A*x.",
        "- Primary metric excludes NIR; all-13 and NIR are reported separately.",
        "- No per-channel scale fitting.",
        "- A is not power-normalized according to 20261117 meta; absolute scale is not interpreted.",
        "",
        "## Outputs",
        "",
        "- `data/pairs_78.csv`",
        "- `data/A_check_per_sample.csv`",
        "- `data/A_check_per_channel.csv`",
        "- `data/A_check_per_batch.csv`",
        "- `data/A_check_by_label.csv`",
        "- `data/A_variants_summary.csv`",
        "- `data/A_check_null_shuffle.csv`",
        "- `data/A_check_null_summary.csv`",
        "- `figures/`",
        "",
        "## Results",
        "",
        "```text",
        variant_summary.to_string(index=False),
        "```",
        "",
        "R1 by batch:",
        "",
        "```text",
        batch_summary[batch_summary["a_variant"] == "R1"].to_string(index=False),
        "```",
        "",
        "Null shuffle:",
        "",
        "```text",
        null_summary.to_string(index=False),
        "```",
        "",
        "## Caveats",
        "",
        "- G0 and E4 are not independent identically distributed sets.",
        "- E4 batch3 is anomalous in this run (R1 median rel-L2 0.5291, worse than the shuffled null median 0.3418); check pairing, source, and geometry before interpreting.",
        "- E4 pairing is by file order; physical source labels and wall clock are missing.",
        "- G0 labels are descriptive only; no physical source split.",
        "- NIR is not valid for a 400-800 nm monochromator scan.",
        "- 400-470 nm and 790-800 nm were suspect in earlier A work; this run uses 400-780.",
        "- Do not use these numbers as formal G2 or paper accuracy claims.",
        "",
    ]
    (OUT / "README.md").write_text("\n".join(readme), encoding="utf-8")
    print(f"wrote {OUT}")
    print(variant_summary.to_string(index=False))


if __name__ == "__main__":
    main()
