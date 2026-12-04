#!/usr/bin/env python
"""Gaussian-smoothed envelope model: auto sigma, PCA+Ridge, LOO and external checks."""

from __future__ import annotations

import csv
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter1d
from sklearn.decomposition import PCA
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src" / "E4" / "scripts"))
import pair89_common as pc

OUT = ROOT / "unarchived" / "20261120_E4_smoothed_envelope"
SIGMA_GRID = [0.0, 5.0, 10.0, 15.0, 20.0, 25.0]
K_GRID = [4, 6, 8, 10, 12]
SEED = 20261120
ALPHA = 0.1
OUTLIER_TOLERANCE = 0.01


def ensure_dirs() -> None:
    for name in ["data", "model", "figures_all"]:
        (OUT / name).mkdir(parents=True, exist_ok=True)


def write_rows(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def gaussian_spectrum(values1: np.ndarray, sigma: float) -> np.ndarray:
    smoothed = values1 if sigma <= 0 else gaussian_filter1d(values1, sigma, mode="reflect")
    smoothed = pc.peak_normalize(smoothed)
    return pc.peak_normalize(np.interp(pc.GRID, pc.GRID1, smoothed))


def smoothed_matrix(truth1: np.ndarray, sigma: float) -> np.ndarray:
    return np.asarray([gaussian_spectrum(row, sigma) for row in truth1], dtype=float)


def fit_predict(X_train: np.ndarray, Y_train: np.ndarray, X_test: np.ndarray, k: int) -> tuple[np.ndarray, dict[str, object]]:
    pca = PCA(n_components=k, random_state=SEED).fit(Y_train)
    coefficients = pca.transform(Y_train)
    scaler = StandardScaler().fit(X_train)
    ridge = Ridge(alpha=ALPHA).fit(scaler.transform(X_train), coefficients)
    predicted = pca.inverse_transform(ridge.predict(scaler.transform(X_test)))
    predicted = np.asarray([pc.peak_normalize(row) for row in predicted], dtype=float)
    return predicted, {"pca": pca, "scaler": scaler, "ridge": ridge, "coeff": coefficients}


def metric_row(prediction: np.ndarray, target: np.ndarray, prefix: str) -> dict[str, float]:
    values = pc.metrics(prediction, target, pc.GRID)
    return {
        f"{prefix}_rel_l2": values["rel_l2"],
        f"{prefix}_sam_deg": values["sam_deg"],
        f"{prefix}_peak_pred_nm": values["peak_pred_nm"],
        f"{prefix}_peak_truth_nm": values["peak_truth_nm"],
    }


def loo_rows(pairs, sensor, target, raw_target, k):
    rows = []
    for index, pair in enumerate(pairs):
        train = [j for j in range(len(pairs)) if j != index]
        predicted, _ = fit_predict(sensor[train], target[train], sensor[index:index + 1], k)
        row = {
            "protocol": "LOO79",
            "pair_id": pair["pair_id"], "dataset": pair["dataset"], "batch": pair["batch"],
            "tcs_id": pair["tcs_id"],
        }
        row.update(metric_row(predicted[0], target[index], "env"))
        row.update(metric_row(predicted[0], raw_target[index], "raw"))
        rows.append(row)
    return rows


def external_rows(name, train_pairs, test_pairs, k, sigma):
    train_sensor = pc.sensor_matrix(train_pairs)
    test_sensor = pc.sensor_matrix(test_pairs)
    train_raw = pc.truth_matrix(train_pairs, pc.GRID)
    test_raw = pc.truth_matrix(test_pairs, pc.GRID)
    train_target = smoothed_matrix(pc.truth_matrix(train_pairs, pc.GRID1), sigma)
    test_target = smoothed_matrix(pc.truth_matrix(test_pairs, pc.GRID1), sigma)
    predicted, _ = fit_predict(train_sensor, train_target, test_sensor, k)
    rows = []
    for index, pair in enumerate(test_pairs):
        row = {
            "protocol": name, "pair_id": pair["pair_id"], "dataset": pair["dataset"],
            "batch": pair["batch"], "label": pair["label"], "tcs_id": pair["tcs_id"],
        }
        row.update(metric_row(predicted[index], test_target[index], "env"))
        row.update(metric_row(predicted[index], test_raw[index], "raw"))
        rows.append(row)
    return rows, predicted


def summary_rows(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    frame = pd.DataFrame(rows)
    summary = []
    for (protocol, dataset, batch), group in frame.groupby(["protocol", "dataset", "batch"]):
        summary.append({
            "protocol": protocol, "dataset": dataset, "batch": batch, "n": len(group),
            "env_rel_l2_median": float(group["env_rel_l2"].median()),
            "env_rel_l2_mean": float(group["env_rel_l2"].mean()),
            "env_sam_deg_median": float(group["env_sam_deg"].median()),
            "raw_rel_l2_median": float(group["raw_rel_l2"].median()),
            "raw_sam_deg_median": float(group["raw_sam_deg"].median()),
        })
    return summary


def channel_fwhm() -> tuple[float, list[float]]:
    A = pc.load_A("R1")[1][pc.NON_NIR]
    values = []
    for row in A:
        normalized = row / np.max(row)
        above = normalized >= 0.5
        if int(above.sum()) >= 2:
            wavelengths = pc.GRID[above]
            values.append(float(wavelengths[-1] - wavelengths[0]))
    return float(np.median(values)), values


def select_sigma(old68, sensor_old, raw1_old) -> tuple[float, list[dict[str, object]], float, list[float]]:
    median_fwhm, fwhms = channel_fwhm()
    sigma_cap = median_fwhm / 2.355
    rows = []
    for sigma in SIGMA_GRID:
        target = smoothed_matrix(raw1_old, sigma)
        predictions = []
        for index in range(len(old68)):
            train = [j for j in range(len(old68)) if j != index]
            predicted, _ = fit_predict(sensor_old[train], target[train], sensor_old[index:index + 1], 8)
            predictions.append(predicted[0])
        predictions = np.asarray(predictions)
        rel = np.linalg.norm(predictions - target, axis=1) / np.linalg.norm(target, axis=1)
        pca = PCA(n_components=8, random_state=SEED).fit(target)
        reconstructed = pca.inverse_transform(pca.transform(target))
        representation = np.linalg.norm(reconstructed - target, axis=1) / np.linalg.norm(target, axis=1)
        rows.append({
            "sigma_nm": sigma,
            "gaussian_fwhm_nm": 2.355 * sigma,
            "sigma_cap_nm": sigma_cap,
            "eligible": int(sigma <= sigma_cap),
            "e4_loo_rel_l2_median": float(np.median(rel)),
            "e4_representation_rel_l2_median": float(np.median(representation)),
        })
    eligible = [row for row in rows if row["eligible"]]
    best = min(eligible, key=lambda row: row["e4_loo_rel_l2_median"])
    return float(best["sigma_nm"]), rows, median_fwhm, fwhms


def select_k(old68, sensor_old, target) -> tuple[int, list[dict[str, object]]]:
    rows = []
    for k in K_GRID:
        predictions = []
        for index in range(len(old68)):
            train = [j for j in range(len(old68)) if j != index]
            predicted, _ = fit_predict(sensor_old[train], target[train], sensor_old[index:index + 1], k)
            predictions.append(predicted[0])
        predictions = np.asarray(predictions)
        rel = np.linalg.norm(predictions - target, axis=1) / np.linalg.norm(target, axis=1)
        sam = np.degrees(np.arccos(np.clip(
            np.sum(predictions * target, axis=1) /
            np.maximum(np.linalg.norm(predictions, axis=1) * np.linalg.norm(target, axis=1), pc.EPS),
            -1.0, 1.0,
        )))
        rows.append({
            "k": k, "e4_loo_rel_l2_median": float(np.median(rel)),
            "e4_loo_rel_l2_mean": float(np.mean(rel)),
            "e4_loo_sam_deg_median": float(np.median(sam)),
        })
    best = min(row["e4_loo_rel_l2_median"] for row in rows)
    selected = next(row["k"] for row in rows if row["e4_loo_rel_l2_median"] <= best * (1.0 + OUTLIER_TOLERANCE))
    return int(selected), rows


def save_targets(pairs, sigma) -> None:
    raw1 = pc.truth_matrix(pairs, pc.GRID1)
    smoothed = smoothed_matrix(raw1, sigma)
    rows = []
    for index, pair in enumerate(pairs):
        row = {"pair_id": pair["pair_id"], "dataset": pair["dataset"], "batch": pair["batch"]}
        row.update({f"wl_{w:.1f}": float(v) for w, v in zip(pc.GRID, smoothed[index])})
        rows.append(row)
    pd.DataFrame(rows).to_csv(OUT / "data" / "smoothed_targets_79.csv", index=False)


def plot_smoothing_examples(pairs, sigma) -> None:
    sun = next(pair for pair in pairs if pair["dataset"] == pc.SUN_DATASET and pair["tcs_id"] == 6)
    led = next(pair for pair in pairs if pair["dataset"] == "G0_20261102" and pair["label"] == "L2 MAX")
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.3))
    for axis, pair, title in [(axes[0], sun, "Sun S00006"), (axes[1], led, "LED L2 MAX")]:
        raw = pc.truth_matrix([pair], pc.GRID1)[0]
        axis.plot(pc.GRID1, raw, color="#777777", lw=1.0, label="raw 1 nm")
        for value, color, lw in [(5.0, "#bbbbbb", 0.9), (10.0, "#888888", 0.9), (sigma, "#1f77b4", 1.8), (20.0, "#d62728", 1.0)]:
            values = gaussian_spectrum(raw, value)
            axis.plot(pc.GRID, values, marker="o", ms=2, lw=lw, color=color, label=f"sigma={value:g}")
        axis.set_xlim(400, 780)
        axis.set_ylim(0, 1.05)
        axis.set_xlabel("wavelength (nm)")
        axis.set_ylabel("peak-normalized")
        axis.set_title(title)
        axis.grid(alpha=0.25)
        axis.legend(frameon=False, fontsize=6)
    fig.suptitle("Gaussian smoothing: raw detail vs target envelope")
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_smoothing_examples.png", dpi=180)
    plt.close(fig)


def plot_sigma_selection(rows, sigma, median_fwhm) -> None:
    frame = pd.DataFrame(rows)
    fig, axis = plt.subplots(figsize=(7.6, 4.2))
    axis.plot(frame["sigma_nm"], frame["e4_loo_rel_l2_median"], marker="o", color="#1f77b4", label="E4 LOO rel-L2")
    axis.plot(frame["sigma_nm"], frame["e4_representation_rel_l2_median"], marker="s", color="#ff7f0e", label="E4 representation")
    axis.axvline(sigma, color="#d62728", linestyle="--", lw=1.2, label=f"selected sigma={sigma:g}")
    axis.axvline(median_fwhm / 2.355, color="#444444", linestyle=":", lw=1, label="A median FWHM cap")
    axis.set_xlabel("Gaussian sigma (nm)")
    axis.set_ylabel("rel-L2 median")
    axis.set_title("Automatic smoothing selection")
    axis.grid(alpha=0.25)
    axis.legend(frameon=False, fontsize=7)
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_smoothing_sigma_selection.png", dpi=180)
    plt.close(fig)


def plot_k_selection(rows, k) -> None:
    frame = pd.DataFrame(rows)
    fig, axis = plt.subplots(figsize=(7.2, 4.1))
    axis.plot(frame["k"], frame["e4_loo_rel_l2_median"], marker="o", color="#1f77b4", label="E4 LOO rel-L2")
    axis.plot(frame["k"], frame["e4_loo_sam_deg_median"], marker="s", color="#ff7f0e", label="E4 LOO SAM")
    axis.axvline(k, color="#d62728", linestyle="--", lw=1.2, label=f"selected K={k}")
    axis.set_xlabel("PCA K")
    axis.set_ylabel("median")
    axis.set_title("K selection on smoothed target")
    axis.grid(alpha=0.25)
    axis.legend(frameon=False, fontsize=7)
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_k_selection_smoothed.png", dpi=180)
    plt.close(fig)


def plot_group(rows, target_raw, target_smooth, name, filename, ncols, title):
    frame = pd.DataFrame(rows)
    nrows = int(np.ceil(len(rows) / ncols))
    fig, axes = plt.subplots(nrows, ncols, figsize=(3.1 * ncols, 2.7 * nrows), sharex=True, sharey=True)
    axes = np.atleast_1d(axes).ravel()
    for axis, row in zip(axes, rows):
        pair_id = row["pair_id"]
        index = next(i for i, pair in enumerate(target_raw["pairs"]) if pair["pair_id"] == pair_id)
        axis.plot(pc.GRID, target_raw["raw"][index], color="#999999", lw=0.9, label="raw")
        axis.plot(pc.GRID, target_smooth["smoothed"][index], color="black", lw=1.8, label="envelope")
        axis.plot(pc.GRID, target_raw["pred"][pair_id], color="#1f77b4", lw=1.3, label="recon")
        title_value = row["label"] if row["label"] not in ("SUN", "E4_unknown") else f"S{row['tcs_id']:05d}"
        axis.set_title(f"{title_value}  env rel={row['env_rel_l2']:.3f}", fontsize=7)
        axis.set_xlim(400, 780)
        axis.set_ylim(0, 1.05)
        axis.grid(alpha=0.2)
    for axis in axes[len(rows):]:
        axis.axis("off")
    axes[0].legend(frameon=False, fontsize=6, loc="upper right")
    fig.suptitle(title, fontsize=10)
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / filename, dpi=180)
    plt.close(fig)


def plot_raw_vs_envelope(rows, target_raw, raw_target, smooth_target):
    frame = pd.DataFrame(rows)
    fig, axes = plt.subplots(2, 3, figsize=(12.0, 6.8), sharex=True, sharey=True)
    for row_index, protocol in enumerate(["LED_G0_external", "sunlight_train68_external"]):
        part = frame[frame["protocol"] == protocol].sort_values("env_rel_l2")
        picks = [part.iloc[0], part.iloc[len(part) // 2], part.iloc[-1]]
        for col_index, (label, row) in enumerate(zip(["best", "median", "worst"], picks)):
            axis = axes[row_index, col_index]
            index = next(i for i, pair in enumerate(target_raw["pairs"]) if pair["pair_id"] == row["pair_id"])
            axis.plot(pc.GRID, raw_target[index], color="#999999", lw=0.9, label="raw truth")
            axis.plot(pc.GRID, smooth_target[index], color="black", lw=1.8, label="smoothed target")
            axis.plot(pc.GRID, target_raw["pred"][row["pair_id"]], color="#1f77b4", lw=1.3, label="recon")
            axis.set_title(f"{protocol} | {label}\nenv={row['env_rel_l2']:.3f}, raw={row['raw_rel_l2']:.3f}", fontsize=7)
            axis.set_xlim(400, 780)
            axis.set_ylim(0, 1.05)
            axis.grid(alpha=0.2)
    axes[0, 0].legend(frameon=False, fontsize=6)
    fig.suptitle("Same prediction against raw and smoothed targets")
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_recon_raw_vs_envelope.png", dpi=180)
    plt.close(fig)


def plot_metrics(metrics_rows: list[dict[str, object]]) -> None:
    frame = pd.DataFrame(metrics_rows)
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.2))
    labels = ["LOO 79", "LED external", "Sun external"]
    groups = [
        frame[frame["protocol"] == "LOO79"],
        frame[frame["protocol"] == "LED_G0_external"],
        frame[frame["protocol"] == "sunlight_train68_external"],
    ]
    env = [float(group["env_rel_l2"].median()) for group in groups]
    raw = [float(group["raw_rel_l2"].median()) for group in groups]
    x = np.arange(len(labels))
    axes[0].bar(x - 0.18, env, width=0.36, color="#1f77b4", label="envelope target")
    axes[0].bar(x + 0.18, raw, width=0.36, color="#d62728", label="raw target")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(labels, rotation=20)
    axes[0].set_ylabel("rel-L2 median")
    axes[0].set_title("envelope vs raw target")
    axes[0].grid(axis="y", alpha=0.25)
    axes[0].legend(frameon=False, fontsize=7)
    axes[1].bar(x - 0.18, [float(group["env_sam_deg"].median()) for group in groups], width=0.36, color="#1f77b4")
    axes[1].bar(x + 0.18, [float(group["raw_sam_deg"].median()) for group in groups], width=0.36, color="#d62728")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(labels, rotation=20)
    axes[1].set_ylabel("SAM median (deg)")
    axes[1].set_title("envelope vs raw target")
    axes[1].grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_metrics_envelope_vs_raw.png", dpi=180)
    plt.close(fig)


def main() -> None:
    ensure_dirs()
    pairs = pc.load_pairs()
    train79 = pc.train_pairs(pairs)
    old68 = [pair for pair in train79 if pair["dataset"] == "E4_20261104"]
    sun11 = [pair for pair in train79 if pair["dataset"] == pc.SUN_DATASET]
    g0 = [pair for pair in pairs if pair["dataset"] == "G0_20261102" and pair["label"] not in ("ENV", "TRIAL")]

    sensor79 = pc.sensor_matrix(train79)
    sensor_old = pc.sensor_matrix(old68)
    raw1_79 = pc.truth_matrix(train79, pc.GRID1)
    raw1_old = pc.truth_matrix(old68, pc.GRID1)
    raw79 = pc.truth_matrix(train79, pc.GRID)
    raw_old = pc.truth_matrix(old68, pc.GRID)

    sigma, sigma_rows, median_fwhm, fwhms = select_sigma(old68, sensor_old, raw1_old)
    write_rows(OUT / "data" / "sigma_selection.csv", sigma_rows)
    target_old = smoothed_matrix(raw1_old, sigma)
    k, k_rows = select_k(old68, sensor_old, target_old)
    write_rows(OUT / "data" / "k_selection.csv", k_rows)
    target79 = smoothed_matrix(raw1_79, sigma)
    save_targets(pairs, sigma)

    loo = loo_rows(train79, sensor79, target79, raw79, k)
    write_rows(OUT / "data" / "metrics_loo79.csv", loo)
    led_rows, led_pred = external_rows("LED_G0_external", train79, g0, k, sigma)
    sun_rows, sun_pred = external_rows("sunlight_train68_external", old68, sun11, k, sigma)
    external = led_rows + sun_rows
    write_rows(OUT / "data" / "metrics_external.csv", external)

    pred_raw = {}
    for pair, prediction in zip(g0, led_pred):
        pred_raw[pair["pair_id"]] = prediction
    for pair, prediction in zip(sun11, sun_pred):
        pred_raw[pair["pair_id"]] = prediction
    target_raw = {"pairs": g0 + sun11, "raw": np.vstack([pc.truth_matrix(g0, pc.GRID), pc.truth_matrix(sun11, pc.GRID)]), "pred": pred_raw}
    target_smooth = {"smoothed": np.vstack([smoothed_matrix(pc.truth_matrix(g0, pc.GRID1), sigma), smoothed_matrix(pc.truth_matrix(sun11, pc.GRID1), sigma)])}

    plot_smoothing_examples(pairs, sigma)
    plot_sigma_selection(sigma_rows, sigma, median_fwhm)
    plot_k_selection(k_rows, k)
    plot_group(led_rows, target_raw, target_smooth, "LED", "fig_recon_LED_envelope.png", 3, "LED external: smoothed envelope vs reconstruction")
    plot_group(sun_rows, target_raw, target_smooth, "Sun", "fig_recon_sun_envelope.png", 4, "Sunlight external: smoothed envelope vs reconstruction")
    plot_raw_vs_envelope(external, target_raw, target_raw["raw"], target_smooth["smoothed"])
    plot_metrics(loo + external)

    model = fit_predict(sensor79, target79, sensor79[:1], k)[1]
    np.savez(
        OUT / "model" / "model_smoothed.npz",
        grid=pc.GRID, channels=np.asarray(pc.CHANNELS), sigma=sigma, k=k,
        mean=model["pca"].mean_, basis=model["pca"].components_,
        x_mean=model["scaler"].mean_, x_scale=model["scaler"].scale_,
        ridge_w=model["ridge"].coef_, ridge_b=model["ridge"].intercept_,
    )
    summary = summary_rows(loo)
    summary.extend(summary_rows(external))
    write_rows(OUT / "data" / "summary.csv", summary)
    cfg = [{
        "n_train": len(train79), "n_sun": len(sun11), "n_g0_led": len(g0),
        "sigma_nm": sigma, "gaussian_fwhm_nm": 2.355 * sigma,
        "a_median_fwhm_nm": median_fwhm, "sigma_cap_nm": median_fwhm / 2.355,
        "pca_k": k, "ridge_alpha": ALPHA, "smoothing": "Gaussian, reflect, 1 nm then 10 nm",
    }]
    write_rows(OUT / "data" / "config.csv", cfg)
    print(f"sigma={sigma} cap={median_fwhm/2.355:.2f} K={k}")


if __name__ == "__main__":
    main()
