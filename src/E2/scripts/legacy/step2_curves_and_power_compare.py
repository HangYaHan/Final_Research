#!/usr/bin/env python
"""Step 2: curve version of the response matrix and power-calibration comparison."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import cm

ROOT = Path(__file__).resolve().parents[4]
STEP1 = ROOT / "unarchived" / "20261111_A_step1"
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
SUSPECT = ((400.0, 470.0), (790.0, 800.0))


def read_matrix(path: Path) -> tuple[np.ndarray, np.ndarray]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        header = next(reader)
        rows = list(reader)
    wavelengths = np.asarray([float(row[0]) for row in rows], dtype=float)
    values = np.asarray([[float(value) for value in row[1:]] for row in rows], dtype=float)
    if header[1:] != CHANNELS:
        raise SystemExit(f"unexpected channel order in {path}: {header[1:]}")
    return wavelengths, values


def read_power(path: Path) -> tuple[np.ndarray, np.ndarray]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
    wavelengths = np.asarray([float(row["wavelength_nm"]) for row in rows], dtype=float)
    power = np.asarray([float(row["power_uW"]) for row in rows], dtype=float)
    return wavelengths, power


def normalize(values: np.ndarray) -> np.ndarray:
    return values / np.maximum(values.max(axis=0, keepdims=True), 1e-12)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--step1", type=Path, default=STEP1)
    args = parser.parse_args()
    step1 = args.step1.resolve()
    out = step1
    (out / "data").mkdir(parents=True, exist_ok=True)
    (out / "figures").mkdir(parents=True, exist_ok=True)

    wavelengths, power = read_power(step1 / "data" / "power_400-800_step5.csv")
    wl_a, matrix_a = read_matrix(step1 / "data" / "A_shape_400-800_step5.csv")
    wl_r, response_corr = read_matrix(step1 / "data" / "R_response_400-800_step5.csv")
    if not (np.allclose(wavelengths, wl_a) and np.allclose(wavelengths, wl_r)):
        raise SystemExit("wavelength grids differ between step-1 files")

    response_uncorr = response_corr * power[:, None]
    shape_corr = normalize(response_corr)
    shape_uncorr = normalize(response_uncorr)

    for name, data in (
        ("R_uncorrected_response_400-800_step5.csv", response_uncorr),
        ("R_uncorrected_shape_400-800_step5.csv", shape_uncorr),
    ):
        with (out / "data" / name).open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["wavelength_nm", *CHANNELS])
            for index, wavelength in enumerate(wavelengths):
                writer.writerow(
                    [f"{float(wavelength):.1f}", *[f"{float(data[index, j]):.10g}" for j in range(len(CHANNELS))]]
                )

    effect_rows = []
    for j, channel in enumerate(CHANNELS):
        before = shape_uncorr[:, j]
        after = shape_corr[:, j]
        corr = float(np.corrcoef(before, after)[0, 1])
        peak_before = float(wavelengths[int(np.argmax(before))])
        peak_after = float(wavelengths[int(np.argmax(after))])
        rms = float(np.sqrt(np.mean((before - after) ** 2)))
        effect_rows.append({
            "channel": channel,
            "corr_before_after": f"{corr:.6f}",
            "peak_uncorr_nm": f"{peak_before:.0f}",
            "peak_corr_nm": f"{peak_after:.0f}",
            "peak_shift_nm": f"{peak_after - peak_before:.0f}",
            "rms_diff": f"{rms:.6f}",
        })

    with (out / "data" / "power_correction_effect.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(effect_rows[0].keys()))
        writer.writeheader()
        writer.writerows(effect_rows)

    colors = [cm.tab20(index % 20) for index in range(len(CHANNELS))]

    fig, axes = plt.subplots(1, 2, figsize=(13.0, 5.0))
    for j, channel in enumerate(CHANNELS):
        axes[0].plot(wavelengths, matrix_a[:, j], color=colors[j], lw=1.2, label=channel)
        axes[1].plot(wavelengths, shape_corr[:, j], color=colors[j], lw=1.2, label=channel)
    axes[0].set_yscale("log")
    axes[0].set_ylabel("A (arb., log)")
    axes[0].set_title("Raw response matrix A = R * 5 nm")
    axes[1].set_ylabel("R / peak")
    axes[1].set_title("Power-corrected response, row-normalized")
    for axis in axes:
        for lo, hi in SUSPECT:
            axis.axvspan(lo, hi, color="#888888", alpha=0.15)
        for boundary in (475, 790):
            axis.axvline(boundary, color="#444444", linestyle="--", lw=1.0, alpha=0.8)
        axis.set_xlim(400, 800)
        axis.set_xlabel("wavelength (nm)")
        axis.grid(alpha=0.2)
    axes[1].legend(frameon=False, fontsize=7, ncol=2, loc="upper right")
    fig.suptitle("TCS3448 response curves, 400-800 nm (power-corrected; grey = suspect)", fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_transmission_curves.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(4, 4, figsize=(13.0, 10.0), sharex=True, sharey=True)
    for j, channel in enumerate(CHANNELS):
        axis = axes.ravel()[j]
        axis.plot(wavelengths, shape_uncorr[:, j], color="#777777", lw=1.1,
                  linestyle="--", label="without power calibration")
        axis.plot(wavelengths, shape_corr[:, j], color=colors[j], lw=1.4,
                  label="with power calibration")
        for lo, hi in SUSPECT:
            axis.axvspan(lo, hi, color="#888888", alpha=0.12)
        axis.axvline(475, color="#444444", linestyle=":", lw=0.8, alpha=0.7)
        axis.axvline(790, color="#444444", linestyle=":", lw=0.8, alpha=0.7)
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
    fig.suptitle("Effect of power-meter calibration on per-channel shape", fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_power_correction_comparison.png", dpi=170)
    plt.close(fig)

    print(f"wrote {out}")
    print("check R_uncorr / R_corr ~ P(lambda):")
    ratio = response_uncorr / np.maximum(response_corr, 1e-12)
    spread = np.nanmax(np.abs(ratio - ratio.mean(axis=1, keepdims=True)), axis=1)
    print(f"  max per-wavelength deviation from row mean: {spread.max():.3e}")
    for row in effect_rows:
        print("  {channel}: corr={corr_before_after} peak {peak_uncorr_nm}->{peak_corr_nm} nm "
              "rms={rms_diff}".format(**row))


if __name__ == "__main__":
    main()
