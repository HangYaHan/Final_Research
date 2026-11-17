#!/usr/bin/env python
"""Run leave-one-out reconstruction on all 68 TCS3448/HPCS pairs."""

from __future__ import annotations

import argparse
import csv
import importlib.util
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
PAIR_ROOT = ROOT / "src" / "E4" / "raw" / "20261104_E4_pairs_68"
DEFAULT_OUT = ROOT / "src" / "E4" / "processed" / "20261104_E4_pairs_68" / "68pairs_loo"
BATCHES = ("batch1_31", "batch2_23", "batch3_14")
METHODS = ["PCA", "PCA+Ridge", "PCA+XGBoost", "PCA+MLP"]
COLORS = {
    "PCA": "#1f77b4",
    "PCA+Ridge": "#2ca02c",
    "PCA+XGBoost": "#9467bd",
    "PCA+MLP": "#d62728",
}

spec = importlib.util.spec_from_file_location(
    "analysis", ROOT / "src" / "E4" / "scripts" / "analyze_31_pca.py"
)
analysis = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analysis)


def load_pairs() -> list[dict[str, object]]:
    pairs: list[dict[str, object]] = []
    for batch in BATCHES:
        tcs_paths = sorted((PAIR_ROOT / batch / "tcs").glob("S*.CSV"))
        hpcs_paths = sorted((PAIR_ROOT / batch / "hpcs").glob("OHS-*.csv"))
        if len(tcs_paths) != len(hpcs_paths):
            raise SystemExit(f"{batch}: TCS {len(tcs_paths)} != HPCS {len(hpcs_paths)}")
        for tcs_path, hpcs_path in zip(tcs_paths, hpcs_paths):
            pairs.append({
                "batch": batch,
                "tcs_path": tcs_path,
                "hpcs_path": hpcs_path,
                "tcs": analysis.read_tcs(tcs_path),
                "hpcs": analysis.read_ohs(hpcs_path),
            })
    if len(pairs) != 68:
        raise SystemExit(f"expected 68 pairs, got {len(pairs)}")
    return pairs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)

    pairs = load_pairs()
    n_samples = len(pairs)
    sensor = np.asarray(
        [item["tcs"]["raw"] / (item["tcs"]["gain_value"] * item["tcs"]["T_ms"]) for item in pairs],
        dtype=float,
    )
    truth = np.asarray([item["hpcs"]["spectrum"] for item in pairs], dtype=float)
    truth_norm = np.asarray([analysis.peak_normalize(item) for item in truth], dtype=float)

    with (out / "pairing_68.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["index", "batch", "tcs_file", "hpcs_file", "tcs_id", "ms", "T_ms", "gain", "sat"])
        for index, item in enumerate(pairs, start=1):
            tcs = item["tcs"]
            writer.writerow([
                index,
                item["batch"],
                f"{item['batch']}/tcs/{item['tcs_path'].name}",
                f"{item['batch']}/hpcs/{item['hpcs_path'].name}",
                tcs["id"], tcs["ms"], tcs["T_ms"], tcs["gain"], tcs["sat"],
            ])

    with (out / "preprocess_68.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow([
            "index", "batch", "tcs_id", "T_ms", "gain", "sat",
            *[f"x_{channel}" for channel in analysis.CHANNELS], "hpcs_peak",
        ])
        for index, item in enumerate(pairs):
            tcs = item["tcs"]
            writer.writerow([
                index + 1, item["batch"], tcs["id"], tcs["T_ms"], tcs["gain"], tcs["sat"],
                *[f"{value:.10f}" for value in sensor[index]],
                f"{float(np.max(truth[index])):.10f}",
            ])

    with (out / "truth_68.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow([
            "index", "batch", "tcs_file", "hpcs_file",
            *[f"wl_{float(wavelength):.1f}" for wavelength in analysis.GRID],
        ])
        for index, item in enumerate(pairs):
            writer.writerow([
                index + 1,
                item["batch"],
                item["tcs_path"].name,
                item["hpcs_path"].name,
                *[f"{value:.10f}" for value in truth_norm[index]],
            ])

    metrics_rows: list[dict[str, object]] = []
    recon_rows: list[dict[str, object]] = []
    for index in range(n_samples):
        train = [item for item in range(n_samples) if item != index]
        predictions = analysis.fit_predict_fold(
            sensor[train], truth_norm[train], sensor[index],
        )
        for method in METHODS:
            prediction = predictions[method]
            values = analysis.metrics(prediction, truth[index])
            metrics_rows.append({
                "index": index + 1,
                "batch": pairs[index]["batch"],
                "tcs_file": pairs[index]["tcs_path"].name,
                "hpcs_file": pairs[index]["hpcs_path"].name,
                "method": method,
                "rel_l2": values["rel_l2"],
                "sam_deg": values["sam_deg"],
                "peak_truth_nm": values["peak_truth_nm"],
                "peak_pred_nm": values["peak_pred_nm"],
                "centroid_truth_nm": values["centroid_truth_nm"],
                "centroid_pred_nm": values["centroid_pred_nm"],
            })
            for wavelength, value in zip(analysis.GRID, prediction):
                recon_rows.append({
                    "index": index + 1,
                    "batch": pairs[index]["batch"],
                    "tcs_file": pairs[index]["tcs_path"].name,
                    "hpcs_file": pairs[index]["hpcs_path"].name,
                    "method": method,
                    "wavelength_nm": float(wavelength),
                    "reconstruction": float(value),
                })
        print(f"fold {index + 1}/{n_samples}")

    with (out / "metrics_68_per_sample.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(metrics_rows[0].keys()))
        writer.writeheader()
        for row in metrics_rows:
            writer.writerow({
                **row,
                "rel_l2": f"{row['rel_l2']:.10f}",
                "sam_deg": f"{row['sam_deg']:.10f}",
                "peak_truth_nm": f"{row['peak_truth_nm']:.4f}",
                "peak_pred_nm": f"{row['peak_pred_nm']:.4f}",
                "centroid_truth_nm": f"{row['centroid_truth_nm']:.6f}",
                "centroid_pred_nm": f"{row['centroid_pred_nm']:.6f}",
            })

    with (out / "recon_68.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(recon_rows[0].keys()))
        writer.writeheader()
        for row in recon_rows:
            writer.writerow({
                **row,
                "wavelength_nm": f"{row['wavelength_nm']:.1f}",
                "reconstruction": f"{row['reconstruction']:.10f}",
            })

    summary_rows: list[dict[str, object]] = []
    for method in METHODS:
        rows = [row for row in metrics_rows if row["method"] == method]
        rel = np.asarray([float(row["rel_l2"]) for row in rows], dtype=float)
        sam = np.asarray([float(row["sam_deg"]) for row in rows], dtype=float)
        summary_rows.append({
            "method": method,
            "n": len(rows),
            "rel_l2_mean": float(np.mean(rel)),
            "rel_l2_median": float(np.median(rel)),
            "sam_deg_mean": float(np.mean(sam)),
            "sam_deg_median": float(np.median(sam)),
        })
    with (out / "summary_68.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)

    sample_scores = {}
    for index in range(1, n_samples + 1):
        values = [float(row["rel_l2"]) for row in metrics_rows if row["index"] == index]
        sample_scores[index] = float(np.mean(values))
    ranked = sorted(sample_scores, key=sample_scores.get)
    representative = {
        "best": ranked[0],
        "median": ranked[len(ranked) // 2],
        "worst": ranked[-1],
    }

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.3))
    labels = METHODS
    axes[0].bar(labels, [row["rel_l2_mean"] for row in summary_rows], color="#1f77b4")
    axes[0].set_ylabel("mean relative L2")
    axes[0].tick_params(axis="x", rotation=25)
    axes[0].grid(axis="y", alpha=0.25)
    axes[1].bar(labels, [row["sam_deg_mean"] for row in summary_rows], color="#ff7f0e")
    axes[1].set_ylabel("mean SAM (deg)")
    axes[1].tick_params(axis="x", rotation=25)
    axes[1].grid(axis="y", alpha=0.25)
    fig.suptitle("68 paired TCS3448 / HPCS captures: LOO reconstruction")
    fig.tight_layout()
    fig.savefig(out / "fig_metrics_68pairs.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.3))
    rel_groups = [[float(row["rel_l2"]) for row in metrics_rows if row["method"] == method] for method in METHODS]
    sam_groups = [[float(row["sam_deg"]) for row in metrics_rows if row["method"] == method] for method in METHODS]
    axes[0].boxplot(rel_groups, tick_labels=METHODS, showfliers=False)
    axes[0].set_ylabel("relative L2")
    axes[0].tick_params(axis="x", rotation=25)
    axes[0].grid(axis="y", alpha=0.25)
    axes[1].boxplot(sam_groups, tick_labels=METHODS, showfliers=False)
    axes[1].set_ylabel("SAM (deg)")
    axes[1].tick_params(axis="x", rotation=25)
    axes[1].grid(axis="y", alpha=0.25)
    fig.suptitle("68 pairs: per-sample LOO error distribution")
    fig.tight_layout()
    fig.savefig(out / "fig_metrics_by_sample_68pairs.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(3, 1, figsize=(9, 10), sharex=True)
    for axis, (label, index) in zip(axes, representative.items()):
        axis.plot(analysis.GRID, truth_norm[index - 1], color="black", linewidth=2.0, label="HPCS truth")
        for method in METHODS:
            values = [
                float(row["reconstruction"])
                for row in recon_rows
                if row["index"] == index and row["method"] == method
            ]
            axis.plot(analysis.GRID, values, color=COLORS[method], linewidth=1.3, label=method)
        item = pairs[index - 1]
        axis.set_title(
            f"{label}: pair {index}, {item['batch']}, {item['tcs_path'].name}, "
            f"mean rel-L2={sample_scores[index]:.4f}"
        )
        axis.set_xlim(400, 780)
        axis.set_ylim(0, 1.05)
        axis.set_ylabel("peak-normalized")
        axis.grid(alpha=0.25)
    axes[0].legend(fontsize=7, ncol=3, frameon=False)
    axes[-1].set_xlabel("wavelength (nm)")
    fig.suptitle("68 pairs: representative LOO reconstructions")
    fig.tight_layout()
    fig.savefig(out / "fig_recon_methods_68pairs.png", dpi=170)
    plt.close(fig)

    report = [
        "# 68 paired TCS3448 / HPCS: LOO reconstruction",
        "",
        "Status: exploratory. Relative spectral shape only; no absolute SPD claim.",
        "",
        "- Training pairs: 68 = batch1 31 + batch2 23 + batch3 14.",
        "- Validation: leave-one-out; each sample is excluded from its training fold.",
        "- Current frames are excluded.",
        "- TCS input: raw/(gain*T).",
        "- HPCS target: peak-normalized, 400-780 nm, 1 nm.",
        "- PCA components: k=8.",
        "- Methods: PCA, PCA+Ridge, PCA+XGBoost, PCA+MLP.",
        "",
        "## Summary",
        "",
        "| method | n | rel-L2 mean | rel-L2 median | SAM mean | SAM median |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for row in summary_rows:
        report.append(
            f"| {row['method']} | {row['n']} | {row['rel_l2_mean']:.4f} | "
            f"{row['rel_l2_median']:.4f} | {row['sam_deg_mean']:.2f} | {row['sam_deg_median']:.2f} |"
        )
    report.extend([
        "",
        "## Representative samples",
        "",
        f"- best: pair {representative['best']}, mean rel-L2={sample_scores[representative['best']]:.4f}",
        f"- median: pair {representative['median']}, mean rel-L2={sample_scores[representative['median']]:.4f}",
        f"- worst: pair {representative['worst']}, mean rel-L2={sample_scores[representative['worst']]:.4f}",
        "",
        "## Caveats",
        "",
        "- 68 samples are not independent; no physical source labels.",
        "- Pairing is by file order, not by per-sample wall clock.",
        "- Leave-one-out is not a substitute for physical-source-grouped validation.",
        "- Do not use these numbers as a formal E4 result or as generalization evidence.",
        "",
        "## Files",
        "",
        "- `pairing_68.csv`",
        "- `preprocess_68.csv`",
        "- `truth_68.csv`",
        "- `recon_68.csv`",
        "- `metrics_68_per_sample.csv`",
        "- `summary_68.csv`",
        "- `fig_metrics_68pairs.png`",
        "- `fig_metrics_by_sample_68pairs.png`",
        "- `fig_recon_methods_68pairs.png`",
        "",
    ])
    (out / "report.md").write_text("\n".join(report), encoding="utf-8")
    print(f"wrote {out}")
    print(f"representative {representative}")


if __name__ == "__main__":
    main()
