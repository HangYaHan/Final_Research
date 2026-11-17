#!/usr/bin/env python
"""Compare PCA reconstruction methods on the 2026-11-04 TCS3448/HPCS pairs."""

from __future__ import annotations

import argparse
import csv
import warnings
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.decomposition import PCA
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from xgboost import XGBRegressor

ROOT = Path(r"D:\Code\Final_Research")
PAIR_ROOT = ROOT / "src" / "E4" / "raw" / "20261104_E4_pairs_68"
DEFAULT_RUN = PAIR_ROOT / "batch1_31" / "tcs"
DEFAULT_REF = PAIR_ROOT / "batch1_31" / "hpcs"
DEFAULT_OUT = ROOT / "src" / "E4" / "processed" / "20261104_E4_pairs_68" / "batch1_31_pca"

GRID = np.arange(400.0, 781.0, 1.0)
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
GAINS = {
    "x0.5": 0.5, "x1": 1.0, "x2": 2.0, "x4": 4.0, "x8": 8.0,
    "x16": 16.0, "x32": 32.0, "x64": 64.0, "x128": 128.0,
    "x256": 256.0, "x512": 512.0, "x1024": 1024.0, "x2048": 2048.0,
}
SEED = 20261104
K = 8
EPS = 1e-12

warnings.filterwarnings("ignore", category=ConvergenceWarning)


def read_tcs(path: Path) -> dict[str, object]:
    with path.open(encoding="utf-8", newline="") as handle:
        row = next(csv.DictReader(handle))
    gain = row["gain"]
    return {
        "id": int(row["sample_id"]),
        "ms": int(row["ms"]),
        "atime": int(row["atime"]),
        "astep": int(row["astep"]),
        "T_ms": float(row["integration_ms"]),
        "gain": gain,
        "gain_value": GAINS[gain],
        "sat": int(row["sat"]),
        "raw": np.asarray([float(row[ch]) for ch in CHANNELS], dtype=float),
    }


def read_ohs(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="gbk", errors="replace")
    points = []
    for line in text.splitlines():
        fields = line.split(",")
        if len(fields) < 2:
            continue
        try:
            wavelength = float(fields[0])
            value = float(fields[1])
        except ValueError:
            continue
        points.append((wavelength, value))
    points.sort()
    values = np.asarray([value for _, value in points], dtype=float)
    wavelengths = np.asarray([wavelength for wavelength, _ in points], dtype=float)
    spectrum = np.interp(GRID, wavelengths, values, left=0.0, right=0.0)
    return {"path": path.name, "spectrum": spectrum}


def peak_normalize(values: np.ndarray) -> np.ndarray:
    values = np.clip(np.asarray(values, dtype=float), 0.0, None)
    peak = float(np.max(values))
    if peak <= EPS:
        return np.zeros_like(values)
    return values / peak


def rel_l2(prediction: np.ndarray, truth: np.ndarray) -> float:
    return float(np.linalg.norm(prediction - truth) / max(np.linalg.norm(truth), EPS))


def sam_deg(prediction: np.ndarray, truth: np.ndarray) -> float:
    denominator = float(np.linalg.norm(prediction) * np.linalg.norm(truth))
    if denominator <= EPS:
        return float("nan")
    cosine = float(np.clip(np.dot(prediction, truth) / denominator, -1.0, 1.0))
    return float(np.degrees(np.arccos(cosine)))


def metrics(prediction: np.ndarray, truth: np.ndarray) -> dict[str, float]:
    prediction = peak_normalize(prediction)
    truth = peak_normalize(truth)
    return {
        "rel_l2": rel_l2(prediction, truth),
        "sam_deg": sam_deg(prediction, truth),
        "peak_truth_nm": float(GRID[int(np.argmax(truth))]),
        "peak_pred_nm": float(GRID[int(np.argmax(prediction))]),
        "centroid_truth_nm": float(np.sum(GRID * truth) / max(np.sum(truth), EPS)),
        "centroid_pred_nm": float(np.sum(GRID * prediction) / max(np.sum(prediction), EPS)),
    }


def fit_predict_fold(
    x_train: np.ndarray,
    spectra_train: np.ndarray,
    x_test: np.ndarray,
) -> dict[str, np.ndarray]:
    pca = PCA(n_components=K, random_state=SEED).fit(spectra_train)
    coefficients = pca.transform(spectra_train)
    x_scaler = StandardScaler().fit(x_train)
    xt = x_scaler.transform(x_train)
    x_test_scaled = x_scaler.transform(x_test.reshape(1, -1))

    models: dict[str, object] = {}
    models["PCA"] = LinearRegression().fit(xt, coefficients)
    models["PCA+Ridge"] = Ridge(alpha=0.1).fit(xt, coefficients)
    models["PCA+MLP"] = MLPRegressor(
        hidden_layer_sizes=(32, 16), alpha=0.01, max_iter=2000,
        random_state=SEED, early_stopping=False,
    ).fit(xt, StandardScaler().fit_transform(coefficients))

    xgb_models = []
    for component in range(K):
        xgb_models.append(
            XGBRegressor(
                n_estimators=100, max_depth=2, learning_rate=0.05,
                subsample=0.8, colsample_bytree=0.8, reg_lambda=1.0,
                n_jobs=1, random_state=SEED, verbosity=0,
            ).fit(xt, coefficients[:, component])
        )
    models["PCA+XGBoost"] = xgb_models

    predictions: dict[str, np.ndarray] = {}
    for name in ["PCA", "PCA+Ridge"]:
        pred_coeff = models[name].predict(x_test_scaled)[0]
        predictions[name] = pca.inverse_transform(pred_coeff.reshape(1, -1))[0]
    coeff_scaler = StandardScaler().fit(coefficients)
    mlp_coeff = models["PCA+MLP"].predict(x_test_scaled)[0]
    mlp_coeff = coeff_scaler.inverse_transform(mlp_coeff.reshape(1, -1))[0]
    predictions["PCA+MLP"] = pca.inverse_transform(mlp_coeff.reshape(1, -1))[0]
    xgb_coeff = np.asarray([model.predict(x_test_scaled)[0] for model in xgb_models])
    predictions["PCA+XGBoost"] = pca.inverse_transform(xgb_coeff.reshape(1, -1))[0]

    return {name: peak_normalize(value) for name, value in predictions.items()}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, default=DEFAULT_RUN)
    parser.add_argument("--ref", type=Path, default=DEFAULT_REF)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    run = args.run.resolve()
    ref = args.ref.resolve()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    tcs_files = sorted(run.glob("S*.CSV"))
    ohs_files = sorted(ref.glob("OHS-*.csv"))
    if len(tcs_files) != 31 or len(ohs_files) != 31:
        raise SystemExit(f"expected 31 TCS and 31 OHS files, got {len(tcs_files)} and {len(ohs_files)}")

    tcs = [read_tcs(path) for path in tcs_files]
    ohs = [read_ohs(path) for path in ohs_files]
    if any(item["sat"] for item in tcs):
        raise SystemExit("saturated TCS sample present; stop")

    truth_raw = np.asarray([item["spectrum"] for item in ohs], dtype=float)
    truth = np.asarray([peak_normalize(item) for item in truth_raw], dtype=float)
    sensor = np.asarray(
        [item["raw"] / (item["gain_value"] * item["T_ms"]) for item in tcs],
        dtype=float,
    )

    with (out / "pairing.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["index", "tcs_file", "tcs_id", "ms", "T_ms", "gain", "sat", "ohs_file"])
        for index, (t, o) in enumerate(zip(tcs, ohs), start=1):
            writer.writerow([index, tcs_files[index - 1].name, t["id"], t["ms"], t["T_ms"], t["gain"], t["sat"], o["path"]])

    with (out / "preprocess.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["index", "tcs_id", *[f"x_{ch}" for ch in CHANNELS], "ohs_peak"])
        for index, (t, o) in enumerate(zip(tcs, ohs), start=1):
            writer.writerow([index, t["id"], *[float(v) for v in sensor[index - 1]], float(np.max(o["spectrum"]))])

    full_pca = PCA(n_components=min(16, len(truth)), random_state=SEED).fit(truth)
    with (out / "pca_variance.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["component", "explained_variance_ratio", "cumulative"])
        cumulative = 0.0
        for index, ratio in enumerate(full_pca.explained_variance_ratio_, start=1):
            cumulative += float(ratio)
            writer.writerow([index, float(ratio), cumulative])

    methods = ["PCA", "PCA+Ridge", "PCA+XGBoost", "PCA+MLP"]
    metric_rows = []
    recon_rows = []
    for test_index in range(len(tcs)):
        train_indices = [i for i in range(len(tcs)) if i != test_index]
        predictions = fit_predict_fold(
            sensor[train_indices], truth[train_indices], sensor[test_index],
        )
        for method in methods:
            prediction = predictions[method]
            row = {"method": method, "sample_id": tcs[test_index]["id"], **metrics(prediction, truth[test_index])}
            metric_rows.append(row)
            for wavelength, pred_value in zip(GRID, prediction):
                recon_rows.append({
                    "sample_id": tcs[test_index]["id"],
                    "method": method,
                    "wavelength_nm": float(wavelength),
                    "reconstruction": float(pred_value),
                })

    with (out / "metrics_pca.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(metric_rows[0].keys()))
        writer.writeheader()
        writer.writerows(metric_rows)

    summary_rows = []
    for method in methods:
        rows = [row for row in metric_rows if row["method"] == method]
        summary_rows.append({
            "method": method,
            "n": len(rows),
            "rel_l2_mean": float(np.mean([row["rel_l2"] for row in rows])),
            "rel_l2_median": float(np.median([row["rel_l2"] for row in rows])),
            "sam_deg_mean": float(np.mean([row["sam_deg"] for row in rows])),
            "sam_deg_median": float(np.median([row["sam_deg"] for row in rows])),
        })
    with (out / "summary.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)

    with (out / "recon_pca.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["sample_id", "method", "wavelength_nm", "reconstruction"])
        for row in recon_rows:
            writer.writerow([row["sample_id"], row["method"], row["wavelength_nm"], row["reconstruction"]])

    figure, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    labels = [row["method"] for row in summary_rows]
    axes[0].bar(labels, [row["rel_l2_mean"] for row in summary_rows], color="#1f77b4")
    axes[0].set_ylabel("mean relative L2")
    axes[0].tick_params(axis="x", rotation=25)
    axes[0].grid(axis="y", alpha=0.25)
    axes[1].bar(labels, [row["sam_deg_mean"] for row in summary_rows], color="#ff7f0e")
    axes[1].set_ylabel("mean SAM (deg)")
    axes[1].tick_params(axis="x", rotation=25)
    axes[1].grid(axis="y", alpha=0.25)
    figure.suptitle("31 paired TCS3448 / HPCS captures: PCA methods")
    figure.tight_layout()
    figure.savefig(out / "fig_metrics.png", dpi=170)
    plt.close(figure)

    report = [
        "# 31 paired TCS3448 / HPCS: PCA reconstruction comparison",
        "",
        "Status: exploratory. Relative spectral shape only; no absolute SPD claim.",
        "",
        "- TCS: `src/E4/raw/20261104_E4_pairs_68/batch1_31/tcs/S00001..S00031.CSV`",
        "- HPCS: `src/E4/raw/20261104_E4_pairs_68/batch1_31/hpcs/OHS-122226..OHS-122757.csv`",
        "- Pairing: file order only; no per-sample wall clock.",
        "- Input: raw counts / (gain 脳 integration_ms).",
        "- Target: peak-normalized HPCS SPD on 400鈥?80 nm, 1 nm.",
        f"- PCA components: k={K}.",
        "- Validation: leave-one-out (no independent source groups available).",
        "",
        "## Summary",
        "",
        "| method | n | rel-L2 mean | rel-L2 median | SAM mean | SAM median |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for row in summary_rows:
        report.append(
            f"| {row['method']} | {row['n']} | {row['rel_l2_mean']:.4f} | "
            f"{row['rel_l2_median']:.4f} | {row['sam_deg_mean']:.2f} | {row['sam_deg_median']:.2f} |"
        )
    report.extend([
        "",
        "## Method definitions",
        "",
        "- PCA: PCA basis on training HPCS + OLS mapping from 13 normalized sensor channels to PCA coefficients.",
        "- PCA+Ridge: same PCA basis + Ridge mapping.",
        "- PCA+XGBoost: same PCA basis + one XGBoost regressor per PCA coefficient.",
        "- PCA+MLP: same PCA basis + sklearn MLPRegressor.",
        "",
        "## Caveats",
        "",
        "- 31 samples are insufficient for a reliable generalization estimate.",
        "- Leave-one-out is not a substitute for physical-source-grouped validation.",
        "- Do not put these numbers in the manuscript as a current result.",
        "",
        "## Files",
        "",
        "- `pairing.csv`, `preprocess.csv`, `pca_variance.csv`",
        "- `metrics_pca.csv`, `summary.csv`, `recon_pca.csv`",
        "- `fig_metrics.png`",
        "",
    ])
    (out / "report.md").write_text("\n".join(report), encoding="utf-8")
    print(f"wrote {out}")
    for row in summary_rows:
        print(f"{row['method']:12s} rel_l2={row['rel_l2_mean']:.4f} SAM={row['sam_deg_mean']:.2f}")


if __name__ == "__main__":
    main()

