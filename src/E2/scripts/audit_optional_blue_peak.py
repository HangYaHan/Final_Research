"""Evaluate a broad nonnegative spectrum with an optional narrow blue component."""

from __future__ import annotations

import json

import numpy as np
from scipy.optimize import nnls
from scipy.signal import find_peaks

from audit_latent_then_envelope import PRIMARY, designs, envelope
from audit_relative_envelope import GRID, RESPONSE, ROOT, invert, peak, reference, rel_error, rows, write_csv

OUT = ROOT / "src/E2/processed/20261127_optional_blue_peak"
FORMAL = ROOT / "src/E2/processed/20261127_led_formal_round1_reference/metrics.json"
FIELD = ROOT / "src/E2/processed/20261127_field8_envelope/pairs_and_metrics.csv"
BLUE = (GRID >= 430) & (GRID <= 475)
WIDE = (GRID >= 500) & (GRID <= 700)


def gaussian_basis(centers: np.ndarray, sigma: float) -> np.ndarray:
    basis = np.exp(-0.5 * ((GRID[:, None] - centers) / sigma) ** 2)
    return basis / basis.sum(axis=0)


def fit_candidates(operator: np.ndarray, observed: np.ndarray) -> tuple[np.ndarray | None, dict]:
    broad = gaussian_basis(np.arange(400.0, 781.0, 20.0), 20.0)
    base_matrix = operator @ broad
    penalty = PRIMARY * np.linalg.norm(base_matrix, ord=2) * np.diff(np.eye(broad.shape[1]), n=2, axis=0)
    norm = np.linalg.norm(observed)

    def fit(mapping, regularization, keep):
        return nnls(np.vstack([mapping[keep], regularization]),
                    np.r_[observed[keep], np.zeros(len(regularization))])[0]

    all_rows = np.ones(len(observed), dtype=bool)
    base_coeff = fit(base_matrix, penalty, all_rows)
    base_error = np.linalg.norm(base_matrix @ base_coeff - observed) / norm
    best = None
    for center in (440, 450, 460, 470):
        for width in (6, 9):
            narrow = gaussian_basis(np.array([center]), width)
            basis = np.column_stack([broad, narrow])
            mapping = np.column_stack([base_matrix, operator @ narrow])
            reg = np.column_stack([penalty, np.zeros(len(penalty))])
            coeff = fit(mapping, reg, all_rows)
            error = np.linalg.norm(mapping @ coeff - observed) / norm
            if best is None or error < best[0]:
                best = (error, center, width, coeff, basis, mapping, reg)
    error, center, width, coeff, basis, mapping, reg = best
    cv_base, cv_peak, supports = [], [], []
    for index in range(len(observed)):
        keep = all_rows.copy()
        keep[index] = False
        c_base = fit(base_matrix, penalty, keep)
        c_peak = fit(mapping, reg, keep)
        cv_base.append(float(base_matrix[index] @ c_base - observed[index]))
        cv_peak.append(float(mapping[index] @ c_peak - observed[index]))
        supports.append(c_peak[-1] > 0.02 * c_peak.sum())
    base_cv_error = np.linalg.norm(cv_base) / norm
    peak_cv_error = np.linalg.norm(cv_peak) / norm
    supported = bool(base_error - error >= 0.003 and peak_cv_error < 0.9 * base_cv_error and sum(supports) >= 9)
    info = {"accepted_peak": supported, "candidate_nm": center, "candidate_sigma_nm": width,
            "channel_rel_l2_without_peak": float(base_error), "channel_rel_l2_with_peak": float(error),
            "held_channel_rel_l2_without_peak": float(base_cv_error),
            "held_channel_rel_l2_with_peak": float(peak_cv_error),
            "positive_peak_in_channel_omissions": int(sum(supports)),
            "narrow_component_area_share": float(coeff[-1] / coeff.sum())}
    return (peak(basis @ coeff) if supported else None), info


def spectrum_metrics(curve: np.ndarray, raw: np.ndarray) -> dict:
    def distinctive_peaks(x):
        indices, _ = find_peaks(x, prominence=0.08, distance=15)
        return [int(GRID[i]) for i in indices]

    return {"raw_rel_l2": rel_error(curve, raw), "main_peak_nm": int(GRID[np.argmax(curve)]),
            "blue_window_max_nm": int(GRID[BLUE][np.argmax(curve[BLUE])]),
            "blue_to_broad_ratio": float(curve[BLUE].max() / curve[WIDE].max()),
            "distinctive_peaks_nm": distinctive_peaks(curve)}


def main() -> None:
    calibration = rows(RESPONSE)
    channels = [k for k in calibration[0] if k not in {"wavelength_nm", "f8", "nir"}]
    wavelengths = [float(r["wavelength_nm"]) for r in calibration]
    operator = np.array([np.interp(GRID, wavelengths, [float(r[k]) for r in calibration]) for k in channels])
    operator[:, [0, -1]] *= 0.5
    design, basis = designs(operator)["latent_then_envelope", PRIMARY]
    formal = json.loads(FORMAL.read_text(encoding="utf-8"))["comparisons"]
    inputs = [("LED " + r["lamp"], r) for r in formal]
    inputs.extend((f"S{int(r['sample_id']):05d}", r) for r in rows(FIELD))
    summary = {}
    curves = {"wavelength_nm": GRID}
    for label, entry in inputs:
        frames = rows(ROOT / entry["tcs"])
        if any(r["gain_idx"] != r["again_status"] or any(r[k] != "0" for k in ("sat", "asat", "dsat", "frame_sat"))
               for r in frames):
            raise ValueError(f"Invalid recorded frame for {label}")
        observed = np.array([[float(r[k]) for k in channels] for r in frames]).mean(axis=0)
        target = peak(reference(ROOT / entry["hpcs"]))
        latent = invert(design, basis, observed)
        oled = envelope(latent)
        hybrid, gate = fit_candidates(operator, observed)
        output = oled if hybrid is None else hybrid
        spectra = {"hpcs_raw": target, "oled": oled, "before_smoothing": latent, "optional_peak": output}
        for name, curve in spectra.items():
            if not np.all(np.isfinite(curve)):
                raise ValueError(f"Invalid spectrum: {label} / {name}")
            curves[f"{label}_{name}"] = curve
        summary[label] = {"tcs": entry["tcs"], "hpcs": entry["hpcs"], "gate": gate,
                          "spectra": {name: spectrum_metrics(curve, target) for name, curve in spectra.items()}}
    OUT.mkdir(parents=True, exist_ok=True)
    write_csv(OUT / "spectra.csv", [dict(zip(curves, values)) for values in zip(*curves.values())])
    report = {"status": "exploratory; same-day data used for diagnosis, not independent validation",
              "fallback_when_peak_rejected": "current OLED output",
              "thresholds": {"minimum_in_sample_rel_l2_gain": 0.003, "held_channel_relative_gain": 0.10,
                             "minimum_supported_channel_omissions": 9, "minimum_narrow_area_share": 0.02},
              "samples": summary}
    (OUT / "metrics.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    for label, result in summary.items():
        print(label, result["gate"]["accepted_peak"], result["gate"]["candidate_nm"],
              *(round(100 * result["spectra"][k]["raw_rel_l2"], 2)
                for k in ("oled", "before_smoothing", "optional_peak")))


if __name__ == "__main__":
    main()
