from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import nnls
from sklearn.decomposition import PCA
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src" / "E2" / "scripts"))
sys.path.insert(0, str(ROOT / "src" / "E4" / "scripts"))
import mono_common as mono
import pair78_common as pairs_common

OUT = ROOT / "src" / "E4" / "processed" / "20261118_E4_mono_idempotency"
RUNS = mono.RUNS
CHANNELS = mono.CHANNELS
NON_NIR = mono.NON_NIR
EPS = mono.EPS
K = 8
SEED = 20261118
RIDGE_SCALES = [1e-4, 1e-3, 1e-2]
OPERATORS = ["pinv", "ridge_1e-4", "ridge_1e-3", "ridge_1e-2", "pca_ls", "pca_ridge_dd_raw", "pca_ridge_dd_shape", "pca_nnls"]


def peak_normalize(values: np.ndarray) -> np.ndarray:
    values = np.clip(np.asarray(values, dtype=float), 0.0, None)
    peak = float(np.max(values))
    if peak <= EPS:
        return np.zeros_like(values)
    return values / peak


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


def cycle_values(A: np.ndarray, x1: np.ndarray, x2: np.ndarray, y: np.ndarray) -> dict[str, float]:
    y1 = A @ x1
    y2 = A @ x2
    return {
        "cycle_x": float(np.linalg.norm(x2 - x1) / max(np.linalg.norm(x1), EPS)),
        "cycle_y": float(np.linalg.norm(y2 - y1) / max(np.linalg.norm(y1), EPS)),
        "fidelity": float(np.linalg.norm(y1 - y) / max(np.linalg.norm(y), EPS)),
        "scale_ratio_y1": float(np.linalg.norm(y1) / max(np.linalg.norm(y), EPS)),
    }


def main() -> None:
    (OUT / "data").mkdir(parents=True, exist_ok=True)
    (OUT / "figures").mkdir(parents=True, exist_ok=True)
    for old_figure in (OUT / "figures").glob("*.png"):
        old_figure.unlink()

    pair_data = pairs_common.load_pairs()
    truth = pairs_common.truth_matrix(pair_data)
    sensor = pairs_common.sensor_matrix(pair_data)[:, NON_NIR]
    pca = PCA(n_components=K, random_state=SEED).fit(truth)
    mu = pca.mean_
    basis = pca.components_
    coefficients = pca.transform(truth)
    scaler = StandardScaler().fit(sensor)
    model = Ridge(alpha=0.1).fit(scaler.transform(sensor), coefficients)
    sensor_norm = sensor / np.maximum(np.linalg.norm(sensor, axis=1, keepdims=True), EPS)
    scaler_shape = StandardScaler().fit(sensor_norm)
    model_shape = Ridge(alpha=0.1).fit(scaler_shape.transform(sensor_norm), coefficients)

    runs = mono.load_all()
    rows = []
    examples = {}
    for run in RUNS:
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
            for operator in OPERATORS:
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
                    "run": run,
                    "wavelength_nm": float(wavelength),
                    "operator": operator,
                    "T_ms": float(data["T_ms"][index]),
                    "gain": data["gain_label"][index],
                    "cycle_x": cycle["cycle_x"],
                    "cycle_y": cycle["cycle_y"],
                    "fidelity": cycle["fidelity"],
                    "scale_ratio_y1": cycle["scale_ratio_y1"],
                    "peak_x1_nm": float(wavelengths[int(np.argmax(p1))]),
                    "peak_x2_nm": float(wavelengths[int(np.argmax(p2))]),
                    "peak_shift_x1_nm": float(wavelengths[int(np.argmax(p1))] - wavelength),
                }
                rows.append(row)
                if run == "R1" and operator in {"pca_ls", "pca_ridge_dd_raw", "pca_ridge_dd_shape", "pca_nnls"}:
                    examples[(float(wavelength), operator)] = (
                        y.copy(), (A @ x1).copy(), (A @ x2).copy()
                    )

    frame = pd.DataFrame(rows)
    frame.to_csv(OUT / "data" / "mono_idempotency_per_point.csv", index=False)

    summary = (
        frame.groupby("operator", as_index=False)
        .agg(
            n=("wavelength_nm", "size"),
            cycle_x_median=("cycle_x", "median"),
            cycle_x_mean=("cycle_x", "mean"),
            cycle_x_q95=("cycle_x", lambda values: float(np.quantile(values, 0.95))),
            cycle_x_max=("cycle_x", "max"),
            cycle_y_median=("cycle_y", "median"),
            fidelity_median=("fidelity", "median"),
            scale_ratio_y1_median=("scale_ratio_y1", "median"),
            peak_shift_x1_median=("peak_shift_x1_nm", "median"),
        )
    )
    summary.to_csv(OUT / "data" / "mono_idempotency_summary.csv", index=False)

    by_run = (
        frame.groupby(["run", "operator"], as_index=False)
        .agg(
            n=("wavelength_nm", "size"),
            cycle_x_median=("cycle_x", "median"),
            cycle_x_max=("cycle_x", "max"),
            fidelity_median=("fidelity", "median"),
            scale_ratio_y1_median=("scale_ratio_y1", "median"),
        )
    )
    by_run.to_csv(OUT / "data" / "mono_idempotency_by_run.csv", index=False)

    definitions = pd.DataFrame([
        {"operator": "pinv", "class": "exact linear", "uses_A": True, "description": "Moore-Penrose pseudoinverse"},
        {"operator": "ridge_1e-4", "class": "regularized linear", "uses_A": True, "description": "Tikhonov with lambda = 1e-4 * trace(A^T A)/n"},
        {"operator": "ridge_1e-3", "class": "regularized linear", "uses_A": True, "description": "Tikhonov with lambda = 1e-3 * trace(A^T A)/n"},
        {"operator": "ridge_1e-2", "class": "regularized linear", "uses_A": True, "description": "Tikhonov with lambda = 1e-2 * trace(A^T A)/n"},
        {"operator": "pca_ls", "class": "physical prior", "uses_A": True, "description": "PCA k=8 prior, unconstrained LS with A"},
        {"operator": "pca_ridge_dd_raw", "class": "data-driven", "uses_A": False, "description": "PCA k=8 prior, Ridge trained on raw 78-pair sensor vectors; mono is OOD"},
        {"operator": "pca_ridge_dd_shape", "class": "data-driven", "uses_A": False, "description": "PCA k=8 prior, Ridge trained on L2-normalized 78-pair sensor vectors; scale-aware OOD control"},
        {"operator": "pca_nnls", "class": "constrained prior", "uses_A": True, "description": "PCA k=8 prior, nonnegative coefficients with A"},
    ])
    definitions.to_csv(OUT / "data" / "operator_definitions.csv", index=False)

    frame_r1 = frame[frame["run"] == "R1"]
    fig, axis = plt.subplots(figsize=(10.5, 5.2))
    values = [frame[frame["operator"] == operator]["cycle_x"].to_numpy(dtype=float) for operator in OPERATORS]
    axis.boxplot(values, tick_labels=OPERATORS, showfliers=False)
    axis.set_yscale("log")
    axis.set_ylabel("cycle_x = ||x2-x1||/||x1||")
    axis.set_title("Mono inputs: cycle consistency by operator")
    axis.tick_params(axis="x", rotation=25)
    axis.grid(axis="y", alpha=0.25, which="both")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_mono_cycle_by_operator.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(2, 4, figsize=(15.0, 7.0), sharex=True)
    for axis, operator in zip(axes.ravel(), OPERATORS):
        subset = frame[frame["operator"] == operator]
        for run in RUNS:
            values = subset[subset["run"] == run].sort_values("wavelength_nm")
            axis.plot(values["wavelength_nm"], np.maximum(values["cycle_x"], 1e-16), marker="o", ms=2.5, lw=1.1, label=run)
        axis.set_yscale("log")
        axis.set_title(operator)
        axis.set_xlabel("input wavelength (nm)")
        axis.set_ylabel("cycle_x")
        axis.grid(alpha=0.25, which="both")
        if operator == OPERATORS[0]:
            axis.legend(frameon=False, fontsize=7)
    fig.suptitle("Mono inputs: cycle vs wavelength")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_mono_cycle_vs_wavelength.png", dpi=170)
    plt.close(fig)

    selected_wavelengths = [400.0, 550.0, 650.0]
    fig, axes = plt.subplots(len(selected_wavelengths), 2, figsize=(13.0, 9.0), sharex=True, sharey=True)
    for row_index, wavelength in enumerate(selected_wavelengths):
        for col_index, operator in enumerate(["pca_ls", "pca_ridge_dd_shape"]):
            axis = axes[row_index, col_index]
            y, y1, y2 = examples[(wavelength, operator)]
            channels = np.arange(len(NON_NIR))
            axis.plot(channels, y / max(np.max(y), EPS), color="black", marker="o", ms=3, label="measured y")
            axis.plot(channels, y1 / max(np.max(y1), EPS), color="#1f77b4", marker="o", ms=3, label="A x1")
            axis.plot(channels, y2 / max(np.max(y2), EPS), color="#d62728", marker="o", ms=3, linestyle="--", label="A x2")
            axis.set_xticks(channels)
            axis.set_xticklabels([CHANNELS[i] for i in NON_NIR], rotation=45, fontsize=7)
            axis.set_ylim(0, 1.05)
            axis.set_title(f"{operator}, {wavelength:.0f} nm")
            axis.set_ylabel("normalized channel")
            axis.grid(alpha=0.25)
    axes[0, 0].legend(fontsize=8, ncol=3, frameon=False)
    for axis in axes[-1, :]:
        axis.set_xlabel("channel")
    fig.suptitle("R1 mono examples: y, A x1, A x2")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_mono_y_examples.png", dpi=170)
    plt.close(fig)

    readme = [
        "# E4 mono idempotency test",
        "",
        "Status: negative-control/tautology test. Mono input is an A column; cycle consistency is not accuracy.",
        "",
        "## Inputs",
        "",
        "- R1/R2/R3 10 nm mono scans used to build A.",
        "- 400-780 nm, 10 nm, 39 points per run; NIR excluded.",
        "- TCS: mean counts/(T*g); no dark subtraction.",
        "- A: same-run A matrix.",
        "- Prior: PCA k=8 fitted on 78 HPCS pairs; mono is not used for training.",
        "",
        "## Method",
        "",
        "```text",
        "x1 = R(y_j)",
        "x2 = R(A x1)",
        "cycle_x = ||x2 - x1|| / ||x1||",
        "cycle_y = ||A x2 - A x1|| / ||A x1||",
        "```",
        "",
        "## Results",
        "",
        "```text",
        summary.to_string(index=False),
        "```",
        "",
        "## How to read",
        "",
        "- Self mono inputs are exactly A columns up to a global scale.",
        "- pinv and pca_ls should cycle near machine precision; that is algebraic, not accuracy.",
        "- ridge cycles shrink with lambda.",
        "- pca_nnls may cycle exactly if the unconstrained solution is nonnegative; otherwise active-set differences appear.",
        "- Data-driven operators are out-of-distribution on mono inputs; their large cycles are not evidence about broadband performance.",
        "- Peak shifts are diagnostic only; single mono peaks do not measure resolution.",
        "",
        "## Outputs",
        "",
        "- `data/mono_idempotency_per_point.csv`",
        "- `data/mono_idempotency_summary.csv`",
        "- `data/mono_idempotency_by_run.csv`",
        "- `data/operator_definitions.csv`",
        "- `figures/`",
        "",
        "## Caveats",
        "",
        "- A absolute scale is not closed; do not compare fidelity across operators.",
        "- Mono input lies in A column space; the inverse is underdetermined.",
        "- No dark subtraction; slit/bandwidth/filter not fully logged.",
        "- Do not present cycle consistency as method innovation or accuracy.",
        "",
    ]
    (OUT / "README.md").write_text("\n".join(readme), encoding="utf-8")
    print(f"wrote {OUT}")
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
