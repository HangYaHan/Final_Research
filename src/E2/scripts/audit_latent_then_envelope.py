"""Compare direct envelope inversion with fitting a finer spectrum first."""

from __future__ import annotations

import json

import numpy as np
from scipy.ndimage import gaussian_filter1d

from audit_ambient_channel_replay import BENCH_REFERENCE, FRAMES, POINT, REFERENCE_NAMES
from audit_relative_envelope import GRID, RESPONSE, ROOT, SIGMA, invert, peak, reference, rel_error, rows, scale_residual, write_csv

OUT = ROOT / "src/E2/processed/20261127_latent_then_envelope"
PAIRS = ROOT / "unarchived/20261125_E4_198_bspline/data/pairs_198.csv"
ALPHAS = (0.003, 0.01, 0.03, 0.1)
PRIMARY = 0.03


def envelope(spectrum: np.ndarray) -> np.ndarray:
    return peak(gaussian_filter1d(spectrum, SIGMA, mode="reflect"))


def designs(operator: np.ndarray) -> dict[tuple[str, float], tuple[np.ndarray, np.ndarray]]:
    result = {}
    for method, width, spacing in (("direct", 20, 20), ("latent_then_envelope", 8, 10)):
        centers = np.arange(400.0, 781.0, spacing)
        basis = np.exp(-0.5 * ((GRID[:, None] - centers) / width) ** 2)
        basis /= basis.sum(axis=0)
        mapping = operator @ basis
        penalty = np.linalg.svd(mapping, compute_uv=False)[0] * np.diff(np.eye(len(centers)), n=2, axis=0)
        for alpha in ALPHAS:
            result[method, alpha] = (np.vstack([mapping, alpha * penalty]), basis)
    return result


def score(operator, library, method, alpha, observed, target):
    design, basis = library[method, alpha]
    fitted_spectrum = invert(design, basis, observed)
    prediction = envelope(fitted_spectrum) if method == "latent_then_envelope" else fitted_spectrum
    return {
        "envelope_rel_l2": rel_error(prediction, target),
        "error_497": float(prediction[POINT] - target[POINT]),
        "fit_channel_rel_l2": scale_residual(observed, operator @ fitted_spectrum),
    }, prediction


def main() -> None:
    calibration = rows(RESPONSE)
    channels = [key for key in calibration[0] if key not in {"wavelength_nm", "nir"}]
    scan_grid = [float(row["wavelength_nm"]) for row in calibration]
    operator = np.array([
        np.interp(GRID, scan_grid, [float(row[channel]) for row in calibration])
        for channel in channels
    ])
    operator[:, [0, -1]] *= 0.5
    library = designs(operator)
    observations = np.array([[float(row[c]) for c in channels] for row in rows(FRAMES)])
    measured = observations.mean(axis=0)
    local_rows = []
    curves = {"wavelength_nm": GRID}
    for name in REFERENCE_NAMES:
        raw = reference(BENCH_REFERENCE / f"{name}.csv")
        target = envelope(raw)
        curves[f"{name}_reference"] = target
        for source, observed in (("simulated", operator @ raw), ("measured", measured)):
            for method, alpha in library:
                metrics, prediction = score(operator, library, method, alpha, observed, target)
                local_rows.append({"reference": name, "source": source, "method": method, "alpha": alpha, **metrics})
                if alpha == PRIMARY:
                    curves[f"{name}_{source}_{method}"] = prediction

    history_rows = []
    for pair in rows(PAIRS):
        raw = reference(ROOT / pair["hpcs_rel"])
        target = envelope(raw)
        observed = operator @ raw
        for method in ("direct", "latent_then_envelope"):
            metrics, _ = score(operator, library, method, PRIMARY, observed, target)
            history_rows.append({"pair_id": pair["pair_id"], "dataset": pair["dataset"], "method": method, **metrics})
    history_summary = []
    for dataset in sorted({row["dataset"] for row in history_rows}):
        for method in ("direct", "latent_then_envelope"):
            selected = [r for r in history_rows if r["dataset"] == dataset and r["method"] == method]
            median, p90 = np.quantile([r["envelope_rel_l2"] for r in selected], [0.5, 0.9])
            history_summary.append({"dataset": dataset, "method": method, "n": len(selected),
                                    "median": float(median), "p90": float(p90)})

    OUT.mkdir(parents=True, exist_ok=True)
    write_csv(OUT / "indoor_comparison.csv", local_rows)
    write_csv(OUT / "indoor_spectra.csv", [dict(zip(curves, values)) for values in zip(*curves.values())])
    write_csv(OUT / "historical_simulation_per_sample.csv", history_rows)
    summary = {
        "status": "exploratory; retrospective simulations, no new hardware acquisition or model selection",
        "envelope_sigma_nm": SIGMA, "primary_alpha": PRIMARY, "diagnostic_alphas": ALPHAS,
        "indoor_primary": [row for row in local_rows if row["alpha"] == PRIMARY],
        "historical_simulation_at_primary": history_summary,
    }
    (OUT / "metrics.json").write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
