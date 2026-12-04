from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "src" / "E2" / "processed" / "20261117_E2_mono_three_runs_replot" / "data"
OUT = ROOT / "unarchived" / "20261120_response_matrix"
RUNS = ("R1", "R2", "R3")
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
COLORS = {"R1": "#1f77b4", "R2": "#2ca02c", "R3": "#d62728"}


def load_run(run: str) -> tuple[np.ndarray, np.ndarray]:
    table = pd.read_csv(DATA / f"{run}_A_shape.csv", index_col=0)
    wavelengths = np.asarray([float(value) for value in table.columns], dtype=float)
    matrix = table.loc[CHANNELS].to_numpy(dtype=float)
    order = np.argsort(wavelengths)
    return wavelengths[order], matrix[:, order]


def panel_axes(figsize: tuple[float, float]):
    fig, axes = plt.subplots(4, 4, figsize=figsize, sharex=True)
    axes = axes.ravel()
    for axis in axes[len(CHANNELS):]:
        axis.axis("off")
    return fig, axes


def plot_single(run: str) -> None:
    wavelengths, matrix = load_run(run)
    fig, axes = panel_axes((12.0, 8.0))
    for index, channel in enumerate(CHANNELS):
        axis = axes[index]
        axis.plot(wavelengths, matrix[index], color=COLORS[run], lw=1.4)
        axis.set_title(channel, fontsize=9)
        axis.grid(alpha=0.25)
        axis.set_xlim(400, 800)
        if index % 4 == 0:
            axis.set_ylabel("A (a.u.)")
        if index >= 8:
            axis.set_xlabel("wavelength (nm)")
    fig.suptitle(f"{run}: A_shape response curves (13 channels x 41 wavelengths)")
    fig.tight_layout()
    fig.savefig(OUT / f"fig_A_shape_curves_{run}.png", dpi=180)
    plt.close(fig)


def plot_overlay() -> None:
    runs = {run: load_run(run) for run in RUNS}
    wavelengths = runs["R1"][0]
    fig, axes = panel_axes((12.5, 8.5))
    for index, channel in enumerate(CHANNELS):
        axis = axes[index]
        for run in RUNS:
            axis.plot(wavelengths, runs[run][1][index], color=COLORS[run], lw=1.2, label=run)
        axis.set_title(channel, fontsize=9)
        axis.grid(alpha=0.25)
        axis.set_xlim(400, 800)
        if index % 4 == 0:
            axis.set_ylabel("A (a.u.)")
        if index >= 8:
            axis.set_xlabel("wavelength (nm)")
    axes[0].legend(fontsize=7, frameon=False, loc="upper right")
    fig.suptitle("A_shape response curves: R1/R2/R3 overlay")
    fig.tight_layout()
    fig.savefig(OUT / "fig_A_shape_curves_R1_R2_R3.png", dpi=180)
    plt.close(fig)


def plot_normalized_overlay() -> None:
    runs = {run: load_run(run) for run in RUNS}
    wavelengths = runs["R1"][0]
    fig, axes = panel_axes((12.5, 8.5))
    for index, channel in enumerate(CHANNELS):
        axis = axes[index]
        for run in RUNS:
            values = runs[run][1][index]
            peak = float(np.max(values))
            axis.plot(wavelengths, values / peak if peak > 0 else values,
                      color=COLORS[run], lw=1.2, label=run)
        axis.set_title(channel, fontsize=9)
        axis.set_ylim(0, 1.05)
        axis.grid(alpha=0.25)
        axis.set_xlim(400, 800)
        if index % 4 == 0:
            axis.set_ylabel("A / max(A)")
        if index >= 8:
            axis.set_xlabel("wavelength (nm)")
    axes[0].legend(fontsize=7, frameon=False, loc="upper right")
    fig.suptitle("A_shape response curves: per-channel normalized")
    fig.tight_layout()
    fig.savefig(OUT / "fig_A_shape_curves_normalized_R1_R2_R3.png", dpi=180)
    plt.close(fig)


def write_readme() -> None:
    lines = [
        "# A_shape response curves",
        "",
        "Status: relative shape only; absolute A scale is not independently calibrated.",
        "",
        "- Source: `src/E2/processed/20261117_E2_mono_three_runs_replot/data/`",
        "- Matrix: 13 channels x 41 wavelengths, 400-800 nm, 10 nm step.",
        "- Quantity: `A_shape = R_shape x 10 nm`; arbitrary relative units.",
        "- NIR is not valid for the 400-800 nm scan.",
        "",
        "## Figures",
        "",
        "- `fig_A_shape_curves_R1.png`: R1 only, 13 per-channel curves.",
        "- `fig_A_shape_curves_R1_R2_R3.png`: R1/R2/R3 overlay, per-channel raw A.",
        "- `fig_A_shape_curves_normalized_R1_R2_R3.png`: each channel normalized to its own max.",
        "",
        "## How to read",
        "",
        "- x-axis: wavelength (nm).",
        "- y-axis: A_shape in arbitrary units; compare shapes, not absolute height.",
        "- R1 and R2 are nearly identical; R3 differs, especially around 450 nm and 650 nm.",
        "- Do not use these curves as absolute spectral responsivity.",
    ]
    (OUT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for run in RUNS:
        plot_single(run)
    plot_overlay()
    plot_normalized_overlay()
    write_readme()
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
