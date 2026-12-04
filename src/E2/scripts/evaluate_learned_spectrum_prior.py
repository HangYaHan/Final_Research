"""Small supervised baselines with physical-light and acquisition-session holdouts."""

from __future__ import annotations

import json

import matplotlib
import numpy as np
from scipy.optimize import nnls
from scipy.signal import find_peaks
from sklearn.decomposition import PCA
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler

from audit_latent_then_envelope import PRIMARY, designs, envelope
from audit_optional_blue_peak import BLUE, FIELD, FORMAL, WIDE, gaussian_basis
from audit_relative_envelope import GRID, RESPONSE, ROOT, invert, peak, reference, rel_error, rows, scale_residual, write_csv

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = ROOT / "src/E2/processed/20261127_learned_spectrum_prior"
METHOD_LABELS = {
    "oled": "Current OLED",
    "raw_physical": "Physical, no final smoothing",
    "pca_ridge": "PCA + Ridge",
    "ridge_prior": "Ridge prior + physics",
}
STYLES = {
    "oled": ("#9c6c52", ":"),
    "raw_physical": ("#206e5c", "--"),
    "pca_ridge": ("#4b72a2", "-."),
    "ridge_prior": ("#95509b", "-"),
}


def load_samples(channels: list[str]) -> list[dict]:
    indoor = json.loads(FORMAL.read_text(encoding="utf-8"))["comparisons"]
    entries = [(f"LED {r['lamp']}", f"LED_{r['lamp']}", r) for r in indoor]
    entries.extend((f"S{int(r['sample_id']):05d}", "outdoor_session", r) for r in rows(FIELD))
    samples = []
    for label, group, entry in entries:
        frames = rows(ROOT / entry["tcs"])
        exposure = {(r["atime"], r["astep"], r["gain_idx"]) for r in frames}
        if len(exposure) != 1 or any(
            r["gain_idx"] != r["again_status"] or any(r[k] != "0" for k in ("sat", "asat", "dsat", "frame_sat"))
            for r in frames
        ):
            raise ValueError(f"Nonuniform exposure or invalid frame for {label}")
        observed = np.array([[float(r[c]) for c in channels] for r in frames]).mean(axis=0)
        if np.any(observed < 0) or not np.any(observed > 0):
            raise ValueError(f"Invalid signal for {label}")
        samples.append({"label": label, "group": group, "tcs": entry["tcs"], "hpcs": entry["hpcs"],
                        "observed": observed, "target": peak(reference(ROOT / entry["hpcs"]))})
    return samples


def feature_metrics(curve: np.ndarray, target: np.ndarray) -> dict:
    def peaks(x):
        indices, _ = find_peaks(x, prominence=0.08, distance=15)
        return GRID[indices]

    found, actual = peaks(curve), peaks(target)
    ratio = float(curve[BLUE].max() / curve[WIDE].max())
    target_ratio = float(target[BLUE].max() / target[WIDE].max())
    return {
        "raw_rel_l2": rel_error(curve, target),
        "peak_nm": int(GRID[np.argmax(curve)]),
        "reference_peak_nm": int(GRID[np.argmax(target)]),
        "blue_to_broad_ratio": ratio,
        "reference_blue_to_broad_ratio": target_ratio,
        "blue_to_broad_ratio_abs_error": abs(ratio - target_ratio),
        "unmatched_prominent_peaks": sum(not np.any(np.abs(actual - p) <= 15) for p in found),
    }


def corrected_with_prior(operator, dictionary, observed, prior):
    mapping = operator @ dictionary
    prior_channel = mapping @ prior
    if not np.any(prior_channel > 0):
        return None
    alignment = max(0.0, float(observed @ prior_channel / (prior_channel @ prior_channel)))
    weight = 0.1 * np.linalg.norm(mapping, ord=2)
    design = np.vstack([mapping, weight * np.eye(mapping.shape[1])])
    rhs = np.r_[observed, weight * alignment * prior]
    coefficients = nnls(design, rhs)[0]
    fitted = dictionary @ coefficients
    return peak(fitted) if np.any(fitted > 0) else None


def main() -> None:
    raw_calibration = rows(RESPONSE)
    channels = [k for k in raw_calibration[0] if k not in {"wavelength_nm", "f8", "nir"}]
    wavelengths = [float(r["wavelength_nm"]) for r in raw_calibration]
    operator = np.array([
        np.interp(GRID, wavelengths, [float(r[k]) for r in raw_calibration]) for k in channels
    ])
    operator[:, [0, -1]] *= 0.5
    design, basis = designs(operator)["latent_then_envelope", PRIMARY]
    dictionary = np.column_stack([
        gaussian_basis(np.arange(400.0, 781.0, 20.0), 20.0),
        gaussian_basis(np.arange(435.0, 476.0, 5.0), 6.0),
        gaussian_basis(np.arange(435.0, 476.0, 5.0), 9.0),
    ])
    samples = load_samples(channels)
    groups = np.array([sample["group"] for sample in samples])
    observed = np.array([sample["observed"] for sample in samples])
    features = observed / observed.sum(axis=1, keepdims=True)
    targets = np.array([sample["target"] for sample in samples])
    # Coefficients are trained on unit-area raw spectra, with unit-area basis columns.
    coefficients = np.array([nnls(dictionary, raw / raw.sum())[0] for raw in targets])
    metrics, predictions, folds = [], {}, []
    for group in dict.fromkeys(groups):
        train, test = groups != group, groups == group
        scaler = StandardScaler().fit(features[train])
        training_features = scaler.transform(features[train])
        testing_features = scaler.transform(features[test])
        n_components = min(3, int(train.sum()) - 1)
        pca = PCA(n_components=n_components).fit(targets[train])
        pca_ridge = Ridge(alpha=1.0).fit(training_features, pca.transform(targets[train]))
        pca_predictions = pca.inverse_transform(pca_ridge.predict(testing_features))
        prior_model = Ridge(alpha=1.0).fit(training_features, coefficients[train])
        priors = np.maximum(prior_model.predict(testing_features), 0.0)
        folds.append({"test_group": group, "train_groups": sorted(set(groups[train])),
                      "train_samples": int(train.sum()), "test_samples": int(test.sum()), "pca_components": n_components})
        for j, i in enumerate(np.flatnonzero(test)):
            sample = samples[i]
            target = targets[i]
            latent = invert(design, basis, observed[i])
            clipped = np.maximum(pca_predictions[j], 0)
            curves = {
                "oled": envelope(latent),
                "raw_physical": latent,
                "pca_ridge": peak(clipped) if np.any(clipped > 0) else None,
                "ridge_prior": corrected_with_prior(operator, dictionary, observed[i], priors[j]),
            }
            predictions[sample["label"]] = {"reference": target, **curves}
            for name, curve in curves.items():
                values = feature_metrics(curve, target) if curve is not None else {
                    key: None for key in feature_metrics(target, target)
                }
                metrics.append({
                    "sample": sample["label"], "held_group": group, "method": name,
                    "valid_prediction": curve is not None, **values,
                    "output_curve_forward_rel_l2": None if curve is None
                    else scale_residual(observed[i], operator @ curve),
                })

    OUT.mkdir(parents=True, exist_ok=True)
    write_csv(OUT / "per_sample.csv", metrics)
    spectra_columns = {
        f"{sample}_{method}": curve if curve is not None else [None] * len(GRID)
        for sample, curves in predictions.items()
        for method, curve in curves.items()
    }
    spectra_columns = {"wavelength_nm": GRID, **spectra_columns}
    write_csv(OUT / "spectra.csv", [
        dict(zip(spectra_columns, values)) for values in zip(*spectra_columns.values())
    ])
    summary = []
    for category in ("LED", "field"):
        for method in METHOD_LABELS:
            subset = [r for r in metrics if r["sample"].startswith("LED") == (category == "LED")
                      and r["method"] == method]
            valid = [r for r in subset if r["valid_prediction"]]
            summary.append({"category": category, "method": method, "n": len(subset),
                            "invalid": len(subset) - len(valid),
                            "median_raw_rel_l2": float(np.median([r["raw_rel_l2"] for r in valid])) if valid else None,
                            "median_blue_to_broad_ratio_abs_error": float(np.median([
                                r["blue_to_broad_ratio_abs_error"] for r in valid])) if valid else None,
                            "unmatched_prominent_peaks": sum(r["unmatched_prominent_peaks"] for r in valid)})
    result = {"status": "pilot only; small same-day grouped evaluation; no final parameter selection",
              "settings": {"ridge_alpha": 1.0, "max_pca_dim": 3, "physical_prior_weight": 0.1,
                           "channels": channels},
              "folds": folds, "summary": summary,
              "inputs": [{k: r[k] for k in ("label", "group", "tcs", "hpcs")} for r in samples]}
    (OUT / "metrics.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    plot_spectra(predictions)
    plot_errors(samples, metrics)
    print(json.dumps({"folds": folds, "summary": summary}, indent=2, allow_nan=False))


def plot_spectra(predictions: dict) -> None:
    selected = ("LED A", "LED B", "LED C", "S00124", "S00127", "S00131")
    figure, axes = plt.subplots(2, 3, figsize=(13, 7.4), sharex=True, sharey=True)
    for axis, label in zip(axes.flat, selected):
        curves = predictions[label]
        axis.axvspan(430, 475, color="#e4edf5", alpha=0.65)
        axis.plot(GRID, curves["reference"], color="#21262b", linewidth=2.1, label="HPCS raw")
        for method, legend in METHOD_LABELS.items():
            color, line = STYLES[method]
            if curves[method] is None:
                axis.plot([], [], color=color, linestyle=line, label=legend)
                axis.text(0.03, 0.97 - 0.09 * list(METHOD_LABELS).index(method),
                          f"{legend}: no valid output", transform=axis.transAxes, va="top", fontsize=8)
            else:
                axis.plot(GRID, curves[method], color=color, linestyle=line, linewidth=1.55, label=legend)
        axis.set(title=label, xlim=(400, 780), ylim=(0, 1.05), xticks=[400, 500, 600, 700, 780])
        axis.grid(alpha=0.17)
    figure.text(0.08, 0.96, "Keep the raw spectrum as the reference", fontsize=17, fontweight="bold")
    figure.text(0.08, 0.92, "Top: held-out lamps. Bottom: three fixed examples from the held-out field session.",
                fontsize=10)
    figure.supylabel("Peak-normalized relative intensity", x=0.015)
    figure.supxlabel("Wavelength (nm)", y=0.075)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    figure.legend(handles, labels, ncol=5, loc="lower center", bbox_to_anchor=(0.5, 0.01), frameon=False)
    figure.subplots_adjust(left=0.08, right=0.987, top=0.86, bottom=0.15, wspace=0.18, hspace=0.25)
    figure.savefig(OUT / "held_out_spectra.png", dpi=170, facecolor="white")
    plt.close(figure)


def plot_errors(samples: list[dict], metrics: list[dict]) -> None:
    figure, axis = plt.subplots(figsize=(11, 4.8), layout="constrained")
    x = np.arange(len(samples))
    for i, (method, label) in enumerate(METHOD_LABELS.items()):
        values = {r["sample"]: r["raw_rel_l2"] for r in metrics if r["method"] == method}
        position = x + (i - 1.5) * 0.19
        axis.bar(position, [100 * values[s["label"]] if values[s["label"]] is not None else np.nan for s in samples], 0.18,
                 color=STYLES[method][0], label=label)
        for x_value, sample in zip(position, samples):
            if values[sample["label"]] is None:
                axis.text(x_value, 0, "X", ha="center", va="bottom", color=STYLES[method][0], fontsize=8)
    axis.axvline(2.5, color="#8f999d", linestyle=":", linewidth=1)
    axis.set(title="Grouped holdout: raw-spectrum relative L2 error (X = no valid output)", ylabel="Relative L2 error (%)",
             xticks=x, xticklabels=[s["label"] for s in samples])
    axis.grid(axis="y", alpha=0.2)
    axis.legend(ncol=2, frameon=False)
    figure.savefig(OUT / "held_out_errors.png", dpi=170, facecolor="white")
    plt.close(figure)


if __name__ == "__main__":
    main()
