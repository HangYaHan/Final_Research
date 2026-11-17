#!/usr/bin/env python
"""Recompute the legacy 2026-09-18 TCS3448 response with new power-meter data.

This is a legacy comparison, not the current response matrix A.
It reads the old scan from D:/Code/TCS3448 (read-only) and a new
power-meter xlsx supplied explicitly with --power-xlsx. It writes only derived files.
The original unarchived xlsx was deleted on 2026-11-10; remeasurement is pending.
"""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import openpyxl

ROOT = Path(__file__).resolve().parents[3]
OLD_RUN = Path(r"D:\Code\TCS3448\data\20260918-133220")
OUT = ROOT / "src" / "E1" / "processed" / "legacy_tcs3448_20260918"
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
LABELS = ["F1", "F2", "FZ", "F3", "F4", "FY", "F5", "FXL", "F6", "F7", "F8", "NIR", "VIS"]


def read_old_mono(path: Path, skip: int = 5) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    scan = rows[skip:]
    wavelengths = 380.0 + 2.0 * np.arange(len(scan))
    gains = np.asarray([int(row["gain_idx"]) for row in scan])
    raw = np.asarray([[float(row[channel]) for channel in CHANNELS] for row in scan])
    return wavelengths, gains, raw


def read_power_xlsx(path: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    workbook = openpyxl.load_workbook(path, data_only=True, read_only=False)
    sheet = workbook.worksheets[0]
    rows = list(sheet.iter_rows(min_row=2, values_only=True))
    workbook.close()
    wavelengths: list[float] = []
    power_mw: list[float] = []
    power_density: list[float] = []
    for row in rows:
        if row is None or len(row) < 2 or row[0] is None or row[1] is None:
            continue
        try:
            wavelength = float(row[0])
            power = float(row[1])
        except (TypeError, ValueError):
            continue
        wavelengths.append(wavelength)
        power_mw.append(power)
        power_density.append(float(row[2]) if len(row) > 2 and row[2] is not None else float("nan"))
    return np.asarray(wavelengths), np.asarray(power_mw), np.asarray(power_density)


def read_csv_by_wavelength(path: Path) -> dict[float, dict[str, float]]:
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    return {float(row["wavelength_nm"]): {key: float(value) for key, value in row.items() if key != "wavelength_nm"} for row in rows}


def norm_by_max(values: np.ndarray) -> np.ndarray:
    out = np.ones_like(values, dtype=float)
    for index in range(values.shape[1]):
        peak = float(np.max(values[:, index]))
        if peak > 0:
            out[:, index] = values[:, index] / peak
        else:
            out[:, index] = np.nan
    return out


def rms_log_ratio(a: np.ndarray, b: np.ndarray, floor: float = 0.01) -> float:
    mask = (a > floor) & (b > floor)
    if np.count_nonzero(mask) < 2:
        return float("nan")
    delta = np.log(a[mask]) - np.log(b[mask])
    return float(np.sqrt(np.mean(delta**2)))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--power-xlsx", type=Path, required=True, help="new power-meter xlsx; old unarchived copy deleted")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)

    wavelengths, gains, raw = read_old_mono(OLD_RUN / "MONO.CSV")
    if len(wavelengths) != 261 or abs(wavelengths[0] - 380.0) > 1e-9 or abs(wavelengths[-1] - 900.0) > 1e-9:
        raise SystemExit(f"unexpected old scan grid: {wavelengths[0]}..{wavelengths[-1]} n={len(wavelengths)}")
    if set(np.unique(gains).tolist()) != {12}:
        raise SystemExit(f"unexpected gain set in main scan: {sorted(set(gains.tolist()))}")

    old_matrix = read_csv_by_wavelength(OLD_RUN / "response_matrix.csv")
    old_abs = read_csv_by_wavelength(OLD_RUN / "absolute_response.csv")
    for channel_index, channel in enumerate(CHANNELS):
        expected = old_matrix[380.0][channel]
        actual = raw[0, channel_index]
        if abs(expected - actual) > 1e-9:
            raise SystemExit(f"old scan alignment failed at 380 nm {channel}: {actual} vs {expected}")

    xlsx = args.power_xlsx.resolve()
    if not xlsx.is_file():
        raise SystemExit(f"power xlsx missing: {xlsx}")
    pw_wavelengths, pw_mw, pw_density = read_power_xlsx(xlsx)
    if len(pw_wavelengths) != 71 or abs(pw_wavelengths[0] - 400.0) > 1e-9 or abs(pw_wavelengths[-1] - 1100.0) > 1e-9:
        raise SystemExit(f"unexpected power grid: {pw_wavelengths[0]}..{pw_wavelengths[-1]} n={len(pw_wavelengths)}")

    with (OUT / "power_new_400-1100.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", "power_mW", "power_density_mW_cm2"])
        writer.writerows(zip(pw_wavelengths.tolist(), pw_mw.tolist(), pw_density.tolist()))

    keep = (wavelengths >= 400.0) & (wavelengths <= 900.0)
    wl = wavelengths[keep]
    raw_keep = raw[keep]
    old_abs_keep = np.asarray([[old_abs[float(w)][channel] for channel in CHANNELS] for w in wl], dtype=float)
    p_interp = np.interp(wl, pw_wavelengths, pw_mw)
    if np.any(p_interp <= 0):
        raise SystemExit("non-positive interpolated power")
    response = raw_keep / p_interp[:, None]

    with (OUT / "response_new_power_400-900_step2.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", *CHANNELS])
        for w, values in zip(wl.tolist(), response.tolist()):
            writer.writerow([w, *values])

    step10_mask = np.isclose(np.mod(wl, 10.0), 0.0)
    with (OUT / "response_new_power_400-900_step10.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", *CHANNELS])
        for w, values in zip(wl[step10_mask].tolist(), response[step10_mask].tolist()):
            writer.writerow([w, *values])

    response_norm = norm_by_max(response)
    old_norm = norm_by_max(old_abs_keep)
    with (OUT / "response_new_power_400-900_step2_norm.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", *CHANNELS])
        for w, values in zip(wl.tolist(), response_norm.tolist()):
            writer.writerow([w, *values])

    with (OUT / "response_old_vs_new_400-900_long.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", "channel", "old_norm", "new_norm"])
        for index, channel in enumerate(CHANNELS):
            for w, old_value, new_value in zip(wl.tolist(), old_norm[:, index].tolist(), response_norm[:, index].tolist()):
                writer.writerow([w, channel, old_value, new_value])

    summary_rows = []
    for index, channel in enumerate(CHANNELS):
        new_peak_index = int(np.argmax(response[:, index]))
        old_peak_index = int(np.argmax(old_abs_keep[:, index]))
        summary_rows.append(
            {
                "channel": channel,
                "new_peak_nm": float(wl[new_peak_index]),
                "old_peak_nm": float(wl[old_peak_index]),
                "peak_shift_nm": float(wl[new_peak_index] - wl[old_peak_index]),
                "shape_corr": float(np.corrcoef(old_norm[:, index], response_norm[:, index])[0, 1]),
                "rms_log_ratio_gt_0.01": rms_log_ratio(response_norm[:, index], old_norm[:, index]),
                "n_points": int(len(wl)),
            }
        )
    with (OUT / "response_summary.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)

    fig, ax = plt.subplots(figsize=(11, 6))
    cmap = plt.get_cmap("turbo")
    for index, (channel, label) in enumerate(zip(CHANNELS, LABELS)):
        ax.plot(wl, response_norm[:, index], label=label, color=cmap(index / (len(CHANNELS) - 1)), lw=1.3)
    ax.set(xlabel="wavelength (nm)", ylabel="normalized response (peak = 1)", title="Legacy TCS3448 2026-09-18 response / new power meter")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=7, ncol=2)
    fig.tight_layout()
    fig.savefig(OUT / "response_norm_new.png", dpi=160)
    plt.close(fig)

    fig, axes = plt.subplots(4, 4, figsize=(14, 10), sharex=True)
    for index, (channel, label) in enumerate(zip(CHANNELS, LABELS)):
        ax = axes.flat[index]
        ax.plot(wl, old_norm[:, index], label="old P", lw=1.2)
        ax.plot(wl, response_norm[:, index], label="new P", lw=1.2)
        ax.set_title(label)
        ax.grid(alpha=0.3)
    for ax in axes.flat[len(CHANNELS) :]:
        ax.axis("off")
    axes.flat[0].legend(fontsize=8)
    fig.suptitle("Legacy TCS3448 response: old vs new power meter (normalized)")
    fig.tight_layout()
    fig.savefig(OUT / "response_old_vs_new.png", dpi=160)
    plt.close(fig)

    old_power_path = Path(r"D:\Code\TCS3448\data\fullpower_step10\power_windowed.csv")
    with old_power_path.open(encoding="utf-8", newline="") as handle:
        old_power_rows = [row for row in csv.DictReader(handle) if 400.0 <= float(row["nominal_nm"]) <= 900.0]
    old_power_wl = np.asarray([float(row["nominal_nm"]) for row in old_power_rows])
    old_power = np.asarray([float(row["power"]) for row in old_power_rows])
    new_power = np.interp(old_power_wl, pw_wavelengths, pw_mw)
    p_shape_corr = float(np.corrcoef(old_power / old_power.max(), new_power / new_power.max())[0, 1])
    p_rms_log = rms_log_ratio(old_power / old_power.max(), new_power / new_power.max())
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(old_power_wl, old_power / old_power.max(), label="old relative P (normalized)", lw=1.4)
    ax.plot(old_power_wl, new_power / new_power.max(), label="new PM100USB P (normalized)", lw=1.4)
    ax.set(xlabel="wavelength (nm)", ylabel="normalized power", title="Power-meter shape comparison, 400-900 nm")
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUT / "power_old_vs_new.png", dpi=160)
    plt.close(fig)

    lines = [
        "# Legacy TCS3448 response with new power meter",
        "",
        "Status: legacy/preliminary. Not the current response matrix A.",
        "",
        "## Sources",
        "",
        f"- Old scan: `{OLD_RUN / 'MONO.CSV'}`",
        f"- Old comparison: `{OLD_RUN / 'absolute_response.csv'}`",
        f"- New power: `{xlsx}`",
        "",
        "## Processing",
        "",
        "- Old MONO: 266 rows; skip first 5 debug rows; 261 scan points, 380-900 nm, step 2 nm, gain x2048.",
        "- New power: 400-1100 nm, step 10 nm, mW; interpolated to the 2 nm scan grid.",
        "- Response: `R_i(lambda) = raw_i(lambda) / P_new(lambda)` at gain x2048. Integration time is not recorded in the archived scan, so this is not an absolute sensitivity in physical units.",
        "- Comparison uses per-channel peak normalization; absolute scale between old relative P and new mW is not comparable.",
        "",
        "## Files",
        "",
        "- `power_new_400-1100.csv`",
        "- `response_new_power_400-900_step2.csv`",
        "- `response_new_power_400-900_step10.csv`",
        "- `response_new_power_400-900_step2_norm.csv`",
        "- `response_old_vs_new_400-900_long.csv`",
        "- `response_summary.csv`",
        "- `response_norm_new.png`",
        "- `response_old_vs_new.png`",
        "- `power_old_vs_new.png`",
        "",
        "## Summary",
        "",
        f"- Old vs new power shape, 400-900 nm: correlation {p_shape_corr:.3f}, rms(log) {p_rms_log:.3f}.",
        "- The two power tables differ strongly; response differences here must not be read as a new sensor mismatch.",
        "",
        "| channel | new peak nm | old peak nm | shift nm | shape corr | rms(log) >0.01 |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for row in summary_rows:
        lines.append(
            f"| {row['channel']} | {row['new_peak_nm']:.0f} | {row['old_peak_nm']:.0f} | "
            f"{row['peak_shift_nm']:+.0f} | {row['shape_corr']:.3f} | {row['rms_log_ratio_gt_0.01']:.3f} |"
        )
    lines.extend(
        [
            "",
            "`rms(log)` uses 400-900 nm and only points where both normalized curves are >0.01.",
            "",
            "## Caveats",
            "",
            "- Old scan has no per-wavelength repeats and no per-setting dark frame.",
            "- Old power and new power were measured at different times and geometries.",
            "- The current TCS3448 has a cosine corrector with unknown parameters; E2 must recalibrate A.",
            "- Do not use this output as current A, for Lux, or for paper performance claims.",
        ]
    )
    (OUT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"wrote {OUT}")
    print(f"new response: {len(wl)} points, {wl[0]:.0f}-{wl[-1]:.0f} nm")
    print(f"power: {pw_wavelengths[0]:.0f}-{pw_wavelengths[-1]:.0f} nm, {len(pw_wavelengths)} points")
    for row in summary_rows:
        print(f"{row['channel']:>3} new_peak={row['new_peak_nm']:.0f} old_peak={row['old_peak_nm']:.0f} corr={row['shape_corr']:.3f}")


if __name__ == "__main__":
    main()
