#!/usr/bin/env python
"""Plot G0 covered dark runs to show that the dark response is near zero."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
PROCESSED = ROOT / "src" / "G0" / "processed"
OUT = PROCESSED / "figures"
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
LABELS = ["F1", "F2", "FZ", "F3", "F4", "FY", "F5", "FXL", "F6", "F7", "F8", "NIR", "VIS"]
T_ORDER = [11.12, 100.08, 400.32]
GAIN_ORDER = ["x1", "x128", "x2048"]
FULL_SCALE = 65535.0
DARK_SPEC_MAX = 5.0


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    overall = read_rows(PROCESSED / "dark_summary_overall.csv")
    channels = read_rows(PROCESSED / "dark_summary.csv")

    overall_index = {(float(row["integration_ms"]), row["gain"]): row for row in overall}
    channel_index = {(row["run_id"], row["channel"]): row for row in channels}

    run_ids: list[str] = []
    run_labels: list[str] = []
    for integration in T_ORDER:
        for gain in GAIN_ORDER:
            row = overall_index[(integration, gain)]
            run_ids.append(row["run_id"])
            run_labels.append(f"{integration:g} ms, {gain}")

    means = np.asarray(
        [[float(overall_index[(integration, gain)]["mean"]) for gain in GAIN_ORDER] for integration in T_ORDER]
    )
    sds = np.asarray(
        [[float(overall_index[(integration, gain)]["sd"]) for gain in GAIN_ORDER] for integration in T_ORDER]
    )
    maxima = np.asarray(
        [[float(overall_index[(integration, gain)]["max"]) for gain in GAIN_ORDER] for integration in T_ORDER]
    )
    matrix = np.asarray(
        [[float(channel_index[(run_id, channel)]["mean"]) for channel in CHANNELS] for run_id in run_ids]
    )

    max_run_mean = float(means.max())
    max_single = float(maxima.max())
    max_cell = float(matrix.max())

    fig, axes = plt.subplots(1, 2, figsize=(14, 5.8), gridspec_kw={"width_ratios": [1.0, 1.45]})
    colors = {"x1": "#4c72b0", "x128": "#55a868", "x2048": "#c44e52"}
    width = 0.24
    x = np.arange(len(T_ORDER))
    for column, gain in enumerate(GAIN_ORDER):
        positions = x + (column - 1) * width
        axes[0].bar(
            positions,
            means[:, column],
            width,
            yerr=sds[:, column],
            capsize=3,
            color=colors[gain],
            edgecolor="black",
            linewidth=0.5,
            label=gain,
            zorder=2,
        )
        axes[0].scatter(
            positions,
            maxima[:, column],
            marker="D",
            s=24,
            color="black",
            zorder=4,
            label="single-sample max" if column == 0 else None,
        )

    axes[0].axhline(DARK_SPEC_MAX, color="gray", linestyle="--", linewidth=1.0, label="datasheet dark max = 5 counts")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels([f"{value:g} ms" for value in T_ORDER])
    axes[0].set_ylim(0, 5.8)
    axes[0].set_xlabel("integration time")
    axes[0].set_ylabel("dark counts")
    axes[0].set_title("(a) run-level dark response (mean ± sd, diamond = max)")
    axes[0].grid(axis="y", alpha=0.3, zorder=0)
    axes[0].legend(fontsize=8, loc="upper left", framealpha=0.95)
    axes[0].text(
        0.98,
        0.95,
        f"max run mean = {max_run_mean:.2f} counts\n= {100 * max_run_mean / FULL_SCALE:.4f}% of 65535 FS",
        transform=axes[0].transAxes,
        ha="right",
        va="top",
        fontsize=9,
        bbox={"facecolor": "white", "alpha": 0.9, "edgecolor": "#999999"},
    )

    image = axes[1].imshow(matrix, cmap="Blues", vmin=0, vmax=DARK_SPEC_MAX, aspect="auto")
    axes[1].set_xticks(np.arange(len(CHANNELS)))
    axes[1].set_xticklabels(LABELS, fontsize=8)
    axes[1].set_yticks(np.arange(len(run_labels)))
    axes[1].set_yticklabels(run_labels, fontsize=8)
    axes[1].set_xlabel("channel")
    axes[1].set_title("(b) per-channel dark mean (counts)")
    for boundary in (2.5, 5.5):
        axes[1].axhline(boundary, color="white", linewidth=1.5)
    for row in range(matrix.shape[0]):
        for column in range(matrix.shape[1]):
            value = matrix[row, column]
            axes[1].text(
                column,
                row,
                f"{value:.2f}",
                ha="center",
                va="center",
                fontsize=6.5,
                color="white" if value > 3.5 else "black",
            )
    colorbar = fig.colorbar(image, ax=axes[1], fraction=0.035, pad=0.02)
    colorbar.set_label("mean dark counts")

    fig.suptitle(
        "G0 covered dark response: near zero (3 integration times × 3 gains, 30 frames/group)",
        fontsize=12,
    )
    fig.text(
        0.5,
        0.015,
        f"preliminary G0 debug data; max per-channel mean = {max_cell:.2f} counts; "
        f"max single sample = {max_single:.0f} counts ({100 * max_single / FULL_SCALE:.4f}% of 65535 FS); "
        "gain trend non-monotonic",
        ha="center",
        fontsize=8.5,
    )
    fig.tight_layout(rect=[0, 0.04, 1, 0.94])

    png = OUT / "g0_dark_response.png"
    pdf = OUT / "g0_dark_response.pdf"
    fig.savefig(png, dpi=180, bbox_inches="tight")
    fig.savefig(pdf, bbox_inches="tight")
    plt.close(fig)

    print(f"wrote {png.relative_to(ROOT)}")
    print(f"wrote {pdf.relative_to(ROOT)}")
    print(
        f"runs={len(run_ids)} channels={len(CHANNELS)} "
        f"max_run_mean={max_run_mean:.4f} max_single={max_single:.1f} max_cell={max_cell:.4f}"
    )


if __name__ == "__main__":
    main()
