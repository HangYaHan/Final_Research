#!/usr/bin/env python
"""Figures for the legacy 13x261 A interpolated to 381 points."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "src" / "E4" / "processed" / "legacy_interp_381"
FIGURES = OUT / "figures"

COLORS = {
    "NNLS": "#d62728",
    "smooth": "#ff7f0e",
    "PCA+Ridge": "#1f77b4",
    "PCA+MLP": "#2ca02c",
}


def peak_normalize(values: np.ndarray) -> np.ndarray:
    values = np.clip(np.asarray(values, dtype=float), 0.0, None)
    peak = float(np.max(values))
    if peak <= 0.0:
        return np.zeros_like(values)
    return values / peak


def read_per_sample() -> list[dict[str, str]]:
    with (OUT / "per_sample.csv").open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def pick_category_indices(categories: np.ndarray) -> list[int]:
    chosen: list[int] = []
    for category in ["LED", "INC", "Halo"]:
        matches = np.flatnonzero(categories == category)
        if len(matches):
            chosen.append(int(matches[0]))
    for index in range(len(categories)):
        if index not in chosen:
            chosen.append(index)
        if len(chosen) >= 3:
            break
    return chosen[:3]


def plot_synthetic_examples(data: np.lib.npyio.NpzFile, categories: np.ndarray) -> None:
    grid = data["grid"]
    truth = data["synthetic_true"]
    methods = {
        "NNLS": data["synthetic_nnls"],
        "smooth": data["synthetic_smooth"],
        "PCA+Ridge": data["synthetic_pca_ridge"],
        "PCA+MLP": data["synthetic_pca_mlp"],
    }
    sample_ids = data["synthetic_sample_ids"]
    indices = pick_category_indices(categories)
    figure, axes = plt.subplots(len(indices), 1, figsize=(10.5, 3.2 * len(indices)), sharex=True)
    axes = np.atleast_1d(axes)
    for axis, index in zip(axes, indices):
        axis.plot(grid, peak_normalize(truth[index]), color="black", linewidth=2.4, linestyle="--", label="reference")
        for name, values in methods.items():
            axis.plot(grid, peak_normalize(values[index]), color=COLORS[name], linewidth=1.4, label=name)
        axis.set_ylabel("normalized")
        axis.set_title(f"{sample_ids[index]}  ({categories[index]})", loc="left", fontsize=10)
        axis.set_xlim(400.0, 780.0)
        axis.set_ylim(0.0, 1.08)
        axis.grid(alpha=0.25)
    axes[0].legend(loc="upper right", ncol=5, fontsize=8, frameon=False)
    axes[-1].set_xlabel("wavelength (nm)")
    figure.suptitle("Legacy A interpolated to 381 points: synthetic test examples", fontsize=11)
    figure.tight_layout()
    figure.savefig(FIGURES / "fig01_synthetic_examples.png", dpi=170)
    plt.close(figure)


def plot_error_box(rows: list[dict[str, str]]) -> None:
    order = ["NNLS", "smooth", "PCA+Ridge", "PCA+MLP"]
    values = [
        [float(row["rel_l2"]) for row in rows if row["dataset"] == "synthetic_public" and row["method"] == method]
        for method in order
    ]
    figure, axis = plt.subplots(figsize=(7.8, 4.6))
    box = axis.boxplot(values, tick_labels=order, patch_artist=True, widths=0.55)
    for patch, method in zip(box["boxes"], order):
        patch.set_facecolor(COLORS[method])
        patch.set_alpha(0.35)
    for index, series in enumerate(values, start=1):
        axis.scatter(np.full(len(series), index), series, color=COLORS[order[index - 1]], s=16, alpha=0.7, zorder=3)
        axis.scatter(index, np.mean(series), color="black", marker="D", s=32, zorder=4)
    axis.set_yscale("log")
    axis.set_ylabel("rel-L2 (log scale)")
    axis.set_title("Synthetic test: shape error on 35 held-out spectra", fontsize=10)
    axis.grid(axis="y", alpha=0.25)
    figure.tight_layout()
    figure.savefig(FIGURES / "fig02_synthetic_rel_l2_box.png", dpi=170)
    plt.close(figure)


def plot_real_examples(data: np.lib.npyio.NpzFile) -> None:
    grid = data["grid"]
    panels = [
        ("six_ids", "six_true", "six_nnls", "six_smooth", "Old SIX / legacy A"),
        ("g0_ids", "g0_true", "g0_nnls", "g0_smooth", "G0 current y / legacy A"),
    ]
    figure, axes = plt.subplots(2, 2, figsize=(11.5, 7.0), sharex=True)
    for row_index, (ids_key, true_key, nnls_key, smooth_key, title) in enumerate(panels):
        ids = data[ids_key]
        truth = data[true_key]
        nnls = data[nnls_key]
        smooth = data[smooth_key]
        for column in range(2):
            axis = axes[row_index, column]
            if column >= len(ids):
                axis.axis("off")
                continue
            axis.plot(grid, peak_normalize(truth[column]), color="black", linewidth=2.4, linestyle="--", label="reference")
            axis.plot(grid, peak_normalize(nnls[column]), color=COLORS["NNLS"], linewidth=1.4, label="NNLS")
            axis.plot(grid, peak_normalize(smooth[column]), color=COLORS["smooth"], linewidth=1.4, label="smooth")
            axis.set_title(f"{title}: {ids[column]}", fontsize=9, loc="left")
            axis.set_xlim(400.0, 780.0)
            axis.set_ylim(0.0, 1.08)
            axis.grid(alpha=0.25)
            if column == 0:
                axis.set_ylabel("normalized")
            if row_index == 1:
                axis.set_xlabel("wavelength (nm)")
    axes[0, 0].legend(loc="upper right", fontsize=8, frameon=False)
    figure.suptitle("Real-data checks with the legacy A", fontsize=11)
    figure.tight_layout()
    figure.savefig(FIGURES / "fig03_real_examples.png", dpi=170)
    plt.close(figure)


def plot_a_curves() -> None:
    table = np.genfromtxt(OUT / "a_interp_381.csv", delimiter=",", names=True)
    grid = table["wavelength_nm"]
    names = [name for name in table.dtype.names if name != "wavelength_nm"]
    figure, axis = plt.subplots(figsize=(8.8, 5.2))
    colors = plt.cm.viridis(np.linspace(0.05, 0.95, len(names)))
    for name, color in zip(names, colors):
        axis.plot(grid, peak_normalize(table[name]), linewidth=1.3, color=color, label=name)
    axis.set_xlim(400.0, 780.0)
    axis.set_ylim(0.0, 1.05)
    axis.set_xlabel("wavelength (nm)")
    axis.set_ylabel("per-channel peak normalized")
    axis.set_title("Legacy A interpolated to 381 points", fontsize=10)
    axis.grid(alpha=0.25)
    axis.legend(ncol=4, fontsize=7, frameon=False, loc="upper left")
    figure.tight_layout()
    figure.savefig(FIGURES / "fig04_a_interp_channels.png", dpi=170)
    plt.close(figure)


def plot_pca_variance() -> None:
    table = np.genfromtxt(OUT / "pca_variance.csv", delimiter=",", names=True)
    ratios = table["explained_variance_ratio"]
    components = np.arange(1, len(ratios) + 1)
    cumulative = np.cumsum(ratios)
    figure, axis = plt.subplots(figsize=(7.5, 4.5))
    axis.bar(components, ratios, color="#1f77b4", alpha=0.55, label="individual")
    axis.plot(components, cumulative, color="#d62728", marker="o", markersize=3, label="cumulative")
    axis.set_xlabel("component")
    axis.set_ylabel("explained variance ratio")
    axis.set_ylim(0.0, 1.05)
    axis.set_title("PCA on 228 public SPDs (training + validation)", fontsize=10)
    axis.grid(axis="y", alpha=0.25)
    axis.legend(frameon=False)
    figure.tight_layout()
    figure.savefig(FIGURES / "fig05_pca_variance.png", dpi=170)
    plt.close(figure)


def main() -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    data = np.load(OUT / "reconstructions.npz")
    categories = data["synthetic_categories"]
    rows = read_per_sample()
    plot_synthetic_examples(data, categories)
    plot_error_box(rows)
    plot_real_examples(data)
    plot_a_curves()
    plot_pca_variance()
    print(f"wrote {FIGURES}")


if __name__ == "__main__":
    main()
