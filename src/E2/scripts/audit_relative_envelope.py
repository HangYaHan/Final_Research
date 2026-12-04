"""Exploratory response-matrix and ambient-envelope audit without training."""

from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import linprog, nnls


ROOT = Path(__file__).resolve().parents[3]
RESPONSE = ROOT / "src/E2/processed/20261117_E2_mono_three_runs_replot/data/R3_R_response.csv"
PAIRS = ROOT / "unarchived/20261125_E4_198_bspline/data/pairs_198.csv"
OUT = ROOT / "src/E2/processed/relative_envelope_exploration"
GRID = np.arange(400.0, 781.0)
SIGMA = 20.0


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def peak(spectrum: np.ndarray) -> np.ndarray:
    maximum = np.max(spectrum)
    if not np.isfinite(maximum) or maximum <= 0:
        raise ValueError("Spectrum has no positive finite peak")
    return spectrum / maximum


def reference(path: Path) -> np.ndarray:
    points = {}
    for line in path.read_bytes().decode("utf-8-sig", errors="replace").splitlines():
        first, sep, second = line.partition(",")
        if sep and first.strip().replace(".", "", 1).isdigit():
            wavelength = float(first)
            if 400 <= wavelength <= 780:
                if wavelength in points:
                    raise ValueError(f"Duplicate wavelength in {path}: {wavelength}")
                points[wavelength] = float(second.split(",")[0])
    return np.array([points[wavelength] for wavelength in GRID])


def scale_residual(observed: np.ndarray, predicted: np.ndarray) -> float:
    scale = max(0.0, float(observed @ predicted / (predicted @ predicted)))
    return float(np.linalg.norm(observed - scale * predicted) / np.linalg.norm(observed))


def rel_error(predicted: np.ndarray, target: np.ndarray) -> float:
    return float(np.linalg.norm(predicted - target) / np.linalg.norm(target))


def invert(design: np.ndarray, basis: np.ndarray, observed: np.ndarray) -> np.ndarray:
    coefficients, _ = nnls(design, np.pad(observed, (0, design.shape[0] - len(observed))))
    return peak(basis @ coefficients)


def ambiguous_pair(operator: np.ndarray, basis: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Find two nonnegative broad mixtures with equal modeled channels and area."""
    count = basis.shape[1]
    equalities = np.vstack([
        np.hstack([operator, -operator]),
        np.r_[np.ones(count), np.zeros(count)],
        np.r_[np.zeros(count), np.ones(count)],
    ])
    target = np.r_[np.zeros(operator.shape[0]), 1.0, 1.0]
    best_gap = -1.0
    for profile in basis[::10]:
        result = linprog(np.r_[-profile, profile], A_eq=equalities, b_eq=target, method="highs")
        if not result.success:
            raise RuntimeError(result.message)
        first, second = basis @ result.x[:count], basis @ result.x[count:]
        gap = np.linalg.norm(peak(first) - peak(second))
        if gap > best_gap:
            best_gap = gap
            best = first, second
    return best


def write_csv(path: Path, data: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(data[0]))
        writer.writeheader()
        writer.writerows(data)


def main() -> None:
    calibration = rows(RESPONSE)
    channels = [name for name in calibration[0] if name not in {"wavelength_nm", "nir"}]
    scan_grid = np.array([float(row["wavelength_nm"]) for row in calibration])
    response = np.array([
        np.interp(GRID, scan_grid, [float(row[channel]) for row in calibration])
        for channel in channels
    ])
    operator = response.copy()
    operator[:, [0, -1]] *= 0.5
    centers = np.arange(400.0, 781.0, 20.0)
    basis = np.exp(-0.5 * ((GRID[:, None] - centers) / SIGMA) ** 2)
    basis /= basis.sum(axis=0)
    mapping = operator @ basis
    singular = np.linalg.svd(mapping, compute_uv=False)
    penalty = 0.03 * singular[0] * np.diff(np.eye(len(centers)), n=2, axis=0)
    design = np.vstack([mapping, penalty])

    first, second = ambiguous_pair(mapping, basis)
    collision_response_error = rel_error(operator @ first, operator @ second)
    if collision_response_error >= 1e-6 or min(first.min(), second.min()) < 0:
        raise RuntimeError("Constructed indistinguishable pair failed verification")

    samples = []
    for pair in rows(PAIRS):
        sensor = rows(ROOT / pair["tcs_rel"])[0]
        observed = np.array([float(sensor[channel]) for channel in channels])
        observed /= float(sensor["integration_ms"]) * float(sensor["gain"].removeprefix("x"))
        raw = reference(ROOT / pair["hpcs_rel"])
        envelope = peak(gaussian_filter1d(raw, SIGMA, mode="reflect"))
        simulated = operator @ raw
        prediction = invert(design, basis, observed)
        simulated_prediction = invert(design, basis, simulated)
        samples.append({
            "pair_id": pair["pair_id"],
            "dataset": pair["dataset"],
            "sat": sensor.get("sat", ""),
            "frame_sat": sensor.get("frame_sat", ""),
            "hpcs_forward_rel_l2": scale_residual(observed, simulated),
            "inversion_forward_rel_l2": scale_residual(observed, operator @ prediction),
            "envelope_rel_l2": rel_error(prediction, envelope),
            "simulated_envelope_rel_l2": rel_error(simulated_prediction, envelope),
        })

    summary = {}
    for dataset in sorted({row["dataset"] for row in samples}):
        selected = [row for row in samples if row["dataset"] == dataset]
        summary[dataset] = {"n": len(selected)}
        for metric in (
            "hpcs_forward_rel_l2",
            "inversion_forward_rel_l2",
            "envelope_rel_l2",
            "simulated_envelope_rel_l2",
        ):
            values = [row[metric] for row in selected]
            summary[dataset][metric] = dict(zip(("median", "p90"), np.quantile(values, [0.5, 0.9]).tolist()))

    result = {
        "status": "exploratory",
        "response_source": str(RESPONSE.relative_to(ROOT).as_posix()),
        "pair_source": str(PAIRS.relative_to(ROOT).as_posix()),
        "grid_nm": [400, 780, 1],
        "channels": channels,
        "envelope_sigma_nm": SIGMA,
        "basis_center_step_nm": 20,
        "relative_second_difference_penalty": 0.03,
        "response_times_broad_basis_singular_values_relative": (singular / singular[0]).tolist(),
        "collision": {
            "relative_response_difference": collision_response_error,
            "peak_normalized_max_spectrum_difference": float(np.max(np.abs(peak(first) - peak(second)))),
            "peak_normalized_spectrum_rms_difference": float(np.sqrt(np.mean((peak(first) - peak(second)) ** 2))),
        },
        "by_dataset": summary,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    write_csv(OUT / "per_sample.csv", samples)
    write_csv(OUT / "ambiguous_spectra.csv", [
        {"wavelength_nm": wavelength, "spectrum_a": a, "spectrum_b": b}
        for wavelength, a, b in zip(GRID, first, second)
    ])
    output = json.dumps(result, indent=2, allow_nan=False)
    (OUT / "metrics.json").write_text(output + "\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
