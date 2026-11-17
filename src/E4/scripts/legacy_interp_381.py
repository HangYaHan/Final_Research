#!/usr/bin/env python
"""Legacy 13x261 response matrix interpolated to 381 points.

Status: legacy/exploratory. The source A is the 2026-09-18 TCS3448 scan,
not the current instrument response matrix.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import nnls
from sklearn.decomposition import PCA
from sklearn.linear_model import Ridge
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src" / "G0" / "scripts"))

import metrics
from g0_data import CHANNELS as G0_CHANNELS
from g0_data import PAIRING, VALID_IDS, hpcs_path, read_hpcs, read_tcs, tcs_path, tcs_values

LEGACY_A = Path(r"D:\Code\TCS3448\data\20260918-133220\response_matrix.csv")
LEGACY_PUBLIC = Path(r"D:\Code\TCS3448\data\public")
LEGACY_SIX = Path(r"D:\Code\TCS3448\data\SIX")
LEGACY_STANDARD = Path(r"D:\Code\TCS3448\data\standard")
OUT = ROOT / "src" / "E4" / "processed" / "legacy_interp_381"
GRID = np.arange(400.0, 781.0, 1.0)
EPS = 1e-12


def read_legacy_a(path: Path) -> tuple[np.ndarray, list[str], np.ndarray]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        header = next(reader)
        rows = [row for row in reader if row]
    wavelengths = np.asarray([float(row[0]) for row in rows], dtype=float)
    values = np.asarray([[float(item) for item in row[1:]] for row in rows], dtype=float)
    channels = [item.strip() for item in header[1:]]
    return wavelengths, channels, values.T


def interpolate_rows(wavelengths: np.ndarray, values: np.ndarray, grid: np.ndarray) -> np.ndarray:
    out = np.empty((values.shape[0], len(grid)), dtype=float)
    for index in range(values.shape[0]):
        out[index] = np.interp(grid, wavelengths, values[index], left=0.0, right=0.0)
    return out


def read_spd(path: Path) -> tuple[np.ndarray, np.ndarray]:
    wavelengths: list[float] = []
    values: list[float] = []
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        next(reader, None)
        for row in reader:
            if len(row) < 2:
                continue
            try:
                wavelengths.append(float(row[0]))
                values.append(float(row[1]))
            except ValueError:
                continue
    return np.asarray(wavelengths), np.asarray(values)


def read_public(grid: np.ndarray) -> tuple[list[str], np.ndarray, np.ndarray]:
    metadata_path = LEGACY_PUBLIC / "metadata.csv"
    metadata: dict[str, dict[str, str]] = {}
    with metadata_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            metadata[row["capture_id"]] = row

    sample_ids: list[str] = []
    categories: list[str] = []
    spectra: list[np.ndarray] = []
    for path in sorted(LEGACY_PUBLIC.glob("spd_*.csv")):
        capture_id = path.stem.removeprefix("spd_")
        meta = metadata.get(capture_id)
        if meta is None:
            continue
        wavelengths, values = read_spd(path)
        if len(wavelengths) < 2 or np.max(values) <= 0:
            continue
        spectrum = np.interp(grid, wavelengths, values, left=0.0, right=0.0)
        spectrum = np.clip(spectrum, 0.0, None)
        if np.max(spectrum) <= 0:
            continue
        sample_ids.append(capture_id)
        categories.append(meta["category"].strip())
        spectra.append(spectrum / np.max(spectrum))
    return sample_ids, np.asarray(categories), np.asarray(spectra, dtype=float)


def read_tcs_group(path: Path) -> np.ndarray:
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    values = np.asarray([[float(row[channel]) for channel in G0_CHANNELS] for row in rows], dtype=float)
    return np.median(values, axis=0)


def load_six(grid: np.ndarray) -> tuple[list[str], np.ndarray, np.ndarray]:
    sample_ids: list[str] = []
    spectra: list[np.ndarray] = []
    counts: list[np.ndarray] = []
    for group_path in sorted(LEGACY_SIX.glob("group_*.csv")):
        name = group_path.stem.split("_")[-1]
        ref_path = LEGACY_STANDARD / f"{int(name)}.csv"
        if not ref_path.exists():
            continue
        _, wavelengths, values = read_hpcs(ref_path)
        spectrum = np.interp(grid, np.asarray(wavelengths, dtype=float), np.asarray(values, dtype=float), left=0.0, right=0.0)
        spectrum = np.clip(spectrum, 0.0, None)
        if np.max(spectrum) <= 0:
            continue
        sample_ids.append(f"six_{name}")
        spectra.append(spectrum / np.max(spectrum))
        counts.append(read_tcs_group(group_path))
    return sample_ids, np.asarray(spectra, dtype=float), np.asarray(counts, dtype=float)


def load_g0(grid: np.ndarray) -> tuple[list[str], np.ndarray, np.ndarray]:
    sample_ids: list[str] = []
    spectra: list[np.ndarray] = []
    counts: list[np.ndarray] = []
    for sample_id in VALID_IDS:
        tcs = read_tcs(tcs_path(sample_id))
        _, wavelengths, values = read_hpcs(hpcs_path(PAIRING[sample_id]))
        spectrum = np.interp(grid, np.asarray(wavelengths, dtype=float), np.asarray(values, dtype=float), left=0.0, right=0.0)
        spectrum = np.clip(spectrum, 0.0, None)
        if np.max(spectrum) <= 0:
            continue
        sample_ids.append(f"S{sample_id:05d}")
        spectra.append(spectrum / np.max(spectrum))
        counts.append(np.asarray(tcs_values(tcs), dtype=float))
    return sample_ids, np.asarray(spectra, dtype=float), np.asarray(counts, dtype=float)


def peak_normalize(values: np.ndarray) -> np.ndarray:
    peak = float(np.max(values))
    if peak <= EPS:
        return np.zeros_like(values)
    return values / peak


def shape_metrics(x_hat: np.ndarray, x_ref: np.ndarray) -> tuple[float, float, float, float]:
    xh = peak_normalize(np.clip(x_hat, 0.0, None))
    xr = peak_normalize(np.clip(x_ref, 0.0, None))
    scale_ratio = float(np.max(np.clip(x_hat, 0.0, None)) / max(np.max(np.clip(x_ref, 0.0, None)), EPS))
    return metrics.rel_l2(xh, xr), metrics.rmse(xh, xr), metrics.sam_deg(xh, xr), scale_ratio


def second_difference(points: int) -> np.ndarray:
    matrix = np.zeros((points - 2, points), dtype=float)
    for index in range(points - 2):
        matrix[index, index] = 1.0
        matrix[index, index + 1] = -2.0
        matrix[index, index + 2] = 1.0
    return matrix


def solve_nnls(a_matrix: np.ndarray, y_values: np.ndarray) -> np.ndarray:
    solution, _ = nnls(a_matrix, y_values)
    return solution


def solve_smooth(a_matrix: np.ndarray, y_values: np.ndarray, lam: float, difference: np.ndarray) -> np.ndarray:
    design = np.vstack([a_matrix, np.sqrt(lam) * difference])
    target = np.concatenate([y_values, np.zeros(difference.shape[0])])
    solution, _ = nnls(design, target)
    return solution


def split_indices(categories: np.ndarray, seed: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    indices = np.arange(len(categories))
    train, rest = train_test_split(indices, test_size=0.30, random_state=seed, stratify=categories)
    validation, test = train_test_split(rest, test_size=0.50, random_state=seed, stratify=categories[rest])
    return np.sort(train), np.sort(validation), np.sort(test)


def add_noise(y_values: np.ndarray, fraction: float, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    scale = np.max(y_values, axis=0)
    return y_values + rng.normal(0.0, fraction * np.maximum(scale, EPS), size=y_values.shape)


def select_smooth_lambda(
    a_matrix: np.ndarray,
    difference: np.ndarray,
    y_train: np.ndarray,
    x_train: np.ndarray,
    y_validation: np.ndarray,
    x_validation: np.ndarray,
) -> tuple[float, list[dict[str, float]]]:
    rows: list[dict[str, float]] = []
    best_lambda = 1e-4
    best_score = float("inf")
    for lam in np.logspace(-8.0, 5.0, 14):
        scores = [shape_metrics(solve_smooth(a_matrix, y, lam, difference), x)[0] for y, x in zip(y_validation, x_validation)]
        score = float(np.mean(scores))
        rows.append({"lambda": float(lam), "val_rel_l2_mean": score})
        if score < best_score:
            best_score = score
            best_lambda = float(lam)
    return best_lambda, rows


def pca_predict(pca: PCA, y_scaler: StandardScaler, regressor, y_values: np.ndarray, k: int) -> np.ndarray:
    coefficients = regressor.predict(y_scaler.transform(y_values))[0]
    spectrum = pca.mean_ + pca.components_[:k].T @ coefficients
    return np.clip(spectrum, 0.0, None)


def run_pca_ridge(
    x_train: np.ndarray,
    y_train: np.ndarray,
    x_validation: np.ndarray,
    y_validation: np.ndarray,
    x_test: np.ndarray,
    y_test: np.ndarray,
    seed: int,
) -> tuple[dict[str, float], list[dict[str, float]], np.ndarray, list[np.ndarray]]:
    k_grid = [4, 6, 8, 10, 12]
    alpha_grid = [1e-4, 1e-3, 1e-2, 1e-1, 1.0, 10.0]
    pca = PCA(n_components=max(k_grid), random_state=seed).fit(x_train)
    train_coefficients = pca.transform(x_train)
    validation_coefficients = pca.transform(x_validation)
    y_scaler = StandardScaler().fit(y_train)
    train_y = y_scaler.transform(y_train)
    validation_y = y_scaler.transform(y_validation)

    rows: list[dict[str, float]] = []
    best = {"score": float("inf"), "k": k_grid[0], "alpha": alpha_grid[0]}
    for k in k_grid:
        for alpha in alpha_grid:
            regressor = Ridge(alpha=alpha).fit(train_y, train_coefficients[:, :k])
            predictions = []
            for y, truth in zip(validation_y, x_validation):
                coefficients = regressor.predict(y.reshape(1, -1))[0]
                predictions.append(np.clip(pca.mean_ + pca.components_[:k].T @ coefficients, 0.0, None))
            score = float(np.mean([shape_metrics(prediction, truth)[0] for prediction, truth in zip(predictions, x_validation)]))
            rows.append({"k": float(k), "alpha": float(alpha), "val_rel_l2_mean": score})
            if score < best["score"]:
                best = {"score": score, "k": k, "alpha": alpha}

    k = int(best["k"])
    alpha = float(best["alpha"])
    pca_final = PCA(n_components=k, random_state=seed).fit(np.vstack([x_train, x_validation]))
    y_scaler_final = StandardScaler().fit(np.vstack([y_train, y_validation]))
    final_coefficients = pca_final.transform(np.vstack([x_train, x_validation]))
    regressor_final = Ridge(alpha=alpha).fit(y_scaler_final.transform(np.vstack([y_train, y_validation])), final_coefficients)
    predictions = [pca_predict(pca_final, y_scaler_final, regressor_final, y.reshape(1, -1), k) for y in y_test]
    scores = [shape_metrics(prediction, truth) for prediction, truth in zip(predictions, x_test)]
    result = {
        "rel_l2_mean": float(np.mean([row[0] for row in scores])),
        "rel_l2_median": float(np.median([row[0] for row in scores])),
        "rmse_mean": float(np.mean([row[1] for row in scores])),
        "sam_deg_mean": float(np.mean([row[2] for row in scores])),
        "k": float(k),
        "alpha": float(alpha),
        "pca_explained_variance": float(np.sum(pca_final.explained_variance_ratio_)),
    }
    return result, rows, pca.explained_variance_ratio_, predictions


def run_pca_mlp(
    x_train: np.ndarray,
    y_train: np.ndarray,
    x_validation: np.ndarray,
    y_validation: np.ndarray,
    x_test: np.ndarray,
    y_test: np.ndarray,
    seed: int,
) -> tuple[dict[str, float], list[dict[str, float]], np.ndarray, list[np.ndarray]]:
    k_grid = [6, 8, 10, 12]
    alpha_grid = [1e-4, 1e-3, 1e-2]
    pca = PCA(n_components=max(k_grid), random_state=seed).fit(x_train)
    train_coefficients = pca.transform(x_train)
    validation_coefficients = pca.transform(x_validation)
    y_scaler = StandardScaler().fit(y_train)
    train_y = y_scaler.transform(y_train)
    validation_y = y_scaler.transform(y_validation)

    rows: list[dict[str, float]] = []
    best = {"score": float("inf"), "k": k_grid[0], "alpha": alpha_grid[0]}
    for k in k_grid:
        coefficient_scaler = StandardScaler().fit(train_coefficients[:, :k])
        train_target = coefficient_scaler.transform(train_coefficients[:, :k])
        for alpha in alpha_grid:
            regressor = MLPRegressor(
                hidden_layer_sizes=(64, 64),
                alpha=alpha,
                max_iter=3000,
                early_stopping=True,
                n_iter_no_change=40,
                learning_rate_init=1e-3,
                random_state=seed,
            ).fit(train_y, train_target)
            predictions = []
            for y in validation_y:
                coefficients = coefficient_scaler.inverse_transform(regressor.predict(y.reshape(1, -1)))[0]
                predictions.append(np.clip(pca.mean_ + pca.components_[:k].T @ coefficients, 0.0, None))
            score = float(np.mean([shape_metrics(prediction, truth)[0] for prediction, truth in zip(predictions, x_validation)]))
            rows.append({"k": float(k), "alpha": float(alpha), "val_rel_l2_mean": score})
            if score < best["score"]:
                best = {"score": score, "k": k, "alpha": alpha}

    k = int(best["k"])
    alpha = float(best["alpha"])
    pca_final = PCA(n_components=k, random_state=seed).fit(np.vstack([x_train, x_validation]))
    y_scaler_final = StandardScaler().fit(np.vstack([y_train, y_validation]))
    final_coefficients = pca_final.transform(np.vstack([x_train, x_validation]))
    coefficient_scaler_final = StandardScaler().fit(final_coefficients)
    regressor_final = MLPRegressor(
        hidden_layer_sizes=(64, 64),
        alpha=alpha,
        max_iter=3000,
        early_stopping=True,
        n_iter_no_change=40,
        learning_rate_init=1e-3,
        random_state=seed,
    ).fit(y_scaler_final.transform(np.vstack([y_train, y_validation])), coefficient_scaler_final.transform(final_coefficients))
    predictions = []
    for y in y_test:
        coefficients = coefficient_scaler_final.inverse_transform(regressor_final.predict(y_scaler_final.transform(y.reshape(1, -1))))[0]
        predictions.append(np.clip(pca_final.mean_ + pca_final.components_.T @ coefficients, 0.0, None))
    scores = [shape_metrics(prediction, truth) for prediction, truth in zip(predictions, x_test)]
    result = {
        "rel_l2_mean": float(np.mean([row[0] for row in scores])),
        "rel_l2_median": float(np.median([row[0] for row in scores])),
        "rmse_mean": float(np.mean([row[1] for row in scores])),
        "sam_deg_mean": float(np.mean([row[2] for row in scores])),
        "k": float(k),
        "alpha": float(alpha),
        "pca_explained_variance": float(np.sum(pca_final.explained_variance_ratio_)),
    }
    return result, rows, pca.explained_variance_ratio_, predictions


def evaluate_reconstruction(
    dataset: str,
    method: str,
    sample_ids: list[str],
    categories: list[str],
    predictions: list[np.ndarray],
    targets: np.ndarray,
    per_sample: list[dict[str, object]],
) -> dict[str, object]:
    scores = [shape_metrics(prediction, target) for prediction, target in zip(predictions, targets)]
    for sample_id, category, prediction, target, score in zip(sample_ids, categories, predictions, targets, scores):
        per_sample.append(
            {
                "dataset": dataset,
                "method": method,
                "sample_id": sample_id,
                "category": category,
                "rel_l2": score[0],
                "rmse": score[1],
                "sam_deg": score[2],
                "scale_ratio": score[3],
                "target_peak": float(np.max(target)),
                "prediction_peak": float(np.max(np.clip(prediction, 0.0, None))),
            }
        )
    return {
        "dataset": dataset,
        "method": method,
        "n": len(scores),
        "rel_l2_mean": float(np.mean([row[0] for row in scores])),
        "rel_l2_median": float(np.median([row[0] for row in scores])),
        "rmse_mean": float(np.mean([row[1] for row in scores])),
        "sam_deg_mean": float(np.mean([row[2] for row in scores])),
        "scale_ratio_mean": float(np.mean([row[3] for row in scores])),
    }


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    fieldnames: list[str] = []
    for row in rows:
        for key in row:
            if key not in fieldnames:
                fieldnames.append(key)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_matrix(path: Path, channels: list[str], grid: np.ndarray, matrix: np.ndarray) -> None:
    header = "wavelength_nm," + ",".join(channels)
    data = np.column_stack([grid, matrix.T])
    np.savetxt(path, data, delimiter=",", header=header, comments="", fmt="%.10g")


def write_report(
    path: Path,
    a_path: Path,
    summary: list[dict[str, object]],
    lambda_rows: list[dict[str, float]],
    ridge_rows: list[dict[str, float]],
    mlp_rows: list[dict[str, float]],
    explained: np.ndarray,
    noise: float,
    seed: int,
) -> None:
    lines = [
        "# Legacy 13x261 A interpolated to 381 points",
        "",
        "Status: legacy/exploratory. Not a current response matrix and not a paper result.",
        "",
        "## Inputs",
        "",
        f"- Legacy A: `{a_path}`",
        "- Source scan: TCS3448 2026-09-18, 380-900 nm, step 2 nm, 261 points.",
        "- Target grid: 400-780 nm, 1 nm, 381 points.",
        "- Interpolation: linear, per channel; no new information is created.",
        "- Training spectra: 228 public SPDs under `D:\\Code\\TCS3448\\data\\public`.",
        "- Real checks: 6 old SIX/standard pairs and 10 current G0 pairs.",
        f"- Synthetic noise fraction: {noise}",
        f"- Random seed: {seed}",
        "",
        "## Summary",
        "",
        "| dataset | method | n | rel-L2 mean | rel-L2 median | SAM deg |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for row in summary:
        lines.append(
            f"| {row['dataset']} | {row['method']} | {row['n']} | "
            f"{row['rel_l2_mean']:.4f} | {row['rel_l2_median']:.4f} | {row['sam_deg_mean']:.3f} |"
        )
    lines.extend(
        [
            "",
            "## Figures",
            "",
            "- `figures/fig01_synthetic_examples.png`: held-out spectra, all four methods.",
            "- `figures/fig02_synthetic_rel_l2_box.png`: rel-L2 distribution.",
            "- `figures/fig03_real_examples.png`: old SIX and current G0 checks.",
            "- `figures/fig04_a_interp_channels.png`: interpolated A channel curves.",
            "- `figures/fig05_pca_variance.png`: PCA explained variance.",
            "",
            "## Selected hyperparameters",
            "",
        ]
    )
    for row in summary:
        extras = []
        if "lambda" in row:
            extras.append(f"lambda={row['lambda']}")
        if "k" in row:
            extras.append(f"k={row['k']}")
        if "alpha" in row:
            extras.append(f"alpha={row['alpha']}")
        if extras:
            lines.append(f"- {row['dataset']} / {row['method']}: " + ", ".join(extras))
    ridge_best = min(ridge_rows, key=lambda item: item["val_rel_l2_mean"]) if ridge_rows else None
    mlp_best = min(mlp_rows, key=lambda item: item["val_rel_l2_mean"]) if mlp_rows else None
    if ridge_best:
        lines.append(f"- PCA+Ridge validation best: k={int(ridge_best['k'])}, alpha={ridge_best['alpha']}, rel-L2={ridge_best['val_rel_l2_mean']:.4f}")
    if mlp_best:
        lines.append(f"- PCA+MLP validation best: k={int(mlp_best['k'])}, alpha={mlp_best['alpha']}, rel-L2={mlp_best['val_rel_l2_mean']:.4f}")
    lines.extend(
        [
            "",
            "## PCA variance",
            "",
            "| component | explained variance ratio | cumulative |",
            "|---:|---:|---:|",
        ]
    )
    cumulative = 0.0
    for index, value in enumerate(explained, start=1):
        cumulative += float(value)
        lines.append(f"| {index} | {float(value):.6f} | {cumulative:.6f} |")
    lines.extend(
        [
            "",
            "## Smooth-lambda validation",
            "",
            "| lambda | val rel-L2 mean |",
            "|---:|---:|",
        ]
    )
    for row in lambda_rows:
        lines.append(f"| {row['lambda']:.3e} | {row['val_rel_l2_mean']:.4f} |")
    lines.extend(
        [
            "",
            "## Caveats",
            "",
            "- NNLS alone is underdetermined here: 13 equations, 381 unknowns. It finds a sparse nonnegative solution, not the true dense spectrum; its high error is expected.",
            "- Closed-loop synthetic results are optimistic: the same interpolated A generates y and is used for reconstruction.",
            "- The legacy scan has no per-point dark repeats, no recorded integration time, and no geometry record.",
            "- `six_legacy_real` uses an old device and old references; it is a legacy sanity check, not current validation.",
            "- `g0_current_real` uses current-device y with legacy A; mismatch is expected and is not a performance claim.",
            "- 1 nm is an evaluation grid, not true spectral resolution.",
            "- Do not put these numbers into the manuscript as current results.",
            "",
            "## Run",
            "",
            "```powershell",
            ".venv\\Scripts\\python src\\E4\\scripts\\legacy_interp_381.py",
            "```",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", type=Path, default=LEGACY_A)
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument("--noise", type=float, default=0.01)
    parser.add_argument("--seed", type=int, default=20261102)
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    wavelengths, channels, legacy_a = read_legacy_a(args.a)
    a_interp = interpolate_rows(wavelengths, legacy_a, GRID)
    write_matrix(args.out / "a_interp_381.csv", channels, GRID, a_interp)

    sample_ids, categories, x_all = read_public(GRID)
    train_idx, validation_idx, test_idx = split_indices(categories, args.seed)
    x_train, x_validation, x_test = x_all[train_idx], x_all[validation_idx], x_all[test_idx]

    a_used = a_interp / max(float(np.linalg.norm(a_interp)), EPS)
    y_all = (x_all @ a_used.T) * 1000.0
    y_all = add_noise(y_all, args.noise, args.seed)
    y_train, y_validation, y_test = y_all[train_idx], y_all[validation_idx], y_all[test_idx]

    difference = second_difference(len(GRID))
    best_lambda, lambda_rows = select_smooth_lambda(a_used, difference, y_train, x_train, y_validation, x_validation)

    per_sample: list[dict[str, object]] = []
    summary: list[dict[str, object]] = []

    nnls_predictions = [solve_nnls(a_used, y) for y in y_test]
    summary.append(evaluate_reconstruction("synthetic_public", "NNLS", [sample_ids[i] for i in test_idx], list(categories[test_idx]), nnls_predictions, x_test, per_sample))

    smooth_predictions = [solve_smooth(a_used, y, best_lambda, difference) for y in y_test]
    smooth_summary = evaluate_reconstruction("synthetic_public", "smooth", [sample_ids[i] for i in test_idx], list(categories[test_idx]), smooth_predictions, x_test, per_sample)
    smooth_summary["lambda"] = best_lambda
    summary.append(smooth_summary)

    ridge_result, ridge_rows, ridge_explained, ridge_predictions = run_pca_ridge(x_train, y_train, x_validation, y_validation, x_test, y_test, args.seed)
    ridge_summary = {"dataset": "synthetic_public", "method": "PCA+Ridge", "n": len(test_idx), **ridge_result}
    summary.append(ridge_summary)

    mlp_result, mlp_rows, mlp_explained, mlp_predictions = run_pca_mlp(x_train, y_train, x_validation, y_validation, x_test, y_test, args.seed)
    mlp_summary = {"dataset": "synthetic_public", "method": "PCA+MLP", "n": len(test_idx), **mlp_result}
    summary.append(mlp_summary)

    evaluate_reconstruction("synthetic_public", "PCA+Ridge", [sample_ids[i] for i in test_idx], list(categories[test_idx]), ridge_predictions, x_test, per_sample)
    evaluate_reconstruction("synthetic_public", "PCA+MLP", [sample_ids[i] for i in test_idx], list(categories[test_idx]), mlp_predictions, x_test, per_sample)

    six_ids, six_x, six_y = load_six(GRID)
    six_nnls: list[np.ndarray] = []
    six_smooth: list[np.ndarray] = []
    if len(six_ids):
        six_nnls = [solve_nnls(a_used, y) for y in six_y]
        summary.append(evaluate_reconstruction("six_legacy_real", "NNLS", six_ids, ["SIX"] * len(six_ids), six_nnls, six_x, per_sample))
        six_smooth = [solve_smooth(a_used, y, best_lambda, difference) for y in six_y]
        summary.append(evaluate_reconstruction("six_legacy_real", "smooth", six_ids, ["SIX"] * len(six_ids), six_smooth, six_x, per_sample))

    g0_ids, g0_x, g0_y = load_g0(GRID)
    g0_nnls: list[np.ndarray] = []
    g0_smooth: list[np.ndarray] = []
    if len(g0_ids):
        g0_nnls = [solve_nnls(a_used, y) for y in g0_y]
        summary.append(evaluate_reconstruction("g0_current_real", "NNLS", g0_ids, ["G0"] * len(g0_ids), g0_nnls, g0_x, per_sample))
        g0_smooth = [solve_smooth(a_used, y, best_lambda, difference) for y in g0_y]
        summary.append(evaluate_reconstruction("g0_current_real", "smooth", g0_ids, ["G0"] * len(g0_ids), g0_smooth, g0_x, per_sample))

    np.savez_compressed(
        args.out / "reconstructions.npz",
        grid=GRID,
        synthetic_sample_ids=np.asarray([sample_ids[i] for i in test_idx]),
        synthetic_categories=np.asarray(categories[test_idx]),
        synthetic_true=x_test,
        synthetic_nnls=np.asarray(nnls_predictions),
        synthetic_smooth=np.asarray(smooth_predictions),
        synthetic_pca_ridge=np.asarray(ridge_predictions),
        synthetic_pca_mlp=np.asarray(mlp_predictions),
        six_ids=np.asarray(six_ids),
        six_true=six_x,
        six_nnls=np.asarray(six_nnls) if six_nnls else np.empty((0, len(GRID))),
        six_smooth=np.asarray(six_smooth) if six_smooth else np.empty((0, len(GRID))),
        g0_ids=np.asarray(g0_ids),
        g0_true=g0_x,
        g0_nnls=np.asarray(g0_nnls) if g0_nnls else np.empty((0, len(GRID))),
        g0_smooth=np.asarray(g0_smooth) if g0_smooth else np.empty((0, len(GRID))),
    )
    write_csv(args.out / "summary.csv", summary)
    write_csv(args.out / "per_sample.csv", per_sample)
    write_csv(args.out / "lambda_selection.csv", lambda_rows)
    write_csv(args.out / "ridge_selection.csv", ridge_rows)
    write_csv(args.out / "mlp_selection.csv", mlp_rows)
    write_csv(
        args.out / "splits.csv",
        [
            {"split": "train", "sample_id": sample_ids[i], "category": categories[i]}
            for i in train_idx
        ]
        + [
            {"split": "validation", "sample_id": sample_ids[i], "category": categories[i]}
            for i in validation_idx
        ]
        + [
            {"split": "test", "sample_id": sample_ids[i], "category": categories[i]}
            for i in test_idx
        ],
    )
    write_csv(
        args.out / "pca_variance.csv",
        [{"component": index + 1, "explained_variance_ratio": float(value)} for index, value in enumerate(ridge_explained)],
    )
    write_report(
        args.out / "report.md",
        args.a,
        summary,
        lambda_rows,
        ridge_rows,
        mlp_rows,
        ridge_explained,
        args.noise,
        args.seed,
    )

    print(f"wrote {args.out}")
    for row in summary:
        print(
            f"{row['dataset']:20s} {row['method']:10s} "
            f"rel-L2={row['rel_l2_mean']:.4f} SAM={row['sam_deg_mean']:.3f} "
            f"n={row['n']}"
        )


if __name__ == "__main__":
    main()
