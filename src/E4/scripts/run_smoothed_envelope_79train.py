#!/usr/bin/env python
"""Smoothed envelope, 79-pair training: auto sigma, PCA K, LOO79."""

from __future__ import annotations

import csv
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src" / "E4" / "scripts"))
import pair89_common as pc
import run_smoothed_envelope as base

OUT = ROOT / "unarchived" / "20261120_E4_smoothed_envelope_79train"
SIGMA_GRID = [0.0, 5.0, 10.0, 15.0, 20.0, 25.0]
K_GRID = [4, 6, 8, 10, 12]
SEED = 20261120
ALPHA = 0.1


def ensure_dirs() -> None:
    for name in ["data", "model", "figures_all"]:
        (OUT / name).mkdir(parents=True, exist_ok=True)


def write_rows(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def select_sigma(pairs, sensor, raw1) -> tuple[float, list[dict[str, object]], float]:
    median_fwhm, _ = base.channel_fwhm()
    sigma_cap = median_fwhm / 2.355
    rows = []
    for sigma in SIGMA_GRID:
        target = base.smoothed_matrix(raw1, sigma)
        predictions = []
        for index in range(len(pairs)):
            train = [j for j in range(len(pairs)) if j != index]
            predicted, _ = base.fit_predict(sensor[train], target[train], sensor[index:index + 1], 8)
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
            "loo79_rel_l2_median": float(np.median(rel)),
            "representation_rel_l2_median": float(np.median(representation)),
        })
    eligible = [row for row in rows if row["eligible"]]
    best = min(eligible, key=lambda row: row["loo79_rel_l2_median"])
    return float(best["sigma_nm"]), rows, median_fwhm


def select_k(pairs, sensor, target) -> tuple[int, list[dict[str, object]]]:
    rows = []
    for k in K_GRID:
        predictions = []
        for index in range(len(pairs)):
            train = [j for j in range(len(pairs)) if j != index]
            predicted, _ = base.fit_predict(sensor[train], target[train], sensor[index:index + 1], k)
            predictions.append(predicted[0])
        predictions = np.asarray(predictions)
        rel = np.linalg.norm(predictions - target, axis=1) / np.linalg.norm(target, axis=1)
        sam = np.degrees(np.arccos(np.clip(
            np.sum(predictions * target, axis=1) /
            np.maximum(np.linalg.norm(predictions, axis=1) * np.linalg.norm(target, axis=1), pc.EPS),
            -1.0, 1.0,
        )))
        pca = PCA(n_components=k, random_state=SEED).fit(target)
        reconstructed = pca.inverse_transform(pca.transform(target))
        representation = np.linalg.norm(reconstructed - target, axis=1) / np.linalg.norm(target, axis=1)
        rows.append({
            "k": k,
            "loo79_rel_l2_median": float(np.median(rel)),
            "loo79_rel_l2_mean": float(np.mean(rel)),
            "loo79_sam_deg_median": float(np.median(sam)),
            "representation_rel_l2_median": float(np.median(representation)),
        })
    best = min(row["loo79_rel_l2_median"] for row in rows)
    selected = next(row["k"] for row in rows if row["loo79_rel_l2_median"] == best)
    return int(selected), rows


def loo_rows(pairs, sensor, target, raw_target, k):
    rows = []
    for index, pair in enumerate(pairs):
        train = [j for j in range(len(pairs)) if j != index]
        predicted, _ = base.fit_predict(sensor[train], target[train], sensor[index:index + 1], k)
        row = {
            "protocol": "LOO79", "pair_id": pair["pair_id"], "dataset": pair["dataset"],
            "batch": pair["batch"], "label": pair["label"], "tcs_id": pair["tcs_id"],
        }
        row.update(base.metric_row(predicted[0], target[index], "env"))
        row.update(base.metric_row(predicted[0], raw_target[index], "raw"))
        rows.append(row)
    return rows


def led_aux_rows(train_pairs, test_pairs, k, sigma):
    train_sensor = pc.sensor_matrix(train_pairs)
    test_sensor = pc.sensor_matrix(test_pairs)
    train_target = base.smoothed_matrix(pc.truth_matrix(train_pairs, pc.GRID1), sigma)
    test_target = base.smoothed_matrix(pc.truth_matrix(test_pairs, pc.GRID1), sigma)
    test_raw = pc.truth_matrix(test_pairs, pc.GRID)
    predicted, _ = base.fit_predict(train_sensor, train_target, test_sensor, k)
    rows = []
    for index, pair in enumerate(test_pairs):
        row = {
            "protocol": "LED_G0_aux", "pair_id": pair["pair_id"], "dataset": pair["dataset"],
            "batch": pair["batch"], "label": pair["label"], "tcs_id": pair["tcs_id"],
        }
        row.update(base.metric_row(predicted[index], test_target[index], "env"))
        row.update(base.metric_row(predicted[index], test_raw[index], "raw"))
        rows.append(row)
    return rows, predicted


def summary(rows, frame_name):
    frame = pd.DataFrame(rows)
    result = []
    groups = [("all", frame)]
    for dataset in ["E4_20261104", pc.SUN_DATASET]:
        groups.append((dataset, frame[frame["dataset"] == dataset]))
    for name, group in groups:
        if len(group) == 0:
            continue
        result.append({
            "protocol": frame_name, "group": name, "n": len(group),
            "env_rel_l2_median": float(group["env_rel_l2"].median()),
            "env_rel_l2_mean": float(group["env_rel_l2"].mean()),
            "env_sam_deg_median": float(group["env_sam_deg"].median()),
            "raw_rel_l2_median": float(group["raw_rel_l2"].median()),
            "raw_rel_l2_mean": float(group["raw_rel_l2"].mean()),
            "raw_sam_deg_median": float(group["raw_sam_deg"].median()),
        })
    return result


def plot_sigma(rows, sigma, median_fwhm):
    frame = pd.DataFrame(rows)
    fig, axis = plt.subplots(figsize=(7.6, 4.2))
    axis.plot(frame["sigma_nm"], frame["loo79_rel_l2_median"], marker="o", color="#1f77b4", label="LOO79 rel-L2")
    axis.plot(frame["sigma_nm"], frame["representation_rel_l2_median"], marker="s", color="#ff7f0e", label="representation")
    axis.axvline(sigma, color="#d62728", linestyle="--", lw=1.2, label=f"selected sigma={sigma:g}")
    axis.axvline(median_fwhm / 2.355, color="#444444", linestyle=":", lw=1, label="A FWHM cap")
    axis.set_xlabel("Gaussian sigma (nm)")
    axis.set_ylabel("rel-L2 median")
    axis.set_title("Sigma selection on 79 pairs")
    axis.grid(alpha=0.25)
    axis.legend(frameon=False, fontsize=7)
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_smoothing_sigma_selection_79.png", dpi=180)
    plt.close(fig)


def plot_k(rows, k):
    frame = pd.DataFrame(rows)
    fig, axes = plt.subplots(1, 2, figsize=(10.6, 4.2))
    axes[0].plot(frame["k"], frame["loo79_rel_l2_median"], marker="o", color="#1f77b4", label="LOO79 rel-L2")
    axes[0].plot(frame["k"], frame["representation_rel_l2_median"], marker="^", color="#2ca02c", label="representation")
    axes[0].axvline(k, color="#d62728", linestyle="--", lw=1.2, label=f"selected K={k}")
    axes[0].set_xlabel("PCA K")
    axes[0].set_ylabel("rel-L2 median")
    axes[0].set_title("Representation and reconstruction")
    axes[0].grid(alpha=0.25)
    axes[0].legend(frameon=False, fontsize=7)
    axes[1].plot(frame["k"], frame["loo79_sam_deg_median"], marker="s", color="#ff7f0e")
    axes[1].axvline(k, color="#d62728", linestyle="--", lw=1.2)
    axes[1].set_xlabel("PCA K")
    axes[1].set_ylabel("SAM median (deg)")
    axes[1].set_title("LOO79 spectral angle")
    axes[1].grid(alpha=0.25)
    fig.suptitle("PCA K selection on 79 smoothed pairs")
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_k_selection_79.png", dpi=180)
    plt.close(fig)


def save_coefficients(target, pairs, k):
    pca = PCA(n_components=k, random_state=SEED).fit(target)
    coefficients = pca.transform(target)
    rows = []
    for pair, values in zip(pairs, coefficients):
        row = {"pair_id": pair["pair_id"], "dataset": pair["dataset"], "batch": pair["batch"]}
        row.update({f"PC{i + 1}": float(values[i]) for i in range(k)})
        rows.append(row)
    frame = pd.DataFrame(rows)
    frame.to_csv(OUT / "data" / "pca_coefficients_79.csv", index=False)
    ev = pca.explained_variance_ratio_
    ev_rows = [{"k": i + 1, "ev_ratio": float(ev[i]), "cumulative": float(np.cumsum(ev)[i])} for i in range(k)]
    write_rows(OUT / "data" / "pca_variance.csv", ev_rows)
    colors = {"E4_20261104": "#1f77b4", pc.SUN_DATASET: "#d62728"}
    markers = {"E4_20261104": "o", pc.SUN_DATASET: "^"}
    fig, axis = plt.subplots(figsize=(6.6, 5.0))
    for dataset, group in frame.groupby("dataset"):
        axis.scatter(group["PC1"], group["PC2"], s=24, alpha=0.8, color=colors.get(dataset, "#555555"),
                     marker=markers.get(dataset, "o"), label=dataset)
    axis.set_xlabel("PC1 coefficient")
    axis.set_ylabel("PC2 coefficient")
    axis.set_title(f"79 smoothed spectra: PC1 vs PC2 (K={k})")
    axis.grid(alpha=0.25)
    axis.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_pca_coefficients_pc1_pc2.png", dpi=180)
    plt.close(fig)
    fig, axes = plt.subplots(2, max(2, int(np.ceil(k / 2))), figsize=(10.0, 5.6), sharex=True)
    axes = axes.ravel()
    for index in range(k):
        values = [frame[frame["dataset"] == dataset][f"PC{index + 1}"].to_numpy(dtype=float)
                  for dataset in ["E4_20261104", pc.SUN_DATASET]]
        axes[index].boxplot(values, tick_labels=["E4", "Sun"], showfliers=False)
        axes[index].set_title(f"PC{index + 1}", fontsize=8)
        axes[index].grid(alpha=0.25, axis="y")
        if index % 2 == 0:
            axes[index].set_ylabel("coefficient")
    for axis in axes[k:]:
        axis.axis("off")
    fig.suptitle("PCA coefficient distribution: E4 vs Sun")
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_pca_coefficients_by_pc.png", dpi=180)
    plt.close(fig)
    return pca, coefficients


def plot_group(rows, pairs, target, raw_target, filename, ncols, title, selector=None):
    selected = rows if selector is None else [rows[i] for i in selector]
    nrows = int(np.ceil(len(selected) / ncols))
    fig, axes = plt.subplots(nrows, ncols, figsize=(3.1 * ncols, 2.7 * nrows), sharex=True, sharey=True)
    axes = np.atleast_1d(axes).ravel()
    for axis, row in zip(axes, selected):
        index = next(i for i, pair in enumerate(pairs) if pair["pair_id"] == row["pair_id"])
        axis.plot(pc.GRID, raw_target[index], color="#999999", lw=0.9, label="raw")
        axis.plot(pc.GRID, target[index], color="black", lw=1.8, label="envelope")
        axis.plot(pc.GRID, row["prediction"], color="#1f77b4", lw=1.3, label="recon")
        if row["dataset"] == "E4_20261104":
            label = f"{row['batch'].replace('batch', 'b')}:{row['tcs_id']:05d}"
        elif row["label"] in ("SUN", "E4_unknown"):
            label = f"S{row['tcs_id']:05d}"
        else:
            label = row["label"]
        axis.set_title(f"{label}  env={row['env_rel_l2']:.3f}", fontsize=7)
        axis.set_xlim(400, 780)
        axis.set_ylim(0, 1.05)
        axis.grid(alpha=0.2)
    for axis in axes[len(selected):]:
        axis.axis("off")
    axes[0].legend(frameon=False, fontsize=6, loc="upper right")
    fig.suptitle(title, fontsize=10)
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / filename, dpi=180)
    plt.close(fig)


def representative(rows, dataset, count=3):
    subset = [row for row in rows if row["dataset"] == dataset]
    subset.sort(key=lambda row: row["env_rel_l2"])
    return [subset[0], subset[len(subset) // 2], subset[-1]]


def plot_representative(rows, pairs, target, raw_target):
    fig, axes = plt.subplots(2, 3, figsize=(12.0, 6.8), sharex=True, sharey=True)
    for row_index, (dataset, name) in enumerate([
        ("E4_20261104", "E4"), (pc.SUN_DATASET, "Sun")
    ]):
        picks = representative(rows, dataset)
        for col_index, (label, row) in enumerate(zip(["best", "median", "worst"], picks)):
            axis = axes[row_index, col_index]
            index = next(i for i, pair in enumerate(pairs) if pair["pair_id"] == row["pair_id"])
            axis.plot(pc.GRID, raw_target[index], color="#999999", lw=0.9, label="raw")
            axis.plot(pc.GRID, target[index], color="black", lw=1.8, label="envelope")
            axis.plot(pc.GRID, row["prediction"], color="#1f77b4", lw=1.3, label="recon")
            axis.set_title(f"{name} {label}\nenv={row['env_rel_l2']:.3f}, raw={row['raw_rel_l2']:.3f}", fontsize=7)
            axis.set_xlim(400, 780)
            axis.set_ylim(0, 1.05)
            axis.grid(alpha=0.2)
    axes[0, 0].legend(frameon=False, fontsize=6)
    fig.suptitle("LOO79 representative: raw, envelope, reconstruction")
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_recon_LOO79_representative.png", dpi=180)
    plt.close(fig)


def plot_metrics(loo_rows_data, led_rows_data):
    frame = pd.DataFrame(loo_rows_data + led_rows_data)
    groups = [
        ("LOO79 all", frame[frame["protocol"] == "LOO79"]),
        ("LOO79 E4", frame[(frame["protocol"] == "LOO79") & (frame["dataset"] == "E4_20261104")]),
        ("LOO79 Sun", frame[(frame["protocol"] == "LOO79") & (frame["dataset"] == pc.SUN_DATASET)]),
        ("G0 LED aux", frame[frame["protocol"] == "LED_G0_aux"]),
    ]
    labels = [name for name, _ in groups]
    x = np.arange(len(groups))
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.3))
    axes[0].bar(x - 0.18, [float(group["env_rel_l2"].median()) for _, group in groups],
                width=0.36, color="#1f77b4", label="envelope")
    axes[0].bar(x + 0.18, [float(group["raw_rel_l2"].median()) for _, group in groups],
                width=0.36, color="#d62728", label="raw")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(labels, rotation=20)
    axes[0].set_ylabel("rel-L2 median")
    axes[0].set_title("Envelope vs raw")
    axes[0].grid(axis="y", alpha=0.25)
    axes[0].legend(frameon=False, fontsize=7)
    axes[1].bar(x - 0.18, [float(group["env_sam_deg"].median()) for _, group in groups],
                width=0.36, color="#1f77b4")
    axes[1].bar(x + 0.18, [float(group["raw_sam_deg"].median()) for _, group in groups],
                width=0.36, color="#d62728")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(labels, rotation=20)
    axes[1].set_ylabel("SAM median (deg)")
    axes[1].set_title("Envelope vs raw")
    axes[1].grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_metrics_LOO79.png", dpi=180)
    plt.close(fig)


def main() -> None:
    ensure_dirs()
    pairs = pc.train_pairs(pc.load_pairs())
    sensor = pc.sensor_matrix(pairs)
    raw1 = pc.truth_matrix(pairs, pc.GRID1)
    raw10 = pc.truth_matrix(pairs, pc.GRID)
    sigma, sigma_rows, median_fwhm = select_sigma(pairs, sensor, raw1)
    target = base.smoothed_matrix(raw1, sigma)
    k, k_rows = select_k(pairs, sensor, target)
    write_rows(OUT / "data" / "sigma_selection.csv", sigma_rows)
    write_rows(OUT / "data" / "k_selection.csv", k_rows)

    loo = loo_rows(pairs, sensor, target, raw10, k)
    for index, row in enumerate(loo):
        predicted, _ = base.fit_predict(sensor[[j for j in range(len(pairs)) if j != index]],
                                        target[[j for j in range(len(pairs)) if j != index]],
                                        sensor[index:index + 1], k)
        row["prediction"] = predicted[0]
    write_rows(OUT / "data" / "metrics_loo79.csv", [{key: value for key, value in row.items() if key != "prediction"} for row in loo])

    g0 = [pair for pair in pc.load_pairs() if pair["dataset"] == "G0_20261102" and pair["label"] not in ("ENV", "TRIAL")]
    led, led_pred = led_aux_rows(pairs, g0, k, sigma)
    for row, prediction in zip(led, led_pred):
        row["prediction"] = prediction
    write_rows(OUT / "data" / "metrics_led_aux.csv", [{key: value for key, value in row.items() if key != "prediction"} for row in led])

    leds = summary(loo, "LOO79") + summary(led, "LED_G0_aux")
    write_rows(OUT / "data" / "metrics_summary.csv", leds)

    target_rows = []
    for index, pair in enumerate(pairs):
        row = {"pair_id": pair["pair_id"], "dataset": pair["dataset"], "batch": pair["batch"]}
        row.update({f"wl_{w:.1f}": float(v) for w, v in zip(pc.GRID, target[index])})
        target_rows.append(row)
    write_rows(OUT / "data" / "smoothed_targets_79.csv", target_rows)
    pca, coefficients = save_coefficients(target, pairs, k)
    plot_sigma(sigma_rows, sigma, median_fwhm)
    plot_k(k_rows, k)
    plot_group(loo, pairs, target, raw10, "fig_recon_LOO79_E4.png", 4,
               "LOO79 E4: raw, envelope, reconstruction",
               selector=[i for i, row in enumerate(loo) if row["dataset"] == "E4_20261104"][::6][:12])
    plot_group(loo, pairs, target, raw10, "fig_recon_LOO79_sun.png", 4,
               "LOO79 Sun: raw, envelope, reconstruction",
               selector=[i for i, row in enumerate(loo) if row["dataset"] == pc.SUN_DATASET])
    plot_representative(loo, pairs, target, raw10)
    g0_target = base.smoothed_matrix(pc.truth_matrix(g0, pc.GRID1), sigma)
    g0_raw = pc.truth_matrix(g0, pc.GRID)
    plot_group(led, g0, g0_target, g0_raw, "fig_recon_LED_aux.png", 3,
               "G0 LED auxiliary: raw, envelope, reconstruction")
    plot_metrics(loo, led)

    model = base.fit_predict(sensor, target, sensor[:1], k)[1]
    np.savez(
        OUT / "model" / "model_smoothed_79.npz",
        grid=pc.GRID, channels=np.asarray(pc.CHANNELS), sigma=sigma, k=k,
        mean=model["pca"].mean_, basis=model["pca"].components_,
        x_mean=model["scaler"].mean_, x_scale=model["scaler"].scale_,
        ridge_w=model["ridge"].coef_, ridge_b=model["ridge"].intercept_,
    )
    config = [{
        "n_train": len(pairs), "sigma_nm": sigma, "gaussian_fwhm_nm": 2.355 * sigma,
        "a_median_fwhm_nm": median_fwhm, "sigma_cap_nm": median_fwhm / 2.355,
        "pca_k": k, "ridge_alpha": ALPHA, "protocol": "LOO79",
    }]
    write_rows(OUT / "data" / "config.csv", config)
    print(f"sigma={sigma} K={k}")


if __name__ == "__main__":
    main()
