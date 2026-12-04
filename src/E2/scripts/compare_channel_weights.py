"""Single-channel residual scaling on the fixed December 1 inversion."""
import numpy as np
from scipy.ndimage import gaussian_filter1d
from diagnose_robust_white_led import (
    BASELINE, GRID, PROCESSED, RESPONSE, gaussian_basis, load_samples,
    peak, plt, rows, solve, write_csv,
)

OUT = PROCESSED / "20261202_channel_weights"


def envelope(x):
    return peak(gaussian_filter1d(x, 20))


def error(x, ref):
    return np.linalg.norm(x - ref) / np.linalg.norm(ref)


def main():
    cal = rows(RESPONSE)
    channels = [c for c in cal[0] if c not in ("wavelength_nm", "f8", "nir")]
    wavelengths = [float(r["wavelength_nm"]) for r in cal]
    operator = np.array([np.interp(GRID, wavelengths, [float(r[c]) for r in cal]) for c in channels])
    operator[:, [0, -1]] *= 0.5
    broad = gaussian_basis(np.arange(400, 781, 20), 20)
    fine = gaussian_basis(np.arange(405, 781, 10), 6)
    basis = np.column_stack((broad, fine))
    design = operator @ basis
    bend = np.diff(np.eye(broad.shape[1]), n=2, axis=0)
    baseline = {r["sample"]: r for r in rows(BASELINE)}
    OUT.mkdir(exist_ok=True)
    records, curves = [], []
    for s in load_samples(channels):
        label, y, ref = s["label"], s["observed"], s["target"]
        penalty = np.zeros((len(bend) + fine.shape[1], basis.shape[1]))
        penalty[:len(bend), :broad.shape[1]] = 0.03 * bend
        penalty[len(bend):, broad.shape[1]:] = float(baseline[label]["weight"]) * np.eye(fine.shape[1])
        penalty *= np.linalg.norm(design, 2)
        env = envelope(ref)
        fig, axes = plt.subplots(3, 4, figsize=(15, 9), sharex=True, sharey=True, layout="constrained")
        base = peak(basis @ solve(design, y, penalty))
        assert np.isclose(error(base, ref), float(baseline[label]["raw_rel_l2"]), atol=1e-9)
        base_env = envelope(base)
        for i, (channel, ax) in enumerate(zip(channels, axes.flat)):
            ax.plot(GRID, env, color="black", label="HPCS")
            ax.plot(GRID, base_env, "--", color="#3273a0", label="Uniform")
            for factor, color in ((0.5, "#bd6721"), (2, "#287a47")):
                w = np.ones(len(channels))
                w[i] = factor
                fit = peak(basis @ solve(w[:, None] * design, w * y, penalty))
                fitted_env = envelope(fit)
                loss = error(fitted_env, env)
                records.append(dict(sample=label, channel=channel, factor=factor,
                                    baseline=error(base_env, env), env_error=loss,
                                    delta=loss-error(base_env, env), raw_error=error(fit, ref)))
                curves.append(dict(sample=label, channel=channel, factor=factor,
                                   **{str(int(nm)): value for nm, value in zip(GRID, fit)}))
                ax.plot(GRID, fitted_env, color=color, linestyle=":", label=f"x{factor}")
            ax.set_title(channel.upper())
        axes.flat[-1].axis("off")
        axes.flat[-1].legend(*axes.flat[0].get_legend_handles_labels(), loc="center")
        fig.suptitle(f"{label} | 20 nm Gaussian envelopes | one channel varied per panel")
        fig.supxlabel("Wavelength (nm)")
        fig.supylabel("Peak-normalized intensity")
        fig.savefig(OUT / (label.replace(" ", "_") + ".png"), dpi=150)
        plt.close(fig)
    write_csv(OUT / "per_sample.csv", records)
    write_csv(OUT / "spectra.csv", curves)
    summary = []
    for channel in channels:
        for factor in (0.5, 2):
            row = dict(channel=channel, factor=factor)
            for led, group in ((True, "led"), (False, "field")):
                d = [r["delta"] for r in records if r["sample"].startswith("LED") == led
                     and r["channel"] == channel and r["factor"] == factor]
                row[group+"_median_delta"] = np.median(d)
                row[group+"_improved"] = np.sum(np.array(d) < 0)
                row[group+"_worst_delta"] = max(d)
            summary.append(row)
    write_csv(OUT / "summary.csv", summary)


if __name__ == "__main__":
    main()
