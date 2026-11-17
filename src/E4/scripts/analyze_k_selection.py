#!/usr/bin/env python
"""Select PCA K for the 68 HPCS spectra using explained variance and representation error."""

from __future__ import annotations

import argparse
import csv
import importlib.util
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.decomposition import PCA

ROOT = Path(__file__).resolve().parents[3]
PAIR_ROOT = ROOT / "src" / "E4" / "raw" / "20261104_E4_pairs_68"
DEFAULT_OUT = ROOT / "unarchived" / "20261110_E4_K_selection"
BATCHES = ("batch1_31", "batch2_23", "batch3_14")
K_MAX = 30
K_PLOT_MAX = 20

spec = importlib.util.spec_from_file_location(
    "analysis", ROOT / "src" / "E4" / "scripts" / "analyze_31_pca.py"
)
analysis = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analysis)


def load_spectra() -> tuple[list[str], np.ndarray]:
    paths: list[Path] = []
    for batch in BATCHES:
        paths.extend(sorted((PAIR_ROOT / batch / "hpcs").glob("OHS-*.csv")))
    if len(paths) != 68:
        raise SystemExit(f"expected 68 HPCS spectra, got {len(paths)}")
    names = [path.name for path in paths]
    spectra = [analysis.peak_normalize(analysis.read_ohs(path)["spectrum"]) for path in paths]
    return names, np.asarray(spectra, dtype=float)


def reconstruct(spectra: np.ndarray, mean: np.ndarray, components: np.ndarray, k: int) -> np.ndarray:
    scores = (spectra - mean) @ components[:k].T
    return mean + scores @ components[:k]


def scores(prediction: np.ndarray, truth: np.ndarray) -> tuple[float, float]:
    values = analysis.metrics(prediction, truth)
    return float(values["rel_l2"]), float(values["sam_deg"])


def aggregate(values: list[float]) -> tuple[float, float, float]:
    array = np.asarray(values, dtype=float)
    return float(np.mean(array)), float(np.median(array)), float(np.percentile(array, 75))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)

    names, spectra = load_spectra()
    n_samples = len(spectra)
    pca = PCA(n_components=K_MAX, svd_solver="full").fit(spectra)

    sweep_rows: list[dict[str, object]] = []
    per_sample_rows: list[dict[str, object]] = []
    in_sample_values: dict[int, list[tuple[float, float]]] = {k: [] for k in range(1, K_MAX + 1)}
    for k in range(1, K_MAX + 1):
        prediction = reconstruct(spectra, pca.mean_, pca.components_, k)
        for name, pred, truth in zip(names, prediction, spectra):
            rel_l2, sam_deg = scores(pred, truth)
            in_sample_values[k].append((rel_l2, sam_deg))
            per_sample_rows.append({
                "fold_type": "in_sample", "k": k, "hpcs_file": name,
                "rel_l2": f"{rel_l2:.8f}", "sam_deg": f"{sam_deg:.8f}",
            })

    loo_values: dict[int, list[tuple[float, float]]] = {k: [] for k in range(1, K_MAX + 1)}
    for index in range(n_samples):
        train = np.delete(spectra, index, axis=0)
        fold = PCA(n_components=K_MAX, svd_solver="full").fit(train)
        for k in range(1, K_MAX + 1):
            prediction = reconstruct(spectra[index:index + 1], fold.mean_, fold.components_, k)[0]
            rel_l2, sam_deg = scores(prediction, spectra[index])
            loo_values[k].append((rel_l2, sam_deg))
            per_sample_rows.append({
                "fold_type": "loo", "k": k, "hpcs_file": names[index],
                "rel_l2": f"{rel_l2:.8f}", "sam_deg": f"{sam_deg:.8f}",
            })

    cumulative = np.cumsum(pca.explained_variance_ratio_)
    for k in range(1, K_MAX + 1):
        i_l2 = [item[0] for item in in_sample_values[k]]
        i_sam = [item[1] for item in in_sample_values[k]]
        l_l2 = [item[0] for item in loo_values[k]]
        l_sam = [item[1] for item in loo_values[k]]
        sweep_rows.append({
            "k": k,
            "ev_ratio": f"{float(pca.explained_variance_ratio_[k - 1]):.12f}",
            "cumulative_ev": f"{float(cumulative[k - 1]):.12f}",
            "insample_rel_l2_mean": f"{np.mean(i_l2):.8f}",
            "insample_rel_l2_median": f"{np.median(i_l2):.8f}",
            "insample_rel_l2_q75": f"{aggregate(i_l2)[2]:.8f}",
            "loo_rel_l2_mean": f"{np.mean(l_l2):.8f}",
            "loo_rel_l2_median": f"{np.median(l_l2):.8f}",
            "loo_rel_l2_q75": f"{aggregate(l_l2)[2]:.8f}",
            "insample_sam_mean": f"{np.mean(i_sam):.8f}",
            "insample_sam_median": f"{np.median(i_sam):.8f}",
            "loo_sam_mean": f"{np.mean(l_sam):.8f}",
            "loo_sam_median": f"{np.median(l_sam):.8f}",
        })

    with (out / "k_sweep.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(sweep_rows[0].keys()))
        writer.writeheader()
        writer.writerows(sweep_rows)

    with (out / "per_sample_representation_error.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(per_sample_rows[0].keys()))
        writer.writeheader()
        writer.writerows(per_sample_rows)

    ks = np.arange(1, K_MAX + 1)
    in_l2 = np.asarray([float(row["insample_rel_l2_mean"]) for row in sweep_rows])
    loo_l2 = np.asarray([float(row["loo_rel_l2_mean"]) for row in sweep_rows])
    in_sam = np.asarray([float(row["insample_sam_mean"]) for row in sweep_rows])
    loo_sam = np.asarray([float(row["loo_sam_mean"]) for row in sweep_rows])
    in_l2_q75 = np.asarray([float(row["insample_rel_l2_q75"]) for row in sweep_rows])
    loo_l2_q75 = np.asarray([float(row["loo_rel_l2_q75"]) for row in sweep_rows])

    threshold_ks = {}
    for threshold in (0.95, 0.99, 0.999):
        hits = np.where(cumulative >= threshold)[0]
        threshold_ks[threshold] = int(hits[0] + 1) if len(hits) else K_MAX
    k_loo_best = int(np.argmin(loo_l2) + 1)
    loo_min = float(np.min(loo_l2))
    plateau = np.where(loo_l2 <= loo_min * 1.05)[0]
    k_loo_plateau = int(plateau[0] + 1) if len(plateau) else K_MAX
    k_default = threshold_ks[0.999]

    fig, axis = plt.subplots(figsize=(7.5, 4.5))
    axis.plot(ks, cumulative, marker="o", markersize=3, color="#1f77b4")
    for threshold, color in ((0.95, "#2ca02c"), (0.99, "#ff7f0e"), (0.999, "#d62728")):
        k = threshold_ks[threshold]
        axis.axhline(threshold, color=color, linestyle="--", linewidth=1, alpha=0.7)
        if k <= K_PLOT_MAX:
            axis.axvline(k, color=color, linestyle=":", linewidth=1, alpha=0.7)
            axis.annotate(f"K={k}", (k, threshold), xytext=(4, -12),
                          textcoords="offset points", color=color, fontsize=8)
    axis.set_xlim(1, K_PLOT_MAX)
    axis.set_ylim(0.6, 1.005)
    axis.set_xlabel("K")
    axis.set_ylabel("cumulative explained variance")
    axis.set_title("68 HPCS spectra: cumulative explained variance")
    axis.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out / "fig_cumulative_variance.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.2))
    axes[0].plot(ks, in_l2, color="#1f77b4", label="in-sample")
    axes[0].fill_between(ks, in_l2, in_l2_q75, color="#1f77b4", alpha=0.12)
    axes[0].plot(ks, loo_l2, color="#d62728", label="LOO")
    axes[0].fill_between(ks, loo_l2, loo_l2_q75, color="#d62728", alpha=0.12)
    axes[0].set_xlim(1, K_PLOT_MAX)
    axes[0].set_xlabel("K")
    axes[0].set_ylabel("relative L2")
    axes[0].set_title("Spectral representation error")
    axes[0].grid(alpha=0.25)
    axes[0].legend(frameon=False, fontsize=8)
    axes[1].plot(ks, in_sam, color="#1f77b4", label="in-sample")
    axes[1].plot(ks, loo_sam, color="#d62728", label="LOO")
    axes[1].set_xlim(1, K_PLOT_MAX)
    axes[1].set_xlabel("K")
    axes[1].set_ylabel("SAM (deg)")
    axes[1].set_title("Spectral angle")
    axes[1].grid(alpha=0.25)
    axes[1].legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(out / "fig_representation_error.png", dpi=170)
    plt.close(fig)

    selected = sorted(set([1, 2, 3, 4, 5, 8, 10, 15, 20, 30, k_loo_best, k_loo_plateau,
                           threshold_ks[0.95], threshold_ks[0.99], threshold_ks[0.999]]))
    report = [
        "# 68 HPCS spectra: PCA K selection",
        "",
        "Status: exploratory. Peak-normalized relative shape only; no absolute SPD claim.",
        "",
        f"- Spectra: {n_samples} HPCS files, 400-780 nm, 1 nm grid.",
        f"- K range: 1-{K_MAX}.",
        "- Representation error: PCA projection/reprojection of HPCS spectra; TCS channels are not used.",
        "- Metrics are computed after peak normalization, consistent with `analyze_31_pca.py`.",
        "",
        "## Explained variance",
        "",
        f"- K at 95%: {threshold_ks[0.95]}",
        f"- K at 99%: {threshold_ks[0.99]}",
        f"- K at 99.9%: {threshold_ks[0.999]}",
        "",
        "## Representation error",
        "",
        f"- LOO minimum: K={k_loo_best}, rel-L2 mean={loo_min:.4f}, SAM mean={loo_sam[k_loo_best - 1]:.2f} deg.",
        f"- First K within 5% of LOO minimum: K={k_loo_plateau}.",
        f"- Suggested K (parsimonious): K={k_default}; 99.9% explained variance.",
        f"  - LOO rel-L2 mean={loo_l2[k_default - 1]:.4f}; SAM mean={loo_sam[k_default - 1]:.2f} deg.",
        f"  - From K=5 to K=8: LOO rel-L2 {loo_l2[4]:.4f} -> {loo_l2[7]:.4f}; cumulative EV {cumulative[4]:.6f} -> {cumulative[7]:.6f}.",
        f"- If pure representation precision is the goal: K={k_loo_plateau}; LOO rel-L2 mean={loo_l2[k_loo_plateau - 1]:.4f}.",
        f"- The LOO curve has no interior minimum in K=1-{K_MAX}; it keeps falling to the sweep boundary.",
        f"- Do not treat the LOO minimum or K={k_loo_plateau} as generalization evidence; near-duplicate spectra can drive this behavior.",
        "",
        "## Selected K values",
        "",
        "| K | cumulative EV | in-sample rel-L2 | LOO rel-L2 | LOO SAM (deg) |",
        "|---:|---:|---:|---:|---:|",
    ]
    for k in selected:
        row = sweep_rows[k - 1]
        report.append(
            f"| {k} | {float(row['cumulative_ev']):.6f} | "
            f"{float(row['insample_rel_l2_mean']):.4f} | "
            f"{float(row['loo_rel_l2_mean']):.4f} | "
            f"{float(row['loo_sam_mean']):.2f} |"
        )
    report.extend([
        "",
        "## Caveats",
        "",
        "- 68 spectra are not independent; repeated source families can inflate explained variance.",
        "- No physical source labels; this is not grouped validation.",
        "- Representation error is not the error of TCS-to-spectrum reconstruction.",
        "- Do not use these numbers as a formal E4 result.",
        "",
        "## Files",
        "",
        "- `k_sweep.csv`",
        "- `per_sample_representation_error.csv`",
        "- `fig_cumulative_variance.png`",
        "- `fig_representation_error.png`",
        "",
    ])
    (out / "report.md").write_text("\n".join(report), encoding="utf-8")
    print(f"wrote {out}")
    print(f"K95={threshold_ks[0.95]} K99={threshold_ks[0.99]} K99.9={threshold_ks[0.999]}")
    print(f"LOO best K={k_loo_best} rel-L2={loo_min:.4f}; plateau K={k_loo_plateau}; suggested K={k_default}")


if __name__ == "__main__":
    main()
