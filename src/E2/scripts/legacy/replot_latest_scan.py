#!/usr/bin/env python
"""Replot power-corrected response curves from the latest saved single-frame scan."""

from __future__ import annotations

import argparse
import csv
import importlib.util
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import cm

ROOT = Path(__file__).resolve().parents[4]
SCAN_DIR = ROOT / "unarchived" / "data"
POWER_XLSX = ROOT / "unarchived" / "400-1100nm光功率数据汇总.xlsx"
PREV_SHAPE = ROOT / "unarchived" / "20261111_A_step1" / "data" / "R_shape_400-800_step5.csv"
DEFAULT_OUT = ROOT / "unarchived" / "20261113_A_replot"
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
WL_START = 400.0
WL_STEP = 5.0
N_POINTS = 81


def load_step1_helpers():
    path = ROOT / "src" / "E2" / "scripts" / "legacy" / "step1_power_and_A.py"
    spec = importlib.util.spec_from_file_location("step1_power_and_A", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_scan() -> tuple[list[Path], list[dict[str, str]]]:
    paths = sorted(SCAN_DIR.glob("tcs_single_*.csv"))
    if len(paths) != N_POINTS:
        raise SystemExit(f"expected {N_POINTS} single files, got {len(paths)}")
    rows: list[dict[str, str]] = []
    for path in paths:
        with path.open(encoding="utf-8", newline="") as handle:
            rows.append(next(csv.DictReader(handle)))
    return paths, rows


def load_previous_shape() -> np.ndarray:
    if not PREV_SHAPE.exists():
        raise SystemExit(f"missing previous shape: {PREV_SHAPE}")
    with PREV_SHAPE.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    return np.asarray([[float(row[channel]) for channel in CHANNELS] for row in rows], dtype=float)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    out = args.out.resolve()
    (out / "data").mkdir(parents=True, exist_ok=True)
    (out / "figures").mkdir(parents=True, exist_ok=True)

    paths, scan_rows = load_scan()
    wavelengths = WL_START + WL_STEP * np.arange(N_POINTS)
    counts = np.asarray([[float(row[channel]) for channel in CHANNELS] for row in scan_rows], dtype=float)
    integration = np.asarray([float(row["integration_ms"]) / 1000.0 for row in scan_rows], dtype=float)
    gain = np.asarray([float(row["gain"].lstrip("x")) for row in scan_rows], dtype=float)

    step1 = load_step1_helpers()
    power_rows = step1.read_power_xlsx(POWER_XLSX)
    power_map = {round(float(wavelength)): power for wavelength, power, _note in power_rows}
    missing = [int(w) for w in wavelengths if round(float(w)) not in power_map]
    if missing:
        raise SystemExit(f"missing power points: {missing[:5]}")
    power = np.asarray([power_map[round(float(w))] for w in wavelengths], dtype=float)

    response = counts / (integration[:, None] * gain[:, None] * power[:, None])
    shape = response / np.maximum(response.max(axis=0, keepdims=True), 1e-12)
    matrix = (response * WL_STEP).T

    with (out / "data" / "scan_index.csv").open("w", encoding="utf-8", newline="") as handle:
        fields = [
            "file_index", "filename", "timestamp", "read_index", "wavelength_nm",
            "integration_ms", "gain", "sat", "asat", "dsat", "als_valid", "als_trig",
        ]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for index, (path, row) in enumerate(zip(paths, scan_rows)):
            writer.writerow({
                "file_index": index,
                "filename": path.name,
                "timestamp": row.get("timestamp", ""),
                "read_index": row.get("read_index", ""),
                "wavelength_nm": f"{float(wavelengths[index]):.1f}",
                "integration_ms": row.get("integration_ms", ""),
                "gain": row.get("gain", ""),
                "sat": row.get("sat", ""),
                "asat": row.get("asat", ""),
                "dsat": row.get("dsat", ""),
                "als_valid": row.get("als_valid", ""),
                "als_trig": row.get("als_trig", ""),
            })

    def write_matrix(name: str, data: np.ndarray) -> None:
        with (out / "data" / name).open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["wavelength_nm", *CHANNELS])
            for index, wavelength in enumerate(wavelengths):
                writer.writerow(
                    [f"{float(wavelength):.1f}", *[f"{float(data[index, j]):.10g}" for j in range(len(CHANNELS))]]
                )

    uncorrected = response * power[:, None]
    uncorrected_shape = uncorrected / np.maximum(uncorrected.max(axis=0, keepdims=True), 1e-12)

    write_matrix("R_response_400-800_step5.csv", response)
    write_matrix("R_shape_400-800_step5.csv", shape)
    write_matrix("R_uncorrected_response_400-800_step5.csv", uncorrected)
    write_matrix("R_uncorrected_shape_400-800_step5.csv", uncorrected_shape)
    with (out / "data" / "A_shape_400-800_step5.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["channel", *[f"{float(w):.1f}" for w in wavelengths]])
        for j, channel in enumerate(CHANNELS):
            writer.writerow([channel, *[f"{float(matrix[j, i]):.10g}" for i in range(N_POINTS)]])

    colors = [cm.tab20(index % 20) for index in range(len(CHANNELS))]

    fig, axis = plt.subplots(figsize=(10.5, 5.2))
    for j, channel in enumerate(CHANNELS):
        axis.plot(wavelengths, shape[:, j], color=colors[j], lw=1.4, label=channel)
    axis.set_xlim(400, 800)
    axis.set_ylim(0, 1.05)
    axis.set_xlabel("wavelength (nm)")
    axis.set_ylabel("R / peak")
    axis.set_title("Latest monochromator scan: power-corrected response")
    axis.grid(alpha=0.2)
    axis.legend(frameon=False, fontsize=7, ncol=2, loc="upper right")
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_power_corrected_curves_new.png", dpi=170)
    plt.close(fig)

    effect_rows = []
    for j, channel in enumerate(CHANNELS):
        before = uncorrected_shape[:, j]
        after = shape[:, j]
        peak_before = float(wavelengths[int(np.argmax(before))])
        peak_after = float(wavelengths[int(np.argmax(after))])
        effect_rows.append({
            "channel": channel,
            "corr_before_after": f"{float(np.corrcoef(before, after)[0, 1]):.6f}",
            "peak_uncorr_nm": f"{peak_before:.0f}",
            "peak_corr_nm": f"{peak_after:.0f}",
            "peak_shift_nm": f"{peak_after - peak_before:.0f}",
            "rms_diff": f"{float(np.sqrt(np.mean((before - after) ** 2))):.6f}",
        })
    with (out / "data" / "power_correction_effect.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(effect_rows[0].keys()))
        writer.writeheader()
        writer.writerows(effect_rows)

    fig, axes = plt.subplots(4, 4, figsize=(13.0, 10.0), sharex=True, sharey=True)
    for j, channel in enumerate(CHANNELS):
        axis = axes.ravel()[j]
        axis.plot(wavelengths, uncorrected_shape[:, j], color="#777777", lw=1.1,
                  linestyle="--", label="without power calibration")
        axis.plot(wavelengths, shape[:, j], color=colors[j], lw=1.4,
                  label="with power calibration")
        axis.set_xlim(400, 800)
        axis.set_ylim(0, 1.05)
        axis.set_title(channel, fontsize=9)
        axis.grid(alpha=0.2)
        if j == 0:
            axis.legend(frameon=False, fontsize=6.5, loc="upper right")
    for axis in axes.ravel()[len(CHANNELS):]:
        axis.axis("off")
    for axis in axes[-1, :]:
        axis.set_xlabel("wavelength (nm)")
    for axis in axes[:, 0]:
        axis.set_ylabel("normalized response")
    fig.suptitle("Latest scan: effect of power-meter calibration on per-channel shape", fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_power_correction_comparison_new.png", dpi=170)
    plt.close(fig)

    previous = load_previous_shape()
    correlations = []
    peak_new = []
    peak_prev = []
    for j in range(len(CHANNELS)):
        a = shape[:, j]
        b = previous[:, j]
        mask = (a > 0.01) & (b > 0.01)
        correlations.append(float(np.corrcoef(a[mask], b[mask])[0, 1]))
        peak_new.append(float(wavelengths[int(np.argmax(a))]))
        peak_prev.append(float(wavelengths[int(np.argmax(b))]))

    fig, axes = plt.subplots(4, 4, figsize=(13.0, 10.0), sharex=True, sharey=True)
    for j, channel in enumerate(CHANNELS):
        axis = axes.ravel()[j]
        axis.plot(wavelengths, shape[:, j], color=colors[j], lw=1.4, label="new")
        axis.plot(wavelengths, previous[:, j], color="#777777", lw=1.0, linestyle="--", label="20261111")
        axis.set_xlim(400, 800)
        axis.set_ylim(0, 1.05)
        axis.set_title(f"{channel}  r={correlations[j]:.3f}", fontsize=9)
        axis.grid(alpha=0.2)
        if j == 0:
            axis.legend(frameon=False, fontsize=7, loc="upper right")
    for axis in axes.ravel()[len(CHANNELS):]:
        axis.axis("off")
    for axis in axes[-1, :]:
        axis.set_xlabel("wavelength (nm)")
    for axis in axes[:, 0]:
        axis.set_ylabel("R / peak")
    fig.suptitle("Latest scan vs 20261111 step-1 scan (normalized response)", fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_curves_new_vs_prev.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(8.5, 6.0))
    extent = [WL_START - WL_STEP / 2, wavelengths[-1] + WL_STEP / 2, -0.5, len(CHANNELS) - 0.5]
    positive = matrix[matrix > 0]
    image = axis.imshow(
        np.ma.masked_less_equal(matrix, 0.0), aspect="auto", origin="lower",
        extent=extent, norm=matplotlib.colors.LogNorm(vmin=float(positive.min()), vmax=float(positive.max())),
        cmap="viridis",
    )
    axis.set_yticks(range(len(CHANNELS)))
    axis.set_yticklabels(CHANNELS, fontsize=8)
    axis.set_xlabel("wavelength (nm)")
    axis.set_ylabel("channel")
    axis.set_title("Latest scan: raw response matrix A = R * 5 nm")
    fig.colorbar(image, ax=axis, label="A (arb.)")
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_A_heatmap_new.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(13.0, 4.5))
    axes[0].bar(range(len(CHANNELS)), correlations, color="#1f77b4")
    axes[0].set_xticks(range(len(CHANNELS)))
    axes[0].set_xticklabels(CHANNELS, rotation=45, ha="right")
    axes[0].set_ylim(0, 1.05)
    axes[0].set_ylabel("Pearson r")
    axes[0].set_title("Shape agreement vs 20261111")
    axes[0].grid(alpha=0.2, axis="y")
    shifts = [new - old for new, old in zip(peak_new, peak_prev)]
    axes[1].bar(range(len(CHANNELS)), shifts, color="#ff7f0e")
    axes[1].set_xticks(range(len(CHANNELS)))
    axes[1].set_xticklabels(CHANNELS, rotation=45, ha="right")
    axes[1].set_ylabel("peak shift (nm)")
    axes[1].set_title("Peak wavelength difference")
    axes[1].grid(alpha=0.2, axis="y")
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_curve_agreement.png", dpi=170)
    plt.close(fig)

    readme = [
        "# Latest monochromator scan: power-corrected response",
        "",
        "Status: exploratory. Relative shape only; no absolute SPD claim.",
        "",
        "## Mapping",
        "",
        "- 81 files from `unarchived/data/tcs_single_*.csv`, sorted by filename.",
        "- Wavelength: 400 + 5*i nm, 400-800 nm.",
        "- `read_index` gaps 46->48 and 80->82 are recorded in `scan_index.csv`;",
        "  they are not used as wavelength indices.",
        "- All frames: 183.48 ms, gain x128.",
        "",
        "## Calculation",
        "",
        "- R = counts / (T * g * P); A = R * 5 nm.",
        "- P from `unarchived/400-1100nm光功率数据汇总.xlsx`.",
        "- R preserves cross-channel scale; R_shape is row-normalized.",
        "",
        "## Flags",
        "",
        "- `asat=1, dsat=1` appear on all 81 saved frames while `sat=0` and",
        "  maximum counts remain below 65535.",
        "- Per user confirmation, the frames are treated as not saturated and",
        "  are not excluded; flags are recorded only in `scan_index.csv`.",
        "- Do not cite these flags as a validated saturation measurement.",
        "",
        "## Power-meter correction",
        "",
        "- `fig_power_correction_comparison_new.png`: grey dashed = without P,",
        "  colored = with P; both row-normalized.",
        "- `power_correction_effect.csv`: per-channel correlation, peak before/after,",
        "  peak shift, and RMS difference.",
        "- The correction is multiplicative and common to all channels; it changes",
        "  relative amplitude across wavelength, not the 13-channel ordering.",
        "",
        "## Files",
        "",
        "- `data/scan_index.csv`",
        "- `data/R_response_400-800_step5.csv`",
        "- `data/R_shape_400-800_step5.csv`",
        "- `data/R_uncorrected_response_400-800_step5.csv`",
        "- `data/R_uncorrected_shape_400-800_step5.csv`",
        "- `data/power_correction_effect.csv`",
        "- `data/A_shape_400-800_step5.csv`",
        "- `figures/fig_power_corrected_curves_new.png`",
        "- `figures/fig_power_correction_comparison_new.png`",
        "- `figures/fig_curves_new_vs_prev.png`",
        "- `figures/fig_A_heatmap_new.png`",
        "- `figures/fig_curve_agreement.png`",
        "",
    ]
    (out / "README.md").write_text("\n".join(readme), encoding="utf-8")

    print(f"wrote {out}")
    print(f"files={len(paths)} wavelength={wavelengths[0]:.0f}-{wavelengths[-1]:.0f} step={WL_STEP:.0f}")
    print("correlation:", " ".join(f"{c}={r:.3f}" for c, r in zip(CHANNELS, correlations)))
    print("peak shifts:", " ".join(f"{c}={int(s):+d}" for c, s in zip(CHANNELS, shifts)))


if __name__ == "__main__":
    main()
