#!/usr/bin/env python
"""Mixed target: E4 raw + sun Gaussian-smoothed; 79-pair training, LOO79."""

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

OUT = ROOT / "unarchived" / "20261120_E4_sun_only_smoothed_79train"
SIGMA = 15.0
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


def mixed_target(raw1: np.ndarray, raw10: np.ndarray, pairs, sigma: float) -> np.ndarray:
    target = raw10.copy()
    for index, pair in enumerate(pairs):
        if pair["dataset"] == pc.SUN_DATASET:
            target[index] = base.gaussian_spectrum(raw1[index], sigma)
    return target


def predict_loo(pairs, sensor, target, k):
    rows = []
    for index, pair in enumerate(pairs):
        train = [j for j in range(len(pairs)) if j != index]
        predicted, _ = base.fit_predict(sensor[train], target[train], sensor[index:index + 1], k)
        row = {
            "protocol": "LOO79", "pair_id": pair["pair_id"], "dataset": pair["dataset"],
            "batch": pair["batch"], "label": pair["label"], "tcs_id": pair["tcs_id"],
            "prediction": predicted[0],
        }
        rows.append(row)
    return rows


def metric_rows(predictions, target, raw10):
    rows = []
    for index, row in enumerate(predictions):
        target_type = "raw" if row["dataset"] == "E4_20261104" else "envelope"
        output = dict(row)
        output["target_type"] = target_type
        output.update(base.metric_row(row["prediction"], target[index], "target"))
        output.update(base.metric_row(row["prediction"], raw10[index], "raw"))
        rows.append(output)
    return rows


def summary(rows):
    frame = pd.DataFrame(rows)
    groups = [
        ("E4_raw", frame[frame["dataset"] == "E4_20261104"], "target"),
        ("SUN_envelope", frame[frame["dataset"] == pc.SUN_DATASET], "target"),
        ("SUN_raw", frame[frame["dataset"] == pc.SUN_DATASET], "raw"),
    ]
    result = []
    for name, group, prefix in groups:
        result.append({
            "group": name, "n": len(group), "target": prefix,
            "rel_l2_median": float(group[f"{prefix}_rel_l2"].median()),
            "rel_l2_mean": float(group[f"{prefix}_rel_l2"].mean()),
            "sam_deg_median": float(group[f"{prefix}_sam_deg"].median()),
        })
    return result


def sigma_sensitivity(pairs, sensor, raw1, raw10):
    frame = pd.DataFrame(pairs)
    rows = []
    for sigma in SIGMA_GRID:
        target = mixed_target(raw1, raw10, pairs, sigma)
        predictions = predict_loo(pairs, sensor, target, 8)
        metrics = metric_rows(predictions, target, raw10)
        metrics = pd.DataFrame(metrics)
        e4 = metrics[metrics["dataset"] == "E4_20261104"]
        sun = metrics[metrics["dataset"] == pc.SUN_DATASET]
        rows.append({
            "sigma_nm": sigma,
            "gaussian_fwhm_nm": 2.355 * sigma,
            "e4_raw_rel_l2_median": float(e4["target_rel_l2"].median()),
            "sun_envelope_rel_l2_median": float(sun["target_rel_l2"].median()),
            "sun_raw_rel_l2_median": float(sun["raw_rel_l2"].median()),
        })
    return rows


def select_k(pairs, sensor, raw1, raw10, sigma):
    target = mixed_target(raw1, raw10, pairs, sigma)
    rows = []
    for k in K_GRID:
        predictions = predict_loo(pairs, sensor, target, k)
        metrics = pd.DataFrame(metric_rows(predictions, target, raw10))
        e4 = metrics[metrics["dataset"] == "E4_20261104"]
        sun = metrics[metrics["dataset"] == pc.SUN_DATASET]
        rows.append({
            "k": k,
            "e4_raw_rel_l2_median": float(e4["target_rel_l2"].median()),
            "sun_envelope_rel_l2_median": float(sun["target_rel_l2"].median()),
            "sun_raw_rel_l2_median": float(sun["raw_rel_l2"].median()),
        })
    e4_min = min(row["e4_raw_rel_l2_median"] for row in rows)
    sun_min = min(row["sun_envelope_rel_l2_median"] for row in rows)
    for row in rows:
        row["joint_score"] = 0.5 * (
            row["e4_raw_rel_l2_median"] / e4_min + row["sun_envelope_rel_l2_median"] / sun_min
        )
    selected = min(rows, key=lambda row: row["joint_score"])["k"]
    return int(selected), rows


def led_aux(train_pairs, g0, sensor, target, k):
    g0_sensor = pc.sensor_matrix(g0)
    g0_raw = pc.truth_matrix(g0, pc.GRID)
    predicted, _ = base.fit_predict(sensor, target, g0_sensor, k)
    rows = []
    for index, pair in enumerate(g0):
        row = {
            "protocol": "LED_G0_aux", "pair_id": pair["pair_id"], "dataset": pair["dataset"],
            "batch": pair["batch"], "label": pair["label"], "tcs_id": pair["tcs_id"],
            "prediction": predicted[index],
        }
        row.update(base.metric_row(predicted[index], g0_raw[index], "target"))
        row.update(base.metric_row(predicted[index], g0_raw[index], "raw"))
        rows.append(row)
    return rows, g0_raw


def target_semantics(pairs, raw10, target):
    e4 = next(i for i, pair in enumerate(pairs) if pair["dataset"] == "E4_20261104")
    sun = next(i for i, pair in enumerate(pairs) if pair["dataset"] == pc.SUN_DATASET)
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.3))
    axes[0].plot(pc.GRID, raw10[e4], color="black", lw=1.8)
    axes[0].set_title("E4 target: raw")
    axes[1].plot(pc.GRID, raw10[sun], color="#999999", lw=1.0, label="raw")
    axes[1].plot(pc.GRID, target[sun], color="#d62728", lw=1.8, label="smoothed")
    axes[1].set_title("Sun target: Gaussian smoothed")
    axes[1].legend(frameon=False, fontsize=8)
    for axis in axes:
        axis.set_xlim(400, 780)
        axis.set_ylim(0, 1.05)
        axis.set_xlabel("wavelength (nm)")
        axis.set_ylabel("peak-normalized")
        axis.grid(alpha=0.25)
    fig.suptitle("Mixed target semantics: E4 raw, Sun envelope")
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_target_semantics.png", dpi=180)
    plt.close(fig)


def plot_sigma(rows, sigma):
    frame = pd.DataFrame(rows)
    fig, axis = plt.subplots(figsize=(7.8, 4.2))
    axis.plot(frame["sigma_nm"], frame["e4_raw_rel_l2_median"], marker="o", color="#1f77b4", label="E4 raw")
    axis.plot(frame["sigma_nm"], frame["sun_envelope_rel_l2_median"], marker="s", color="#d62728", label="Sun envelope")
    axis.plot(frame["sigma_nm"], frame["sun_raw_rel_l2_median"], marker="^", color="#999999", label="Sun raw")
    axis.axvline(sigma, color="#d62728", linestyle="--", lw=1.1, label=f"fixed sigma={sigma:g}")
    axis.set_xlabel("Gaussian sigma (nm), sun only")
    axis.set_ylabel("LOO79 rel-L2 median")
    axis.set_title("Sigma sensitivity under mixed target")
    axis.grid(alpha=0.25)
    axis.legend(frameon=False, fontsize=7)
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_sigma_sensitivity.png", dpi=180)
    plt.close(fig)


def plot_k(rows, k):
    frame = pd.DataFrame(rows)
    fig, axes = plt.subplots(1, 2, figsize=(10.6, 4.2))
    axes[0].plot(frame["k"], frame["e4_raw_rel_l2_median"], marker="o", color="#1f77b4", label="E4 raw")
    axes[0].plot(frame["k"], frame["sun_envelope_rel_l2_median"], marker="s", color="#d62728", label="Sun envelope")
    axes[0].axvline(k, color="#d62728", linestyle="--", lw=1.1, label=f"selected K={k}")
    axes[0].set_xlabel("PCA K")
    axes[0].set_ylabel("LOO79 rel-L2 median")
    axes[0].set_title("Group-specific error")
    axes[0].grid(alpha=0.25)
    axes[0].legend(frameon=False, fontsize=7)
    axes[1].plot(frame["k"], frame["joint_score"], marker="o", color="#9467bd")
    axes[1].axvline(k, color="#d62728", linestyle="--", lw=1.1)
    axes[1].set_xlabel("PCA K")
    axes[1].set_ylabel("joint score")
    axes[1].set_title("E4 + Sun normalized joint")
    axes[1].grid(alpha=0.25)
    fig.suptitle("K selection on mixed target")
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_k_selection_mixed.png", dpi=180)
    plt.close(fig)


def plot_coefficients(target, pairs, k):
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
    write_rows(OUT / "data" / "pca_variance.csv", [
        {"k": i + 1, "ev_ratio": float(ev[i]), "cumulative": float(np.cumsum(ev)[i])} for i in range(k)
    ])
    colors = {"E4_20261104": "#1f77b4", pc.SUN_DATASET: "#d62728"}
    markers = {"E4_20261104": "o", pc.SUN_DATASET: "^"}
    fig, axis = plt.subplots(figsize=(6.6, 5.0))
    for dataset, group in frame.groupby("dataset"):
        axis.scatter(group["PC1"], group["PC2"], s=24, alpha=0.8, color=colors.get(dataset, "#555555"),
                     marker=markers.get(dataset, "o"), label=dataset)
    axis.set_xlabel("PC1 coefficient")
    axis.set_ylabel("PC2 coefficient")
    axis.set_title(f"Mixed target PCA: PC1 vs PC2 (K={k})")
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
    fig.suptitle("Mixed target PCA coefficients: E4 vs Sun")
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_pca_coefficients_by_pc.png", dpi=180)
    plt.close(fig)
    return pca


def plot_e4(rows, pairs, raw10, filename, ncols):
    subset = [row for row in rows if row["dataset"] == "E4_20261104"]
    subset = subset[::6][:12]
    nrows = int(np.ceil(len(subset) / ncols))
    fig, axes = plt.subplots(nrows, ncols, figsize=(3.1 * ncols, 2.7 * nrows), sharex=True, sharey=True)
    axes = np.atleast_1d(axes).ravel()
    for axis, row in zip(axes, subset):
        index = next(i for i, pair in enumerate(pairs) if pair["pair_id"] == row["pair_id"])
        axis.plot(pc.GRID, raw10[index], color="black", lw=1.8, label="raw target")
        axis.plot(pc.GRID, row["prediction"], color="#1f77b4", lw=1.3, label="recon")
        axis.set_title(f"{row['batch'].replace('batch', 'b')}:{row['tcs_id']:05d} rel={row['target_rel_l2']:.3f}", fontsize=7)
        axis.set_xlim(400, 780)
        axis.set_ylim(0, 1.05)
        axis.grid(alpha=0.2)
    for axis in axes[len(subset):]:
        axis.axis("off")
    axes[0].legend(frameon=False, fontsize=6)
    fig.suptitle("LOO79 E4: raw target vs reconstruction")
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / filename, dpi=180)
    plt.close(fig)


def plot_sun(rows, pairs, raw10, target):
    subset = [row for row in rows if row["dataset"] == pc.SUN_DATASET]
    fig, axes = plt.subplots(3, 4, figsize=(12.4, 8.1), sharex=True, sharey=True)
    axes = axes.ravel()
    for axis, row in zip(axes, subset):
        index = next(i for i, pair in enumerate(pairs) if pair["pair_id"] == row["pair_id"])
        axis.plot(pc.GRID, raw10[index], color="#999999", lw=0.9, label="raw")
        axis.plot(pc.GRID, target[index], color="black", lw=1.8, label="envelope target")
        axis.plot(pc.GRID, row["prediction"], color="#d62728", lw=1.3, label="recon")
        axis.set_title(f"S{row['tcs_id']:05d} env={row['target_rel_l2']:.3f}", fontsize=7)
        axis.set_xlim(400, 780)
        axis.set_ylim(0, 1.05)
        axis.grid(alpha=0.2)
    for axis in axes[len(subset):]:
        axis.axis("off")
    axes[0].legend(frameon=False, fontsize=6)
    fig.suptitle("LOO79 Sun: raw, smoothed target, reconstruction")
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_recon_LOO79_sun_envelope.png", dpi=180)
    plt.close(fig)


def plot_representative(rows, pairs, raw10, target):
    fig, axes = plt.subplots(2, 3, figsize=(12.0, 6.8), sharex=True, sharey=True)
    for row_index, dataset in enumerate(["E4_20261104", pc.SUN_DATASET]):
        subset = [row for row in rows if row["dataset"] == dataset]
        subset.sort(key=lambda row: row["target_rel_l2"])
        picks = [subset[0], subset[len(subset) // 2], subset[-1]]
        for col_index, (label, row) in enumerate(zip(["best", "median", "worst"], picks)):
            axis = axes[row_index, col_index]
            index = next(i for i, pair in enumerate(pairs) if pair["pair_id"] == row["pair_id"])
            axis.plot(pc.GRID, raw10[index], color="#999999", lw=0.9, label="raw")
            if dataset == pc.SUN_DATASET:
                axis.plot(pc.GRID, target[index], color="black", lw=1.8, label="envelope")
            else:
                axis.plot(pc.GRID, raw10[index], color="black", lw=1.4, label="raw target")
            axis.plot(pc.GRID, row["prediction"], color="#1f77b4", lw=1.3, label="recon")
            name = "E4" if dataset == "E4_20261104" else "Sun"
            axis.set_title(f"{name} {label}\ntarget={row['target_rel_l2']:.3f}, raw={row['raw_rel_l2']:.3f}", fontsize=7)
            axis.set_xlim(400, 780)
            axis.set_ylim(0, 1.05)
            axis.grid(alpha=0.2)
    axes[0, 0].legend(frameon=False, fontsize=6)
    fig.suptitle("LOO79 representative: mixed targets")
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_recon_LOO79_representative.png", dpi=180)
    plt.close(fig)


def plot_led(rows, g0, g0_raw):
    nrows = int(np.ceil(len(rows) / 3))
    fig, axes = plt.subplots(nrows, 3, figsize=(10.2, 2.7 * nrows), sharex=True, sharey=True)
    axes = np.atleast_1d(axes).ravel()
    for axis, row in zip(axes, rows):
        index = next(i for i, pair in enumerate(g0) if pair["pair_id"] == row["pair_id"])
        axis.plot(pc.GRID, g0_raw[index], color="black", lw=1.8, label="raw")
        axis.plot(pc.GRID, row["prediction"], color="#1f77b4", lw=1.3, label="recon")
        axis.set_title(f"{row['label']} rel={row['target_rel_l2']:.3f}", fontsize=7)
        axis.set_xlim(400, 780)
        axis.set_ylim(0, 1.05)
        axis.grid(alpha=0.2)
    for axis in axes[len(rows):]:
        axis.axis("off")
    axes[0].legend(frameon=False, fontsize=6)
    fig.suptitle("G0 LED auxiliary: raw target vs reconstruction")
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_recon_LED_aux_raw.png", dpi=180)
    plt.close(fig)


def plot_metrics(rows, led):
    frame = pd.DataFrame(rows + led)
    groups = [
        ("E4 raw", frame[frame["dataset"] == "E4_20261104"]),
        ("Sun env", frame[frame["dataset"] == pc.SUN_DATASET]),
        ("LED aux raw", frame[frame["protocol"] == "LED_G0_aux"]),
    ]
    labels = [name for name, _ in groups]
    x = np.arange(len(groups))
    fig, axes = plt.subplots(1, 2, figsize=(9.8, 4.2))
    axes[0].bar(x, [float(group["target_rel_l2"].median()) for _, group in groups], color=["#1f77b4", "#d62728", "#2ca02c"])
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(labels, rotation=15)
    axes[0].set_ylabel("rel-L2 median")
    axes[0].set_title("Group-specific target error")
    axes[0].grid(axis="y", alpha=0.25)
    axes[1].bar(x, [float(group["target_sam_deg"].median()) for _, group in groups], color=["#1f77b4", "#d62728", "#2ca02c"])
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(labels, rotation=15)
    axes[1].set_ylabel("SAM median (deg)")
    axes[1].set_title("Group-specific target SAM")
    axes[1].grid(axis="y", alpha=0.25)
    fig.suptitle("Mixed target: no combined total rel-L2")
    fig.tight_layout()
    fig.savefig(OUT / "figures_all" / "fig_metrics_grouped.png", dpi=180)
    plt.close(fig)


def main() -> None:
    ensure_dirs()
    pairs = pc.train_pairs(pc.load_pairs())
    sensor = pc.sensor_matrix(pairs)
    raw1 = pc.truth_matrix(pairs, pc.GRID1)
    raw10 = pc.truth_matrix(pairs, pc.GRID)
    target = mixed_target(raw1, raw10, pairs, SIGMA)

    sigma_rows = sigma_sensitivity(pairs, sensor, raw1, raw10)
    write_rows(OUT / "data" / "sigma_sensitivity.csv", sigma_rows)
    k, k_rows = select_k(pairs, sensor, raw1, raw10, SIGMA)
    write_rows(OUT / "data" / "k_selection.csv", k_rows)

    predictions = predict_loo(pairs, sensor, target, k)
    rows = metric_rows(predictions, target, raw10)
    write_rows(OUT / "data" / "metrics_loo79.csv", [{key: value for key, value in row.items() if key != "prediction"} for row in rows])

    g0 = [pair for pair in pc.load_pairs() if pair["dataset"] == "G0_20261102" and pair["label"] not in ("ENV", "TRIAL")]
    led, g0_raw = led_aux(pairs, g0, sensor, target, k)
    write_rows(OUT / "data" / "metrics_led_aux.csv", [{key: value for key, value in row.items() if key != "prediction"} for row in led])

    summary_rows = summary(rows)
    summary_rows.append({
        "group": "LED_aux_raw", "n": len(led), "target": "raw",
        "rel_l2_median": float(pd.DataFrame(led)["target_rel_l2"].median()),
        "rel_l2_mean": float(pd.DataFrame(led)["target_rel_l2"].mean()),
        "sam_deg_median": float(pd.DataFrame(led)["target_sam_deg"].median()),
    })
    write_rows(OUT / "data" / "metrics_summary_by_group.csv", summary_rows)

    target_rows = []
    for index, pair in enumerate(pairs):
        row = {"pair_id": pair["pair_id"], "dataset": pair["dataset"], "batch": pair["batch"],
               "target_type": "raw" if pair["dataset"] == "E4_20261104" else "envelope"}
        row.update({f"wl_{w:.1f}": float(v) for w, v in zip(pc.GRID, target[index])})
        target_rows.append(row)
    write_rows(OUT / "data" / "targets_79_mixed.csv", target_rows)

    pca = plot_coefficients(target, pairs, k)
    target_semantics(pairs, raw10, target)
    plot_sigma(sigma_rows, SIGMA)
    plot_k(k_rows, k)
    plot_e4(rows, pairs, raw10, "fig_recon_LOO79_E4_raw.png", 4)
    plot_sun(rows, pairs, raw10, target)
    plot_representative(rows, pairs, raw10, target)
    plot_led(led, g0, g0_raw)
    plot_metrics(rows, led)

    model = base.fit_predict(sensor, target, sensor[:1], k)[1]
    np.savez(
        OUT / "model" / "model_mixed_79.npz",
        grid=pc.GRID, channels=np.asarray(pc.CHANNELS), sigma=SIGMA, k=k,
        mean=model["pca"].mean_, basis=model["pca"].components_,
        x_mean=model["scaler"].mean_, x_scale=model["scaler"].scale_,
        ridge_w=model["ridge"].coef_, ridge_b=model["ridge"].intercept_,
    )
    write_rows(OUT / "data" / "config.csv", [{
        "n_train": len(pairs), "target_e4": "raw 10 nm", "target_sun": "Gaussian sigma=15 nm",
        "pca_k": k, "ridge_alpha": ALPHA, "protocol": "LOO79", "sigma_nm": SIGMA,
    }])
    print(f"K={k}")


if __name__ == "__main__":
    main()
