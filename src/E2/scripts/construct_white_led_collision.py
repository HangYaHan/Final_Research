"""Construct a response-matrix collision around a measured white LED spectrum."""

import json

import matplotlib
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import linprog

from audit_optional_blue_peak import FORMAL, gaussian_basis
from audit_relative_envelope import GRID, RESPONSE, ROOT, peak, reference, rows, write_csv

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    output = ROOT / "src/E2/processed/20261202_white_led_collision"
    comparisons = json.loads(FORMAL.read_text(encoding="utf-8"))["comparisons"]
    sample = next(row for row in comparisons if row["lamp"] == "B")
    anchor = peak(np.maximum(reference(ROOT / sample["hpcs"]), 0))
    calibration = rows(RESPONSE)
    wavelengths = [float(row["wavelength_nm"]) for row in calibration]
    channels = [key for key in calibration[0] if key not in {"wavelength_nm", "nir"}]
    operator = np.array([
        np.interp(GRID, wavelengths, [float(row[key]) for row in calibration])
        for key in channels
    ])
    operator[:, [0, -1]] *= 0.5

    # Taper perturbations by the measured shape and preserve all channel integrals.
    basis = anchor[:, None] * gaussian_basis(np.arange(400, 781, 10), 8)
    equalities = operator @ basis
    equalities /= np.linalg.norm(equalities, axis=1, keepdims=True)
    yellow = (GRID >= 550) & (GRID <= 600)
    result = linprog(-basis[yellow].mean(axis=0),
                     A_ub=np.vstack((basis, -basis)), b_ub=np.tile(0.45 * anchor, 2),
                     A_eq=equalities, b_eq=np.zeros(len(channels)),
                     bounds=(None, None), method="highs")
    if not result.success:
        raise RuntimeError(result.message)
    perturbation = basis @ result.x
    first, second = anchor + perturbation, anchor - perturbation
    reading_a, reading_b = operator @ first, operator @ second
    response_gap = np.linalg.norm(reading_a - reading_b) / np.linalg.norm(reading_a)
    if min(first.min(), second.min()) < 0 or response_gap > 1e-8:
        raise RuntimeError("Collision failed verification")

    shape_a, shape_b = peak(first), peak(second)
    smooth_a = peak(gaussian_filter1d(first, 20))
    smooth_b = peak(gaussian_filter1d(second, 20))
    settings = {
        "status": "simulated_response_to_constructed_spectra",
        "anchor": sample["hpcs"],
        "response": RESPONSE.relative_to(ROOT).as_posix(),
        "channels": channels,
        "relative_response_difference": response_gap,
        "max_channel_difference_relative_to_channel_a": float(
            np.max(np.abs(reading_a - reading_b) / reading_a)),
        "peak_normalized_spectral_rms_difference": float(np.mean((shape_a - shape_b) ** 2) ** 0.5),
        "peak_normalized_spectral_max_difference": float(np.max(np.abs(shape_a - shape_b))),
        "peak_normalized_envelope_rms_difference_sigma20nm": float(
            np.mean((smooth_a - smooth_b) ** 2) ** 0.5),
    }
    output.mkdir(exist_ok=True)
    write_csv(output / "spectra.csv", [
        dict(wavelength_nm=nm, spectrum_a=a, spectrum_b=b, anchor=x,
             shape_a=pa, shape_b=pb, envelope_a=ea, envelope_b=eb)
        for nm, a, b, x, pa, pb, ea, eb in zip(
            GRID, first, second, anchor, shape_a, shape_b, smooth_a, smooth_b)
    ])
    write_csv(output / "channels.csv", [
        dict(channel=channel, prediction_a=a, prediction_b=b, relative_difference=(b - a) / a)
        for channel, a, b in zip(channels, reading_a, reading_b)
    ])
    (output / "metrics.json").write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")
    fig, axes = plt.subplots(3, 1, figsize=(9, 8), layout="constrained")
    for ax, a, b, title in (
        (axes[0], shape_a, shape_b, "Constructed spectra"),
        (axes[1], smooth_a, smooth_b, "Broad envelopes (Gaussian sigma = 20 nm)"),
    ):
        ax.plot(GRID, a, color="#00639b", label="Spectrum A")
        ax.plot(GRID, b, "--", color="#ad4d08", label="Spectrum B")
        ax.set(title=title, xlim=(400, 780), ylim=(0, 1.06),
               xlabel="Wavelength (nm)", ylabel="Peak-normalized intensity")
        ax.legend()
        ax.grid(alpha=0.2)
    scale = reading_a.max()
    axes[2].plot(channels, reading_a / scale, "o", color="#00639b", label="Spectrum A")
    axes[2].plot(channels, reading_b / scale, "x", color="#ad4d08", label="Spectrum B")
    axes[2].set(title="R3 predicted readings", ylabel="Common-scale response")
    axes[2].legend()
    axes[2].grid(alpha=0.2)
    fig.savefig(output / "comparison.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()
