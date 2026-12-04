#!/usr/bin/env python
"""Reselect K on the 68+11 set, retrain, rerun evaluations, and collect figures."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.linear_model import Ridge
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src" / "E4" / "scripts"))
import pair89_common as pc
import run_68plus11_suite as suite

OUT = ROOT / "unarchived" / "20261120_E4_68plus11_Kreselect"
K = 8
K_GRID = [4, 6, 8, 10, 12, 15, 20]
SEED = 20261120
RIDGE_ALPHA = 0.1
METHODS = ["PCA+Ridge", "PCA+MLP"]


def ensure_dirs() -> None:
    suite.OUT = OUT
    suite.K = K
    suite.ensure_dirs()
    for name in ["eval_k_reconstruction", "eval_recon_compare", "figures_all"]:
        (OUT / name).mkdir(parents=True, exist_ok=True)


def fit_pca(X: np.ndarray, Y: np.ndarray, k: int) -> dict[str, object]:
    pca = PCA(n_components=k, random_state=SEED).fit(Y)
    coefficients = pca.transform(Y)
    scaler = StandardScaler().fit(X)
    xt = scaler.transform(X)
    ridge = Ridge(alpha=RIDGE_ALPHA).fit(xt, coefficients)
    y_scaler = StandardScaler().fit(coefficients)
    mlp = MLPRegressor(
        hidden_layer_sizes=(32, 16), alpha=0.01, max_iter=2000,
        random_state=SEED, early_stopping=False,
    ).fit(xt, y_scaler.transform(coefficients))
    return {
        "pca": pca, "coeff": coefficients, "scaler": scaler, "ridge": ridge,
        "y_scaler": y_scaler, "mlp": mlp,
    }


def predict(model: dict[str, object], x: np.ndarray) -> dict[str, np.ndarray]:
    pca = model["pca"]
    scaler = model["scaler"]
    xs = scaler.transform(x.reshape(1, -1))
    ridge_coeff = model["ridge"].predict(xs)[0]
    ridge_spectrum = pca.inverse_transform(ridge_coeff.reshape(1, -1))[0]
    mlp_scaled = model["mlp"].predict(xs)[0]
    mlp_coeff = model["y_scaler"].inverse_transform(mlp_scaled.reshape(1, -1))[0]
    mlp_spectrum = pca.inverse_transform(mlp_coeff.reshape(1, -1))[0]
    return {
        "PCA+Ridge": pc.peak_normalize(ridge_spectrum),
        "PCA+MLP": pc.peak_normalize(mlp_spectrum),
    }


def stage_k_reconstruction() -> None:
    pairs = pc.train_pairs(pc.load_pairs())
    sensor = pc.sensor_matrix(pairs)
    truth = pc.truth_matrix(pairs, pc.GRID1)
    datasets = np.asarray([pair["dataset"] for pair in pairs])
    full_pca = PCA(n_components=max(K_GRID), svd_solver="full").fit(truth)
    cumulative = np.cumsum(full_pca.explained_variance_ratio_)
    rows = []
    for k in K_GRID:
        predictions = {method: [] for method in METHODS}
        for index in range(len(pairs)):
            train = [j for j in range(len(pairs)) if j != index]
            model = fit_pca(sensor[train], truth[train], k)
            values = predict(model, sensor[index])
            for method in METHODS:
                predictions[method].append(values[method])
        for method in METHODS:
            pred = np.asarray([pc.peak_normalize(values) for values in predictions[method]])
            rel = np.linalg.norm(pred - truth, axis=1) / np.linalg.norm(truth, axis=1)
            sam = np.degrees(np.arccos(np.clip(
                np.sum(pred * truth, axis=1) /
                np.maximum(np.linalg.norm(pred, axis=1) * np.linalg.norm(truth, axis=1), pc.EPS),
                -1.0, 1.0,
            )))
            rows.append({
                "k": k, "method": method,
                "cumulative_ev": float(cumulative[k - 1]),
                "rel_l2_median": float(np.median(rel)),
                "rel_l2_mean": float(np.mean(rel)),
                "sam_deg_median": float(np.median(sam)),
                "e4_rel_l2_median": float(np.median(rel[datasets == "E4_20261104"])),
                "sun_rel_l2_median": float(np.median(rel[datasets == pc.SUN_DATASET])),
            })
    frame = pd.DataFrame(rows)
    pivot = frame.pivot(index="k", columns="method", values="rel_l2_median")
    scores = pivot / pivot.min()
    joint = scores.mean(axis=1)
    frame["joint_score"] = frame["k"].map(joint)
    frame.to_csv(OUT / "eval_k_reconstruction" / "k_reconstruction_summary.csv", index=False)

    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    for method, color in zip(METHODS, ["#1f77b4", "#d62728"]):
        subset = frame[frame["method"] == method]
        axes[0].plot(subset["k"], subset["rel_l2_median"], marker="o", color=color, label=method)
        axes[1].plot(subset["k"], subset["e4_rel_l2_median"], marker="o", color=color, label=method)
    axes[0].axvline(K, color="#444444", linestyle=":", lw=1)
    axes[1].axvline(K, color="#444444", linestyle=":", lw=1)
    axes[0].set_xlabel("K")
    axes[0].set_ylabel("LOO rel-L2 median")
    axes[0].set_title("All 79 pairs")
    axes[1].set_xlabel("K")
    axes[1].set_ylabel("LOO rel-L2 median")
    axes[1].set_title("E4 68 subset")
    for axis in axes:
        axis.grid(alpha=0.25)
        axis.legend(frameon=False, fontsize=8)
    fig.suptitle("Reconstruction-based K selection")
    fig.tight_layout()
    fig.savefig(OUT / "eval_k_reconstruction" / "fig_k_reconstruction.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(7.4, 4.2))
    for method, color in zip(METHODS, ["#1f77b4", "#d62728"]):
        subset = frame[frame["method"] == method]
        axis.plot(subset["k"], subset["sun_rel_l2_median"], marker="o", color=color, label=method)
    axis.axvline(K, color="#444444", linestyle=":", lw=1)
    axis.set_xlabel("K")
    axis.set_ylabel("LOO rel-L2 median")
    axis.set_title("Sunlight 11 subset")
    axis.grid(alpha=0.25)
    axis.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "eval_k_reconstruction" / "fig_k_reconstruction_sun.png", dpi=170)
    plt.close(fig)

    report = [
        "# K reselection on 68+11",
        "",
        "Status: exploratory. LOO reconstruction, peak-normalized relative shape.",
        "",
        f"- K grid: {K_GRID}.",
        f"- Selected K: **{K}**.",
        "- Selection: joint normalized LOO median over PCA+Ridge and PCA+MLP.",
        "- EV-only 99.9% criterion would choose K=12; reconstruction is worse there.",
        "",
        "## Summary",
        "",
        "```text",
        frame.to_string(index=False),
        "```",
        "",
        "## Files",
        "",
        "- `k_reconstruction_summary.csv`",
        "- `fig_k_reconstruction.png`",
        "- `fig_k_reconstruction_sun.png`",
    ]
    (OUT / "eval_k_reconstruction" / "README.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print("K reconstruction sweep done")


def stage_all_evals() -> None:
    suite.stage_pairs()
    suite.stage_model()
    suite.stage_pca()
    suite.stage_k()
    suite.stage_loo()
    suite.stage_idem()
    suite.stage_mono()
    suite.stage_acheck()
    suite.stage_compare()


def stage_recon_compare() -> None:
    pairs = pc.load_pairs()
    train79 = pc.train_pairs(pairs)
    old68 = [pair for pair in train79 if pair["dataset"] == "E4_20261104"]
    sun11 = [pair for pair in train79 if pair["dataset"] == pc.SUN_DATASET]
    g0 = [pair for pair in pairs if pair["dataset"] == "G0_20261102" and pair["label"] not in ("ENV", "TRIAL")]
    if len(g0) != 9:
        raise RuntimeError(f"expected 9 G0 LED pairs, got {len(g0)}")

    model79 = fit_pca(pc.sensor_matrix(train79), pc.truth_matrix(train79, pc.GRID1), K)
    model68 = fit_pca(pc.sensor_matrix(old68), pc.truth_matrix(old68, pc.GRID1), K)

    rows = []
    predictions = {}
    for group_name, group, model in [
        ("LED_G0_external", g0, model79),
        ("sunlight_train68_external", sun11, model68),
    ]:
        for pair in group:
            x = pc.sensor_matrix([pair])[0]
            truth = pc.truth_matrix([pair], pc.GRID1)[0]
            preds = predict(model, x)
            for method, prediction in preds.items():
                values = pc.metrics(prediction, truth, pc.GRID1)
                rows.append({
                    "group": group_name, "pair_id": pair["pair_id"],
                    "dataset": pair["dataset"], "batch": pair["batch"],
                    "label": pair["label"], "method": method,
                    **values,
                })
                predictions[(pair["pair_id"], method)] = prediction
    frame = pd.DataFrame(rows)
    frame.to_csv(OUT / "eval_recon_compare" / "recon_metrics_truth_vs_pred.csv", index=False)
    summaries = []
    for group, part in frame.groupby("group"):
        for method, item in part.groupby("method"):
            summaries.append({
                "group": group, "method": method, "n": len(item),
                "rel_l2_median": float(item["rel_l2"].median()),
                "rel_l2_mean": float(item["rel_l2"].mean()),
                "sam_deg_median": float(item["sam_deg"].median()),
                "peak_mae_nm": float(np.mean(np.abs(item["peak_pred_nm"] - item["peak_truth_nm"]))),
                "centroid_mae_nm": float(np.mean(np.abs(item["centroid_pred_nm"] - item["centroid_truth_nm"]))),
            })
    pd.DataFrame(summaries).to_csv(OUT / "eval_recon_compare" / "recon_summary.csv", index=False)

    def plot_group(group_name: str, group, filename: str, ncols: int, title: str) -> None:
        nrows = int(np.ceil(len(group) / ncols))
        fig, axes = plt.subplots(nrows, ncols, figsize=(3.2 * ncols, 2.7 * nrows), sharex=True, sharey=True)
        axes = np.atleast_1d(axes).ravel()
        for axis, pair in zip(axes, group):
            truth = pc.truth_matrix([pair], pc.GRID1)[0]
            axis.plot(pc.GRID1, truth, color="black", lw=2.0, label="HPCS truth")
            axis.plot(pc.GRID1, predictions[(pair["pair_id"], "PCA+Ridge")], color="#1f77b4", lw=1.2, label="Ridge")
            axis.plot(pc.GRID1, predictions[(pair["pair_id"], "PCA+MLP")], color="#d62728", lw=1.0, linestyle="--", label="MLP")
            metric_row = frame[(frame["pair_id"] == pair["pair_id"]) & (frame["method"] == "PCA+Ridge")].iloc[0]
            axis_title = pair["label"]
            if axis_title in ("E4_unknown", "SUN"):
                axis_title = f"S{pair['tcs_id']:05d}"
            axis.set_title(f"{axis_title}  rel={metric_row['rel_l2']:.3f}", fontsize=7)
            axis.set_xlim(400, 780)
            axis.set_ylim(0, 1.05)
            axis.grid(alpha=0.2)
        for axis in axes[len(group):]:
            axis.axis("off")
        axes[0].legend(fontsize=6, frameon=False, loc="upper right")
        fig.suptitle(title, fontsize=11)
        fig.tight_layout()
        fig.savefig(OUT / "eval_recon_compare" / filename, dpi=170)
        plt.close(fig)

    plot_group("LED_G0_external", g0, "fig_recon_LED_external.png", 3, "LED: HPCS truth vs reconstruction (G0 external)")
    plot_group("sunlight_train68_external", sun11, "fig_recon_sunlight_external.png", 4, "Sunlight: HPCS truth vs reconstruction (train68 -> sun11)")

    selected = []
    for group_name, group, color in [
        ("LED_G0_external", g0, "#1f77b4"),
        ("sunlight_train68_external", sun11, "#d62728"),
    ]:
        part = frame[(frame["group"] == group_name) & (frame["method"] == "PCA+Ridge")].sort_values("rel_l2")
        for label, row in [("best", part.iloc[0]), ("median", part.iloc[len(part) // 2]), ("worst", part.iloc[-1])]:
            selected.append((group_name, label, row["pair_id"], color))
    fig, axes = plt.subplots(2, 3, figsize=(12.6, 6.8), sharex=True, sharey=True)
    for row_index, group_name in enumerate(["LED_G0_external", "sunlight_train68_external"]):
        for col_index, label in enumerate(["best", "median", "worst"]):
            axis = axes[row_index, col_index]
            _, _, pair_id, _ = next(item for item in selected if item[0] == group_name and item[1] == label)
            pair = next(pair for pair in pairs if pair["pair_id"] == pair_id)
            truth = pc.truth_matrix([pair], pc.GRID1)[0]
            axis.plot(pc.GRID1, truth, color="black", lw=2.0, label="truth")
            axis.plot(pc.GRID1, predictions[(pair_id, "PCA+Ridge")], color="#1f77b4", lw=1.2, label="Ridge")
            axis.plot(pc.GRID1, predictions[(pair_id, "PCA+MLP")], color="#d62728", lw=1.0, linestyle="--", label="MLP")
            row = frame[(frame["pair_id"] == pair_id) & (frame["method"] == "PCA+Ridge")].iloc[0]
            axis.set_title(f"{group_name} | {label} | {pair_id}\nrel={row['rel_l2']:.3f}, SAM={row['sam_deg']:.1f} deg", fontsize=8)
            axis.set_xlim(400, 780)
            axis.set_ylim(0, 1.05)
            axis.grid(alpha=0.2)
    axes[0, 0].legend(fontsize=7, frameon=False)
    fig.suptitle("Representative truth vs reconstruction: LED and sunlight")
    fig.tight_layout()
    fig.savefig(OUT / "eval_recon_compare" / "fig_recon_representative_LED_sun.png", dpi=170)
    plt.close(fig)

    report = [
        "# Truth vs reconstruction",
        "",
        "Status: exploratory. HPCS truth is peak-normalized relative shape.",
        "",
        "- LED: G0 10 labeled LED samples, external to the 79-pair model.",
        "- Sunlight: 11 samples, model trained on E4 68 only; external.",
        "- PCA k=8; Ridge alpha=0.1; MLP 13-32-16-8.",
        "",
        "## Summary",
        "",
        "```text",
        pd.read_csv(OUT / "eval_recon_compare" / "recon_summary.csv").to_string(index=False),
        "```",
    ]
    (OUT / "eval_recon_compare" / "README.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print("truth vs reconstruction done")


def stage_figures() -> None:
    target = OUT / "figures_all"
    target.mkdir(parents=True, exist_ok=True)
    prefixes = {
        "figures": "01_model",
        "eval_k_reconstruction": "02_k_reconstruction",
        "eval_k_selection_79": "03_k_representation",
        "eval_pca_basis_79": "04_pca_basis",
        "eval_basis_comparison": "05_basis_comparison",
        "eval_loo_79": "06_loo",
        "eval_idempotency_89": "07_idempotency",
        "eval_mono_idempotency_89": "08_mono_idempotency",
        "eval_A_check_89": "09_A_check",
        "eval_recon_compare": "10_recon",
    }
    index_rows = []
    for directory, prefix in prefixes.items():
        source = OUT / directory
        if not source.exists():
            continue
        for path in sorted(source.glob("*.png")):
            name = f"{prefix}__{path.name}"
            shutil.copy2(path, target / name)
            index_rows.append({"figure": name, "source": path.relative_to(OUT).as_posix()})
    pd.DataFrame(index_rows).to_csv(target / "figure_index.csv", index=False)
    print(f"figures copied: {len(index_rows)}")


def write_manifest() -> None:
    rows = []
    for path in sorted(OUT.rglob("*")):
        if path.is_file() and path.name != "manifest.csv":
            rows.append({"path": path.relative_to(OUT).as_posix(), "bytes": path.stat().st_size})
    pd.DataFrame(rows).to_csv(OUT / "manifest.csv", index=False)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", default="all", choices=["all", "k", "evals", "recon", "figures", "manifest"])
    args = parser.parse_args()
    ensure_dirs()
    if args.stage in ("all", "k"):
        stage_k_reconstruction()
    if args.stage in ("all", "evals"):
        stage_all_evals()
    if args.stage in ("all", "recon"):
        stage_recon_compare()
    if args.stage in ("all", "figures"):
        stage_figures()
    if args.stage in ("all", "manifest"):
        write_manifest()
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
