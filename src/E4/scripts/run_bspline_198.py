#!/usr/bin/env python
"""Merge 119 new TCS/HPCS pairs with old 79 and compare PCA and B-spline models."""

from __future__ import annotations

import argparse
import csv
import json
import math
import warnings
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BSpline
from scipy.ndimage import gaussian_filter1d
from scipy.stats import spearmanr
from sklearn.decomposition import PCA
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from xgboost import XGBRegressor

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "unarchived" / "20261125_E4_198_bspline"
NEW_TCS_ROOT = ROOT / "unarchived" / "20261125_TCS3448_storage_export" / "DATA"
NEW_HPCS_ROOT = ROOT / "unarchived" / "20261125-00"
G0_PAIRING = ROOT / "src" / "G0" / "processed" / "20261102_pairing.csv"
G0_ROOT = ROOT / "src" / "G0" / "raw" / "20261102_G0_pairing"
E4_PAIRING = ROOT / "src" / "E4" / "processed" / "20261104_E4_pairs_68" / "68pairs_loo" / "pairing_68.csv"
E4_ROOT = ROOT / "src" / "E4" / "raw" / "20261104_E4_pairs_68"
SUN_TCS_ROOT = ROOT / "unarchived" / "20261118_TCS3448_storage_export" / "DATA"
SUN_HPCS_ROOT = ROOT / "unarchived" / "20261120-00"

GRID1 = np.arange(400.0, 781.0, 1.0)
GRID10 = np.arange(400.0, 781.0, 10.0)
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
NON_NIR = [index for index, channel in enumerate(CHANNELS) if channel != "nir"]
GAINS = {
    "x0.5": 0.5, "x1": 1.0, "x2": 2.0, "x4": 4.0, "x8": 8.0,
    "x16": 16.0, "x32": 32.0, "x64": 64.0, "x128": 128.0,
    "x256": 256.0, "x512": 512.0, "x1024": 1024.0, "x2048": 2048.0,
}
K = 8
EPS = 1e-12
SEED = 20261125
RIDGE_ALPHA = 0.1
MLP_ALPHA = 0.01
MLP_SEEDS = [20261125, 20261126, 20261127, 20261128, 20261129]
M_GRID = [8, 12, 16, 20, 24]
LAM1_GRID = [0.0, 1e-4, 1e-3, 1e-2, 1e-1, 1.0]
LAM2_GRID = [1e-4, 1e-3, 1e-2, 1e-1, 1.0, 10.0, 100.0]
SMOOTH_BASIS = 40
ENVELOPE_SIGMA = 15.0
NEW_DATASET = "NEW_20261125"
NEW_BATCH = "new119"
SUN_DATASET = "SUN_20261120"
G0_DATASET = "G0_20261102"
E4_DATASET = "E4_20261104"

warnings.filterwarnings("ignore", category=ConvergenceWarning)
warnings.filterwarnings("ignore", category=RuntimeWarning)


def ensure_dirs() -> None:
    for name in [
        "data", "qc", "eval_loo198", "eval_grouped", "eval_external_g0",
        "eval_bspline", "figures",
    ]:
        (OUT / name).mkdir(parents=True, exist_ok=True)


def read_tcs(path: Path) -> dict[str, object]:
    with path.open(encoding="utf-8", newline="") as handle:
        row = next(csv.DictReader(handle))
    gain = row["gain"]
    return {
        "id": int(row["sample_id"]),
        "ms": int(row["ms"]),
        "T_ms": float(row["integration_ms"]),
        "gain": gain,
        "gain_value": GAINS[gain],
        "sat": int(row["sat"]),
        "frame_sat": int(row.get("frame_sat", 0) or 0),
        "raw": np.asarray([float(row[channel]) for channel in CHANNELS], dtype=float),
    }


def read_hpcs(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="gb18030", errors="replace")
    lines = text.splitlines()
    meta = {"date": "", "time": "", "lux": "", "cct": "", "duv": "", "x": "", "y": "", "ra": ""}
    positions = {"date": 3, "time": 4, "lux": 5, "cct": 7, "duv": 8, "x": 9, "y": 10, "ra": 16}
    for key, index in positions.items():
        if len(lines) > index:
            fields = [item.strip() for item in lines[index].split(",")]
            if len(fields) >= 2:
                meta[key] = fields[1]
    points: list[tuple[float, float]] = []
    for line in lines:
        fields = line.split(",")
        if len(fields) < 2:
            continue
        try:
            wavelength = float(fields[0])
            value = float(fields[1])
        except ValueError:
            continue
        points.append((wavelength, value))
    if not points:
        raise ValueError(f"no HPCS points: {path}")
    points.sort()
    wavelengths = np.asarray([point[0] for point in points], dtype=float)
    values = np.asarray([point[1] for point in points], dtype=float)
    return {"wavelengths": wavelengths, "values": values, "meta": meta}


def hpcs_on_grid(path: Path, grid: np.ndarray = GRID1) -> np.ndarray:
    data = read_hpcs(path)
    return np.interp(grid, data["wavelengths"], data["values"], left=0.0, right=0.0)


def peak_normalize(values: np.ndarray) -> np.ndarray:
    values = np.clip(np.asarray(values, dtype=float), 0.0, None)
    peak = float(np.max(values))
    if peak <= EPS:
        return np.zeros_like(values)
    return values / peak


def rel_l2(prediction: np.ndarray, truth: np.ndarray) -> float:
    return float(np.linalg.norm(prediction - truth) / max(float(np.linalg.norm(truth)), EPS))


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
        "peak_truth_nm": float(GRID1[int(np.argmax(truth))]),
        "peak_pred_nm": float(GRID1[int(np.argmax(prediction))]),
        "centroid_truth_nm": float(np.sum(GRID1 * truth) / max(float(np.sum(truth)), EPS)),
        "centroid_pred_nm": float(np.sum(GRID1 * prediction) / max(float(np.sum(prediction)), EPS)),
    }


def envelope(values: np.ndarray) -> np.ndarray:
    return peak_normalize(gaussian_filter1d(peak_normalize(values), sigma=ENVELOPE_SIGMA, mode="reflect"))


def envelope_metrics(prediction: np.ndarray, truth: np.ndarray) -> dict[str, float]:
    return metrics(envelope(prediction), envelope(truth))


def make_bspline_basis(n_basis: int, grid: np.ndarray = GRID1, degree: int = 3) -> tuple[np.ndarray, np.ndarray]:
    if n_basis < degree + 1:
        raise ValueError("n_basis must exceed degree")
    low = float(grid[0])
    high = float(grid[-1])
    n_interior = n_basis - degree - 1
    interior = np.linspace(low, high, n_interior + 2)[1:-1]
    knots = np.concatenate([np.full(degree + 1, low), interior, np.full(degree + 1, high)])
    design = BSpline.design_matrix(grid, knots, degree, extrapolate=False).toarray()
    return design, knots


def second_difference(n_basis: int) -> np.ndarray:
    if n_basis <= 2:
        return np.zeros((0, n_basis), dtype=float)
    matrix = np.zeros((n_basis - 2, n_basis), dtype=float)
    for index in range(n_basis - 2):
        matrix[index, index:index + 3] = [1.0, -2.0, 1.0]
    return matrix


def fit_spline_coeff(target: np.ndarray, design: np.ndarray, lam: float) -> np.ndarray:
    diff = second_difference(design.shape[1])
    matrix = design.T @ design + lam * (diff.T @ diff)
    rhs = design.T @ np.asarray(target, dtype=float).T
    return np.linalg.solve(matrix, rhs).T


def reconstruct_spline(coefficients: np.ndarray, design: np.ndarray) -> np.ndarray:
    return peak_normalize(np.asarray(coefficients, dtype=float) @ design.T)


def _pair_record(
    dataset: str,
    batch: str,
    label: str,
    tcs_path: Path,
    hpcs_path: Path,
    tcs: dict[str, object] | None = None,
    hpcs: dict[str, object] | None = None,
) -> dict[str, object]:
    tcs = tcs or read_tcs(tcs_path)
    hpcs = hpcs or read_hpcs(hpcs_path)
    meta = hpcs["meta"]
    return {
        "dataset": dataset,
        "batch": batch,
        "label": label,
        "tcs_id": int(tcs["id"]),
        "tcs_path": tcs_path,
        "hpcs_path": hpcs_path,
        "tcs": tcs,
        "hpcs": hpcs,
        "hpcs_date": str(meta["date"]),
        "hpcs_time": str(meta["time"]),
        "E_lx": str(meta["lux"]),
        "CCT": str(meta["cct"]),
        "Duv": str(meta["duv"]),
        "cie_x": str(meta["x"]),
        "cie_y": str(meta["y"]),
        "Ra": str(meta["ra"]),
    }


def load_old_pairs() -> list[dict[str, object]]:
    pairs: list[dict[str, object]] = []
    with G0_PAIRING.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["status"] != "paired":
                continue
            tcs_path = G0_ROOT / "tcs" / row["tcs_file"]
            hpcs_path = G0_ROOT / "hpcs" / row["hpcs_file"]
            pairs.append(_pair_record(G0_DATASET, "G0", row["label"], tcs_path, hpcs_path))
    with E4_PAIRING.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            tcs_path = E4_ROOT / row["tcs_file"]
            hpcs_path = E4_ROOT / row["hpcs_file"]
            pairs.append(_pair_record(E4_DATASET, str(row["batch"]), "E4_unknown", tcs_path, hpcs_path))
    sun_tcs = sorted(SUN_TCS_ROOT.glob("S*.CSV"))
    sun_hpcs = sorted(SUN_HPCS_ROOT.glob("OHS-*.csv"))
    if len(sun_tcs) != 11 or len(sun_hpcs) != 11:
        raise RuntimeError(f"expected 11 sunlight pairs, got {len(sun_tcs)} and {len(sun_hpcs)}")
    for tcs_path, hpcs_path in zip(sun_tcs, sun_hpcs):
        pairs.append(_pair_record(SUN_DATASET, "sunlight_11", "SUN", tcs_path, hpcs_path))
    if len(pairs) != 89:
        raise RuntimeError(f"expected 89 old pairs, got {len(pairs)}")
    return pairs


def load_new_pairs() -> list[dict[str, object]]:
    tcs_paths = sorted(NEW_TCS_ROOT.glob("S*.CSV"))
    hpcs_paths = sorted(NEW_HPCS_ROOT.glob("OHS-*.csv"))
    if len(tcs_paths) != 119 or len(hpcs_paths) != 119:
        raise RuntimeError(f"expected 119 new pairs, got {len(tcs_paths)} and {len(hpcs_paths)}")
    pairs = [
        _pair_record(NEW_DATASET, NEW_BATCH, "NEW_unknown", tcs_path, hpcs_path)
        for tcs_path, hpcs_path in zip(tcs_paths, hpcs_paths)
    ]
    return pairs


def index_pairs(pairs: list[dict[str, object]]) -> list[dict[str, object]]:
    for index, pair in enumerate(pairs, start=1):
        pair["pair_index"] = index
        pair["pair_id"] = f"{pair['dataset']}:{pair['batch']}:{int(pair['tcs_id']):05d}"
    return pairs


def sensor_matrix(pairs: list[dict[str, object]], indices: list[int] | None = None) -> np.ndarray:
    values = np.asarray(
        [pair["tcs"]["raw"] / (pair["tcs"]["gain_value"] * pair["tcs"]["T_ms"]) for pair in pairs],
        dtype=float,
    )
    if indices is not None:
        values = values[:, indices]
    return values


def truth_matrix(pairs: list[dict[str, object]]) -> np.ndarray:
    return np.asarray([peak_normalize(hpcs_on_grid(pair["hpcs_path"])) for pair in pairs], dtype=float)


def write_pairs_csv(pairs: list[dict[str, object]], path: Path) -> None:
    fields = [
        "pair_index", "pair_id", "dataset", "batch", "label", "tcs_id",
        "tcs_rel", "hpcs_rel", "T_ms", "gain", "tcs_ms", "sat", "frame_sat",
        "hpcs_date", "hpcs_time", "E_lx", "CCT", "Duv", "cie_x", "cie_y", "Ra",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for pair in pairs:
            writer.writerow({
                "pair_index": pair["pair_index"],
                "pair_id": pair["pair_id"],
                "dataset": pair["dataset"],
                "batch": pair["batch"],
                "label": pair["label"],
                "tcs_id": pair["tcs_id"],
                "tcs_rel": pair["tcs_path"].relative_to(ROOT).as_posix(),
                "hpcs_rel": pair["hpcs_path"].relative_to(ROOT).as_posix(),
                "T_ms": f"{float(pair['tcs']['T_ms']):.6f}",
                "gain": pair["tcs"]["gain"],
                "tcs_ms": pair["tcs"]["ms"],
                "sat": pair["tcs"]["sat"],
                "frame_sat": pair["tcs"]["frame_sat"],
                "hpcs_date": pair["hpcs_date"],
                "hpcs_time": pair["hpcs_time"],
                "E_lx": pair["E_lx"],
                "CCT": pair["CCT"],
                "Duv": pair["Duv"],
                "cie_x": pair["cie_x"],
                "cie_y": pair["cie_y"],
                "Ra": pair["Ra"],
            })


def time_seconds(value: str) -> float:
    try:
        hour, minute, second = [int(item) for item in value.split(":")]
        return hour * 3600 + minute * 60 + second
    except Exception:
        return float("nan")


def qc_new_pairs(new_pairs: list[dict[str, object]]) -> dict[str, object]:
    lux = np.asarray([float(pair["E_lx"]) for pair in new_pairs], dtype=float)
    cct = np.asarray([float(pair["CCT"]) for pair in new_pairs], dtype=float)
    tcs_ms = np.asarray([int(pair["tcs"]["ms"]) for pair in new_pairs], dtype=float)
    ohs_t = np.asarray([time_seconds(str(pair["hpcs_time"])) for pair in new_pairs], dtype=float)
    total = sensor_matrix(new_pairs).sum(axis=1)
    counts = np.asarray([pair["tcs"]["raw"].max() for pair in new_pairs], dtype=float)
    finite = bool(np.isfinite(lux).all() and np.isfinite(cct).all() and np.isfinite(total).all())
    result = {
        "n_new_pairs": len(new_pairs),
        "finite_metadata": finite,
        "tcs_id_first_last": [int(new_pairs[0]["tcs_id"]), int(new_pairs[-1]["tcs_id"])],
        "tcs_ms_min_max": [float(tcs_ms.min()), float(tcs_ms.max())],
        "tcs_ms_monotonic": bool(np.all(np.diff(tcs_ms) > 0)),
        "ohs_time_monotonic": bool(np.all(np.diff(ohs_t) > 0)),
        "ohs_time_first_last": [str(new_pairs[0]["hpcs_time"]), str(new_pairs[-1]["hpcs_time"])],
        "lux_min_median_max": [float(lux.min()), float(np.median(lux)), float(lux.max())],
        "cct_min_median_max": [float(cct.min()), float(np.median(cct)), float(cct.max())],
        "lux_below_100": int((lux < 100).sum()),
        "lux_below_500": int((lux < 500).sum()),
        "lux_above_30000": int((lux > 30000).sum()),
        "tcs_total_lux_spearman": float(spearmanr(total, lux).statistic),
        "tcs_total_lux_spearman_reversed": float(spearmanr(total, list(reversed(lux))).statistic),
        "max_count": float(counts.max()),
        "max_count_above_60000": int((counts > 60000).sum()),
        "sat_counts": {str(value): int((np.asarray([pair["tcs"]["sat"] for pair in new_pairs]) == value).sum()) for value in [0, 1]},
        "frame_sat_counts": {str(value): int((np.asarray([pair["tcs"]["frame_sat"] for pair in new_pairs]) == value).sum()) for value in [0, 1]},
        "pairing_method": "file_order",
        "timestamp_pairing": False,
    }
    return result


def write_qc(new_pairs: list[dict[str, object]]) -> dict[str, object]:
    qc = qc_new_pairs(new_pairs)
    with (OUT / "qc" / "qc_summary.json").open("w", encoding="utf-8") as handle:
        json.dump(qc, handle, indent=2, ensure_ascii=False)
    with (OUT / "qc" / "low_light.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["pair_id", "E_lx", "CCT", "tcs_ms", "gain", "T_ms", "max_count"])
        for pair in new_pairs:
            if float(pair["E_lx"]) < 100:
                writer.writerow([
                    pair["pair_id"], pair["E_lx"], pair["CCT"], pair["tcs"]["ms"],
                    pair["tcs"]["gain"], pair["tcs"]["T_ms"], float(pair["tcs"]["raw"].max()),
                ])
    with (OUT / "qc" / "pairing_check.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["pair_id", "tcs_id", "tcs_ms", "tcs_total", "ohs_file", "ohs_time", "E_lx", "CCT"])
        for pair, total in zip(new_pairs, sensor_matrix(new_pairs).sum(axis=1)):
            writer.writerow([
                pair["pair_id"], pair["tcs_id"], pair["tcs"]["ms"], float(total),
                pair["hpcs_path"].name, pair["hpcs_time"], pair["E_lx"], pair["CCT"],
            ])
    return qc


def fit_predict_pca(
    train_sensor: np.ndarray,
    train_truth: np.ndarray,
    test_sensor: np.ndarray,
    seeds: list[int],
    include_xgb: bool = True,
) -> dict[str, dict[int, np.ndarray]]:
    usable = min(K, train_truth.shape[0], train_truth.shape[1])
    pca = PCA(n_components=usable, random_state=SEED).fit(train_truth)
    coefficients = pca.transform(train_truth)
    sensor_scaler = StandardScaler().fit(train_sensor)
    x_train = sensor_scaler.transform(train_sensor)
    x_test = sensor_scaler.transform(test_sensor)
    result: dict[str, dict[int, np.ndarray]] = {}

    ols = LinearRegression().fit(x_train, coefficients)
    result["PCA+OLS"] = {0: pca.inverse_transform(ols.predict(x_test))}
    ridge = Ridge(alpha=RIDGE_ALPHA).fit(x_train, coefficients)
    result["PCA+Ridge"] = {0: pca.inverse_transform(ridge.predict(x_test))}

    coefficient_scaler = StandardScaler().fit(coefficients)
    for seed in seeds:
        mlp = MLPRegressor(
            hidden_layer_sizes=(32, 16), alpha=MLP_ALPHA, max_iter=2000,
            random_state=seed, early_stopping=False,
        ).fit(x_train, coefficient_scaler.transform(coefficients))
        mlp_coeff = coefficient_scaler.inverse_transform(mlp.predict(x_test))
        result.setdefault("PCA+MLP", {})[seed] = pca.inverse_transform(mlp_coeff)

    if include_xgb:
        xgb_predictions = []
        for component in range(usable):
            model = XGBRegressor(
                n_estimators=100, max_depth=2, learning_rate=0.05,
                subsample=0.8, colsample_bytree=0.8, reg_lambda=1.0,
                n_jobs=1, random_state=SEED, verbosity=0,
            ).fit(x_train, coefficients[:, component])
            xgb_predictions.append(model.predict(x_test))
        xgb_coeff = np.asarray(xgb_predictions).T
        result["PCA+XGBoost"] = {0: pca.inverse_transform(xgb_coeff)}

    return {name: {seed: peak_normalize(values) for seed, values in seed_map.items()} for name, seed_map in result.items()}


def fit_predict_spline(
    train_sensor: np.ndarray,
    train_coeff: np.ndarray,
    test_sensor: np.ndarray,
    design: np.ndarray,
    seeds: list[int],
    prefix: str,
) -> dict[str, dict[int, np.ndarray]]:
    sensor_scaler = StandardScaler().fit(train_sensor)
    x_train = sensor_scaler.transform(train_sensor)
    x_test = sensor_scaler.transform(test_sensor)
    result: dict[str, dict[int, np.ndarray]] = {}
    ridge = Ridge(alpha=RIDGE_ALPHA).fit(x_train, train_coeff)
    result[f"{prefix}+Ridge"] = {0: reconstruct_spline(ridge.predict(x_test), design)}
    coeff_scaler = StandardScaler().fit(train_coeff)
    for seed in seeds:
        mlp = MLPRegressor(
            hidden_layer_sizes=(32, 16), alpha=MLP_ALPHA, max_iter=2000,
            random_state=seed, early_stopping=False,
        ).fit(x_train, coeff_scaler.transform(train_coeff))
        predicted = coeff_scaler.inverse_transform(mlp.predict(x_test))
        result.setdefault(f"{prefix}+MLP", {})[seed] = reconstruct_spline(predicted, design)
    return result


def prediction_rows(
    protocol: str,
    eval_group: str,
    pairs: list[dict[str, object]],
    predictions: dict[str, dict[int, np.ndarray]],
    truth: np.ndarray,
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for method, seed_map in predictions.items():
        for seed, values in seed_map.items():
            for index, pair in enumerate(pairs):
                raw = metrics(values[index], truth[index])
                env = envelope_metrics(values[index], truth[index])
                rows.append({
                    "protocol": protocol,
                    "eval_group": eval_group,
                    "method": method,
                    "seed": int(seed),
                    "pair_id": pair["pair_id"],
                    "dataset": pair["dataset"],
                    "batch": pair["batch"],
                    "label": pair["label"],
                    "E_lx": pair["E_lx"],
                    "CCT": pair["CCT"],
                    "rel_l2": raw["rel_l2"],
                    "sam_deg": raw["sam_deg"],
                    "env_rel_l2": env["rel_l2"],
                    "env_sam_deg": env["sam_deg"],
                    "peak_truth_nm": raw["peak_truth_nm"],
                    "peak_pred_nm": raw["peak_pred_nm"],
                    "centroid_truth_nm": raw["centroid_truth_nm"],
                    "centroid_pred_nm": raw["centroid_pred_nm"],
                })
    return rows


def write_rows(rows: list[dict[str, object]], path: Path) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def _bootstrap_ci(values: np.ndarray, statistic, n_boot: int = 1000, seed: int = 0) -> tuple[float, float]:
    if len(values) == 0:
        return float("nan"), float("nan")
    rng = np.random.default_rng(seed)
    draws = rng.choice(values, size=(n_boot, len(values)), replace=True)
    estimates = statistic(draws, axis=1)
    return float(np.percentile(estimates, 2.5)), float(np.percentile(estimates, 97.5))


def summarize(rows: list[dict[str, object]], path: Path) -> list[dict[str, object]]:
    groups: dict[tuple[str, str, str], list[dict[str, object]]] = {}
    for row in rows:
        groups.setdefault((row["protocol"], row["eval_group"], row["method"]), []).append(row)
    summary: list[dict[str, object]] = []
    for (protocol, eval_group, method), group_rows in sorted(groups.items()):
        rel = np.asarray([float(row["rel_l2"]) for row in group_rows], dtype=float)
        sam = np.asarray([float(row["sam_deg"]) for row in group_rows], dtype=float)
        env_rel = np.asarray([float(row["env_rel_l2"]) for row in group_rows], dtype=float)
        env_sam = np.asarray([float(row["env_sam_deg"]) for row in group_rows], dtype=float)
        seeds = sorted({int(row["seed"]) for row in group_rows})
        seed_medians = []
        for seed in seeds:
            values = [float(row["rel_l2"]) for row in group_rows if int(row["seed"]) == seed]
            seed_medians.append(float(np.median(values)))
        rel_ci = _bootstrap_ci(rel, np.mean)
        sam_ci = _bootstrap_ci(sam, np.mean)
        summary.append({
            "protocol": protocol,
            "eval_group": eval_group,
            "method": method,
            "n_samples": len({row["pair_id"] for row in group_rows}),
            "n_rows": len(group_rows),
            "n_seeds": len(seeds),
            "rel_l2_mean": float(np.mean(rel)),
            "rel_l2_median": float(np.median(rel)),
            "rel_l2_std": float(np.std(rel)),
            "rel_l2_mean_ci95_low": rel_ci[0],
            "rel_l2_mean_ci95_high": rel_ci[1],
            "sam_deg_mean": float(np.nanmean(sam)),
            "sam_deg_median": float(np.nanmedian(sam)),
            "sam_deg_std": float(np.nanstd(sam)),
            "sam_deg_mean_ci95_low": sam_ci[0],
            "sam_deg_mean_ci95_high": sam_ci[1],
            "env_rel_l2_median": float(np.median(env_rel)),
            "env_sam_deg_median": float(np.nanmedian(env_sam)),
            "seed_median_mean": float(np.mean(seed_medians)),
            "seed_median_std": float(np.std(seed_medians)),
        })
    write_rows(summary, path)
    return summary


def select_bspline_params(old79: list[dict[str, object]]) -> tuple[dict[str, object], list[dict[str, object]]]:
    sensor = sensor_matrix(old79)
    truth = truth_matrix(old79)
    n = len(old79)
    rows: list[dict[str, object]] = []
    best: dict[str, object] | None = None
    for n_basis in M_GRID:
        design, _ = make_bspline_basis(n_basis)
        for lam in LAM1_GRID:
            coefficients = fit_spline_coeff(truth, design, lam)
            values = []
            for index in range(n):
                train = np.arange(n) != index
                scaler = StandardScaler().fit(sensor[train])
                ridge = Ridge(alpha=RIDGE_ALPHA).fit(scaler.transform(sensor[train]), coefficients[train])
                prediction = reconstruct_spline(ridge.predict(scaler.transform(sensor[index:index + 1])), design)[0]
                values.append(rel_l2(prediction, truth[index]))
            median = float(np.median(values))
            mean = float(np.mean(values))
            row = {"model": "B-spline", "n_basis": n_basis, "lambda": lam, "loo_rel_l2_median": median, "loo_rel_l2_mean": mean}
            rows.append(row)
            candidate = {"n_basis": n_basis, "lambda": lam, "loo_rel_l2_median": median, "loo_rel_l2_mean": mean}
            if best is None or (candidate["loo_rel_l2_median"], candidate["n_basis"], candidate["lambda"]) < (
                best["loo_rel_l2_median"], best["n_basis"], best["lambda"]
            ):
                best = candidate
    if best is None:
        raise RuntimeError("no B-spline candidate selected")
    return best, rows


def select_smoothing_lambda(old79: list[dict[str, object]]) -> tuple[dict[str, object], list[dict[str, object]]]:
    sensor = sensor_matrix(old79)
    truth = truth_matrix(old79)
    n = len(old79)
    design, _ = make_bspline_basis(SMOOTH_BASIS)
    rows: list[dict[str, object]] = []
    best: dict[str, object] | None = None
    for lam in LAM2_GRID:
        smoothed = reconstruct_spline(fit_spline_coeff(truth, design, lam), design)
        values = []
        for index in range(n):
            train = np.arange(n) != index
            usable = min(K, train.sum(), smoothed.shape[1])
            pca = PCA(n_components=usable, random_state=SEED).fit(smoothed[train])
            coefficients = pca.transform(smoothed[train])
            scaler = StandardScaler().fit(sensor[train])
            ridge = Ridge(alpha=RIDGE_ALPHA).fit(scaler.transform(sensor[train]), coefficients)
            predicted_coeff = ridge.predict(scaler.transform(sensor[index:index + 1]))
            prediction = pca.inverse_transform(predicted_coeff)[0]
            values.append(rel_l2(peak_normalize(prediction), truth[index]))
        median = float(np.median(values))
        mean = float(np.mean(values))
        row = {"model": "B-spline smoothing + PCA+Ridge", "n_basis": SMOOTH_BASIS, "lambda": lam, "loo_rel_l2_median": median, "loo_rel_l2_mean": mean}
        rows.append(row)
        candidate = {"n_basis": SMOOTH_BASIS, "lambda": lam, "loo_rel_l2_median": median, "loo_rel_l2_mean": mean}
        if best is None or (candidate["loo_rel_l2_median"], candidate["lambda"]) < (best["loo_rel_l2_median"], best["lambda"]):
            best = candidate
    if best is None:
        raise RuntimeError("no smoothing candidate selected")
    return best, rows


def evaluate_loo(
    pairs: list[dict[str, object]],
    sensor: np.ndarray,
    truth: np.ndarray,
    coefficients: np.ndarray,
    smoothed_truth: np.ndarray,
    design: np.ndarray,
    seeds: list[int],
) -> tuple[list[dict[str, object]], dict[str, dict[str, np.ndarray]]]:
    n = len(pairs)
    rows: list[dict[str, object]] = []
    examples: dict[str, dict[str, np.ndarray]] = {}
    example_indices: dict[int, str] = {}
    for dataset in [E4_DATASET, SUN_DATASET, NEW_DATASET]:
        index = next((i for i, pair in enumerate(pairs) if pair["dataset"] == dataset), None)
        if index is not None:
            example_indices[index] = dataset
    for index in range(n):
        train = np.arange(n) != index
        base = fit_predict_pca(sensor[train], truth[train], sensor[index:index + 1], seeds, include_xgb=True)
        spline = fit_predict_spline(sensor[train], coefficients[train], sensor[index:index + 1], design, seeds, "BSpline")
        smooth = fit_predict_pca(sensor[train], smoothed_truth[train], sensor[index:index + 1], seeds, include_xgb=False)
        result = {}
        result.update(base)
        result.update(spline)
        result.update({f"BSplineSmooth+{name}": value for name, value in smooth.items() if name in {"PCA+Ridge", "PCA+MLP"}})
        rows.extend(prediction_rows("LOO198", pairs[index]["dataset"], [pairs[index]], result, truth[index:index + 1]))
        if index in example_indices:
            examples[example_indices[index]] = {
                "truth": truth[index],
                "sensor": sensor[index],
                "predictions": {name: seed_map[sorted(seed_map)[0]][0] for name, seed_map in result.items()},
            }
        if (index + 1) % 10 == 0 or index == n - 1:
            print(f"LOO {index + 1}/{n}", flush=True)
    return rows, examples


def evaluate_grouped(
    pairs: list[dict[str, object]],
    sensor: np.ndarray,
    truth: np.ndarray,
    coefficients: np.ndarray,
    smoothed_truth: np.ndarray,
    design: np.ndarray,
    seeds: list[int],
) -> list[dict[str, object]]:
    groups = ["batch1_31", "batch2_23", "batch3_14", "sunlight_11", NEW_BATCH]
    rows: list[dict[str, object]] = []
    for group in groups:
        test = np.asarray([pair["batch"] == group for pair in pairs])
        train = ~test
        base = fit_predict_pca(sensor[train], truth[train], sensor[test], seeds, include_xgb=True)
        spline = fit_predict_spline(sensor[train], coefficients[train], sensor[test], design, seeds, "BSpline")
        smooth = fit_predict_pca(sensor[train], smoothed_truth[train], sensor[test], seeds, include_xgb=False)
        result = {}
        result.update(base)
        result.update(spline)
        result.update({f"BSplineSmooth+{name}": value for name, value in smooth.items() if name in {"PCA+Ridge", "PCA+MLP"}})
        rows.extend(prediction_rows("grouped_holdout", group, [pair for pair, keep in zip(pairs, test) if keep], result, truth[test]))
        print(f"grouped {group}: train={int(train.sum())} test={int(test.sum())}", flush=True)
    return rows


def evaluate_g0(
    pairs: list[dict[str, object]],
    g0_pairs: list[dict[str, object]],
    sensor: np.ndarray,
    truth: np.ndarray,
    coefficients: np.ndarray,
    smoothed_truth: np.ndarray,
    design: np.ndarray,
    seeds: list[int],
) -> list[dict[str, object]]:
    g0_sensor = sensor_matrix(g0_pairs)
    g0_truth = truth_matrix(g0_pairs)
    base = fit_predict_pca(sensor, truth, g0_sensor, seeds, include_xgb=True)
    spline = fit_predict_spline(sensor, coefficients, g0_sensor, design, seeds, "BSpline")
    smooth = fit_predict_pca(sensor, smoothed_truth, g0_sensor, seeds, include_xgb=False)
    result = {}
    result.update(base)
    result.update(spline)
    result.update({f"BSplineSmooth+{name}": value for name, value in smooth.items() if name in {"PCA+Ridge", "PCA+MLP"}})
    rows = prediction_rows("external_G0", "G0_all", g0_pairs, result, g0_truth)
    led = [pair for pair in g0_pairs if pair["label"] != "ENV"]
    led_indices = [i for i, pair in enumerate(g0_pairs) if pair["label"] != "ENV"]
    led_result = {
        name: {seed: values[led_indices] for seed, values in seed_map.items()}
        for name, seed_map in result.items()
    }
    rows.extend(prediction_rows("external_G0", "G0_LED", led, led_result, g0_truth[led_indices]))
    print(f"external G0: all={len(g0_pairs)} led={len(led)}", flush=True)
    return rows


def plot_outputs(
    summary_loo: list[dict[str, object]],
    summary_grouped: list[dict[str, object]],
    summary_g0: list[dict[str, object]],
    b1_selection: list[dict[str, object]],
    design: np.ndarray,
    selected_b1: dict[str, object],
    loo_rows: list[dict[str, object]],
    examples: dict[str, dict[str, np.ndarray]],
) -> None:
    methods = sorted({row["method"] for row in summary_loo})
    groups = [E4_DATASET, SUN_DATASET, NEW_DATASET]
    fig, axes = plt.subplots(1, 2, figsize=(14, 4.5))
    width = 0.8 / max(len(methods), 1)
    for index, group in enumerate(groups):
        subset = [row for row in summary_loo if row["eval_group"] == group]
        for j, method in enumerate(methods):
            value = next((row["rel_l2_median"] for row in subset if row["method"] == method), np.nan)
            axes[0].bar(index + j * width, value, width=width, label=method if index == 0 else None)
        for j, method in enumerate(methods):
            value = next((row["sam_deg_median"] for row in subset if row["method"] == method), np.nan)
            axes[1].bar(index + j * width, value, width=width)
    axes[0].set_xticks(np.arange(len(groups)) + 0.4 - width / 2)
    axes[0].set_xticklabels(["E4_68", "SUN_11", "NEW_119"])
    axes[0].set_ylabel("median rel-L2")
    axes[0].set_title("LOO198 by dataset")
    axes[1].set_xticks(np.arange(len(groups)) + 0.4 - width / 2)
    axes[1].set_xticklabels(["E4_68", "SUN_11", "NEW_119"])
    axes[1].set_ylabel("median SAM (deg)")
    axes[1].set_title("LOO198 by dataset")
    axes[0].legend(fontsize=6, ncol=2)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_metrics_loo198.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(12, 5))
    grouped_methods = sorted({row["method"] for row in summary_grouped})
    grouped_groups = ["batch1_31", "batch2_23", "batch3_14", "sunlight_11", NEW_BATCH]
    width = 0.8 / max(len(grouped_methods), 1)
    for i, group in enumerate(grouped_groups):
        subset = [row for row in summary_grouped if row["eval_group"] == group]
        for j, method in enumerate(grouped_methods):
            value = next((row["rel_l2_median"] for row in subset if row["method"] == method), np.nan)
            axis.bar(i + j * width, value, width=width, label=method if i == 0 else None)
    axis.set_xticks(np.arange(len(grouped_groups)) + 0.4 - width / 2)
    axis.set_xticklabels(["E4 b1", "E4 b2", "E4 b3", "SUN", "NEW119"], rotation=20)
    axis.set_ylabel("median rel-L2")
    axis.set_title("Grouped holdout")
    axis.legend(fontsize=6, ncol=3)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_metrics_grouped.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(8, 4))
    for i in range(design.shape[1]):
        axis.plot(GRID1, design[:, i], lw=1.0)
    axis.set_xlabel("wavelength (nm)")
    axis.set_ylabel("basis value")
    axis.set_title(f"Selected B-spline basis: m={selected_b1['n_basis']}")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_bspline_basis.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(8, 4))
    for n_basis in sorted({row["n_basis"] for row in b1_selection}):
        subset = [row for row in b1_selection if row["n_basis"] == n_basis]
        axis.plot([row["lambda"] for row in subset], [row["loo_rel_l2_median"] for row in subset], marker="o", label=f"m={n_basis}")
    axis.set_xscale("symlog", linthresh=1e-4)
    axis.set_xlabel("smoothing lambda")
    axis.set_ylabel("old79 LOO median rel-L2")
    axis.set_title("B-spline parameter selection")
    axis.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_bspline_selection.png", dpi=170)
    plt.close(fig)

    if examples:
        fig, axes = plt.subplots(len(examples), 1, figsize=(10, 3.2 * len(examples)), squeeze=False)
        for axis, (name, item) in zip(axes[:, 0], examples.items()):
            axis.plot(GRID1, item["truth"], color="black", lw=1.8, label="HPCS")
            for method in ["PCA+Ridge", "BSpline+Ridge", "BSpline+MLP"]:
                if method in item["predictions"]:
                    axis.plot(GRID1, item["predictions"][method], lw=1.0, label=method)
            axis.set_title(name)
            axis.set_xlabel("wavelength (nm)")
            axis.set_ylabel("relative")
            axis.legend(fontsize=7)
        fig.tight_layout()
        fig.savefig(OUT / "figures" / "fig_recon_examples.png", dpi=170)
        plt.close(fig)

    fig, axis = plt.subplots(figsize=(8, 4))
    for method in ["PCA+Ridge", "BSpline+Ridge"]:
        subset = [row for row in loo_rows if row["eval_group"] == NEW_DATASET and row["method"] == method and int(row["seed"]) == 0]
        if subset:
            axis.scatter([float(row["E_lx"]) for row in subset], [float(row["rel_l2"]) for row in subset], s=10, label=method, alpha=0.7)
    axis.set_xscale("log")
    axis.set_xlabel("HPCS Lux")
    axis.set_ylabel("rel-L2")
    axis.set_title("NEW_119 LOO error vs Lux")
    axis.legend()
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_error_vs_lux.png", dpi=170)
    plt.close(fig)


def write_report(
    qc: dict[str, object],
    selected_b1: dict[str, object],
    selected_b2: dict[str, object],
    summary_loo: list[dict[str, object]],
    summary_grouped: list[dict[str, object]],
    summary_g0: list[dict[str, object]],
) -> None:
    def table(rows: list[dict[str, object]], group: str) -> list[str]:
        selected = [row for row in rows if row["eval_group"] == group]
        lines = ["| method | n | rel-L2 mean | rel-L2 median | SAM median |", "|---|---:|---:|---:|---:|"]
        for row in sorted(selected, key=lambda item: item["rel_l2_median"]):
            lines.append(
                f"| {row['method']} | {row['n_samples']} | {row['rel_l2_mean']:.4f} | "
                f"{row['rel_l2_median']:.4f} | {row['sam_deg_median']:.2f} |"
            )
        return lines

    lines = [
        "# 2026-11-25 E4 198 pairs + B-spline",
        "",
        "Status: exploratory. Relative shape only; no absolute SPD, Lux or CCT conclusion.",
        "",
        "## Data",
        "",
        f"- New pairs: {qc['n_new_pairs']}.",
        f"- Pairing: file order (`pairing_method=file_order`); no timestamp pairing.",
        f"- TCS total vs HPCS Lux Spearman: {qc['tcs_total_lux_spearman']:.3f}.",
        f"- Lux range: {qc['lux_min_median_max'][0]:.2f} to {qc['lux_min_median_max'][2]:.2f} lx.",
        f"- TCS max count: {qc['max_count']:.0f}; sat=0; frame_sat counts: {qc['frame_sat_counts']}.",
        "- 119 new samples are one source/session; LOO198 is same-source leaky.",
        "",
        "## B-spline selection on old79",
        "",
        f"- B-spline basis: m={selected_b1['n_basis']}, lambda={selected_b1['lambda']}, old79 LOO median={selected_b1['loo_rel_l2_median']:.4f}.",
        f"- Smoothing + PCA+Ridge: m={selected_b2['n_basis']}, lambda={selected_b2['lambda']}, old79 LOO median={selected_b2['loo_rel_l2_median']:.4f}.",
        "",
        "## LOO198",
        "",
    ]
    for group in [E4_DATASET, SUN_DATASET, NEW_DATASET]:
        lines.append(f"### {group}")
        lines.append("")
        lines.extend(table(summary_loo, group))
        lines.append("")
    lines.extend(["## Grouped holdout", ""])
    for group in ["batch1_31", "batch2_23", "batch3_14", "sunlight_11", NEW_BATCH]:
        lines.append(f"### {group}")
        lines.append("")
        lines.extend(table(summary_grouped, group))
        lines.append("")
    lines.extend(["## G0 external", ""])
    lines.extend(table(summary_g0, "G0_all"))
    lines.append("")
    lines.extend(table(summary_g0, "G0_LED"))
    lines.extend([
        "",
        "## Caveats",
        "",
        "- LOO198 includes 119 same-source samples; not a generalization estimate.",
        "- New batch pairing is file-order, not timestamp-based.",
        "- frame_sat=1 persists with sat=0; not independently validated saturation.",
        "- B-spline is a fixed basis; results do not imply method novelty.",
        "- No commit.",
    ])
    (OUT / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    global OUT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mlp-seeds", type=int, default=5)
    parser.add_argument("--skip-eval", action="store_true")
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    OUT = args.out.resolve()
    ensure_dirs()
    seeds = MLP_SEEDS[: args.mlp_seeds]

    old_pairs = index_pairs(load_old_pairs())
    new_pairs = load_new_pairs()
    all_train = [pair for pair in old_pairs if pair["dataset"] != G0_DATASET]
    all_train = index_pairs(all_train + new_pairs)
    g0_pairs = [pair for pair in old_pairs if pair["dataset"] == G0_DATASET]
    new_pairs = [pair for pair in all_train if pair["dataset"] == NEW_DATASET]
    if len(all_train) != 198:
        raise RuntimeError(f"expected 198 training pairs, got {len(all_train)}")
    if len(g0_pairs) != 10:
        raise RuntimeError(f"expected 10 G0 pairs, got {len(g0_pairs)}")

    print(f"old79={len(all_train) - len(new_pairs)} new119={len(new_pairs)} g0={len(g0_pairs)}", flush=True)
    qc = write_qc(new_pairs)
    write_pairs_csv(new_pairs, OUT / "data" / "pairs_new119.csv")
    write_pairs_csv([pair for pair in all_train if pair["dataset"] != NEW_DATASET], OUT / "data" / "pairs_old79.csv")
    write_pairs_csv(all_train, OUT / "data" / "pairs_198.csv")

    old79 = [pair for pair in all_train if pair["dataset"] != NEW_DATASET]
    old_sensor = sensor_matrix(old79)
    old_truth = truth_matrix(old79)
    selected_b1, b1_rows = select_bspline_params(old79)
    selected_b2, b2_rows = select_smoothing_lambda(old79)
    write_rows(b1_rows, OUT / "eval_bspline" / "selection_basis.csv")
    write_rows(b2_rows, OUT / "eval_bspline" / "selection_smoothing.csv")
    print(f"selected B-spline {selected_b1}", flush=True)
    print(f"selected smoothing {selected_b2}", flush=True)

    design, _ = make_bspline_basis(int(selected_b1["n_basis"]))
    smooth_design, _ = make_bspline_basis(SMOOTH_BASIS)
    truth = truth_matrix(all_train)
    sensor = sensor_matrix(all_train)
    coefficients = fit_spline_coeff(truth, design, float(selected_b1["lambda"]))
    smoothed_truth = reconstruct_spline(fit_spline_coeff(truth, smooth_design, float(selected_b2["lambda"])), smooth_design)

    representation_rows = []
    for n_basis in M_GRID:
        basis, _ = make_bspline_basis(n_basis)
        for lam in LAM1_GRID:
            recovered = reconstruct_spline(fit_spline_coeff(truth, basis, lam), basis)
            values = [rel_l2(recovered[i], truth[i]) for i in range(len(truth))]
            representation_rows.append({
                "n_basis": n_basis, "lambda": lam, "n": len(values),
                "representation_rel_l2_mean": float(np.mean(values)),
                "representation_rel_l2_median": float(np.median(values)),
            })
    write_rows(representation_rows, OUT / "eval_bspline" / "representation_198.csv")

    with (OUT / "data" / "preprocess_198.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["pair_id", "dataset", "batch", "T_ms", "gain", "tcs_ms", "E_lx", "CCT", "max_count", "sat", "frame_sat"])
        for pair in all_train:
            writer.writerow([
                pair["pair_id"], pair["dataset"], pair["batch"], pair["tcs"]["T_ms"], pair["tcs"]["gain"],
                pair["tcs"]["ms"], pair["E_lx"], pair["CCT"], float(pair["tcs"]["raw"].max()),
                pair["tcs"]["sat"], pair["tcs"]["frame_sat"],
            ])

    if args.skip_eval:
        print(f"skip-eval wrote {OUT}", flush=True)
        return

    loo_rows, examples = evaluate_loo(all_train, sensor, truth, coefficients, smoothed_truth, design, seeds)
    write_rows(loo_rows, OUT / "eval_loo198" / "per_sample.csv")
    summary_loo = summarize(loo_rows, OUT / "eval_loo198" / "summary.csv")

    grouped_rows = evaluate_grouped(all_train, sensor, truth, coefficients, smoothed_truth, design, seeds)
    write_rows(grouped_rows, OUT / "eval_grouped" / "per_sample.csv")
    summary_grouped = summarize(grouped_rows, OUT / "eval_grouped" / "summary.csv")

    g0_rows = evaluate_g0(all_train, g0_pairs, sensor, truth, coefficients, smoothed_truth, design, seeds)
    write_rows(g0_rows, OUT / "eval_external_g0" / "per_sample.csv")
    summary_g0 = summarize(g0_rows, OUT / "eval_external_g0" / "summary.csv")

    plot_outputs(summary_loo, summary_grouped, summary_g0, b1_rows, design, selected_b1, loo_rows, examples)
    write_report(qc, selected_b1, selected_b2, summary_loo, summary_grouped, summary_g0)

    payload = {
        "config": {
            "k": K,
            "ridge_alpha": RIDGE_ALPHA,
            "mlp_alpha": MLP_ALPHA,
            "mlp_seeds": seeds,
            "b1_grid": {"m": M_GRID, "lambda": LAM1_GRID},
            "b2_grid": {"m": SMOOTH_BASIS, "lambda": LAM2_GRID},
            "envelope_sigma_nm": ENVELOPE_SIGMA,
        },
        "qc": qc,
        "selected_b1": selected_b1,
        "selected_b2": selected_b2,
        "summary_loo198": summary_loo,
        "summary_grouped": summary_grouped,
        "summary_external_g0": summary_g0,
        "caveats": [
            "LOO198 contains 119 same-source samples; not a generalization estimate.",
            "New batch pairing is file-order, not timestamp-based.",
            "frame_sat=1 persists with sat=0.",
            "B-spline is a fixed basis; no novelty claim.",
        ],
    }
    (OUT / "metrics.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {OUT}", flush=True)


if __name__ == "__main__":
    main()
