#!/usr/bin/env python
"""Make explanatory plots for E1-TG S1 preliminary results."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
LABELS = ["F1", "F2", "FZ", "F3", "F4", "FY", "F5", "FXL", "F6", "F7", "F8", "NIR", "VIS"]
GAINS = [0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048]
REPRESENTATIVE = ["fz", "f4", "fxl", "f6", "f7", "vis"]
LOW_T = {"f1", "f2", "f8", "nir"}
LOW_G = {"f1", "f8", "nir"}
CLEAN_T = [c for c in CHANNELS if c not in LOW_T]
CLEAN_G = [c for c in CHANNELS if c not in LOW_G]


def read_means(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def group_means(rows: list[dict[str, str]], key: str) -> tuple[list[float], np.ndarray]:
    keys = sorted({float(row[key]) for row in rows})
    means = []
    for value in keys:
        selected = [row for row in rows if float(row[key]) == value]
        means.append([np.mean([float(row[f"mean_{c}"]) for row in selected]) for c in CHANNELS])
    return keys, np.asarray(means)


def color_map() -> dict[str, tuple[float, float, float]]:
    cmap = plt.get_cmap("turbo")
    return {channel: cmap(index / (len(CHANNELS) - 1)) for index, channel in enumerate(CHANNELS)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", type=Path, default=ROOT / "src" / "E1" / "processed" / "20261102_E1_TG_S1")
    args = parser.parse_args()
    run = args.run.resolve()
    figures = run / "figures"
    figures.mkdir(parents=True, exist_ok=True)

    rows = read_means(run / "samples_mean.csv")
    t_rows = [row for row in rows if row["block"] == "T"]
    g_rows = [row for row in rows if row["block"] == "G1"]
    t_values, t_means = group_means(t_rows, "T_ms")
    gains, g_means = group_means(g_rows, "gain_idx")
    gain_values = np.asarray([GAINS[int(index)] for index in gains], dtype=float)
    colors = color_map()
    colors_clean = plt.get_cmap("viridis")(np.linspace(0, 1, len(CHANNELS)))

    # Figure 1: T raw log-log + normalized.
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.8))
    for channel in CHANNELS:
        index = CHANNELS.index(channel)
        axes[0].plot(t_values, t_means[:, index], marker="o", lw=1.2, label=LABELS[index], color=colors[channel], linestyle="--" if channel in LOW_T else "-")
    axes[0].set_xscale("log", base=2)
    axes[0].set_yscale("log")
    axes[0].set(xlabel="integration time (ms)", ylabel="mean raw counts", title="T sweep: raw counts (all channels; dashed = low signal)")
    axes[0].grid(alpha=0.3, which="both")
    axes[0].legend(fontsize=7, ncol=2)
    ref_index = int(np.argmin(np.abs(np.asarray(t_values) - 100.08)))
    for channel in CHANNELS:
        index = CHANNELS.index(channel)
        normalized = t_means[:, index] / np.asarray(t_values)
        ref = normalized[ref_index]
        axes[1].plot(t_values, normalized / ref, marker="o", lw=1.2, color=colors[channel], label=LABELS[index])
    axes[1].axhline(1.0, color="black", lw=0.8, ls="--")
    axes[1].set_xscale("log", base=2)
    axes[1].set(xlabel="integration time (ms)", ylabel="z/T normalized at 100.08 ms", title="T sweep: normalized (all channels)")
    axes[1].grid(alpha=0.3, which="both")
    axes[1].legend(fontsize=7, ncol=2)
    fig.suptitle("E1-TG S1 preliminary: integration-time linearity")
    fig.tight_layout()
    fig.savefig(figures / "fig01_T_linearity.png", dpi=180)
    plt.close(fig)

    # Figure 2: T heatmap, all channels; low-signal rows masked.
    t_ratio = []
    for channel in CHANNELS:
        index = CHANNELS.index(channel)
        normalized = t_means[:, index] / np.asarray(t_values)
        ref = normalized[ref_index]
        t_ratio.append((normalized / ref - 1.0) * 100.0)
    t_ratio_arr = np.asarray(t_ratio)
    t_mask = np.asarray([[channel in LOW_T for _ in t_values] for channel in CHANNELS])
    t_masked = np.ma.masked_where(t_mask, t_ratio_arr)
    t_cmap = plt.get_cmap("coolwarm").copy()
    t_cmap.set_bad("#d9d9d9")
    fig, ax = plt.subplots(figsize=(12, 6.8))
    image = ax.imshow(t_masked, aspect="auto", cmap=t_cmap, vmin=-5, vmax=5)
    ax.set_xticks(range(len(t_values)))
    ax.set_xticklabels([f"{value:g}" for value in t_values])
    ax.set_yticks(range(len(CHANNELS)))
    ax.set_yticklabels(LABELS)
    ax.set(xlabel="integration time (ms)", ylabel="channel", title="T linearity residual: (z/T)/(reference) - 1 [%] (gray = low signal)")
    for row in range(t_ratio_arr.shape[0]):
        for col in range(t_ratio_arr.shape[1]):
            ax.text(col, row, f"{t_ratio_arr[row, col]:+.1f}", ha="center", va="center", fontsize=7)
    fig.colorbar(image, ax=ax, label="percent")
    fig.tight_layout()
    fig.savefig(figures / "fig02_T_residual_heatmap.png", dpi=180)
    plt.close(fig)

    # Figure 3: gain raw log-log + normalized.
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.8))
    for channel in CHANNELS:
        index = CHANNELS.index(channel)
        axes[0].plot(gain_values, g_means[:, index], marker="o", lw=1.2, label=LABELS[index], color=colors[channel], linestyle="--" if channel in LOW_G else "-")
    axes[0].set_xscale("log", base=2)
    axes[0].set_yscale("log")
    axes[0].set(xlabel="nominal gain", ylabel="mean raw counts", title="Gain sweep: raw counts, T=400.32 ms (all channels; dashed = low signal)")
    axes[0].grid(alpha=0.3, which="both")
    axes[0].legend(fontsize=7, ncol=2)
    ref_gain_index = int(np.argmin(np.abs(gain_values - 8.0)))
    for channel in CHANNELS:
        index = CHANNELS.index(channel)
        normalized = g_means[:, index] / gain_values
        ref = normalized[ref_gain_index]
        axes[1].plot(gain_values, normalized / ref, marker="o", lw=1.2, color=colors[channel], label=LABELS[index])
    axes[1].axhline(1.0, color="black", lw=0.8, ls="--")
    axes[1].set_xscale("log", base=2)
    axes[1].set(xlabel="nominal gain", ylabel="z/gain normalized at x8", title="Gain sweep: normalized (all channels)")
    axes[1].grid(alpha=0.3, which="both")
    axes[1].legend(fontsize=7, ncol=2)
    fig.suptitle("E1-TG S1 preliminary: gain linearity")
    fig.tight_layout()
    fig.savefig(figures / "fig03_G_linearity.png", dpi=180)
    plt.close(fig)

    # Figure 4: gain residual heatmap, all channels; low-signal rows masked.
    g_ratio = []
    for channel in CHANNELS:
        index = CHANNELS.index(channel)
        normalized = g_means[:, index] / gain_values
        ref = normalized[ref_gain_index]
        g_ratio.append((normalized / ref - 1.0) * 100.0)
    g_ratio_arr = np.asarray(g_ratio)
    g_mask = np.asarray([[channel in LOW_G for _ in gain_values] for channel in CHANNELS])
    g_masked = np.ma.masked_where(g_mask, g_ratio_arr)
    g_cmap = plt.get_cmap("coolwarm").copy()
    g_cmap.set_bad("#d9d9d9")
    fig, ax = plt.subplots(figsize=(10, 6.8))
    image = ax.imshow(g_masked, aspect="auto", cmap=g_cmap, vmin=-5, vmax=5)
    ax.set_xticks(range(len(gain_values)))
    ax.set_xticklabels([f"x{value:g}" for value in gain_values])
    ax.set_yticks(range(len(CHANNELS)))
    ax.set_yticklabels(LABELS)
    ax.set(xlabel="nominal gain", ylabel="channel", title="Gain linearity residual: (z/g)/(reference) - 1 [%] (gray = low signal)")
    for row in range(g_ratio_arr.shape[0]):
        for col in range(g_ratio_arr.shape[1]):
            ax.text(col, row, f"{g_ratio_arr[row, col]:+.1f}", ha="center", va="center", fontsize=7)
    fig.colorbar(image, ax=ax, label="percent")
    fig.tight_layout()
    fig.savefig(figures / "fig04_G_residual_heatmap.png", dpi=180)
    plt.close(fig)

    # Figure 5: summary max/min bars.
    t_summary = []
    for channel in CHANNELS:
        index = CHANNELS.index(channel)
        normalized = t_means[:, index] / np.asarray(t_values)
        ref = normalized[ref_index]
        ratios = normalized / ref
        t_summary.append(float(np.nanmax(ratios) / np.nanmin(ratios)))
    g_summary = []
    for channel in CHANNELS:
        index = CHANNELS.index(channel)
        normalized = g_means[:, index] / gain_values
        ref = normalized[ref_gain_index]
        ratios = normalized / ref
        g_summary.append(float(np.nanmax(ratios) / np.nanmin(ratios)))
    order = np.argsort(t_summary)
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.8), sharey=True)
    labels = [LABELS[index] for index in order]
    y = np.arange(len(order))
    axes[0].barh(y, [t_summary[index] for index in order], color=["#777777" if CHANNELS[index] in LOW_T else "#1f77b4" for index in order])
    axes[0].axvline(1.05, color="red", ls="--", lw=1)
    axes[0].set(xlabel="max/min of z/T", title="T: max/min (closer to 1 is better)")
    axes[0].set_yticks(y)
    axes[0].set_yticklabels(labels)
    axes[0].grid(axis="x", alpha=0.3)
    axes[1].barh(y, [g_summary[index] for index in order], color=["#777777" if CHANNELS[index] in LOW_G else "#2ca02c" for index in order])
    axes[1].axvline(1.05, color="red", ls="--", lw=1)
    axes[1].set(xlabel="max/min of z/gain", title="Gain: max/min (closer to 1 is better)")
    axes[1].grid(axis="x", alpha=0.3)
    fig.suptitle("E1-TG S1 preliminary: linearity summary (gray = low-signal channel)")
    fig.tight_layout()
    fig.savefig(figures / "fig05_summary.png", dpi=180)
    plt.close(fig)

    # Figure 6: x64 overlap between T block and G1.
    t_index = int(np.argmin(np.abs(np.asarray(t_values) - 400.32)))
    g_index = int(np.argmin(np.abs(gain_values - 64.0)))
    overlap = g_means[g_index] / t_means[t_index]
    fig, ax = plt.subplots(figsize=(12, 4.8))
    x = np.arange(len(CHANNELS))
    bars = ax.bar(x, overlap, color=["#777777" if c in LOW_T or c in LOW_G else "#ff7f0e" for c in CHANNELS])
    ax.axhline(1.0, color="black", lw=0.8, ls="--")
    ax.set_xticks(x)
    ax.set_xticklabels(LABELS)
    ax.set_ylabel("G1 x64 / T-block x64 at T=400.32 ms")
    ax.set_title("E1-TG S1: x64 overlap check (gray = low-signal channel)")
    ax.set_ylim(0.98, 1.02)
    ax.grid(axis="y", alpha=0.3)
    for bar, value in zip(bars, overlap):
        ax.text(bar.get_x() + bar.get_width() / 2, min(1.019, max(0.981, value)), f"{value:.4f}", ha="center", va="bottom", fontsize=7)
    fig.tight_layout()
    fig.savefig(figures / "fig06_x64_overlap.png", dpi=180)
    plt.close(fig)

    print(f"wrote {figures}")


if __name__ == "__main__":
    main()





