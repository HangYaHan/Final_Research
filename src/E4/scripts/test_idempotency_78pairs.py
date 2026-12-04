from __future__ import annotations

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
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src" / "E4" / "scripts"))
import pair78_common as common

OUT = ROOT / "src" / "E4" / "processed" / "20261118_E4_idempotency_78pairs"
A_VARIANTS = ["R1", "R2", "R3"]
RIDGE_SCALES = [1e-4, 1e-3, 1e-2]
OPERATORS = ["pinv", "ridge_1e-4", "ridge_1e-3", "ridge_1e-2", "pca_ls", "pca_ridge_dd_raw", "pca_ridge_dd_shape", "pca_nnls"]
K = 8
SEED = 20261118
EPS = common.EPS
NON_NIR = common.NON_NIR
CHANNELS = [channel for index, channel in enumerate(common.CHANNELS) if index in NON_NIR]
GRID = common.GRID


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


def cycle_values(A: np.ndarray, x1: np.ndarray, x2: np.ndarray, y: np.ndarray) -> dict[str, float]:
    y1 = A @ x1
    y2 = A @ x2
    cycle_x = float(np.linalg.norm(x2 - x1) / max(np.linalg.norm(x1), EPS))
    cycle_y = float(np.linalg.norm(y2 - y1) / max(np.linalg.norm(y1), EPS))
    fidelity = float(np.linalg.norm(y1 - y) / max(np.linalg.norm(y), EPS))
    scale_ratio_y1 = float(np.linalg.norm(y1) / max(np.linalg.norm(y), EPS))
    scale_ratio_y2 = float(np.linalg.norm(y2) / max(np.linalg.norm(y), EPS))
    p1 = peak_normalize(x1)
    p2 = peak_normalize(x2)
    cycle_x_peak = float(np.linalg.norm(p2 - p1) / max(np.linalg.norm(p1), EPS))
    return {
        "cycle_x": cycle_x,
        "cycle_x_peaknorm": cycle_x_peak,
        "cycle_y": cycle_y,
        "fidelity": fidelity,
        "scale_ratio_y1": scale_ratio_y1,
        "scale_ratio_y2": scale_ratio_y2,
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


def predict_data_driven(y: np.ndarray, mu: np.ndarray, basis: np.ndarray, scaler, model) -> np.ndarray:
    coefficients = model.predict(scaler.transform(y.reshape(1, -1)))[0]
    return mu + basis.T @ coefficients


def predict_data_driven_shape(y: np.ndarray, mu: np.ndarray, basis: np.ndarray, scaler, model) -> np.ndarray:
    normalized = y / max(float(np.linalg.norm(y)), EPS)
    coefficients = model.predict(scaler.transform(normalized.reshape(1, -1)))[0]
    return mu + basis.T @ coefficients


def main() -> None:
    (OUT / "data").mkdir(parents=True, exist_ok=True)
    (OUT / "figures").mkdir(parents=True, exist_ok=True)
    for old_figure in (OUT / "figures").glob("*.png"):
        old_figure.unlink()
    pairs = common.load_pairs()
    common.write_pairs_csv(pairs, OUT / "data" / "pairs_78.csv")
    sensor = common.sensor_matrix(pairs)
    truth = common.truth_matrix(pairs)
    y_all = sensor[:, NON_NIR]
    n_samples = len(pairs)

    matrices = {}
    lambdas = {}
    for variant in A_VARIANTS:
        _, A_full = common.load_A(variant)
        A = A_full[NON_NIR]
        matrices[variant] = A
        scale = float(np.trace(A.T @ A) / A.shape[1])
        lambdas[variant] = {name: scale * value for name, value in zip(["1e-4", "1e-3", "1e-2"], RIDGE_SCALES)}

    rows = []
    examples = {}
    for index in range(n_samples):
        train = np.asarray([item for item in range(n_samples) if item != index], dtype=int)
        pca = PCA(n_components=K, random_state=SEED).fit(truth[train])
        mu = pca.mean_
        basis = pca.components_
        coefficients = pca.transform(truth[train])
        scaler = StandardScaler().fit(y_all[train])
        model = Ridge(alpha=0.1).fit(scaler.transform(y_all[train]), coefficients)
        y_train_norm = y_all[train] / np.maximum(np.linalg.norm(y_all[train], axis=1, keepdims=True), EPS)
        scaler_shape = StandardScaler().fit(y_train_norm)
        model_shape = Ridge(alpha=0.1).fit(scaler_shape.transform(y_train_norm), coefficients)
        y = y_all[index]

        for variant in A_VARIANTS:
            A = matrices[variant]
            pinv_A = np.linalg.pinv(A)
            for operator in OPERATORS:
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
                elif operator == "pca_ridge_dd_raw":
                    x1 = predict_data_driven(y, mu, basis, scaler, model)
                    x2 = predict_data_driven(A @ x1, mu, basis, scaler, model)
                elif operator == "pca_ridge_dd_shape":
                    x1 = predict_data_driven_shape(y, mu, basis, scaler_shape, model_shape)
                    x2 = predict_data_driven_shape(A @ x1, mu, basis, scaler_shape, model_shape)
                elif operator == "pca_nnls":
                    x1 = solve_pca_nnls(A, y, mu, basis)
                    x2 = solve_pca_nnls(A, A @ x1, mu, basis)
                else:
                    raise ValueError(operator)

                cycle = cycle_values(A, x1, x2, y)
                p1 = peak_normalize(x1)
                p2 = peak_normalize(x2)
                row = {
                    "pair_index": pairs[index]["pair_index"],
                    "pair_id": pairs[index]["pair_id"],
                    "dataset": pairs[index]["dataset"],
                    "batch": pairs[index]["batch"],
                    "label": pairs[index]["label"],
                    "a_variant": variant,
                    "operator": operator,
                    "T_ms": float(pairs[index]["tcs"]["T_ms"]),
                    "gain": pairs[index]["tcs"]["gain"],
                    "cycle_x": cycle["cycle_x"],
                    "cycle_x_peaknorm": cycle["cycle_x_peaknorm"],
                    "cycle_y": cycle["cycle_y"],
                    "fidelity": cycle["fidelity"],
                    "scale_ratio_y1": cycle["scale_ratio_y1"],
                    "scale_ratio_y2": cycle["scale_ratio_y2"],
                    "rel_l2_x1": rel_l2(p1, truth[index]),
                    "rel_l2_x2": rel_l2(p2, truth[index]),
                    "delta_rel_l2": rel_l2(p2, truth[index]) - rel_l2(p1, truth[index]),
                    "sam_x1_deg": sam_deg(p1, truth[index]),
                    "sam_x2_deg": sam_deg(p2, truth[index]),
                    "peak_truth_nm": float(GRID[int(np.argmax(truth[index]))]),
                    "peak_x1_nm": float(GRID[int(np.argmax(p1))]),
                    "peak_x2_nm": float(GRID[int(np.argmax(p2))]),
                }
                rows.append(row)
                if variant == "R1" and operator in {"pca_ls", "pca_ridge_dd_raw", "pca_ridge_dd_shape", "pca_nnls"}:
                    examples[(index, operator)] = (truth[index].copy(), p1.copy(), p2.copy(), y.copy(), (A @ x1).copy(), (A @ x2).copy())

    frame = pd.DataFrame(rows)
    frame.to_csv(OUT / "data" / "idempotency_per_sample.csv", index=False)

    summary = (
        frame.groupby(["a_variant", "operator"], as_index=False)
        .agg(
            n=("pair_index", "size"),
            cycle_x_median=("cycle_x", "median"),
            cycle_x_mean=("cycle_x", "mean"),
            cycle_x_q95=("cycle_x", lambda values: float(np.quantile(values, 0.95))),
            cycle_x_max=("cycle_x", "max"),
            cycle_y_median=("cycle_y", "median"),
            fidelity_median=("fidelity", "median"),
            scale_ratio_y1_median=("scale_ratio_y1", "median"),
            rel_l2_x1_median=("rel_l2_x1", "median"),
            rel_l2_x2_median=("rel_l2_x2", "median"),
            delta_rel_l2_median=("delta_rel_l2", "median"),
        )
    )
    summary.to_csv(OUT / "data" / "idempotency_summary.csv", index=False)

    by_batch = (
        frame.groupby(["a_variant", "operator", "dataset", "batch"], as_index=False)
        .agg(
            n=("pair_index", "size"),
            cycle_x_median=("cycle_x", "median"),
            cycle_y_median=("cycle_y", "median"),
            rel_l2_x1_median=("rel_l2_x1", "median"),
            rel_l2_x2_median=("rel_l2_x2", "median"),
            delta_rel_l2_median=("delta_rel_l2", "median"),
        )
    )
    by_batch.to_csv(OUT / "data" / "idempotency_by_batch.csv", index=False)

    truth_rows = []
    for (variant, operator), group in frame.groupby(["a_variant", "operator"]):
        rho, p_value = spearmanr(group["cycle_x"], group["rel_l2_x1"], nan_policy="omit")
        truth_rows.append({
            "a_variant": variant,
            "operator": operator,
            "n": len(group),
            "spearman_cycle_x_vs_rel_l2_x1": float(rho),
            "p_value": float(p_value),
            "cycle_x_median": float(np.median(group["cycle_x"])),
            "rel_l2_x1_median": float(np.median(group["rel_l2_x1"])),
        })
    truth_frame = pd.DataFrame(truth_rows)
    truth_frame.to_csv(OUT / "data" / "idempotency_vs_truth.csv", index=False)

    definitions = pd.DataFrame([
        {"operator": "pinv", "class": "exact linear", "uses_A": True, "description": "Moore-Penrose pseudoinverse; cycle expected exact"},
        {"operator": "ridge_1e-4", "class": "regularized linear", "uses_A": True, "description": "Tikhonov with lambda = 1e-4 * trace(A^T A)/n"},
        {"operator": "ridge_1e-3", "class": "regularized linear", "uses_A": True, "description": "Tikhonov with lambda = 1e-3 * trace(A^T A)/n"},
        {"operator": "ridge_1e-2", "class": "regularized linear", "uses_A": True, "description": "Tikhonov with lambda = 1e-2 * trace(A^T A)/n"},
        {"operator": "pca_ls", "class": "physical prior", "uses_A": True, "description": "PCA k=8 prior, unconstrained least squares with A"},
        {"operator": "pca_ridge_dd_raw", "class": "data-driven", "uses_A": False, "description": "PCA k=8 prior, Ridge y->c trained on raw y; A used only in forward cycle"},
        {"operator": "pca_ridge_dd_shape", "class": "data-driven", "uses_A": False, "description": "PCA k=8 prior, Ridge y->c trained on L2-normalized y; scale-aware data-driven control"},
        {"operator": "pca_nnls", "class": "constrained prior", "uses_A": True, "description": "PCA k=8 prior, nonnegative coefficients with A"},
    ])
    definitions.to_csv(OUT / "data" / "operator_definitions.csv", index=False)

    r1 = frame[frame["a_variant"] == "R1"]
    fig, axis = plt.subplots(figsize=(10.5, 5.0))
    values = [r1[r1["operator"] == operator]["cycle_x"].to_numpy(dtype=float) for operator in OPERATORS]
    axis.boxplot(values, tick_labels=OPERATORS, showfliers=False)
    axis.set_yscale("log")
    axis.set_ylabel("cycle_x = ||x2-x1||/||x1||")
    axis.set_title("R1: cycle consistency by operator")
    axis.tick_params(axis="x", rotation=25)
    axis.grid(axis="y", alpha=0.25, which="both")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_cycle_error_by_operator.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(2, 4, figsize=(15.0, 7.0))
    for axis, operator in zip(axes.ravel(), OPERATORS):
        subset = r1[r1["operator"] == operator]
        axis.scatter(subset["cycle_x"], subset["rel_l2_x1"], s=12, alpha=0.7, color="#1f77b4")
        axis.set_xscale("log")
        axis.set_xlabel("cycle_x")
        axis.set_ylabel("rel-L2 to HPCS")
        axis.set_title(operator)
        axis.grid(alpha=0.25, which="both")
    fig.suptitle("R1: cycle consistency is not accuracy")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_cycle_vs_truth.png", dpi=170)
    plt.close(fig)

    for operator in ["pca_ls", "pca_ridge_dd_raw", "pca_ridge_dd_shape", "pca_nnls"]:
        subset = r1[r1["operator"] == operator].sort_values("rel_l2_x1")
        picks = {
            "best": int(subset.iloc[0]["pair_index"]),
            "median": int(subset.iloc[len(subset) // 2]["pair_index"]),
            "worst": int(subset.iloc[-1]["pair_index"]),
        }
        fig, axes = plt.subplots(3, 1, figsize=(10.0, 9.0), sharex=True)
        for axis, (label, pair_index) in zip(axes, picks.items()):
            index = pair_index - 1
            truth_spectrum, x1, x2, y, y1, y2 = examples[(index, operator)]
            axis.plot(GRID, truth_spectrum, color="black", lw=2.0, label="HPCS truth")
            axis.plot(GRID, x1, color="#1f77b4", lw=1.3, label="x1 = R(y)")
            axis.plot(GRID, x2, color="#d62728", lw=1.0, linestyle="--", label="x2 = R(A x1)")
            axis.set_xlim(400, 780)
            axis.set_ylim(0, 1.05)
            axis.set_ylabel("peak-normalized")
            axis.set_title(f"{label}: pair {pair_index}, rel-L2 x1={rel_l2(x1, truth_spectrum):.4f}")
            axis.grid(alpha=0.25)
        axes[0].legend(fontsize=8, ncol=3, frameon=False)
        axes[-1].set_xlabel("wavelength (nm)")
        fig.suptitle(f"R1 {operator}: spectrum cycle examples")
        fig.tight_layout()
        fig.savefig(OUT / "figures" / f"fig_x_cycle_examples_{operator}.png", dpi=170)
        plt.close(fig)

        fig, axes = plt.subplots(3, 1, figsize=(10.0, 9.0), sharex=True)
        for axis, (label, pair_index) in zip(axes, picks.items()):
            index = pair_index - 1
            _, _, _, y, y1, y2 = examples[(index, operator)]
            channels = np.arange(len(CHANNELS))
            axis.plot(channels, y / max(np.max(y), EPS), color="black", marker="o", ms=3, label="measured y")
            axis.plot(channels, y1 / max(np.max(y1), EPS), color="#1f77b4", marker="o", ms=3, label="A x1")
            axis.plot(channels, y2 / max(np.max(y2), EPS), color="#d62728", marker="o", ms=3, linestyle="--", label="A x2")
            axis.set_xticks(channels)
            axis.set_xticklabels(CHANNELS, rotation=45, fontsize=7)
            axis.set_ylim(0, 1.05)
            axis.set_ylabel("normalized channel")
            axis.set_title(f"{label}: pair {pair_index}")
            axis.grid(alpha=0.25)
        axes[0].legend(fontsize=8, ncol=3, frameon=False)
        axes[-1].set_xlabel("channel")
        fig.suptitle(f"R1 {operator}: channel cycle examples")
        fig.tight_layout()
        fig.savefig(OUT / "figures" / f"fig_y_cycle_examples_{operator}.png", dpi=170)
        plt.close(fig)

    readme = [
        "# E4 idempotency test: 78 pairs",
        "",
        "Status: exploratory. Cycle consistency is not accuracy.",
        "",
        "## Inputs",
        "",
        "- 78 pairs: G0 10 + E4 68.",
        "- A variants: 20261117 R1, R2, R3, 10 nm grid.",
        "- TCS: raw/(gain*T_ms), no dark subtraction.",
        "- HPCS: per-sample peak-normalized, 400-780 nm, 10 nm.",
        "- Reconstruction excludes NIR; 12 channels are used.",
        "",
        "## Operators",
        "",
        "| operator | class | uses A |",
        "|---|---|---|",
        "| pinv | exact linear | yes |",
        "| ridge_1e-4/1e-3/1e-2 | regularized linear | yes |",
        "| pca_ls | physical prior | yes |",
        "| pca_ridge_dd_raw | data-driven, raw y | no |",
        "| pca_ridge_dd_shape | data-driven, L2-normalized y | no |",
        "| pca_nnls | constrained prior | yes |",
        "",
        "PCA k=8. Every fold excludes the test pair from PCA training and the data-driven Ridge fit.",
        "",
        "## Cycle",
        "",
        "```text",
        "x1 = R(y)",
        "x2 = R(A x1)",
        "cycle_x = ||x2 - x1|| / ||x1||",
        "cycle_y = ||A x2 - A x1|| / ||A x1||",
        "fidelity = ||A x1 - y|| / ||y||",
        "```",
        "",
        "No per-pass normalization is applied, so the pinv control remains an exact projection.",
        "",
        "## Expected",
        "",
        "- pinv: cycle_x near machine precision; otherwise code bug.",
        "- pca_ls: cycle_x near zero if unconstrained and AB has full column rank.",
        "- ridge: nonzero; regularization shrinks the cycle.",
        "- pca_nnls: exact if the unconstrained PCA-LS solution is nonnegative; otherwise active-set differences appear.",
        "- pca_ridge_dd_raw: nonzero; raw-y data-driven mapping does not use A in reconstruction and is sensitive to A scale.",
        "- pca_ridge_dd_shape: scale-aware data-driven control; use it to separate A-scale effects from non-idempotency.",
        "- cycle_x small does not imply rel-L2 small; use `idempotency_vs_truth.csv`.",
        "",
        "## Outputs",
        "",
        "- `data/pairs_78.csv`",
        "- `data/idempotency_per_sample.csv`",
        "- `data/idempotency_summary.csv`",
        "- `data/idempotency_by_batch.csv`",
        "- `data/idempotency_vs_truth.csv`",
        "- `data/operator_definitions.csv`",
        "- `figures/`",
        "",
        "## Results",
        "",
        "R1:",
        "",
        "```text",
        summary[summary["a_variant"] == "R1"].to_string(index=False),
        "```",
        "",
        "Cycle vs truth:",
        "",
        "```text",
        truth_frame[truth_frame["a_variant"] == "R1"].to_string(index=False),
        "```",
        "",
        "## Caveats",
        "",
        "- A absolute scale is not calibrated; x is compared after peak normalization only.",
        "- `pca_ridge_dd_raw` sees A*x1 outside its training scale; `pca_ridge_dd_shape` is the scale-aware control.",
        "- The same A is used in forward and inverse steps; a wrong A can still cycle.",
        "- A has rank at most 12 on 39 wavelengths; the nullspace is large.",
        "- 78 pairs are not independent; G0 and E4 have different acquisition conditions.",
        "- Do not present cycle consistency as method innovation or accuracy.",
        "",
    ]
    (OUT / "README.md").write_text("\n".join(readme), encoding="utf-8")
    print(f"wrote {OUT}")
    print(summary[summary["a_variant"] == "R1"].to_string(index=False))


if __name__ == "__main__":
    main()
