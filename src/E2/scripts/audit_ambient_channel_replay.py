"""Replay measured channel residuals for the 2026-11-27 indoor bracket."""

from __future__ import annotations

import json

import matplotlib
import numpy as np
from scipy.ndimage import gaussian_filter1d

from audit_relative_envelope import (
    GRID, RESPONSE, ROOT, SIGMA, invert, peak, reference, rel_error, rows, write_csv,
)

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = ROOT / "src/E2/processed/20261127_ambient_channel_replay"
FRAMES = ROOT / "src/G0/raw/20261127_153257_G0_ambient_manual_bracket/T131_G11.csv"
REFERENCE_NAMES = ("OHS-154146", "OHS-154257")
BENCH_REFERENCE = ROOT / "src/G0/raw/20261127_HPCS_bench_reference/reference"
POINT = int(np.flatnonzero(GRID == 497)[0])
SHORT = GRID < 500


def fit_scale(observed: np.ndarray, predicted: np.ndarray) -> float:
    return float(observed @ predicted / (predicted @ predicted))


def main() -> None:
    calibration = rows(RESPONSE)
    channels = [name for name in calibration[0] if name not in {"wavelength_nm", "nir"}]
    scan_grid = np.array([float(row["wavelength_nm"]) for row in calibration])
    operator = np.array([
        np.interp(GRID, scan_grid, [float(row[channel]) for row in calibration])
        for channel in channels
    ])
    operator[:, [0, -1]] *= 0.5
    centers = np.arange(400.0, 781.0, 20.0)
    basis = np.exp(-0.5 * ((GRID[:, None] - centers) / SIGMA) ** 2)
    basis /= basis.sum(axis=0)
    mapping = operator @ basis
    penalty = 0.03 * np.linalg.svd(mapping, compute_uv=False)[0] * np.diff(np.eye(len(centers)), n=2, axis=0)
    design = np.vstack([mapping, penalty])

    frames = rows(FRAMES)
    exposure = {(r["atime"], r["astep"], r["gain_idx"]) for r in frames}
    if len(frames) != 5 or len(exposure) != 1 or any(
        r["gain_idx"] != r["again_status"] or any(r[k] != "0" for k in ("sat", "asat", "dsat", "frame_sat"))
        for r in frames
    ):
        raise ValueError("Bracket must contain five valid frames at the same exposure")
    observations = np.array([[float(r[c]) for c in channels] for r in frames])
    observed = observations.mean(axis=0)
    real = invert(design, basis, observed)
    frame_spectra = np.array([invert(design, basis, frame) for frame in observations])
    channel_peak = GRID[np.argmax(operator, axis=1)]
    spectral = np.array([name != "vis" for name in channels])
    groups = {
        "spectral_peak_below_500": np.flatnonzero(spectral & (channel_peak < 500)),
        "spectral_peak_500_to_599": np.flatnonzero(spectral & (channel_peak >= 500) & (channel_peak < 600)),
        "spectral_peak_600_or_above": np.flatnonzero(spectral & (channel_peak >= 600)),
        "broadband_vis": np.array([channels.index("vis")]),
    }

    OUT.mkdir(parents=True, exist_ok=True)
    figure, axes = plt.subplots(2, 1, figsize=(9, 7), sharex=True, constrained_layout=True)
    replay_rows, channel_rows, frame_rows = [], [], []
    summary = {"settings": {"sigma_nm": SIGMA, "penalty": 0.03, "point_nm": 497,
                            "short_band_nm": [400, 499]}, "references": {}}
    for axis, name in zip(axes, REFERENCE_NAMES):
        raw = reference(BENCH_REFERENCE / f"{name}.csv")
        target = peak(gaussian_filter1d(raw, SIGMA, mode="reflect"))
        simulated = operator @ raw
        predicted = fit_scale(observed, simulated) * simulated
        residual = observed - predicted
        ideal = invert(design, basis, predicted)
        complete = invert(design, basis, predicted + residual)
        if not np.allclose(complete, real, atol=1e-10, rtol=1e-10):
            raise RuntimeError("Full residual replay did not reproduce measured inversion")
        short_real = real[SHORT] - target[SHORT]
        summary["references"][name] = {
            "forward_rel_l2": rel_error(predicted, observed),
            "target_497": float(target[POINT]),
            "ideal_497": float(ideal[POINT]),
            "real_497": float(real[POINT]),
            "frame_497_range": [float(frame_spectra[:, POINT].min()), float(frame_spectra[:, POINT].max())],
            "short_band_squared_error_share": float((short_real @ short_real) / np.sum((real - target) ** 2)),
        }
        for index, channel in enumerate(channels):
            channel_rows.append({
                "reference": name, "channel": channel, "response_peak_nm": channel_peak[index],
                "mean_counts": observed[index], "predicted_counts": predicted[index],
                "residual_counts": residual[index], "repeat_sd_counts": observations[:, index].std(ddof=1),
            })
        for i, frame in enumerate(frame_spectra, 1):
            frame_rows.append({"reference": name, "frame": i, "spectrum_497": frame[POINT],
                               "error_497": frame[POINT] - target[POINT], "relative_l2": rel_error(frame, target)})
        scenarios = {"ideal": ideal, "all_residuals": complete}
        masks = {f"channel_{k}": np.array([i]) for i, k in enumerate(channels)}
        for key, idx in {**masks, **groups}.items():
            partial = predicted.copy()
            partial[idx] += residual[idx]
            scenarios[key] = invert(design, basis, partial)
            if key in masks:
                leave_out = observed.copy()
                leave_out[idx] -= residual[idx]
                scenarios[f"all_except_{key}"] = invert(design, basis, leave_out)
        for key, curve in scenarios.items():
            members = masks.get(key, groups.get(key, []))
            replay_rows.append({
                "reference": name, "scenario": key, "channels_added_if_partial": ";".join(channels[i] for i in members),
                "spectrum_497": curve[POINT], "error_497": curve[POINT] - target[POINT],
                "delta_vs_ideal_497": curve[POINT] - ideal[POINT],
                "short_band_rms": np.sqrt(np.mean((curve[SHORT] - target[SHORT]) ** 2)),
                "relative_l2": rel_error(curve, target),
            })

        axis.axhline(0, color="#8c989c", linewidth=0.8)
        axis.axvspan(400, 499, color="#e7f0f6", alpha=0.65)
        axis.axvline(497, color="#8c989c", linewidth=0.8, linestyle=":")
        axis.fill_between(GRID, frame_spectra.min(axis=0) - target, frame_spectra.max(axis=0) - target,
                          color="#d78a64", alpha=0.4, label="Range across 5 frames")
        axis.plot(GRID, ideal - target, color="#276e96", label="Ideal-channel inversion")
        axis.plot(GRID, real - target, color="#a34324", label="Mean measured-channel inversion")
        axis.set(title=name, ylabel="Reconstruction minus reference")
        axis.legend(loc="best", fontsize=8)
    axes[-1].set(xlabel="Wavelength (nm)", xlim=(400, 780))
    figure.savefig(OUT / "wavelength_error.png", dpi=165)
    plt.close(figure)
    write_csv(OUT / "replay.csv", replay_rows)
    write_csv(OUT / "channel_residuals.csv", channel_rows)
    write_csv(OUT / "frame_repeatability.csv", frame_rows)
    (OUT / "metrics.json").write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
