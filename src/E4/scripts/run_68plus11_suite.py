#!/usr/bin/env python
"""Train the 68+11 model and rerun the existing E4/E2 evaluation suite."""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import nnls
from scipy.stats import spearmanr
from sklearn.decomposition import PCA
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from xgboost import XGBRegressor

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src" / "E4" / "scripts"))
sys.path.insert(0, str(ROOT / "src" / "E2" / "scripts"))
import pair89_common as pc
import mono_common as mono

spec = importlib.util.spec_from_file_location(
    "analysis", ROOT / "src" / "E4" / "scripts" / "analyze_31_pca.py"
)
analysis = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analysis)

OUT = ROOT / "unarchived" / "20261120_E4_68plus11_model"
K = 8
K_MAX = 30
SEED = 20261120
RIDGE_ALPHA = 0.1
A_VARIANTS = ["R1", "R2", "R3"]
METHODS = ["PCA", "PCA+Ridge", "PCA+XGBoost", "PCA+MLP"]
IDEM_OPERATORS = [
    "pinv", "ridge_1e-4", "ridge_1e-3", "ridge_1e-2",
    "pca_ls", "pca_ridge_dd_raw", "pca_ridge_dd_shape", "pca_nnls",
]
RIDGE_SCALES = [1e-4, 1e-3, 1e-2]
CHANNELS = pc.CHANNELS
NON_NIR = pc.NON_NIR
EPS = pc.EPS


def ensure_dirs() -> None:
    for name in [
        "model", "data", "figures", "eval_pca_basis_79", "eval_k_selection_79",
        "eval_loo_79", "eval_idempotency_89", "eval_mono_idempotency_89",
        "eval_A_check_89", "eval_basis_comparison",
    ]:
        (OUT / name).mkdir(parents=True, exist_ok=True)


def save_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        return
    frame = pd.DataFrame(rows)
    frame.to_csv(path, index=False)


def sign_fix(components: np.ndarray) -> np.ndarray:
    fixed = np.array(components, dtype=float, copy=True)
    for row in fixed:
        if row[np.argmax(np.abs(row))] < 0:
            row *= -1.0
    return fixed


def c_array(name: str, values: np.ndarray, shape: str) -> str:
    flat = np.asarray(values).reshape(-1)
    body = ", ".join(f"{float(value):.9g}f" for value in flat)
    return f"static const float {name}{shape} = {{\n    {body},\n}};\n"


def stage_pairs() -> None:
    pairs = pc.load_pairs()
    train79 = pc.train_pairs(pairs)
    old78 = [pair for pair in pairs if pair["dataset"] != pc.SUN_DATASET]
    old68 = [pair for pair in pairs if pair["dataset"] == "E4_20261104"]
    sun11 = [pair for pair in pairs if pair["dataset"] == pc.SUN_DATASET]
    pc.write_pairs_csv(pairs, OUT / "data" / "pairs_89.csv")
    pc.write_pairs_csv(train79, OUT / "data" / "pairs_79.csv")
    pc.write_pairs_csv(old78, OUT / "data" / "pairs_78.csv")
    pc.write_pairs_csv(old68, OUT / "data" / "pairs_68.csv")
    pc.write_pairs_csv(sun11, OUT / "data" / "pairs_11.csv")
    print(f"pairs: 89={len(pairs)} 79={len(train79)} 78={len(old78)} 68={len(old68)} 11={len(sun11)}")


def stage_model() -> None:
    pairs = pc.load_pairs()
    train79 = pc.train_pairs(pairs)
    sensor = pc.sensor_matrix(train79)
    truth1 = pc.truth_matrix(train79, pc.GRID1)
    pca = PCA(n_components=K, random_state=SEED).fit(truth1)
    signs = np.asarray([
        1.0 if row[np.argmax(np.abs(row))] >= 0 else -1.0 for row in pca.components_
    ])
    components = pca.components_ * signs[:, None]
    coeff = pca.transform(truth1) * signs[None, :]
    x_scaler = StandardScaler().fit(sensor)
    xt = x_scaler.transform(sensor)
    ols = LinearRegression().fit(xt, coeff)
    ridge = Ridge(alpha=RIDGE_ALPHA).fit(xt, coeff)
    y_scaler = StandardScaler().fit(coeff)
    yt = y_scaler.transform(coeff)
    mlp = MLPRegressor(
        hidden_layer_sizes=(32, 16), alpha=0.01, max_iter=5000,
        random_state=SEED, early_stopping=False,
    ).fit(xt, yt)
    xgb_models = []
    for component in range(K):
        model = XGBRegressor(
            n_estimators=100, max_depth=2, learning_rate=0.05,
            subsample=0.8, colsample_bytree=0.8, reg_lambda=1.0,
            n_jobs=1, random_state=SEED, verbosity=0,
        ).fit(xt, coeff[:, component])
        xgb_models.append(model)
        model.save_model(str(OUT / "model" / f"xgboost_pc{component + 1}.json"))

    with (OUT / "model" / "mean_spectrum.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", "mean"])
        for wavelength, value in zip(pc.GRID1, pca.mean_):
            writer.writerow([f"{float(wavelength):.1f}", f"{float(value):.10f}"])

    with (OUT / "model" / "pca_components_k8.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", *[f"PC{i}" for i in range(1, K + 1)]])
        for index, wavelength in enumerate(pc.GRID1):
            writer.writerow([f"{float(wavelength):.1f}", *[f"{float(components[j, index]):.10f}" for j in range(K)]])

    ev = pca.explained_variance_ratio_
    cumulative = np.cumsum(ev)
    with (OUT / "model" / "pca_ev_k8.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["k", "ev_ratio", "cumulative_ev"])
        for index in range(K):
            writer.writerow([index + 1, f"{float(ev[index]):.12f}", f"{float(cumulative[index]):.12f}"])

    np.savez(
        OUT / "model" / "model_79.npz",
        grid=pc.GRID1, channels=np.asarray(CHANNELS), mean=pca.mean_, basis=components,
        ev_ratio=ev, ridge_w=ridge.coef_, ridge_b=ridge.intercept_,
        ols_w=ols.coef_, ols_b=ols.intercept_,
        x_mean=x_scaler.mean_, x_scale=x_scaler.scale_,
        y_mean=y_scaler.mean_, y_scale=y_scaler.scale_,
        mlp_w0=mlp.coefs_[0], mlp_b0=mlp.intercepts_[0],
        mlp_w1=mlp.coefs_[1], mlp_b1=mlp.intercepts_[1],
        mlp_w2=mlp.coefs_[2], mlp_b2=mlp.intercepts_[2],
    )

    arrays = [
        f"static const unsigned int EMBEDDED_PCA_K = {K};\n",
        f"static const unsigned int EMBEDDED_PCA_GRID = {len(pc.GRID1)};\n",
        c_array("EMBEDDED_PCA_MEAN", pca.mean_, f"[{len(pc.GRID1)}]"),
        c_array("EMBEDDED_PCA_BASIS", components, f"[{K}][{len(pc.GRID1)}]"),
        c_array("EMBEDDED_OLS_W", ols.coef_, f"[{K}][{len(CHANNELS)}]"),
        c_array("EMBEDDED_OLS_B", ols.intercept_, f"[{K}]"),
        c_array("EMBEDDED_RIDGE_W", ridge.coef_, f"[{K}][{len(CHANNELS)}]"),
        c_array("EMBEDDED_RIDGE_B", ridge.intercept_, f"[{K}]"),
        c_array("EMBEDDED_MLP_X_MEAN", x_scaler.mean_, f"[{len(CHANNELS)}]"),
        c_array("EMBEDDED_MLP_X_SCALE", x_scaler.scale_, f"[{len(CHANNELS)}]"),
        c_array("EMBEDDED_MLP_Y_MEAN", y_scaler.mean_, f"[{K}]"),
        c_array("EMBEDDED_MLP_Y_SCALE", y_scaler.scale_, f"[{K}]"),
        c_array("EMBEDDED_MLP_W0", mlp.coefs_[0], f"[{len(CHANNELS)}][32]"),
        c_array("EMBEDDED_MLP_B0", mlp.intercepts_[0], "[32]"),
        c_array("EMBEDDED_MLP_W1", mlp.coefs_[1], "[32][16]"),
        c_array("EMBEDDED_MLP_B1", mlp.intercepts_[1], "[16]"),
        c_array("EMBEDDED_MLP_W2", mlp.coefs_[2], "[16][8]"),
        c_array("EMBEDDED_MLP_B2", mlp.intercepts_[2], "[8]"),
    ]
    (OUT / "model" / "model_params_79.h").write_text("#pragma once\n\n" + "\n".join(arrays), encoding="utf-8")

    coeff_rows = []
    for pair, values in zip(train79, coeff):
        row = {
            "pair_id": pair["pair_id"], "dataset": pair["dataset"], "batch": pair["batch"],
        }
        row.update({f"PC{index + 1}": float(values[index]) for index in range(K)})
        coeff_rows.append(row)
    save_csv(OUT / "data" / "coefficients_79.csv", coeff_rows)

    frame = pd.DataFrame(coeff_rows)
    stats_rows = []
    for dataset, group in frame.groupby("dataset"):
        for index in range(K):
            values = group[f"PC{index + 1}"].to_numpy(dtype=float)
            stats_rows.append({
                "dataset": dataset, "component": f"PC{index + 1}", "n": len(values),
                "mean": float(np.mean(values)), "std": float(np.std(values, ddof=1)),
                "min": float(np.min(values)), "q05": float(np.quantile(values, 0.05)),
                "median": float(np.median(values)), "q95": float(np.quantile(values, 0.95)),
                "max": float(np.max(values)),
                "abs_max": float(np.max(np.abs(values))),
            })
    save_csv(OUT / "data" / "coefficient_stats.csv", stats_rows)

    summary_rows = [{
        "n_pairs": len(train79), "k": K,
        "ev_pc1": float(ev[0]), "ev_pc2": float(ev[1]), "ev_pc3": float(ev[2]),
        "cumulative_ev_k8": float(cumulative[-1]),
        "mean_peak_nm": float(pc.GRID1[int(np.argmax(pca.mean_))]),
    }]
    save_csv(OUT / "model" / "training_summary.csv", summary_rows)

    fig, axis = plt.subplots(figsize=(8.2, 4.4))
    axis.plot(pc.GRID1, pca.mean_, color="#1f77b4", lw=1.8)
    axis.set_xlim(400, 780)
    axis.set_xlabel("wavelength (nm)")
    axis.set_ylabel("mean (peak-normalized)")
    axis.set_title("68+11 training spectra: mean")
    axis.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_model_mean_spectrum.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(2, 4, figsize=(13.0, 6.6), sharex=True)
    for index, axis in enumerate(axes.ravel()):
        axis.plot(pc.GRID1, components[index], color="#1f77b4", lw=1.5)
        axis.axhline(0.0, color="#444444", lw=0.8, linestyle="--", alpha=0.7)
        axis.set_xlim(400, 780)
        axis.set_title(f"PC{index + 1} EV={ev[index] * 100:.2f}%", fontsize=9)
        axis.grid(alpha=0.2)
        if index % 4 == 0:
            axis.set_ylabel("loading")
        if index >= 4:
            axis.set_xlabel("wavelength (nm)")
    fig.suptitle("68+11 training spectra: PCA k=8", fontsize=11)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_model_pca_bases.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(8.0, 4.4))
    ks = np.arange(1, K + 1)
    axis.bar(ks, ev * 100.0, color="#1f77b4", alpha=0.85, label="individual EV")
    axis.set_xlabel("principal component")
    axis.set_ylabel("explained variance (%)")
    axis.set_xticks(ks)
    axis.grid(alpha=0.25, axis="y")
    twin = axis.twinx()
    twin.plot(ks, cumulative * 100.0, color="#d62728", marker="o", ms=3, lw=1.4)
    twin.set_ylim(0, 105)
    twin.set_ylabel("cumulative explained variance (%)")
    twin.annotate(f"K=8: {cumulative[-1] * 100:.4f}%", (K, cumulative[-1] * 100.0),
                  xytext=(-70, -20), textcoords="offset points", color="#d62728", fontsize=8)
    axis.set_title("68+11 training spectra: PCA explained variance")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_model_pca_ev.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(6.6, 5.2))
    colors = {"E4_20261104": "#1f77b4", pc.SUN_DATASET: "#d62728"}
    markers = {"E4_20261104": "o", pc.SUN_DATASET: "^"}
    for dataset, group in frame.groupby("dataset"):
        axis.scatter(group["PC1"], group["PC2"], s=24, alpha=0.8,
                     color=colors.get(dataset, "#555555"), marker=markers.get(dataset, "o"),
                     label=dataset)
    axis.set_xlabel("PC1 coefficient")
    axis.set_ylabel("PC2 coefficient")
    axis.set_title("68+11 truth coefficients: PC1 vs PC2")
    axis.grid(alpha=0.25)
    axis.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_model_coefficients_pc1_pc2.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(2, 4, figsize=(13.0, 6.0), sharex=True)
    for index, axis in enumerate(axes.ravel()):
        values = [frame[frame["dataset"] == dataset][f"PC{index + 1}"].to_numpy(dtype=float)
                  for dataset in ["E4_20261104", pc.SUN_DATASET]]
        axis.boxplot(values, tick_labels=["E4_68", "SUN_11"], showfliers=False)
        axis.set_title(f"PC{index + 1}", fontsize=9)
        axis.grid(alpha=0.25, axis="y")
        if index % 4 == 0:
            axis.set_ylabel("coefficient")
    fig.suptitle("68+11 truth coefficients: distribution shift", fontsize=11)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_model_coefficients_by_pc.png", dpi=170)
    plt.close(fig)

    print(f"model trained: n={len(train79)} cumEV={cumulative[-1]:.6f}")


def stage_pca() -> None:
    pairs = pc.load_pairs()
    train79 = pc.train_pairs(pairs)
    truth = pc.truth_matrix(train79, pc.GRID1)
    pca = PCA(n_components=K, svd_solver="full").fit(truth)
    components = sign_fix(pca.components_)
    ev = pca.explained_variance_ratio_
    cumulative = np.cumsum(ev)
    out = OUT / "eval_pca_basis_79"

    with (out / "mean_spectrum.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", "mean"])
        for wavelength, value in zip(pc.GRID1, pca.mean_):
            writer.writerow([f"{float(wavelength):.1f}", f"{float(value):.10f}"])

    with (out / "pca_components_k8.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", *[f"PC{i}" for i in range(1, K + 1)]])
        for index, wavelength in enumerate(pc.GRID1):
            writer.writerow([f"{float(wavelength):.1f}", *[f"{float(components[j, index]):.10f}" for j in range(K)]])

    with (out / "pca_ev_k8.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["k", "ev_ratio", "cumulative_ev"])
        for index in range(K):
            writer.writerow([index + 1, f"{float(ev[index]):.12f}", f"{float(cumulative[index]):.12f}"])

    residual_rows = []
    scores = pca.transform(truth)
    reconstructed = pca.inverse_transform(scores)
    for pair, truth_row, pred_row in zip(train79, truth, reconstructed):
        residual_rows.append({
            "pair_id": pair["pair_id"], "dataset": pair["dataset"], "batch": pair["batch"],
            "rel_l2": pc.rel_l2(pred_row, truth_row),
            "sam_deg": pc.sam_deg(pred_row, truth_row),
        })
    save_csv(out / "projection_residuals_k8.csv", residual_rows)
    residual_frame = pd.DataFrame(residual_rows)
    summary_rows = []
    for dataset, group in residual_frame.groupby("dataset"):
        summary_rows.append({
            "dataset": dataset, "n": len(group),
            "rel_l2_median": float(group["rel_l2"].median()),
            "rel_l2_max": float(group["rel_l2"].max()),
            "sam_deg_median": float(group["sam_deg"].median()),
        })
    save_csv(out / "projection_summary.csv", summary_rows)

    fig, axis = plt.subplots(figsize=(8.2, 4.4))
    axis.plot(pc.GRID1, pca.mean_, color="#1f77b4", lw=1.8)
    axis.set_xlim(400, 780)
    axis.set_xlabel("wavelength (nm)")
    axis.set_ylabel("mean (peak-normalized)")
    axis.set_title("79 spectra: mean")
    axis.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out / "fig_mean_spectrum.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(2, 4, figsize=(13.0, 6.6), sharex=True)
    for index, axis in enumerate(axes.ravel()):
        axis.plot(pc.GRID1, components[index], color="#1f77b4", lw=1.5)
        axis.axhline(0.0, color="#444444", lw=0.8, linestyle="--", alpha=0.7)
        axis.set_xlim(400, 780)
        axis.set_title(f"PC{index + 1} EV={ev[index] * 100:.2f}%", fontsize=9)
        axis.grid(alpha=0.2)
        if index % 4 == 0:
            axis.set_ylabel("loading")
        if index >= 4:
            axis.set_xlabel("wavelength (nm)")
    fig.suptitle("79 spectra: PCA k=8", fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "fig_pca_bases_k8.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(8.0, 4.4))
    axis.bar(np.arange(1, K + 1), ev * 100.0, color="#1f77b4", alpha=0.85)
    axis.set_xlabel("principal component")
    axis.set_ylabel("explained variance (%)")
    axis.set_xticks(np.arange(1, K + 1))
    axis.grid(alpha=0.25, axis="y")
    twin = axis.twinx()
    twin.plot(np.arange(1, K + 1), cumulative * 100.0, color="#d62728", marker="o", ms=3, lw=1.4)
    twin.set_ylim(0, 105)
    twin.set_ylabel("cumulative explained variance (%)")
    axis.set_title("79 spectra: PCA explained variance")
    fig.tight_layout()
    fig.savefig(out / "fig_pca_ev.png", dpi=170)
    plt.close(fig)

    report = [
        "# PCA basis: 68+11 (79 spectra)",
        "",
        "Status: exploratory. Peak-normalized relative shape only.",
        "",
        f"- Spectra: {len(train79)} HPCS files, 400-780 nm, 1 nm.",
        f"- Cumulative EV at k=8: {float(cumulative[-1]):.8f}.",
        f"- Mean peak: {float(pc.GRID1[int(np.argmax(pca.mean_))]):.0f} nm.",
        "",
        "## Projection residual",
        "",
    ]
    for row in summary_rows:
        report.append(
            f"- {row['dataset']}: n={row['n']}, rel-L2 median={row['rel_l2_median']:.4f}, "
            f"max={row['rel_l2_max']:.4f}, SAM median={row['sam_deg_median']:.2f} deg"
        )
    (out / "README.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"pca basis 79: cumEV={cumulative[-1]:.6f}")


def stage_k() -> None:
    pairs = pc.load_pairs()
    train79 = pc.train_pairs(pairs)
    truth = pc.truth_matrix(train79, pc.GRID1)
    out = OUT / "eval_k_selection_79"
    pca = PCA(n_components=K_MAX, svd_solver="full").fit(truth)
    sweep_rows = []
    per_sample_rows = []
    in_sample = {k: [] for k in range(1, K_MAX + 1)}
    loo = {k: [] for k in range(1, K_MAX + 1)}

    for k in range(1, K_MAX + 1):
        scores = (truth - pca.mean_) @ pca.components_[:k].T
        pred_all = pca.mean_ + scores @ pca.components_[:k]
        for pair, pred, target in zip(train79, pred_all, truth):
            values = pc.metrics(pred, target, pc.GRID1)
            in_sample[k].append((values["rel_l2"], values["sam_deg"]))
            per_sample_rows.append({
                "fold_type": "in_sample", "k": k, "pair_id": pair["pair_id"],
                "rel_l2": values["rel_l2"], "sam_deg": values["sam_deg"],
            })

    for index, pair in enumerate(train79):
        train = np.delete(truth, index, axis=0)
        fold = PCA(n_components=K_MAX, svd_solver="full").fit(train)
        for k in range(1, K_MAX + 1):
            scores = (truth[index:index + 1] - fold.mean_) @ fold.components_[:k].T
            pred = fold.mean_ + scores @ fold.components_[:k]
            values = pc.metrics(pred[0], truth[index], pc.GRID1)
            loo[k].append((values["rel_l2"], values["sam_deg"]))
            per_sample_rows.append({
                "fold_type": "loo", "k": k, "pair_id": pair["pair_id"],
                "rel_l2": values["rel_l2"], "sam_deg": values["sam_deg"],
            })

    cumulative = np.cumsum(pca.explained_variance_ratio_)
    for k in range(1, K_MAX + 1):
        i_l2 = np.asarray([item[0] for item in in_sample[k]])
        i_sam = np.asarray([item[1] for item in in_sample[k]])
        l_l2 = np.asarray([item[0] for item in loo[k]])
        l_sam = np.asarray([item[1] for item in loo[k]])
        sweep_rows.append({
            "k": k,
            "ev_ratio": float(pca.explained_variance_ratio_[k - 1]),
            "cumulative_ev": float(cumulative[k - 1]),
            "insample_rel_l2_mean": float(np.mean(i_l2)),
            "insample_rel_l2_median": float(np.median(i_l2)),
            "insample_rel_l2_q75": float(np.quantile(i_l2, 0.75)),
            "loo_rel_l2_mean": float(np.mean(l_l2)),
            "loo_rel_l2_median": float(np.median(l_l2)),
            "loo_rel_l2_q75": float(np.quantile(l_l2, 0.75)),
            "insample_sam_mean": float(np.mean(i_sam)),
            "insample_sam_median": float(np.median(i_sam)),
            "loo_sam_mean": float(np.mean(l_sam)),
            "loo_sam_median": float(np.median(l_sam)),
        })
    save_csv(out / "k_sweep.csv", sweep_rows)
    save_csv(out / "per_sample_representation_error.csv", per_sample_rows)

    ks = np.arange(1, K_MAX + 1)
    l2 = np.asarray([row["loo_rel_l2_mean"] for row in sweep_rows])
    sam = np.asarray([row["loo_sam_mean"] for row in sweep_rows])
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.3))
    axes[0].plot(ks, [row["insample_rel_l2_mean"] for row in sweep_rows], color="#1f77b4", label="in-sample")
    axes[0].plot(ks, l2, color="#d62728", label="LOO")
    axes[0].set_xlabel("K")
    axes[0].set_ylabel("relative L2")
    axes[0].set_title("79 spectra: representation error")
    axes[0].grid(alpha=0.25)
    axes[0].legend(frameon=False, fontsize=8)
    axes[1].plot(ks, [row["insample_sam_mean"] for row in sweep_rows], color="#1f77b4", label="in-sample")
    axes[1].plot(ks, sam, color="#d62728", label="LOO")
    axes[1].set_xlabel("K")
    axes[1].set_ylabel("SAM (deg)")
    axes[1].set_title("79 spectra: spectral angle")
    axes[1].grid(alpha=0.25)
    axes[1].legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(out / "fig_representation_error.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(7.5, 4.5))
    axis.plot(ks, cumulative, marker="o", markersize=3, color="#1f77b4")
    for threshold, color in ((0.95, "#2ca02c"), (0.99, "#ff7f0e"), (0.999, "#d62728")):
        axis.axhline(threshold, color=color, linestyle="--", linewidth=1, alpha=0.7)
    axis.set_xlim(1, K_MAX)
    axis.set_ylim(0.6, 1.005)
    axis.set_xlabel("K")
    axis.set_ylabel("cumulative explained variance")
    axis.set_title("79 spectra: cumulative explained variance")
    axis.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out / "fig_cumulative_variance.png", dpi=170)
    plt.close(fig)

    threshold_ks = {}
    for threshold in (0.95, 0.99, 0.999):
        hits = np.where(cumulative >= threshold)[0]
        threshold_ks[threshold] = int(hits[0] + 1) if len(hits) else K_MAX
    best = int(np.argmin(l2) + 1)
    report = [
        "# K selection: 68+11 (79 spectra)",
        "",
        "Status: exploratory. Representation error only.",
        "",
        f"- K at 95% EV: {threshold_ks[0.95]}",
        f"- K at 99% EV: {threshold_ks[0.99]}",
        f"- K at 99.9% EV: {threshold_ks[0.999]}",
        f"- LOO minimum: K={best}, mean rel-L2={l2[best - 1]:.4f}, SAM={sam[best - 1]:.2f} deg",
        f"- K=8: LOO mean rel-L2={l2[7]:.4f}, SAM={sam[7]:.2f} deg",
    ]
    (out / "README.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"k selection 79: best K={best}, K8 rel={l2[7]:.4f}")


def stage_loo() -> None:
    pairs = pc.load_pairs()
    train79 = pc.train_pairs(pairs)
    sensor = pc.sensor_matrix(train79)
    truth = pc.truth_matrix(train79, pc.GRID1)
    out = OUT / "eval_loo_79"

    pairing_rows = []
    preprocess_rows = []
    for index, pair in enumerate(train79, start=1):
        pairing_rows.append({
            "index": index, "pair_id": pair["pair_id"], "dataset": pair["dataset"],
            "batch": pair["batch"], "tcs_rel": pair["tcs_path"].relative_to(ROOT).as_posix(),
            "hpcs_rel": pair["hpcs_path"].relative_to(ROOT).as_posix(), "tcs_id": pair["tcs_id"],
            "ms": pair["tcs"]["ms"], "T_ms": pair["tcs"]["T_ms"], "gain": pair["tcs"]["gain"],
            "sat": pair["tcs"]["sat"], "frame_sat": pair["tcs"]["frame_sat"],
        })
        row = {
            "index": index, "pair_id": pair["pair_id"], "dataset": pair["dataset"],
            "batch": pair["batch"], "tcs_id": pair["tcs_id"],
        }
        row.update({f"x_{channel}": float(sensor[index - 1, j]) for j, channel in enumerate(CHANNELS)})
        row["hpcs_peak"] = float(np.max(truth[index - 1]))
        preprocess_rows.append(row)
    save_csv(out / "pairing_79.csv", pairing_rows)
    save_csv(out / "preprocess_79.csv", preprocess_rows)

    truth_rows = []
    for index, (pair, values) in enumerate(zip(train79, truth), start=1):
        row = {"index": index, "pair_id": pair["pair_id"], "dataset": pair["dataset"]}
        row.update({f"wl_{wavelength:.1f}": float(value) for wavelength, value in zip(pc.GRID1, values)})
        truth_rows.append(row)
    save_csv(out / "truth_79.csv", truth_rows)

    metric_rows = []
    recon_rows = []
    for index in range(len(train79)):
        train_indices = [j for j in range(len(train79)) if j != index]
        predictions = analysis.fit_predict_fold(sensor[train_indices], truth[train_indices], sensor[index])
        for method in METHODS:
            values = analysis.metrics(predictions[method], truth[index])
            metric_rows.append({
                "index": index + 1, "pair_id": train79[index]["pair_id"],
                "dataset": train79[index]["dataset"], "batch": train79[index]["batch"],
                "method": method, **values,
            })
            for wavelength, value in zip(pc.GRID1, predictions[method]):
                recon_rows.append({
                    "index": index + 1, "pair_id": train79[index]["pair_id"],
                    "method": method, "wavelength_nm": float(wavelength),
                    "reconstruction": float(value),
                })
        print(f"loo fold {index + 1}/{len(train79)}")
    save_csv(out / "metrics_79_per_sample.csv", metric_rows)
    save_csv(out / "recon_79.csv", recon_rows)

    frame = pd.DataFrame(metric_rows)
    summary_rows = []
    for method in METHODS:
        group = frame[frame["method"] == method]
        summary_rows.append({
            "method": method, "n": len(group),
            "rel_l2_mean": float(group["rel_l2"].mean()),
            "rel_l2_median": float(group["rel_l2"].median()),
            "sam_deg_mean": float(group["sam_deg"].mean()),
            "sam_deg_median": float(group["sam_deg"].median()),
            "peak_mae_nm": float(np.mean(np.abs(group["peak_pred_nm"] - group["peak_truth_nm"]))),
            "centroid_mae_nm": float(np.mean(np.abs(group["centroid_pred_nm"] - group["centroid_truth_nm"]))),
        })
    save_csv(out / "summary_79.csv", summary_rows)

    subset_rows = []
    for dataset, group in frame.groupby("dataset"):
        for method in METHODS:
            part = group[group["method"] == method]
            subset_rows.append({
                "dataset": dataset, "method": method, "n": len(part),
                "rel_l2_median": float(part["rel_l2"].median()),
                "rel_l2_mean": float(part["rel_l2"].mean()),
                "sam_deg_median": float(part["sam_deg"].median()),
            })
    save_csv(out / "summary_by_dataset.csv", subset_rows)

    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.3))
    axes[0].bar(METHODS, [row["rel_l2_mean"] for row in summary_rows], color="#1f77b4")
    axes[0].set_ylabel("mean relative L2")
    axes[0].tick_params(axis="x", rotation=25)
    axes[0].grid(axis="y", alpha=0.25)
    axes[1].bar(METHODS, [row["sam_deg_mean"] for row in summary_rows], color="#ff7f0e")
    axes[1].set_ylabel("mean SAM (deg)")
    axes[1].tick_params(axis="x", rotation=25)
    axes[1].grid(axis="y", alpha=0.25)
    fig.suptitle("79 pairs: LOO reconstruction")
    fig.tight_layout()
    fig.savefig(out / "fig_metrics_79pairs.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.3))
    rel_groups = [frame[frame["method"] == method]["rel_l2"].to_numpy(dtype=float) for method in METHODS]
    sam_groups = [frame[frame["method"] == method]["sam_deg"].to_numpy(dtype=float) for method in METHODS]
    axes[0].boxplot(rel_groups, tick_labels=METHODS, showfliers=False)
    axes[0].set_ylabel("relative L2")
    axes[0].tick_params(axis="x", rotation=25)
    axes[0].grid(axis="y", alpha=0.25)
    axes[1].boxplot(sam_groups, tick_labels=METHODS, showfliers=False)
    axes[1].set_ylabel("SAM (deg)")
    axes[1].tick_params(axis="x", rotation=25)
    axes[1].grid(axis="y", alpha=0.25)
    fig.suptitle("79 pairs: per-sample LOO error")
    fig.tight_layout()
    fig.savefig(out / "fig_metrics_by_sample_79pairs.png", dpi=170)
    plt.close(fig)

    report = [
        "# 79 paired TCS3448 / HPCS: LOO reconstruction",
        "",
        "Status: exploratory. Relative spectral shape only; no absolute SPD claim.",
        "",
        "- Training pairs: 79 = E4 68 + sunlight 11.",
        "- Validation: leave-one-out; each fold excludes the test pair from PCA and regression.",
        "- TCS input: raw/(gain*T), 13 channels.",
        "- HPCS target: peak-normalized, 400-780 nm, 1 nm.",
        "- PCA k=8. Methods: PCA, PCA+Ridge, PCA+XGBoost, PCA+MLP.",
        "",
        "## Summary",
        "",
        "| method | n | rel-L2 mean | rel-L2 median | SAM mean | SAM median | peak MAE nm | centroid MAE nm |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in summary_rows:
        report.append(
            f"| {row['method']} | {row['n']} | {row['rel_l2_mean']:.4f} | {row['rel_l2_median']:.4f} | "
            f"{row['sam_deg_mean']:.2f} | {row['sam_deg_median']:.2f} | "
            f"{row['peak_mae_nm']:.1f} | {row['centroid_mae_nm']:.1f} |"
        )
    report.extend([
        "",
        "## Caveats",
        "",
        "- The 11 sunlight samples are one physical source session; LOO on them is optimistic.",
        "- 79 samples are not independent.",
        "- Leave-one-out is not a substitute for physical-source-grouped validation.",
    ])
    (out / "README.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print("loo 79 done")


def cycle_values(A: np.ndarray, x1: np.ndarray, x2: np.ndarray, y: np.ndarray) -> dict[str, float]:
    y1 = A @ x1
    y2 = A @ x2
    return {
        "cycle_x": float(np.linalg.norm(x2 - x1) / max(np.linalg.norm(x1), EPS)),
        "cycle_y": float(np.linalg.norm(y2 - y1) / max(np.linalg.norm(y1), EPS)),
        "fidelity": float(np.linalg.norm(y1 - y) / max(np.linalg.norm(y), EPS)),
        "scale_ratio_y1": float(np.linalg.norm(y1) / max(np.linalg.norm(y), EPS)),
        "scale_ratio_y2": float(np.linalg.norm(y2) / max(np.linalg.norm(y), EPS)),
    }


def solve_ridge(A: np.ndarray, y: np.ndarray, lam: float) -> np.ndarray:
    matrix = A.T @ A + lam * np.eye(A.shape[1])
    return np.linalg.solve(matrix, A.T @ y)


def solve_pca_ls(A: np.ndarray, y: np.ndarray, mu: np.ndarray, basis: np.ndarray) -> np.ndarray:
    design = A @ basis.T
    coefficients = np.linalg.lstsq(design, y - A @ mu, rcond=None)[0]
    return mu + basis.T @ coefficients


def solve_pca_nnls(A: np.ndarray, y: np.ndarray, mu: np.ndarray, basis: np.ndarray) -> np.ndarray:
    design = A @ basis.T
    coefficients = nnls(design, y - A @ mu)[0]
    return mu + basis.T @ coefficients


def predict_dd(y: np.ndarray, mu: np.ndarray, basis: np.ndarray, scaler, model) -> np.ndarray:
    coefficients = model.predict(scaler.transform(y.reshape(1, -1)))[0]
    return mu + basis.T @ coefficients


def predict_dd_shape(y: np.ndarray, mu: np.ndarray, basis: np.ndarray, scaler, model) -> np.ndarray:
    normalized = y / max(float(np.linalg.norm(y)), EPS)
    coefficients = model.predict(scaler.transform(normalized.reshape(1, -1)))[0]
    return mu + basis.T @ coefficients


def stage_idem() -> None:
    pairs = pc.load_pairs()
    sensor = pc.sensor_matrix(pairs)[:, NON_NIR]
    truth = pc.truth_matrix(pairs, pc.GRID)
    out = OUT / "eval_idempotency_89"
    n_samples = len(pairs)
    matrices = {}
    lambdas = {}
    for variant in A_VARIANTS:
        _, A_full = pc.load_A(variant)
        A = A_full[NON_NIR]
        matrices[variant] = A
        scale = float(np.trace(A.T @ A) / A.shape[1])
        lambdas[variant] = {name: scale * value for name, value in zip(["1e-4", "1e-3", "1e-2"], RIDGE_SCALES)}

    rows = []
    for index in range(n_samples):
        train = np.asarray([item for item in range(n_samples) if item != index], dtype=int)
        pca = PCA(n_components=K, random_state=SEED).fit(truth[train])
        mu = pca.mean_
        basis = pca.components_
        coefficients = pca.transform(truth[train])
        scaler = StandardScaler().fit(sensor[train])
        model = Ridge(alpha=RIDGE_ALPHA).fit(scaler.transform(sensor[train]), coefficients)
        sensor_norm = sensor[train] / np.maximum(np.linalg.norm(sensor[train], axis=1, keepdims=True), EPS)
        scaler_shape = StandardScaler().fit(sensor_norm)
        model_shape = Ridge(alpha=RIDGE_ALPHA).fit(scaler_shape.transform(sensor_norm), coefficients)
        y = sensor[index]
        for variant in A_VARIANTS:
            A = matrices[variant]
            pinv_A = np.linalg.pinv(A)
            for operator in IDEM_OPERATORS:
                if operator == "pinv":
                    x1 = pinv_A @ y
                    x2 = pinv_A @ (A @ x1)
                elif operator.startswith("ridge_"):
                    lam = lambdas[variant][operator.split("_", 1)[1]]
                    x1 = solve_ridge(A, y, lam)
                    x2 = solve_ridge(A, A @ x1, lam)
                elif operator == "pca_ls":
                    x1 = solve_pca_ls(A, y, mu, basis)
                    x2 = solve_pca_ls(A, A @ x1, mu, basis)
                elif operator == "pca_nnls":
                    x1 = solve_pca_nnls(A, y, mu, basis)
                    x2 = solve_pca_nnls(A, A @ x1, mu, basis)
                elif operator == "pca_ridge_dd_raw":
                    x1 = predict_dd(y, mu, basis, scaler, model)
                    x2 = predict_dd(A @ x1, mu, basis, scaler, model)
                elif operator == "pca_ridge_dd_shape":
                    x1 = predict_dd_shape(y, mu, basis, scaler_shape, model_shape)
                    x2 = predict_dd_shape(A @ x1, mu, basis, scaler_shape, model_shape)
                else:
                    raise ValueError(operator)
                cycle = cycle_values(A, x1, x2, y)
                p1 = pc.peak_normalize(x1)
                p2 = pc.peak_normalize(x2)
                rows.append({
                    "pair_index": pairs[index]["pair_index"], "pair_id": pairs[index]["pair_id"],
                    "dataset": pairs[index]["dataset"], "batch": pairs[index]["batch"],
                    "label": pairs[index]["label"], "a_variant": variant, "operator": operator,
                    "T_ms": float(pairs[index]["tcs"]["T_ms"]), "gain": pairs[index]["tcs"]["gain"],
                    "cycle_x": cycle["cycle_x"], "cycle_y": cycle["cycle_y"],
                    "fidelity": cycle["fidelity"], "scale_ratio_y1": cycle["scale_ratio_y1"],
                    "scale_ratio_y2": cycle["scale_ratio_y2"],
                    "rel_l2_x1": pc.rel_l2(p1, truth[index]), "rel_l2_x2": pc.rel_l2(p2, truth[index]),
                    "sam_x1_deg": pc.sam_deg(p1, truth[index]), "sam_x2_deg": pc.sam_deg(p2, truth[index]),
                })
        if (index + 1) % 10 == 0:
            print(f"idempotency fold {index + 1}/{n_samples}")
    frame = pd.DataFrame(rows)
    frame.to_csv(out / "idempotency_per_sample.csv", index=False)
    summary = (
        frame.groupby(["a_variant", "operator"], as_index=False)
        .agg(
            n=("pair_index", "size"),
            cycle_x_median=("cycle_x", "median"), cycle_x_mean=("cycle_x", "mean"),
            cycle_x_q95=("cycle_x", lambda values: float(np.quantile(values, 0.95))),
            cycle_y_median=("cycle_y", "median"), fidelity_median=("fidelity", "median"),
            scale_ratio_y1_median=("scale_ratio_y1", "median"),
            rel_l2_x1_median=("rel_l2_x1", "median"), rel_l2_x2_median=("rel_l2_x2", "median"),
        )
    )
    summary.to_csv(out / "idempotency_summary.csv", index=False)
    by_dataset = (
        frame.groupby(["a_variant", "operator", "dataset"], as_index=False)
        .agg(
            n=("pair_index", "size"),
            cycle_x_median=("cycle_x", "median"), cycle_y_median=("cycle_y", "median"),
            rel_l2_x1_median=("rel_l2_x1", "median"), rel_l2_x2_median=("rel_l2_x2", "median"),
        )
    )
    by_dataset.to_csv(out / "idempotency_by_dataset.csv", index=False)
    truth_rows = []
    for (variant, operator), group in frame.groupby(["a_variant", "operator"]):
        rho, p_value = spearmanr(group["cycle_x"], group["rel_l2_x1"], nan_policy="omit")
        truth_rows.append({
            "a_variant": variant, "operator": operator, "n": len(group),
            "spearman_cycle_x_vs_rel_l2_x1": float(rho), "p_value": float(p_value),
            "cycle_x_median": float(np.median(group["cycle_x"])),
            "rel_l2_x1_median": float(np.median(group["rel_l2_x1"])),
        })
    pd.DataFrame(truth_rows).to_csv(out / "idempotency_vs_truth.csv", index=False)
    pd.DataFrame([
        {"operator": "pinv", "class": "exact linear", "uses_A": True},
        {"operator": "ridge_1e-4", "class": "regularized linear", "uses_A": True},
        {"operator": "ridge_1e-3", "class": "regularized linear", "uses_A": True},
        {"operator": "ridge_1e-2", "class": "regularized linear", "uses_A": True},
        {"operator": "pca_ls", "class": "physical prior", "uses_A": True},
        {"operator": "pca_nnls", "class": "constrained prior", "uses_A": True},
        {"operator": "pca_ridge_dd_raw", "class": "data-driven raw y", "uses_A": False},
        {"operator": "pca_ridge_dd_shape", "class": "data-driven shape y", "uses_A": False},
    ]).to_csv(out / "operator_definitions.csv", index=False)

    r1 = frame[frame["a_variant"] == "R1"]
    fig, axis = plt.subplots(figsize=(10.5, 5.0))
    values = [r1[r1["operator"] == operator]["cycle_x"].to_numpy(dtype=float) for operator in IDEM_OPERATORS]
    axis.boxplot(values, tick_labels=IDEM_OPERATORS, showfliers=False)
    axis.set_yscale("log")
    axis.set_ylabel("cycle_x")
    axis.set_title("R1: cycle consistency by operator (89 pairs)")
    axis.tick_params(axis="x", rotation=25)
    axis.grid(axis="y", alpha=0.25, which="both")
    fig.tight_layout()
    fig.savefig(out / "fig_cycle_error_by_operator.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(2, 4, figsize=(15.0, 7.0))
    for axis, operator in zip(axes.ravel(), IDEM_OPERATORS):
        subset = r1[r1["operator"] == operator]
        axis.scatter(subset["cycle_x"], subset["rel_l2_x1"], s=12, alpha=0.7, color="#1f77b4")
        axis.set_xscale("log")
        axis.set_xlabel("cycle_x")
        axis.set_ylabel("rel-L2 to HPCS")
        axis.set_title(operator)
        axis.grid(alpha=0.25, which="both")
    fig.suptitle("R1: cycle consistency is not accuracy")
    fig.tight_layout()
    fig.savefig(out / "fig_cycle_vs_truth.png", dpi=170)
    plt.close(fig)

    report = [
        "# Idempotency: 89 pairs (G0 10 + E4 68 + sunlight 11)",
        "",
        "Status: exploratory. Cycle consistency is not accuracy.",
        "",
        "- 10 nm grid, 12 non-NIR channels, PCA k=8.",
        "- A variants R1/R2/R3; per-fold PCA and data-driven Ridge exclude the test pair.",
        "- 89 pairs include the 11 same-source sunlight samples.",
        "",
        "## R1 summary",
        "",
        "```text",
        summary[summary["a_variant"] == "R1"].to_string(index=False),
        "```",
        "",
        "## Caveats",
        "",
        "- Same A in forward and inverse; a wrong A can still cycle.",
        "- New 11 are one physical source session.",
    ]
    (out / "README.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print("idempotency 89 done")


def stage_mono() -> None:
    pairs = pc.load_pairs()
    truth = pc.truth_matrix(pairs, pc.GRID)
    sensor = pc.sensor_matrix(pairs)[:, NON_NIR]
    pca = PCA(n_components=K, random_state=SEED).fit(truth)
    mu = pca.mean_
    basis = pca.components_
    coefficients = pca.transform(truth)
    scaler = StandardScaler().fit(sensor)
    model = Ridge(alpha=RIDGE_ALPHA).fit(scaler.transform(sensor), coefficients)
    sensor_norm = sensor / np.maximum(np.linalg.norm(sensor, axis=1, keepdims=True), EPS)
    scaler_shape = StandardScaler().fit(sensor_norm)
    model_shape = Ridge(alpha=RIDGE_ALPHA).fit(scaler_shape.transform(sensor_norm), coefficients)
    runs = mono.load_all()
    out = OUT / "eval_mono_idempotency_89"
    rows = []
    for run in mono.RUNS:
        data = runs[run]
        keep = data["wavelengths"] <= 780.0 + 1e-9
        wavelengths = data["wavelengths"][keep]
        A_full = data["A"][:, keep]
        A = A_full[NON_NIR]
        lambdas = {
            name: float(np.trace(A.T @ A) / A.shape[1]) * value
            for name, value in zip(["1e-4", "1e-3", "1e-2"], RIDGE_SCALES)
        }
        pinv_A = np.linalg.pinv(A)
        for index, wavelength in enumerate(wavelengths):
            y = data["y"][index, NON_NIR]
            for operator in IDEM_OPERATORS:
                if operator == "pinv":
                    x1 = pinv_A @ y
                    x2 = pinv_A @ (A @ x1)
                elif operator.startswith("ridge_"):
                    lam = lambdas[operator.split("_", 1)[1]]
                    x1 = solve_ridge(A, y, lam)
                    x2 = solve_ridge(A, A @ x1, lam)
                elif operator == "pca_ls":
                    x1 = solve_pca_ls(A, y, mu, basis)
                    x2 = solve_pca_ls(A, A @ x1, mu, basis)
                elif operator == "pca_nnls":
                    x1 = solve_pca_nnls(A, y, mu, basis)
                    x2 = solve_pca_nnls(A, A @ x1, mu, basis)
                elif operator == "pca_ridge_dd_raw":
                    x1 = predict_dd(y, mu, basis, scaler, model)
                    x2 = predict_dd(A @ x1, mu, basis, scaler, model)
                elif operator == "pca_ridge_dd_shape":
                    x1 = predict_dd_shape(y, mu, basis, scaler_shape, model_shape)
                    x2 = predict_dd_shape(A @ x1, mu, basis, scaler_shape, model_shape)
                else:
                    raise ValueError(operator)
                cycle = cycle_values(A, x1, x2, y)
                p1 = pc.peak_normalize(x1)
                p2 = pc.peak_normalize(x2)
                rows.append({
                    "run": run, "wavelength_nm": float(wavelength), "operator": operator,
                    "T_ms": float(data["T_ms"][index]), "gain": data["gain_label"][index],
                    "cycle_x": cycle["cycle_x"], "cycle_y": cycle["cycle_y"],
                    "fidelity": cycle["fidelity"], "scale_ratio_y1": cycle["scale_ratio_y1"],
                    "peak_shift_x1_nm": float(wavelengths[int(np.argmax(p1))] - wavelength),
                })
    frame = pd.DataFrame(rows)
    frame.to_csv(out / "mono_idempotency_per_point.csv", index=False)
    summary = (
        frame.groupby("operator", as_index=False)
        .agg(
            n=("wavelength_nm", "size"),
            cycle_x_median=("cycle_x", "median"), cycle_x_mean=("cycle_x", "mean"),
            cycle_x_q95=("cycle_x", lambda values: float(np.quantile(values, 0.95))),
            cycle_y_median=("cycle_y", "median"), fidelity_median=("fidelity", "median"),
            scale_ratio_y1_median=("scale_ratio_y1", "median"),
            peak_shift_x1_median=("peak_shift_x1_nm", "median"),
        )
    )
    summary.to_csv(out / "mono_idempotency_summary.csv", index=False)
    by_run = (
        frame.groupby(["run", "operator"], as_index=False)
        .agg(n=("wavelength_nm", "size"), cycle_x_median=("cycle_x", "median"),
             cycle_y_median=("cycle_y", "median"), fidelity_median=("fidelity", "median"))
    )
    by_run.to_csv(out / "mono_idempotency_by_run.csv", index=False)
    pd.DataFrame([
        {"operator": "pinv", "class": "exact linear", "uses_A": True},
        {"operator": "ridge_1e-4", "class": "regularized linear", "uses_A": True},
        {"operator": "ridge_1e-3", "class": "regularized linear", "uses_A": True},
        {"operator": "ridge_1e-2", "class": "regularized linear", "uses_A": True},
        {"operator": "pca_ls", "class": "physical prior", "uses_A": True},
        {"operator": "pca_nnls", "class": "constrained prior", "uses_A": True},
        {"operator": "pca_ridge_dd_raw", "class": "data-driven raw y", "uses_A": False},
        {"operator": "pca_ridge_dd_shape", "class": "data-driven shape y", "uses_A": False},
    ]).to_csv(out / "operator_definitions.csv", index=False)

    fig, axis = plt.subplots(figsize=(10.5, 5.0))
    values = [frame[frame["operator"] == operator]["cycle_x"].to_numpy(dtype=float) for operator in IDEM_OPERATORS]
    axis.boxplot(values, tick_labels=IDEM_OPERATORS, showfliers=False)
    axis.set_yscale("log")
    axis.set_ylabel("cycle_x")
    axis.set_title("Mono: cycle consistency by operator")
    axis.tick_params(axis="x", rotation=25)
    axis.grid(axis="y", alpha=0.25, which="both")
    fig.tight_layout()
    fig.savefig(out / "fig_mono_cycle_by_operator.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(1, 3, figsize=(15.0, 4.2), sharey=True)
    for axis, run in zip(axes, mono.RUNS):
        subset = frame[(frame["run"] == run) & (frame["operator"] == "pca_ridge_dd_shape")]
        axis.plot(subset["wavelength_nm"], subset["cycle_x"], color="#1f77b4", marker="o", ms=2)
        axis.set_title(run)
        axis.set_xlabel("wavelength (nm)")
        axis.set_ylabel("cycle_x")
        axis.grid(alpha=0.25)
    fig.suptitle("Mono: pca_ridge_dd_shape cycle vs wavelength")
    fig.tight_layout()
    fig.savefig(out / "fig_mono_cycle_vs_wavelength.png", dpi=170)
    plt.close(fig)

    report = [
        "# Mono idempotency with 89-pair prior",
        "",
        "Status: exploratory. Cycle consistency is not accuracy.",
        "",
        "- Prior PCA/Ridge fitted on 89 pairs (G0 10 + E4 68 + sunlight 11).",
        "- Mono runs R1/R2/R3, 10 nm, 12 non-NIR channels.",
        "",
        "## Summary",
        "",
        "```text",
        summary.to_string(index=False),
        "```",
    ]
    (out / "README.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print("mono idempotency 89 done")


def vector_metrics(y: np.ndarray, yhat: np.ndarray) -> dict[str, float]:
    rel = float(np.linalg.norm(yhat - y) / max(np.linalg.norm(y), EPS))
    denominator = float(np.linalg.norm(yhat) * np.linalg.norm(y))
    if denominator <= EPS:
        return {"rel_l2": rel, "cosine": float("nan"), "sam_deg": float("nan")}
    cosine = float(np.clip(np.dot(yhat, y) / denominator, -1.0, 1.0))
    return {"rel_l2": rel, "cosine": cosine, "sam_deg": float(np.degrees(np.arccos(cosine)))}


def fit_scale(y: np.ndarray, predicted: np.ndarray) -> float:
    denominator = float(np.dot(predicted, predicted))
    if denominator <= EPS:
        return float("nan")
    return float(np.dot(y, predicted) / denominator)


def stage_acheck() -> None:
    pairs = pc.load_pairs()
    sensor = pc.sensor_matrix(pairs)
    truth = pc.truth_matrix(pairs, pc.GRID)
    out = OUT / "eval_A_check_89"
    per_sample_frames = []
    residual_frames = []
    for variant in A_VARIANTS:
        _, A_full = pc.load_A(variant)
        rows = []
        residuals = []
        for index, pair in enumerate(pairs):
            y_full = sensor[index]
            y12 = y_full[NON_NIR]
            x = truth[index]
            pred_full = A_full @ x
            pred12 = pred_full[NON_NIR]
            scale = fit_scale(y12, pred12)
            yhat12 = scale * pred12
            yhat_full = scale * pred_full
            no_nir = vector_metrics(y12, yhat12)
            all_channels = vector_metrics(y_full, yhat_full)
            mask475 = pc.GRID >= 475.0
            pred_trunc = A_full[:, mask475] @ x[mask475]
            scale_trunc = fit_scale(y12, pred_trunc[NON_NIR])
            trunc = vector_metrics(y12, scale_trunc * pred_trunc[NON_NIR])
            pred_total = float(np.sum(pred_full))
            shortwave = float(np.sum(A_full[:, pc.GRID < 475.0] @ x[pc.GRID < 475.0]))
            rows.append({
                "pair_index": pair["pair_index"], "pair_id": pair["pair_id"],
                "dataset": pair["dataset"], "batch": pair["batch"], "label": pair["label"],
                "a_variant": variant, "T_ms": float(pair["tcs"]["T_ms"]),
                "gain": pair["tcs"]["gain"], "sat": int(pair["tcs"]["sat"]),
                "frame_sat": int(pair["tcs"]["frame_sat"]),
                "scale_no_nir": scale, "scale_trunc475": scale_trunc,
                "rel_l2_no_nir": no_nir["rel_l2"], "cosine_no_nir": no_nir["cosine"],
                "sam_no_nir_deg": no_nir["sam_deg"], "rel_l2_all13": all_channels["rel_l2"],
                "cosine_all13": all_channels["cosine"], "sam_all13_deg": all_channels["sam_deg"],
                "rel_l2_trunc475": trunc["rel_l2"],
                "shortwave_pred_fraction": shortwave / pred_total if abs(pred_total) > EPS else float("nan"),
            })
            residuals.append(np.abs(yhat_full - y_full) / np.maximum(np.abs(y_full), EPS))
        per_sample_frames.append(pd.DataFrame(rows))
        residuals = np.asarray(residuals)
        for row_index, row in enumerate(rows):
            for channel_index, channel in enumerate(CHANNELS):
                residual_frames.append({
                    "pair_index": row["pair_index"], "pair_id": row["pair_id"],
                    "dataset": row["dataset"], "batch": row["batch"],
                    "a_variant": variant, "channel": channel,
                    "relative_residual": float(residuals[row_index, channel_index]),
                })
    per_sample = pd.concat(per_sample_frames, ignore_index=True)
    per_channel = pd.DataFrame(residual_frames)
    per_sample.to_csv(out / "A_check_per_sample.csv", index=False)
    per_channel.to_csv(out / "A_check_per_channel.csv", index=False)

    channel_summary = (
        per_channel.groupby(["a_variant", "channel"], as_index=False)
        .agg(n=("relative_residual", "size"),
             median_relative_residual=("relative_residual", "median"),
             mean_relative_residual=("relative_residual", "mean"))
    )
    channel_summary.to_csv(out / "A_check_per_channel_summary.csv", index=False)
    batch_summary = (
        per_sample.groupby(["a_variant", "dataset", "batch"], as_index=False)
        .agg(n=("pair_index", "size"),
             rel_l2_no_nir_median=("rel_l2_no_nir", "median"),
             rel_l2_no_nir_mean=("rel_l2_no_nir", "mean"),
             cosine_no_nir_median=("cosine_no_nir", "median"),
             sam_no_nir_median=("sam_no_nir_deg", "median"),
             rel_l2_all13_median=("rel_l2_all13", "median"))
    )
    batch_summary.to_csv(out / "A_check_per_batch.csv", index=False)
    variant_summary = (
        per_sample.groupby("a_variant", as_index=False)
        .agg(n=("pair_index", "size"),
             rel_l2_no_nir_median=("rel_l2_no_nir", "median"),
             rel_l2_no_nir_mean=("rel_l2_no_nir", "mean"),
             cosine_no_nir_median=("cosine_no_nir", "median"),
             sam_no_nir_median=("sam_no_nir_deg", "median"),
             rel_l2_all13_median=("rel_l2_all13", "median"),
             rel_l2_trunc475_median=("rel_l2_trunc475", "median"))
    )
    variant_summary.to_csv(out / "A_variants_summary.csv", index=False)

    null_rows = []
    rng = np.random.default_rng(20261120)
    for variant in A_VARIANTS:
        _, A_full = pc.load_A(variant)
        A12 = A_full[NON_NIR]
        for perm_index in range(100):
            order = rng.permutation(len(pairs))
            values = []
            for index in range(len(pairs)):
                predicted = A12 @ truth[order[index]]
                y12 = sensor[index][NON_NIR]
                scale = fit_scale(y12, predicted)
                values.append(vector_metrics(y12, scale * predicted)["rel_l2"])
            values = np.asarray(values)
            null_rows.append({
                "a_variant": variant, "permutation": perm_index,
                "rel_l2_no_nir_mean": float(np.mean(values)),
                "rel_l2_no_nir_median": float(np.median(values)),
                "rel_l2_no_nir_q05": float(np.quantile(values, 0.05)),
                "rel_l2_no_nir_q95": float(np.quantile(values, 0.95)),
            })
    pd.DataFrame(null_rows).to_csv(out / "A_check_null_shuffle.csv", index=False)

    for variant in A_VARIANTS:
        subset = per_channel[per_channel["a_variant"] == variant]
        matrix = np.zeros((len(pairs), len(CHANNELS)))
        for index, pair in enumerate(pairs):
            row = subset[subset["pair_index"] == pair["pair_index"]]
            matrix[index] = row.set_index("channel").loc[CHANNELS, "relative_residual"].to_numpy(dtype=float)
        fig, axis = plt.subplots(figsize=(10.5, 9.0))
        image = axis.imshow(np.clip(matrix, 0.0, 2.0), aspect="auto", cmap="magma", vmin=0.0, vmax=2.0)
        axis.set_xticks(range(len(CHANNELS)))
        axis.set_xticklabels(CHANNELS, rotation=45, fontsize=8)
        axis.set_yticks(np.arange(0, len(pairs), 5))
        axis.set_yticklabels([f"{pairs[i]['dataset']}:{pairs[i]['tcs_id']:05d}" for i in range(0, len(pairs), 5)], fontsize=6)
        axis.set_ylabel("pair")
        axis.set_title(f"{variant}: per-channel relative residual")
        fig.colorbar(image, ax=axis, label="relative residual (clip 2)")
        fig.tight_layout()
        fig.savefig(out / f"fig_A_residual_heatmap_{variant}.png", dpi=170)
        plt.close(fig)

    fig, axis = plt.subplots(figsize=(13.0, 5.2))
    values = [per_channel[per_channel["channel"] == channel]["relative_residual"].to_numpy(dtype=float) for channel in CHANNELS]
    axis.boxplot(values, tick_labels=CHANNELS, showfliers=False)
    axis.tick_params(axis="x", rotation=60, labelsize=7)
    axis.set_ylabel("relative residual")
    axis.set_title("A forward check: per-channel residual (R1/R2/R3 pooled)")
    axis.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(out / "fig_A_per_channel.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(1, 3, figsize=(15.0, 4.5))
    for axis, variant in zip(axes, A_VARIANTS):
        subset = batch_summary[batch_summary["a_variant"] == variant]
        axis.plot(range(len(subset)), subset["rel_l2_no_nir_median"], marker="o", color="#1f77b4")
        axis.set_xticks(range(len(subset)))
        axis.set_xticklabels([f"{row.batch}" for row in subset.itertuples()], rotation=45, ha="right", fontsize=7)
        axis.set_ylabel("median relative L2")
        axis.set_title(variant)
        axis.grid(alpha=0.25)
    fig.suptitle("A forward check by batch")
    fig.tight_layout()
    fig.savefig(out / "fig_A_by_batch.png", dpi=170)
    plt.close(fig)

    report = [
        "# A forward check: 89 pairs",
        "",
        "Status: A shape check only; no absolute SPD claim.",
        "",
        "- 89 pairs = G0 10 + E4 68 + sunlight 11.",
        "- Per-sample scale fitted on 12 non-NIR channels.",
        "- A variants R1/R2/R3; null shuffle 100 permutations.",
        "",
        "## Variant summary",
        "",
        "```text",
        variant_summary.to_string(index=False),
        "```",
    ]
    (out / "README.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print("A check 89 done")


def stage_compare() -> None:
    pairs = pc.load_pairs()
    train79 = pc.train_pairs(pairs)
    old68 = [pair for pair in train79 if pair["dataset"] == "E4_20261104"]
    sun11 = [pair for pair in train79 if pair["dataset"] == pc.SUN_DATASET]
    truth_old = pc.truth_matrix(old68, pc.GRID1)
    truth_all = pc.truth_matrix(train79, pc.GRID1)
    pca_old = PCA(n_components=K, svd_solver="full").fit(truth_old)
    pca_new = PCA(n_components=K, svd_solver="full").fit(truth_all)
    old_components = sign_fix(pca_old.components_)
    new_components = sign_fix(pca_new.components_)
    out = OUT / "eval_basis_comparison"

    ev_rows = []
    old_ev = pca_old.explained_variance_ratio_
    new_ev = pca_new.explained_variance_ratio_
    old_cum = np.cumsum(old_ev)
    new_cum = np.cumsum(new_ev)
    for index in range(K):
        ev_rows.append({
            "k": index + 1,
            "ev_old68": float(old_ev[index]), "ev_new79": float(new_ev[index]),
            "cumulative_old68": float(old_cum[index]), "cumulative_new79": float(new_cum[index]),
        })
    save_csv(out / "pca_ev_old68_vs_new79.csv", ev_rows)

    cosines = np.linalg.svd(old_components @ new_components.T, compute_uv=False)
    angle_rows = []
    for index, cosine in enumerate(cosines, start=1):
        angle_rows.append({
            "order": index, "cosine": float(cosine),
            "angle_deg": float(np.degrees(np.arccos(np.clip(cosine, -1.0, 1.0)))),
        })
    save_csv(out / "principal_angles.csv", angle_rows)

    corr = np.corrcoef(old_components, new_components)[:K, K:]
    corr_rows = []
    for old_index in range(K):
        row = {"old_component": f"PC{old_index + 1}"}
        row.update({f"new_PC{new_index + 1}": float(corr[old_index, new_index]) for new_index in range(K)})
        corr_rows.append(row)
    save_csv(out / "component_correlations.csv", corr_rows)

    old_scores = pca_old.transform(truth_all)
    old_fit = pca_old.inverse_transform(old_scores)
    old_residual_rows = []
    old_coeff_rows = []
    for pair, truth_row, fit_row, scores in zip(train79, truth_all, old_fit, old_scores):
        old_residual_rows.append({
            "pair_id": pair["pair_id"], "dataset": pair["dataset"], "batch": pair["batch"],
            "rel_l2_old68_basis": pc.rel_l2(fit_row, truth_row),
            "sam_deg_old68_basis": pc.sam_deg(fit_row, truth_row),
        })
        row = {"pair_id": pair["pair_id"], "dataset": pair["dataset"], "batch": pair["batch"]}
        row.update({f"PC{index + 1}": float(scores[index]) for index in range(K)})
        old_coeff_rows.append(row)
    save_csv(out / "projection_old68_basis.csv", old_residual_rows)
    save_csv(out / "coefficients_old68_basis.csv", old_coeff_rows)

    residual_frame = pd.DataFrame(old_residual_rows)
    residual_summary = (
        residual_frame.groupby("dataset", as_index=False)
        .agg(
            n=("pair_id", "size"),
            rel_l2_median=("rel_l2_old68_basis", "median"),
            rel_l2_max=("rel_l2_old68_basis", "max"),
            sam_deg_median=("sam_deg_old68_basis", "median"),
        )
    )
    residual_summary.to_csv(out / "projection_old68_summary.csv", index=False)

    coeff_frame = pd.DataFrame(old_coeff_rows)
    old_coeff_stats = []
    for dataset, group in coeff_frame.groupby("dataset"):
        for index in range(K):
            values = group[f"PC{index + 1}"].to_numpy(dtype=float)
            old_coeff_stats.append({
                "basis": "old68", "dataset": dataset, "component": f"PC{index + 1}", "n": len(values),
                "mean": float(np.mean(values)), "std": float(np.std(values, ddof=1)),
                "min": float(np.min(values)), "q05": float(np.quantile(values, 0.05)),
                "median": float(np.median(values)), "q95": float(np.quantile(values, 0.95)),
                "max": float(np.max(values)), "abs_max": float(np.max(np.abs(values))),
            })
    save_csv(out / "coefficient_stats_old68_basis.csv", old_coeff_stats)

    mean_rel = pc.rel_l2(pca_new.mean_, pca_old.mean_)
    mean_corr = float(np.corrcoef(pca_new.mean_, pca_old.mean_)[0, 1])
    summary_rows = [{
        "n_old68": len(old68), "n_new79": len(train79),
        "mean_spectrum_rel_l2": mean_rel, "mean_spectrum_correlation": mean_corr,
        "mean_peak_old68_nm": float(pc.GRID1[int(np.argmax(pca_old.mean_))]),
        "mean_peak_new79_nm": float(pc.GRID1[int(np.argmax(pca_new.mean_))]),
        "cumulative_ev_old68_k8": float(old_cum[-1]),
        "cumulative_ev_new79_k8": float(new_cum[-1]),
        "max_principal_angle_deg": float(np.degrees(np.arccos(np.clip(cosines[-1], -1.0, 1.0)))),
    }]
    save_csv(out / "basis_comparison_summary.csv", summary_rows)

    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.3))
    ks = np.arange(1, K + 1)
    axes[0].bar(ks - 0.18, old_ev * 100.0, width=0.36, color="#1f77b4", label="old 68")
    axes[0].bar(ks + 0.18, new_ev * 100.0, width=0.36, color="#d62728", label="new 79")
    axes[0].set_xticks(ks)
    axes[0].set_xlabel("principal component")
    axes[0].set_ylabel("explained variance (%)")
    axes[0].set_title("PCA explained variance")
    axes[0].grid(alpha=0.25, axis="y")
    axes[0].legend(frameon=False, fontsize=8)
    axes[1].plot(ks, old_cum * 100.0, marker="o", color="#1f77b4", label="old 68")
    axes[1].plot(ks, new_cum * 100.0, marker="s", color="#d62728", label="new 79")
    axes[1].set_xticks(ks)
    axes[1].set_xlabel("K")
    axes[1].set_ylabel("cumulative explained variance (%)")
    axes[1].set_title("Cumulative EV")
    axes[1].grid(alpha=0.25)
    axes[1].legend(frameon=False, fontsize=8)
    fig.suptitle("68-only basis vs 68+11 basis")
    fig.tight_layout()
    fig.savefig(out / "fig_pca_ev_old_vs_new.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(8.4, 4.4))
    axis.plot(pc.GRID1, pca_old.mean_, color="#1f77b4", lw=1.7, label="old 68")
    axis.plot(pc.GRID1, pca_new.mean_, color="#d62728", lw=1.4, linestyle="--", label="new 79")
    axis.set_xlim(400, 780)
    axis.set_xlabel("wavelength (nm)")
    axis.set_ylabel("mean (peak-normalized)")
    axis.set_title("Mean spectrum: old vs new")
    axis.grid(alpha=0.25)
    axis.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(out / "fig_mean_old_vs_new.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(2, 2, figsize=(11.0, 6.4), sharex=True)
    for index, axis in enumerate(axes.ravel()):
        axis.plot(pc.GRID1, old_components[index], color="#1f77b4", lw=1.5, label="old 68")
        axis.plot(pc.GRID1, new_components[index], color="#d62728", lw=1.2, linestyle="--", label="new 79")
        axis.set_xlim(400, 780)
        axis.set_title(f"PC{index + 1}", fontsize=9)
        axis.grid(alpha=0.25)
        if index % 2 == 0:
            axis.set_ylabel("loading")
    axes[0, 0].legend(frameon=False, fontsize=7)
    fig.suptitle("First four PCA loadings: old 68 vs new 79")
    fig.tight_layout()
    fig.savefig(out / "fig_pca_loadings_old_vs_new.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(6.6, 5.2))
    colors = {"E4_20261104": "#1f77b4", pc.SUN_DATASET: "#d62728"}
    markers = {"E4_20261104": "o", pc.SUN_DATASET: "^"}
    for dataset, group in coeff_frame.groupby("dataset"):
        axis.scatter(group["PC1"], group["PC2"], s=24, alpha=0.8,
                     color=colors.get(dataset, "#555555"), marker=markers.get(dataset, "o"),
                     label=dataset)
    axis.set_xlabel("PC1 coefficient (old 68 basis)")
    axis.set_ylabel("PC2 coefficient (old 68 basis)")
    axis.set_title("79 spectra projected on old 68 basis")
    axis.grid(alpha=0.25)
    axis.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(out / "fig_coefficients_old_basis_pc1_pc2.png", dpi=170)
    plt.close(fig)

    old_loo_path = ROOT / "src" / "E4" / "processed" / "20261104_E4_pairs_68" / "68pairs_loo" / "summary_68.csv"
    new_loo_path = OUT / "eval_loo_79" / "summary_79.csv"
    if old_loo_path.exists() and new_loo_path.exists():
        old = pd.read_csv(old_loo_path).rename(columns={
            "rel_l2_mean": "old68_rel_l2_mean", "rel_l2_median": "old68_rel_l2_median",
            "sam_deg_mean": "old68_sam_deg_mean", "sam_deg_median": "old68_sam_deg_median",
        })
        new = pd.read_csv(new_loo_path).rename(columns={
            "rel_l2_mean": "new79_rel_l2_mean", "rel_l2_median": "new79_rel_l2_median",
            "sam_deg_mean": "new79_sam_deg_mean", "sam_deg_median": "new79_sam_deg_median",
        })
        merged = old.merge(new, on="method", suffixes=("", "_new"))
        merged["delta_rel_l2_mean"] = merged["new79_rel_l2_mean"] - merged["old68_rel_l2_mean"]
        merged["delta_rel_l2_median"] = merged["new79_rel_l2_median"] - merged["old68_rel_l2_median"]
        merged.to_csv(OUT / "eval_loo_79" / "comparison_to_68.csv", index=False)
        fig, axis = plt.subplots(figsize=(8.8, 4.4))
        x = np.arange(len(merged))
        axis.bar(x - 0.18, merged["old68_rel_l2_mean"], width=0.36, color="#1f77b4", label="old 68-only")
        axis.bar(x + 0.18, merged["new79_rel_l2_mean"], width=0.36, color="#d62728", label="new 79")
        axis.set_xticks(x)
        axis.set_xticklabels(merged["method"], rotation=20)
        axis.set_ylabel("mean relative L2")
        axis.set_title("LOO reconstruction: old 68 vs new 79")
        axis.grid(axis="y", alpha=0.25)
        axis.legend(frameon=False, fontsize=8)
        fig.tight_layout()
        fig.savefig(OUT / "eval_loo_79" / "fig_loo_old_vs_new.png", dpi=170)
        plt.close(fig)

    old_idem = ROOT / "src" / "E4" / "processed" / "20261118_E4_idempotency_78pairs" / "data" / "idempotency_summary.csv"
    new_idem = OUT / "eval_idempotency_89" / "idempotency_summary.csv"
    if old_idem.exists() and new_idem.exists():
        old = pd.read_csv(old_idem).rename(columns={
            "cycle_x_median": "old78_cycle_x_median", "rel_l2_x1_median": "old78_rel_l2_x1_median",
        })
        new = pd.read_csv(new_idem).rename(columns={
            "cycle_x_median": "new89_cycle_x_median", "rel_l2_x1_median": "new89_rel_l2_x1_median",
        })
        merged = old[["a_variant", "operator", "old78_cycle_x_median", "old78_rel_l2_x1_median"]].merge(
            new[["a_variant", "operator", "new89_cycle_x_median", "new89_rel_l2_x1_median"]],
            on=["a_variant", "operator"],
        )
        merged.to_csv(OUT / "eval_idempotency_89" / "comparison_to_78.csv", index=False)

    old_mono = ROOT / "src" / "E4" / "processed" / "20261118_E4_mono_idempotency" / "data" / "mono_idempotency_summary.csv"
    new_mono = OUT / "eval_mono_idempotency_89" / "mono_idempotency_summary.csv"
    if old_mono.exists() and new_mono.exists():
        old = pd.read_csv(old_mono).rename(columns={"cycle_x_median": "old78_cycle_x_median"})
        new = pd.read_csv(new_mono).rename(columns={"cycle_x_median": "new89_cycle_x_median"})
        merged = old[["operator", "old78_cycle_x_median"]].merge(
            new[["operator", "new89_cycle_x_median"]], on="operator"
        )
        merged.to_csv(OUT / "eval_mono_idempotency_89" / "comparison_to_78.csv", index=False)

    old_a = ROOT / "src" / "E2" / "processed" / "20261118_E2_A_check_78pairs" / "data" / "A_variants_summary.csv"
    new_a = OUT / "eval_A_check_89" / "A_variants_summary.csv"
    if old_a.exists() and new_a.exists():
        old = pd.read_csv(old_a).rename(columns={"rel_l2_no_nir_median": "old78_rel_l2_no_nir_median"})
        new = pd.read_csv(new_a).rename(columns={"rel_l2_no_nir_median": "new89_rel_l2_no_nir_median"})
        merged = old[["a_variant", "old78_rel_l2_no_nir_median"]].merge(
            new[["a_variant", "new89_rel_l2_no_nir_median"]], on="a_variant"
        )
        merged.to_csv(OUT / "eval_A_check_89" / "comparison_to_78.csv", index=False)

    report = [
        "# Basis comparison: old 68 vs new 79",
        "",
        "Status: exploratory. Peak-normalized relative shape only.",
        "",
        f"- Mean spectrum rel-L2: {mean_rel:.4f}; correlation: {mean_corr:.6f}.",
        f"- Mean peak: {pc.GRID1[int(np.argmax(pca_old.mean_))]:.0f} -> {pc.GRID1[int(np.argmax(pca_new.mean_))]:.0f} nm.",
        f"- Cumulative EV k=8: {old_cum[-1]:.8f} -> {new_cum[-1]:.8f}.",
        f"- Maximum principal angle: {float(np.degrees(np.arccos(np.clip(cosines[-1], -1.0, 1.0)))):.2f} deg.",
        "",
        "## Projection on old 68 basis",
        "",
        "```text",
        residual_summary.to_string(index=False),
        "```",
        "",
        "## Files",
        "",
        "- `pca_ev_old68_vs_new79.csv`",
        "- `principal_angles.csv`",
        "- `component_correlations.csv`",
        "- `projection_old68_basis.csv` / `projection_old68_summary.csv`",
        "- `coefficients_old68_basis.csv` / `coefficient_stats_old68_basis.csv`",
    ]
    (out / "README.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print("basis comparison done")


def write_manifest() -> None:
    rows = []
    for path in sorted(OUT.rglob("*")):
        if path.is_file() and path.name != "manifest.csv":
            rows.append({
                "path": path.relative_to(OUT).as_posix(),
                "bytes": path.stat().st_size,
            })
    pd.DataFrame(rows).to_csv(OUT / "manifest.csv", index=False)


def write_readme() -> None:
    model_summary = pd.read_csv(OUT / "model" / "training_summary.csv").iloc[0]
    loo = pd.read_csv(OUT / "eval_loo_79" / "summary_79.csv")
    loo_compare = pd.read_csv(OUT / "eval_loo_79" / "comparison_to_68.csv")
    loo_by_dataset = pd.read_csv(OUT / "eval_loo_79" / "summary_by_dataset.csv")
    basis = pd.read_csv(OUT / "eval_basis_comparison" / "basis_comparison_summary.csv").iloc[0]
    old_proj = pd.read_csv(OUT / "eval_basis_comparison" / "projection_old68_summary.csv")
    angles = pd.read_csv(OUT / "eval_basis_comparison" / "principal_angles.csv")
    coeff = pd.read_csv(OUT / "data" / "coefficient_stats.csv")
    k_sweep = pd.read_csv(OUT / "eval_k_selection_79" / "k_sweep.csv")
    idem = pd.read_csv(OUT / "eval_idempotency_89" / "idempotency_summary.csv")
    idem_r1 = idem[idem["a_variant"] == "R1"]
    acheck = pd.read_csv(OUT / "eval_A_check_89" / "A_variants_summary.csv")
    lines = [
        "# E4 68+11 ????????",
        "",
        "????????????????? SPD?Lux ? CCT ???",
        "",
        "## ??",
        "",
        "- ?????E4 68 + ??? 11 = **79 ?**?",
        "- ??????G0 10 + E4 68 + ??? 11 = **89 ?**?",
        "- ??????TCS `S00001`?`S00011` ? HPCS `OHS-154453`?`OHS-154851` ??????",
        "- 11 ??? `sat=0`?`frame_sat=1`???????",
        "- TCS ?????? 2026-11-20 15:41????/VERIFY ? 2026-11-18?????????",
        "",
        "## ??",
        "",
        f"- PCA k=8??? 79 ????? HPCS?400?780 nm?1 nm?",
        f"- ?????? k=8?**{model_summary['cumulative_ev_k8']:.6f}**????? **{model_summary['mean_peak_nm']:.0f} nm**?",
        "- ????PCA + Ridge alpha=0.1?",
        "- ???? OLS/MLP/XGBoost ??????????",
        "- ?????`model/model_params_79.h`????`model/model_79.npz`?",
        "",
        "## ????",
        "",
        "### 1. PCA ??? 68 vs ? 79",
        "",
        f"- ??? rel-L2?**{basis['mean_spectrum_rel_l2']:.4f}**??? **{basis['mean_spectrum_correlation']:.6f}**?",
        f"- ?????{basis['mean_peak_old68_nm']:.0f} ? {basis['mean_peak_new79_nm']:.0f} nm?",
        f"- ?? EV k=8?{basis['cumulative_ev_old68_k8']:.6f} ? {basis['cumulative_ev_new79_k8']:.6f}?",
        f"- ??????**{basis['max_principal_angle_deg']:.2f}?**?",
        "- ? 5 ?????????PC7/PC8 ?????",
        "",
        "| ??? | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
        "| deg | " + " | ".join(f"{value:.2f}" for value in angles["angle_deg"]) + " |",
        "",
        "? 68 ??? 79 ??",
        "",
        "| dataset | n | rel-L2 median | rel-L2 max | SAM median |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in old_proj.itertuples():
        lines.append(
            f"| {row.dataset} | {row.n} | {row.rel_l2_median:.4f} | {row.rel_l2_max:.4f} | {row.sam_deg_median:.2f}? |"
        )
    lines.extend([
        "",
        "### 2. ????",
        "",
        "? 79 ?????? 11 ??? E4 68 ???? PC1/PC2 ??????",
        "",
        "| dataset | PC1 mean | PC2 mean | PC1 absmax | PC2 absmax | PC8 absmax |",
        "|---|---:|---:|---:|---:|---:|",
    ])
    for dataset, group in coeff.groupby("dataset"):
        values = {row.component: row for row in group.itertuples()}
        lines.append(
            f"| {dataset} | {values['PC1'].mean:.2f} | {values['PC2'].mean:.2f} | "
            f"{values['PC1'].abs_max:.2f} | {values['PC2'].abs_max:.2f} | {values['PC8'].abs_max:.2f} |"
        )
    lines.extend([
        "",
        "? 68 ???? 11?rel-L2 ?? **0.188**??? **0.242**?? 68 ????? **0.009**?",
        "????????????????????",
        "",
        "### 3. 79 ? LOO ??",
        "",
        "| method | n | rel-L2 mean | rel-L2 median | SAM mean | SAM median |",
        "|---|---:|---:|---:|---:|---:|",
    ])
    for row in loo.itertuples():
        lines.append(
            f"| {row.method} | {row.n} | {row.rel_l2_mean:.4f} | {row.rel_l2_median:.4f} | "
            f"{row.sam_deg_mean:.2f} | {row.sam_deg_median:.2f} |"
        )
    lines.extend([
        "",
        "?? 68-only LOO ???",
        "",
        "| method | old68 mean | new79 mean | delta mean | old68 median | new79 median | delta median |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ])
    for row in loo_compare.itertuples():
        lines.append(
            f"| {row.method} | {row.old68_rel_l2_mean:.4f} | {row.new79_rel_l2_mean:.4f} | "
            f"{row.delta_rel_l2_mean:+.4f} | {row.old68_rel_l2_median:.4f} | "
            f"{row.new79_rel_l2_median:.4f} | {row.delta_rel_l2_median:+.4f} |"
        )
    lines.extend([
        "",
        "?? 11 ???79 ???? LOO ???????????????????? 68 ???",
        "???????????????",
        "",
        "| dataset | method | n | rel-L2 median | SAM median |",
        "|---|---|---:|---:|---:|",
    ])
    for row in loo_by_dataset.itertuples():
        lines.append(
            f"| {row.dataset} | {row.method} | {row.n} | {row.rel_l2_median:.4f} | {row.sam_deg_median:.2f}? |"
        )
    k8 = k_sweep[k_sweep["k"] == 8].iloc[0]
    lines.extend([
        "",
        "### 4. K ??",
        "",
        f"- K=8 LOO ???????**{k8['loo_rel_l2_mean']:.4f}**?SAM **{k8['loo_sam_mean']:.2f}?**?",
        f"- ?? EV K=8?**{k8['cumulative_ev']:.6f}**?",
        "- LOO ????? K ?????K=30 ???????????????",
        "",
        "### 5. Idempotency 89 ??R1?",
        "",
        "| operator | cycle_x median | rel-L2 x1 median |",
        "|---|---:|---:|",
    ])
    for name in ["pinv", "pca_ls", "pca_nnls", "pca_ridge_dd_raw", "pca_ridge_dd_shape"]:
        row = idem_r1[idem_r1["operator"] == name].iloc[0]
        lines.append(f"| {name} | {row['cycle_x_median']:.3e} | {row['rel_l2_x1_median']:.4f} |")
    lines.extend([
        "",
        "- `pca_nnls` ? rel-L2 ?? 78 ? 0.924 ?? 89 ? 0.732??????????????",
        "- `pca_ridge_dd_shape` ? 0.127 ?? 0.146????? 11 ?????????",
        "- `pca_ls` ????A ????/?????",
        "",
        "### 6. A ???? 89 ?",
        "",
        "| A | n | rel-L2 no-NIR median | SAM no-NIR median |",
        "|---|---:|---:|---:|",
    ])
    for row in acheck.itertuples():
        lines.append(
            f"| {row.a_variant} | {row.n} | {row.rel_l2_no_nir_median:.4f} | {row.sam_no_nir_median:.2f}? |"
        )
    lines.extend([
        "",
        "## ????",
        "",
        "- `eval_pca_basis_79/`?79 ? PCA ??EV??????",
        "- `eval_basis_comparison/`?? 68 vs ? 79 ??????????????",
        "- `eval_k_selection_79/`?K=1?30 ?????",
        "- `eval_loo_79/`?79 ??? LOO?? `comparison_to_68.csv`?",
        "- `eval_idempotency_89/`?89 ? 8 operators?? `comparison_to_78.csv`?",
        "- `eval_mono_idempotency_89/`???? idempotency?",
        "- `eval_A_check_89/`?A ???????????null shuffle?",
        "- `model/`?PCA/Ridge/OLS/MLP/XGBoost ??? C ???",
        "",
        "## Caveats",
        "",
        "- ??? 11 ??????????????????79/89 ?????",
        "- 79 ? LOO ????????????????????",
        "- `frame_sat=1` ?????????????",
        "- A ???????????",
        "- ????????????????? E4 ???",
        "- No commit.",
    ])
    (OUT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", default="all", choices=[
        "all", "pairs", "model", "pca", "k", "loo", "idem", "mono", "acheck", "compare", "docs",
    ])
    args = parser.parse_args()
    ensure_dirs()
    if args.stage in ("all", "pairs"):
        stage_pairs()
    if args.stage in ("all", "model"):
        stage_model()
    if args.stage in ("all", "pca"):
        stage_pca()
    if args.stage in ("all", "k"):
        stage_k()
    if args.stage in ("all", "loo"):
        stage_loo()
    if args.stage in ("all", "idem"):
        stage_idem()
    if args.stage in ("all", "mono"):
        stage_mono()
    if args.stage in ("all", "acheck"):
        stage_acheck()
    if args.stage in ("all", "compare"):
        stage_compare()
    if args.stage in ("all", "docs"):
        if not (OUT / "README.md").exists():
            write_readme()
        write_manifest()
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
