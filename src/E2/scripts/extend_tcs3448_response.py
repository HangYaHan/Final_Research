"""Build an exploratory band-edge extension of the R3 response matrix."""

import csv
import json
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from audit_relative_envelope import GRID as VISIBLE_GRID, SIGMA, invert, rel_error


E2 = Path(__file__).resolve().parents[1]
SOURCE = E2 / "processed/20261117_E2_mono_three_runs_replot/data"
OUT = E2 / "processed/20261201_tcs3448_band_extension"
GRID = np.arange(380, 901, 10)
CURVES = {
    # DS001121 v1-01, p.13 fig.3. Manual raster readout, rounded to 0.01.
    # Only identifiable segments are transcribed. Near-baseline points are
    # retained for context; they are not used to assign system response.
    ("f1", "short"): (350, [0, 0, .01, .08, .33, .84, .88, .22, .02, 0, 0, 0]),
    ("f2", "short"): (350, [0, 0, 0, 0, .01, .09, .55, 1, .70, .17, .04, .01, 0]),
    ("fz", "short"): (350, [0, 0, 0, 0, 0, .05, .18, .52, .88, .98, 1, .93, .72]),
    ("vis", "short"): (350, [0, 0, .04, .04, .13, .25, .36, .39, .42, .45, .48, .52, .54, .56, .60]),
    ("f8", "long"): (700, [.23, .47, .78, .96, .99, .90, .79, .70, .55, .32, .11, .01, .01]),
    ("vis", "long"): (700, [.96, .98, .98, 1, .96, .88, .80, .66, .49, .30, .09, .02, .01]),
    ("nir", "long"): (770, [.01, .03, .07, .15, .29, .45, .63, .87, 1, .90, .63, .31, .02, 0, 0, 0, 0, 0, 0, .01, .01, .01, .01, .01]),
}
READABLE = .02


def curve_at(curve, wavelength):
    start, values = curve
    return np.interp(wavelength, start + 10 * np.arange(len(values)), values, left=np.nan, right=np.nan)


def fit_tail(curve, wave, response, edge, side):
    """Fit a horizontal shift and anchor the scale to the measured join."""
    inward = wave - edge if side == "short" else edge - wave
    window = (inward >= 0) & (inward <= 40)
    x, y = wave[window], response[window]
    edge_value = response[wave == edge].item()
    best = None
    for shift in np.arange(-15, 16):
        anchor = curve_at(curve, edge - shift)
        shape = curve_at(curve, x - shift)
        if not np.isfinite(shape).all() or anchor < READABLE:
            continue
        reliable = (shape >= .05) & (y >= .05 * response.max())
        if reliable.sum() < 3 or shape[reliable].max() < .35:
            continue
        scale = edge_value / anchor
        rmse = float(np.sqrt(np.mean((scale * shape - y) ** 2)) / y.max())
        if best is None or rmse < best["fit_nrmse"]:
            best = {"shift_nm": int(shift), "scale": float(scale), "fit_nrmse": rmse}
    return best


def predict(curve, fit, grid):
    shape = curve_at(curve, grid - fit["shift_nm"])
    return np.where(shape >= READABLE, fit["scale"] * shape, np.nan)


def read_run(run):
    return np.genfromtxt(SOURCE / f"{run}_R_response.csv", delimiter=",", names=True)


def write_csv(name, header, rows):
    with (OUT / name).open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


def plot_comparison(wave, channels, r3, extended, metrics):
    fig, axes = plt.subplots(4, 4, figsize=(13, 9), sharex=True, sharey=True)
    measured_line = None
    estimated_line = None
    for axis, channel in zip(axes.flat, channels):
        peak = r3[channel].max()
        axis.axvspan(380, 400, color="#f5ebe4")
        axis.axvspan(800, 900, color="#f5ebe4")
        for edge in (400, 800):
            axis.axvline(edge, color="0.7", lw=.7)
        measured_line, = axis.plot(wave, r3[channel] / peak, color="#175479", lw=1.7,
                                   label="Before / R3 measured")
        for mask, outside in ((GRID <= 400, GRID < 400), (GRID >= 800, GRID > 800)):
            if np.isfinite(extended[channel][outside]).any():
                estimated_line, = axis.plot(GRID[mask], extended[channel][mask] / peak, '--o', ms=4,
                                            markevery=np.flatnonzero(outside[mask]).tolist(),
                                            color="#a94820", label="After / estimated tail")
        if channel == "nir":
            grid = GRID[GRID >= 770]
            axis.plot(grid, curve_at(CURVES[("nir", "long")], grid), ':', color="0.35",
                      label="NIR datasheet shape / separate normalization")
        if channel == "f1":
            provisional = metrics["f1_short"]["run_predictions"].get("R3", {})
            points = [(int(w), value / peak) for w, value in provisional.items()]
            if points:
                x, y = zip(*points, (400, r3[channel][0] / peak))
                axis.plot(x, y, ':x', markevery=list(range(len(points))), color="#6b6170",
                          label="F1 provisional / withheld from matrix")
        axis.set_title(channel.upper(), loc="left", fontweight="bold")
        axis.set(xlim=(377, 903), ylim=(-.035, 1.18), xticks=[400, 500, 600, 700, 800, 900])
        axis.spines[["top", "right"]].set_visible(False)
        axis.tick_params(labelsize=7, labelbottom=True)
    for axis in axes.flat[len(channels):]:
        axis.set_visible(False)
    handles = [measured_line, estimated_line, axes.flat[channels.index("f1")].lines[-1],
               axes.flat[channels.index("nir")].lines[-1]]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(.5, .042), ncol=2, frameon=False)
    fig.suptitle("TCS3448 response before and after band-edge extension", fontweight="bold")
    fig.supxlabel("Wavelength (nm)  |  gaps indicate missing estimates", y=.025)
    fig.supylabel("Response divided by each channel's measured peak (display only)")
    fig.tight_layout(rect=(.028, .115, 1, .94))
    fig.savefig(OUT / "response_before_after.png", dpi=180)
    plt.close(fig)


def sensitivity(wave, r3, channels, extended, metrics):
    """Inject 5% integrated power at selected wavelengths into a smooth visible spectrum."""
    visible = [channel for channel in channels if channel != "nir"]
    operator = np.array([np.interp(VISIBLE_GRID, wave, r3[channel]) for channel in visible])
    operator[:, [0, -1]] *= .5
    centers = np.arange(400, 781, 20)
    basis = np.exp(-.5 * ((VISIBLE_GRID[:, None] - centers) / SIGMA) ** 2)
    basis /= basis.sum(axis=0)
    mapping = operator @ basis
    penalty = .03 * np.linalg.svd(mapping, compute_uv=False)[0] * np.diff(np.eye(len(centers)), n=2, axis=0)
    design = np.vstack([mapping, penalty])
    reference = basis.mean(axis=1)
    baseline = operator @ reference
    baseline_envelope = invert(design, basis, baseline)
    rows = []
    for w in (380, 390, 790, 800, 810, 850):
        known = {c: extended[c][GRID == w].item() for c in channels}
        # Blank for unquantified channel contributions. The solver below applies
        # known contributions only to illustrate the partial-response scenario.
        delta = np.array([.05 * known[c] for c in visible])
        partial_envelope = invert(design, basis, baseline + np.nan_to_num(delta)) if np.isfinite(delta).any() else None
        f1_provisional = metrics["f1_short"]["run_predictions"].get("R3", {}).get(str(w))
        nir_shape = curve_at(CURVES[("nir", "long")], w)
        rows.append([w, *[.05 * known[c] if np.isfinite(known[c]) else "" for c in ("f1", "f8", "vis", "nir")],
                     "" if f1_provisional is None else .05 * f1_provisional,
                     .05 * nir_shape if np.isfinite(nir_shape) else "",
                     int(np.isfinite(delta).sum()),
                     "" if partial_envelope is None else rel_error(partial_envelope, baseline_envelope)])
    write_csv("synthetic_sensitivity.csv", ["injected_wavelength_nm", "f1_delta", "f8_delta", "vis_delta", "nir_delta",
              "f1_unvalidated_delta", "nir_delta_per_unknown_peak", "known_non_nir_channels",
              "partial_envelope_rel_l2"], rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    scans = {run: read_run(run) for run in ("R1", "R2", "R3")}
    r3 = scans["R3"]
    wave = r3["wavelength_nm"]
    channels = list(r3.dtype.names[1:])
    measured = (GRID >= 400) & (GRID <= 800)
    np.testing.assert_array_equal(GRID[measured], wave)
    extended = {channel: np.full(GRID.size, np.nan) for channel in channels}
    metrics = {}
    for channel in channels:
        extended[channel][measured] = r3[channel]
    for (channel, side), curve in CURVES.items():
        edge, backtest_edge = (400, 420) if side == "short" else (800, 780)
        withheld = ((wave < backtest_edge) if side == "short" else (wave > backtest_edge))
        test_wave = wave[withheld]
        fits = {run: fit_tail(curve, scan["wavelength_nm"], scan[channel], edge, side)
                for run, scan in scans.items()}
        hindcast = fit_tail(curve, wave[~withheld], r3[channel][~withheld], backtest_edge, side)
        row = metrics[f"{channel}_{side}"] = {"fits": fits, "backtest": []}
        backtest_pass = False
        if hindcast is not None:
            estimates = predict(curve, hindcast, test_wave)
            errors = np.abs(estimates - r3[channel][withheld]) / r3[channel].max()
            row["backtest"] = [
                {"wavelength_nm": int(w), "measured": float(y),
                 "predicted": float(p) if np.isfinite(p) else None,
                 "abs_error_fraction_of_peak": float(e) if np.isfinite(e) else None}
                for w, y, p, e in zip(test_wave, r3[channel][withheld], estimates, errors)
            ]
            backtest_pass = bool(np.isfinite(errors).all() and errors.max() <= .25)
        fit = fits["R3"]
        outside = GRID < edge if side == "short" else GRID > edge
        if channel != "nir" and fit is not None and fit["fit_nrmse"] <= .20 and backtest_pass:
            extended[channel][outside] = predict(curve, fit, GRID[outside])
        row["backtest_pass"] = backtest_pass
        row["candidate_points_nm"] = GRID[outside & np.isfinite(extended[channel])].tolist()
        row["run_predictions"] = {
            run: {str(w): float(value) for w, value in zip(GRID[outside], predict(curve, model, GRID[outside]))
                  if np.isfinite(value)}
            for run, model in fits.items() if model is not None
        }

    write_csv("datasheet_edge_shapes.csv", ["wavelength_nm", *["_".join(key) for key in CURVES]],
              ([w, *[f"{v:.2f}" if np.isfinite(v) else ""
                      for v in (curve_at(curve, w) for curve in CURVES.values())]] for w in range(350, 1001, 10)))
    write_csv("A_candidate_380-900_step10.csv", ["channel", *GRID],
              ([c, *[f"{10 * v:.12g}" if np.isfinite(v) else "" for v in extended[c]]] for c in channels))
    write_csv("point_sources.csv", ["channel", "wavelength_nm", "status", "source"],
              ((c, w, "measured" if m else "estimated" if np.isfinite(v) else "missing",
                "R3" if m else "R3 + DS001121 v1-01 fig.3" if np.isfinite(v) else "")
               for c in channels for w, m, v in zip(GRID, measured, extended[c])))
    (OUT / "metrics.json").write_text(json.dumps(metrics, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    sensitivity(wave, r3, channels, extended, metrics)
    plot_comparison(wave, channels, r3, extended, metrics)


if __name__ == "__main__":
    main()
