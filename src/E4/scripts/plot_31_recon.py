#!/usr/bin/env python
"""Plot 31 TCS3448 reconstruction vs HPCS truth for all PCA methods."""

from __future__ import annotations

import argparse
import csv
import importlib.util
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(r"D:\Code\Final_Research")
PAIR_ROOT = ROOT / "src" / "E4" / "raw" / "20261104_E4_pairs_68"
DEFAULT_RUN = PAIR_ROOT / "batch1_31" / "tcs"
DEFAULT_REF = PAIR_ROOT / "batch1_31" / "hpcs"
DEFAULT_OUT = ROOT / "src" / "E4" / "processed" / "20261104_E4_pairs_68" / "batch1_31_pca"
RUN = DEFAULT_RUN
REF = DEFAULT_REF
OUT = DEFAULT_OUT
GRID = np.arange(400.0, 781.0, 1.0)
METHODS = ["PCA", "PCA+Ridge", "PCA+XGBoost", "PCA+MLP"]
COLORS = {
    "PCA": "#1f77b4",
    "PCA+Ridge": "#2ca02c",
    "PCA+XGBoost": "#9467bd",
    "PCA+MLP": "#d62728",
}

spec = importlib.util.spec_from_file_location("analysis", ROOT / "src" / "E4" / "scripts" / "analyze_31_pca.py")
analysis = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analysis)
peak_normalize = analysis.peak_normalize


def read_truth() -> dict[int, np.ndarray]:
    files = sorted(REF.glob("OHS-*.csv"))
    out = {}
    for index, path in enumerate(files, start=1):
        out[index] = peak_normalize(analysis.read_ohs(path)["spectrum"])
    return out


def read_reconstructions() -> tuple[dict[tuple[int, str], np.ndarray], list[dict[str, str]]]:
    data: dict[tuple[int, str], np.ndarray] = {}
    for method in METHODS:
        data.update({(sample, method): np.zeros_like(GRID) for sample in range(1, 32)})
    with (OUT / "recon_pca.csv").open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            sample = int(row["sample_id"])
            method = row["method"]
            wavelength = float(row["wavelength_nm"])
            index = int(round(wavelength - GRID[0]))
            data[(sample, method)][index] = float(row["reconstruction"])
    with (OUT / "metrics_pca.csv").open(encoding="utf-8", newline="") as handle:
        metrics = list(csv.DictReader(handle))
    return data, metrics


def main() -> None:
    global RUN, REF, OUT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, default=DEFAULT_RUN)
    parser.add_argument("--ref", type=Path, default=DEFAULT_REF)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    RUN = args.run.resolve()
    REF = args.ref.resolve()
    OUT = args.out.resolve()
    truth = read_truth()
    reconstructions, metrics = read_reconstructions()

    with (OUT / "recon_truth.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["sample_id", "method", "wavelength_nm", "truth", "reconstruction"])
        for sample in range(1, 32):
            for method in METHODS:
                for wavelength, truth_value, recon_value in zip(
                    GRID, truth[sample], reconstructions[(sample, method)]
                ):
                    writer.writerow([sample, method, float(wavelength), float(truth_value), float(recon_value)])

    mlp_rows = [row for row in metrics if row["method"] == "PCA+MLP"]
    ordered = sorted(mlp_rows, key=lambda row: float(row["rel_l2"]))
    representative = [
        ("best", int(ordered[0]["sample_id"]), float(ordered[0]["rel_l2"])),
        ("median", int(ordered[len(ordered) // 2]["sample_id"]), float(ordered[len(ordered) // 2]["rel_l2"])),
        ("worst", int(ordered[-1]["sample_id"]), float(ordered[-1]["rel_l2"])),
    ]

    rows, cols = 7, 5
    figure, axes = plt.subplots(rows, cols, figsize=(18, 21), sharex=True, sharey=True)
    for sample in range(1, 32):
        row = (sample - 1) // cols
        col = (sample - 1) % cols
        axis = axes[row, col]
        axis.plot(GRID, truth[sample], color="black", linewidth=1.8, label="HPCS truth")
        for method in METHODS:
            axis.plot(GRID, reconstructions[(sample, method)], color=COLORS[method], linewidth=0.9, label=method)
        axis.set_xlim(400, 780)
        axis.set_ylim(0, 1.05)
        axis.set_title(f"S{sample:02d}", fontsize=8)
        axis.tick_params(labelsize=6, length=2)
        axis.grid(alpha=0.2)
    for sample in range(31, rows * cols):
        axes[sample // cols, sample % cols].axis("off")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    figure.legend(handles, labels, loc="lower center", ncol=6, fontsize=9,
                  frameon=False, bbox_to_anchor=(0.5, 0.002))
    figure.suptitle("31 paired captures: HPCS truth vs PCA reconstructions", fontsize=13, y=0.995)
    figure.tight_layout(rect=(0, 0.018, 1, 0.985))
    figure.savefig(OUT / "fig_recon_grid.png", dpi=150)
    plt.close(figure)

    figure, axes = plt.subplots(1, 3, figsize=(18, 4.8), sharey=True)
    for axis, (kind, sample, rel_l2) in zip(axes, representative):
        axis.plot(GRID, truth[sample], color="black", linewidth=2.0, label="HPCS truth")
        for method in METHODS:
            axis.plot(GRID, reconstructions[(sample, method)], color=COLORS[method],
                      linewidth=1.1, label=method)
        axis.set_xlim(400, 780)
        axis.set_ylim(0, 1.05)
        axis.set_title(f"{kind}: S{sample:02d} (MLP rel-L2={rel_l2:.3f})", fontsize=9)
        axis.set_xlabel("wavelength (nm)")
        axis.grid(alpha=0.25)
    axes[0].set_ylabel("peak-normalized")
    handles, labels = axes[0].get_legend_handles_labels()
    figure.legend(handles, labels, loc="lower center", ncol=6, fontsize=9,
                  frameon=False, bbox_to_anchor=(0.5, 0.002))
    figure.suptitle("Representative paired captures: all PCA methods", fontsize=12, y=0.98)
    figure.tight_layout(rect=(0, 0.08, 1, 0.94))
    figure.savefig(OUT / "fig_recon_methods.png", dpi=170)
    plt.close(figure)

    samples = np.arange(1, 32)
    figure, axes = plt.subplots(2, 1, figsize=(12, 7), sharex=True)
    for method in METHODS:
        method_rows = sorted(
            [row for row in metrics if row["method"] == method],
            key=lambda row: int(row["sample_id"]),
        )
        rel = np.asarray([float(row["rel_l2"]) for row in method_rows])
        sam = np.asarray([float(row["sam_deg"]) for row in method_rows])
        axes[0].plot(samples, rel, marker="o", markersize=2.5, linewidth=1, label=method, color=COLORS[method])
        axes[1].plot(samples, sam, marker="o", markersize=2.5, linewidth=1, label=method, color=COLORS[method])
    axes[0].set_ylabel("relative L2")
    axes[1].set_ylabel("SAM (deg)")
    axes[1].set_xlabel("sample order")
    axes[0].set_xticks(samples)
    axes[0].tick_params(axis="x", labelsize=6)
    for axis in axes:
        axis.grid(alpha=0.25)
    axes[0].legend(ncol=5, fontsize=8, frameon=False)
    figure.suptitle("Per-sample reconstruction metrics")
    figure.tight_layout()
    figure.savefig(OUT / "fig_recon_metrics_by_sample.png", dpi=170)
    plt.close(figure)

    with (OUT / "report.md").open("a", encoding="utf-8") as handle:
        handle.write("\n## Added comparison figures\n\n")
        handle.write("- `fig_recon_grid.png`: 31 panels, HPCS truth + all four PCA methods.\n")
        handle.write("- `fig_recon_methods.png`: best/median/worst samples, HPCS truth + all methods.\n")
        handle.write("- `fig_recon_metrics_by_sample.png`: per-sample relative L2 and SAM.\n")
        handle.write("- `recon_truth.csv`: truth + reconstruction long table.\n")

    print("wrote", OUT)
    print("representative", representative)


if __name__ == "__main__":
    main()

