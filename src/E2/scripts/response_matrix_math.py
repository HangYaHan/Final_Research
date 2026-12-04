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

OUT = ROOT / "unarchived" / "20261120_response_matrix_math"
RUNS = ("R1", "R2", "R3")
K = 8
SEED = 20261120
COLORS = {"E4_20261104": "#1f77b4", "G0_20261102": "#2ca02c", "SUN_20261120": "#d62728"}
LABELS = {"E4_20261104": "E4 68", "G0_20261102": "G0 LED 9", "SUN_20261120": "Sun 11"}


def ensure_dirs() -> None:
    for name in ["data", "figures"]:
        (OUT / name).mkdir(parents=True, exist_ok=True)


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def load_A(run: str) -> np.ndarray:
    _, matrix = pc.load_A(run)
    return matrix[pc.NON_NIR]


def row_space_projector(A: np.ndarray) -> np.ndarray:
    return A.T @ np.linalg.solve(A @ A.T, A)


def svd_rows() -> tuple[list[dict[str, object]], dict[str, np.ndarray]]:
    rows = []
    singular = {}
    for run in RUNS:
        A = load_A(run)
        values = np.linalg.svd(A, compute_uv=False)
        singular[run] = values
        energy = np.cumsum(values ** 2) / np.sum(values ** 2)
        effective = int(np.searchsorted(energy, 0.99) + 1)
        for index, value in enumerate(values, start=1):
            rows.append({
                "run": run,
                "index": index,
                "singular_value": float(value),
                "cumulative_energy": float(energy[index - 1]),
                "condition_number": float(values[0] / values[-1]),
                "effective_rank_99pct": effective,
            })
    return rows, singular


def observability_rows() -> tuple[list[dict[str, object]], dict[str, np.ndarray]]:
    rows = []
    observability = {}
    for run in RUNS:
        A = load_A(run)
        P = row_space_projector(A)
        diagonal = np.diag(P)
        observability[run] = diagonal
        for wavelength, value in zip(pc.GRID, diagonal):
            rows.append({"run": run, "wavelength_nm": float(wavelength), "observable_fraction": float(value)})
    return rows, observability


def sample_nullspace_rows(pairs: list[dict[str, object]], A: np.ndarray) -> list[dict[str, object]]:
    P = row_space_projector(A)
    P_null = np.eye(A.shape[1]) - P
    truth = pc.truth_matrix(pairs, pc.GRID)
    truth1 = pc.truth_matrix(pairs, pc.GRID1)
    mask_window = (pc.GRID >= 750.0) & (pc.GRID <= 770.0)
    mask_red = (pc.GRID >= 740.0) & (pc.GRID <= 780.0)
    red_wavelengths = pc.GRID[mask_red]
    rows = []
    for index, pair in enumerate(pairs):
        vector = truth[index]
        full = float(np.linalg.norm(P_null @ vector) / max(np.linalg.norm(vector), pc.EPS))
        window = np.zeros_like(vector)
        window[mask_window] = vector[mask_window]
        window_ratio = float(np.linalg.norm(P_null @ window) / max(np.linalg.norm(window), pc.EPS))
        segment = vector[mask_red]
        coefficients = np.polyfit(red_wavelengths, segment, 2)
        baseline = np.polyval(coefficients, red_wavelengths)
        detrended = np.zeros_like(vector)
        detrended[mask_red] = segment - baseline
        detrended_ratio = float(np.linalg.norm(P_null @ detrended) / max(np.linalg.norm(detrended), pc.EPS))
        window1 = (pc.GRID1 >= 740.0) & (pc.GRID1 <= 780.0)
        segment1 = truth1[index][window1]
        depth = float((np.max(segment1) - np.min(segment1)) / max(np.max(segment1), pc.EPS))
        rows.append({
            "pair_id": pair["pair_id"],
            "dataset": pair["dataset"],
            "batch": pair["batch"],
            "nullspace_full_spectrum": full,
            "nullspace_750_770": window_ratio,
            "nullspace_detrended_740_780": detrended_ratio,
            "red_window_dip_depth": depth,
        })
    return rows


def pca_condition_rows(pairs: list[dict[str, object]]) -> tuple[list[dict[str, object]], dict[str, float], np.ndarray]:
    e4 = [pair for pair in pairs if pair["dataset"] == "E4_20261104"]
    train79 = [pair for pair in pairs if pair["dataset"] != "G0_20261102"]
    rows = []
    conditions = {}
    for basis_name, subset in [("E4_68", e4), ("train_79", train79)]:
        truth = pc.truth_matrix(subset, pc.GRID)
        basis = PCA(n_components=K, random_state=SEED).fit(truth).components_
        for run in RUNS:
            A = load_A(run)
            design = A @ basis.T
            values = np.linalg.svd(design, compute_uv=False)
            condition = float(values[0] / values[-1])
            rows.append({
                "basis": basis_name, "run": run, "condition_number": condition,
                "min_singular": float(values[-1]), "max_singular": float(values[0]),
            })
            if basis_name == "E4_68" and run == "R1":
                conditions["E4_68_R1"] = condition
    e4_basis = PCA(n_components=K, random_state=SEED).fit(pc.truth_matrix(e4, pc.GRID))
    return rows, conditions, e4_basis


def error_budget_rows(
    pairs: list[dict[str, object]],
    nullspace_rows: list[dict[str, object]],
    e4_basis: PCA,
    conditions: dict[str, float],
) -> list[dict[str, object]]:
    sun = [pair for pair in pairs if pair["dataset"] == pc.SUN_DATASET]
    truth = pc.truth_matrix(sun, pc.GRID)
    scores = e4_basis.transform(truth)
    reconstructed = e4_basis.inverse_transform(scores)
    representation = np.linalg.norm(reconstructed - truth, axis=1) / np.linalg.norm(truth, axis=1)
    sun_null = np.asarray([
        row["nullspace_full_spectrum"] for row in nullspace_rows if row["dataset"] == pc.SUN_DATASET
    ])
    sun_window = np.asarray([
        row["nullspace_750_770"] for row in nullspace_rows if row["dataset"] == pc.SUN_DATASET
    ])
    return [
        {"term": "A-only full spectrum lower bound", "value": float(np.median(sun_null)), "scope": "sun full 400-780 nm"},
        {"term": "A-only 750-770 nm lower bound", "value": float(np.median(sun_window)), "scope": "sun narrow red window"},
        {"term": "PCA k=8 representation residual", "value": float(np.median(representation)), "scope": "sun vs E4 68 basis"},
        {"term": "Observed external rel-L2", "value": 0.47668462423284436, "scope": "sun train68, best Ridge/MLP median"},
        {"term": "AB condition number", "value": conditions.get("E4_68_R1", float("nan")), "scope": "E4 68 PCA k=8, A=R1"},
    ]


def plot_singular(singular: dict[str, np.ndarray]) -> None:
    fig, axis = plt.subplots(figsize=(7.6, 4.4))
    for run in RUNS:
        axis.plot(np.arange(1, len(singular[run]) + 1), singular[run], marker="o", ms=3, lw=1.3, label=run)
    axis.set_yscale("log")
    axis.set_xlabel("singular value index")
    axis.set_ylabel("singular value (log scale)")
    axis.set_title("A singular values: 12 non-NIR channels x 39 wavelengths")
    axis.grid(alpha=0.25, which="both")
    axis.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_singular_values_A.png", dpi=180)
    plt.close(fig)


def plot_observability(observability: dict[str, np.ndarray]) -> None:
    fig, axis = plt.subplots(figsize=(8.0, 4.4))
    for run in RUNS:
        axis.plot(pc.GRID, observability[run], marker="o", ms=3, lw=1.3, label=run)
    axis.axvspan(750, 780, color="#d62728", alpha=0.08, label="750-780 nm")
    axis.set_xlim(400, 780)
    axis.set_ylim(0, 0.7)
    axis.set_xlabel("wavelength (nm)")
    axis.set_ylabel("diag(P_row)")
    axis.set_title("Per-wavelength observable fraction from A")
    axis.grid(alpha=0.25)
    axis.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_observability_vs_wavelength.png", dpi=180)
    plt.close(fig)


def plot_nullspace_by_group(nullspace_rows: list[dict[str, object]]) -> None:
    frame = pd.DataFrame(nullspace_rows)
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.2))
    datasets = ["E4_20261104", "G0_20261102", "SUN_20261120"]
    for axis, column, title in [
        (axes[0], "nullspace_full_spectrum", "Full 400-780 nm"),
        (axes[1], "nullspace_750_770", "750-770 nm window"),
    ]:
        values = [frame[frame["dataset"] == dataset][column].to_numpy(dtype=float) for dataset in datasets]
        axis.boxplot(values, tick_labels=[LABELS[dataset] for dataset in datasets], showfliers=False)
        for index, dataset in enumerate(datasets, start=1):
            points = frame[frame["dataset"] == dataset][column].to_numpy(dtype=float)
            axis.scatter(np.full(len(points), index) + np.linspace(-0.08, 0.08, len(points)),
                         points, s=10, alpha=0.6, color=COLORS[dataset])
        axis.set_ylabel("nullspace energy ratio")
        axis.set_title(title)
        axis.set_ylim(0, 1.0)
        axis.grid(axis="y", alpha=0.25)
    fig.suptitle("How much of the spectrum is invisible to A")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_nullspace_ratio_by_group.png", dpi=180)
    plt.close(fig)


def representative_sun(pairs: list[dict[str, object]], nullspace_rows: list[dict[str, object]]) -> dict[str, object]:
    frame = pd.DataFrame(nullspace_rows)
    sun_rows = frame[frame["dataset"] == pc.SUN_DATASET].copy()
    target = float(sun_rows["nullspace_full_spectrum"].median())
    sun_rows["distance"] = (sun_rows["nullspace_full_spectrum"] - target).abs()
    pair_id = str(sun_rows.sort_values("distance").iloc[0]["pair_id"])
    return next(pair for pair in pairs if pair["pair_id"] == pair_id)


def plot_sun_762(pair: dict[str, object], A: np.ndarray) -> list[dict[str, object]]:
    P = row_space_projector(A)
    truth1 = pc.truth_matrix([pair], pc.GRID1)[0]
    truth10 = pc.truth_matrix([pair], pc.GRID)[0]
    projection10 = P @ truth10
    projection1 = np.interp(pc.GRID1, pc.GRID, projection10)
    null1 = truth1 - projection1
    rows = []
    for wavelength, truth, projection, residual in zip(pc.GRID1, truth1, projection1, null1):
        rows.append({
            "pair_id": pair["pair_id"], "wavelength_nm": float(wavelength),
            "truth": float(truth), "row_space_projection": float(projection),
            "nullspace_residual": float(residual),
        })
    fig, axes = plt.subplots(1, 2, figsize=(12.0, 4.4))
    axes[0].plot(pc.GRID1, truth1, color="black", lw=1.8, label="HPCS truth")
    axes[0].plot(pc.GRID1, projection1, color="#1f77b4", lw=1.3, label="row-space projection")
    axes[0].set_xlim(400, 780)
    axes[0].set_xlabel("wavelength (nm)")
    axes[0].set_ylabel("peak-normalized")
    axes[0].set_title(f"{pair['pair_id']}: full spectrum")
    axes[0].grid(alpha=0.25)
    axes[0].legend(frameon=False, fontsize=8)
    axes[1].plot(pc.GRID1, truth1, color="black", lw=1.8, label="HPCS truth")
    axes[1].plot(pc.GRID1, projection1, color="#1f77b4", lw=1.3, label="row-space projection")
    axes[1].plot(pc.GRID1, null1, color="#d62728", lw=1.0, linestyle="--", label="nullspace residual")
    axes[1].axvspan(750, 770, color="#d62728", alpha=0.08)
    axes[1].set_xlim(730, 790)
    axes[1].set_xlabel("wavelength (nm)")
    axes[1].set_ylabel("peak-normalized")
    axes[1].set_title("zoom: 762 nm O2 A-band")
    axes[1].grid(alpha=0.25)
    axes[1].legend(frameon=False, fontsize=8)
    fig.suptitle("Sun spectrum: observable projection and invisible residual")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_sun_762nm_nullspace.png", dpi=180)
    plt.close(fig)
    return rows


def plot_error_budget(budget: list[dict[str, object]]) -> None:
    selected = [
        row for row in budget
        if row["term"] in {
            "A-only full spectrum lower bound",
            "A-only 750-770 nm lower bound",
            "PCA k=8 representation residual",
            "Observed external rel-L2",
        }
    ]
    labels = ["A-only\nfull", "A-only\n750-770", "PCA k8\nrepresentation", "observed\nexternal"]
    values = [float(row["value"]) for row in selected]
    colors = ["#1f77b4", "#d62728", "#ff7f0e", "#444444"]
    fig, axis = plt.subplots(figsize=(8.4, 4.5))
    bars = axis.bar(labels, values, color=colors)
    for bar, value in zip(bars, values):
        axis.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.015,
                  f"{value:.3f}", ha="center", va="bottom", fontsize=8)
    axis.set_ylabel("dimensionless error ratio")
    axis.set_ylim(0, max(values) * 1.25)
    axis.set_title("Error budget: dimensionless terms, not additive")
    axis.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_error_budget.png", dpi=180)
    plt.close(fig)


def plot_ab_condition(condition_rows: list[dict[str, object]]) -> None:
    frame = pd.DataFrame(condition_rows)
    fig, axis = plt.subplots(figsize=(7.8, 4.2))
    positions = np.arange(2)
    width = 0.24
    for offset, run in zip([-width, 0.0, width], RUNS):
        subset = frame[frame["run"] == run]
        values = [
            float(subset[subset["basis"] == basis]["condition_number"].iloc[0])
            for basis in ["E4_68", "train_79"]
        ]
        axis.bar(positions + offset, values, width=width, label=run)
    axis.set_xticks(positions)
    axis.set_xticklabels(["E4 68 basis", "train 79 basis"])
    axis.set_ylabel("condition number of A B_k")
    axis.set_title("PCA k=8 design conditioning")
    axis.grid(axis="y", alpha=0.25)
    axis.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_ab_condition.png", dpi=180)
    plt.close(fig)


def main() -> None:
    ensure_dirs()
    pairs = pc.load_pairs()
    A = load_A("R1")

    singular_rows, singular = svd_rows()
    write_csv(OUT / "data" / "A_singular_values.csv", singular_rows)
    observability_rows_data, observability = observability_rows()
    write_csv(OUT / "data" / "observability.csv", observability_rows_data)
    nullspace_rows = sample_nullspace_rows(pairs, A)
    write_csv(OUT / "data" / "nullspace_per_sample.csv", nullspace_rows)
    frame = pd.DataFrame(nullspace_rows)
    summary = (
        frame.groupby("dataset", as_index=False)
        .agg(
            n=("pair_id", "size"),
            nullspace_full_median=("nullspace_full_spectrum", "median"),
            nullspace_full_max=("nullspace_full_spectrum", "max"),
            nullspace_750_770_median=("nullspace_750_770", "median"),
            nullspace_detrended_740_780_median=("nullspace_detrended_740_780", "median"),
            red_window_dip_depth_median=("red_window_dip_depth", "median"),
        )
    )
    summary.to_csv(OUT / "data" / "nullspace_summary.csv", index=False)
    condition_rows, conditions, e4_basis = pca_condition_rows(pairs)
    write_csv(OUT / "data" / "ab_condition.csv", condition_rows)
    budget = error_budget_rows(pairs, nullspace_rows, e4_basis, conditions)
    write_csv(OUT / "data" / "error_budget.csv", budget)

    plot_singular(singular)
    plot_observability(observability)
    plot_nullspace_by_group(nullspace_rows)
    representative = representative_sun(pairs, nullspace_rows)
    sun_rows = plot_sun_762(representative, A)
    write_csv(OUT / "data" / "sun_762nm_example.csv", sun_rows)
    plot_error_budget(budget)
    plot_ab_condition(condition_rows)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
