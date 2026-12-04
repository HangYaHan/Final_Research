"""Compare uniform smoothing with fixed Huber loss on the 11 diagnostic cases."""

import json

import matplotlib
import numpy as np
from scipy.optimize import nnls

from audit_optional_blue_peak import GRID, ROOT, gaussian_basis, rows, peak, write_csv
from evaluate_learned_spectrum_prior import feature_metrics, load_samples

matplotlib.use("Agg")
import matplotlib.pyplot as plt


PROCESSED = ROOT / "src/E2/processed"
RESPONSE = PROCESSED / "20261201_candidate_replay/visible_R_from_candidate.csv"
BASELINE = PROCESSED / "20261201_multiscale_inversion/summary.csv"
OUT = PROCESSED / "20261202_white_led_huber_diagnostic"
HUBER_FRACTION = 0.02


def solve(design, observed, penalty, threshold=None):
    scales = np.ones(len(observed))
    previous = None
    for _ in range(500):
        coefficients = nnls(
            np.vstack((design * scales[:, None], penalty)),
            np.r_[observed * scales, np.zeros(len(penalty))],
        )[0]
        if threshold is None:
            return coefficients
        predicted = design @ coefficients
        if previous is not None and np.max(np.abs(predicted - previous)) <= 1e-8 * observed.max():
            return coefficients
        previous = predicted
        residual = np.abs(predicted - observed)
        scales = np.sqrt(threshold / np.maximum(threshold, residual))
    raise RuntimeError("Huber iterations did not converge")


def main():
    calibration = rows(RESPONSE)
    channels = [key for key in calibration[0] if key not in ("wavelength_nm", "f8", "nir")]
    wavelength = [float(row["wavelength_nm"]) for row in calibration]
    operator = np.array([
        np.interp(GRID, wavelength, [float(row[channel]) for row in calibration])
        for channel in channels
    ])
    operator[:, [0, -1]] *= 0.5
    broad = gaussian_basis(np.arange(400, 781, 20), 20)
    fine = gaussian_basis(np.arange(405, 781, 10), 6)
    basis = np.column_stack((broad, fine))
    design = operator @ basis
    bend = np.diff(np.eye(broad.shape[1]), n=2, axis=0)
    weights = {row["sample"]: float(row["weight"]) for row in rows(BASELINE)}
    summaries, spectra, residuals = [], [], []
    OUT.mkdir(exist_ok=True)
    for sample in load_samples(channels):
        label, observed, reference = (sample[key] for key in ("label", "observed", "target"))
        penalty = np.zeros((len(bend) + fine.shape[1], basis.shape[1]))
        penalty[:len(bend), :broad.shape[1]] = 0.03 * bend
        penalty[len(bend):, broad.shape[1]:] = weights[label] * np.eye(fine.shape[1])
        penalty *= np.linalg.norm(design, 2)
        threshold = HUBER_FRACTION * observed.max()
        baseline_coef = solve(design, observed, penalty)
        candidate_coef = solve(design, observed, penalty, threshold)
        baseline = peak(basis @ baseline_coef)
        candidate = peak(basis @ candidate_coef)
        name = label.replace(" ", "_") + ".png"
        summary = dict(sample=label, group=sample["group"], tcs=sample["tcs"],
                       hpcs=sample["hpcs"], weight=weights[label], plot=name)
        for method, curve, coef in (("uniform", baseline, baseline_coef),
                                    ("huber", candidate, candidate_coef)):
            report = feature_metrics(curve, reference)
            delta = design @ coef - observed
            report["channel_rel_l2"] = float(np.linalg.norm(delta) / np.linalg.norm(observed))
            report["sam_deg"] = float(np.degrees(np.arccos(np.clip(
                (curve @ reference) / (np.linalg.norm(curve) * np.linalg.norm(reference)), -1, 1
            ))))
            summary.update({f"{method}_{key}": value for key, value in report.items()})
            residuals.extend(dict(sample=label, method=method, channel=channel,
                                  observed=y, residual=error, huber_threshold=threshold)
                             for channel, y, error in zip(channels, observed, delta))
        summaries.append(summary)
        spectra.extend(dict(sample=label, wavelength_nm=nm, hpcs=ref, uniform=base, huber=fit)
                       for nm, ref, base, fit in zip(GRID, reference, baseline, candidate))
        fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
        ax.plot(GRID, reference, color="#222222", label="HPCS reference", linewidth=2)
        ax.plot(GRID, baseline, "--", color="#00639b",
                label=f"Uniform smoothing · {summary['uniform_raw_rel_l2']:.1%}")
        ax.plot(GRID, candidate, "-.", color="#ad4d08",
                label=f"Huber data term · {summary['huber_raw_rel_l2']:.1%}")
        ax.set(title=f"{label} | Diagnostic comparison", xlabel="Wavelength (nm)",
               ylabel="Peak-normalized intensity", xlim=(400, 780), ylim=(0, 1.06))
        ax.grid(alpha=0.2)
        ax.legend()
        fig.savefig(OUT / name, dpi=180)
        plt.close(fig)

    write_csv(OUT / "summary.csv", summaries)
    write_csv(OUT / "spectra.csv", spectra)
    write_csv(OUT / "channel_residuals.csv", residuals)
    settings = dict(status="diagnostic_only", channels=channels, huber_fraction=HUBER_FRACTION,
                    response=RESPONSE.relative_to(ROOT).as_posix(),
                    baseline=BASELINE.relative_to(ROOT).as_posix(), cases=len(summaries))
    (OUT / "settings.json").write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
