"""Separate envelope representation, target mismatch, and channel inversion."""

from __future__ import annotations

import json

import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import nnls

from audit_ambient_channel_replay import BENCH_REFERENCE, POINT, REFERENCE_NAMES
from audit_relative_envelope import GRID, RESPONSE, ROOT, SIGMA, invert, peak, reference, rel_error, rows, write_csv

OUT = ROOT / "src/E2/processed/20261127_envelope_representation"
PENALTIES = (0.0, 0.003, 0.01, 0.03, 0.1)


def main() -> None:
    calibration = rows(RESPONSE)
    channels = [key for key in calibration[0] if key not in {"wavelength_nm", "nir"}]
    scan_grid = [float(row["wavelength_nm"]) for row in calibration]
    operator = np.array([
        np.interp(GRID, scan_grid, [float(row[channel]) for row in calibration])
        for channel in channels
    ])
    operator[:, [0, -1]] *= 0.5
    centers = np.arange(400.0, 781.0, 20.0)
    basis = np.exp(-0.5 * ((GRID[:, None] - centers) / SIGMA) ** 2)
    basis /= basis.sum(axis=0)
    mapping = operator @ basis
    channel_norm = np.linalg.svd(mapping, compute_uv=False)[0]
    second_difference = np.diff(np.eye(len(centers)), n=2, axis=0)
    short = GRID < 500
    comparison = []
    curves = {"wavelength_nm": GRID}

    for name in REFERENCE_NAMES:
        raw = reference(BENCH_REFERENCE / f"{name}.csv")
        target = peak(gaussian_filter1d(raw, SIGMA, mode="reflect"))
        coefficients, _ = nnls(basis, target)
        direct = peak(basis @ coefficients)
        scenarios = [("direct_envelope_fit", None, direct, None)]
        for source, spectrum in (("raw_spectrum_channels", raw), ("envelope_channels", target)):
            observed = operator @ spectrum
            for alpha in PENALTIES:
                design = np.vstack([mapping, alpha * channel_norm * second_difference])
                prediction = invert(design, basis, observed)
                scenarios.append((source, alpha, prediction, observed))
        curves[f"{name}_reference"] = target
        for scenario, alpha, curve, observed in scenarios:
            if not np.all(np.isfinite(curve)) or not np.isclose(curve.max(), 1):
                raise ValueError(f"Invalid normalized spectrum: {name}, {scenario}, {alpha}")
            curves[f"{name}_{scenario}_{alpha}"] = curve
            predicted_channels = operator @ curve
            fitted = None
            if observed is not None:
                scale = observed @ predicted_channels / (predicted_channels @ predicted_channels)
                fitted = rel_error(scale * predicted_channels, observed)
            comparison.append({
                "reference": name, "scenario": scenario, "penalty": alpha,
                "target_497": float(target[POINT]), "estimated_497": float(curve[POINT]),
                "error_497": float(curve[POINT] - target[POINT]), "relative_l2": rel_error(curve, target),
                "short_band_rms": float(np.sqrt(np.mean((curve[short] - target[short]) ** 2))),
                "fitted_channel_relative_l2": fitted,
            })
    OUT.mkdir(parents=True, exist_ok=True)
    write_csv(OUT / "comparison.csv", comparison)
    write_csv(OUT / "spectra.csv", [dict(zip(curves, values)) for values in zip(*curves.values())])
    summary = {
        "status": "single indoor scene; exploratory sensitivity, no model selected",
        "sigma_nm": SIGMA, "basis_spacing_nm": 20, "penalties": PENALTIES,
        "baseline_and_direct": [row for row in comparison if row["penalty"] in (None, 0.03)],
    }
    (OUT / "metrics.json").write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
