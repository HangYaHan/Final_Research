#!/usr/bin/env python
"""Export the mean spectrum and first 8 PCA components of the 68 HPCS spectra."""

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
DEFAULT_OUT = ROOT / "src" / "E4" / "processed" / "20261110_E4_PCA_basis_k8"
BATCHES = ("batch1_31", "batch2_23", "batch3_14")
K = 8

spec = importlib.util.spec_from_file_location(
    "analysis", ROOT / "src" / "E4" / "scripts" / "analyze_31_pca.py"
)
analysis = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analysis)

GRID = analysis.GRID


def load_spectra() -> tuple[list[str], np.ndarray]:
    paths: list[Path] = []
    for batch in BATCHES:
        paths.extend(sorted((PAIR_ROOT / batch / "hpcs").glob("OHS-*.csv")))
    if len(paths) != 68:
        raise SystemExit(f"expected 68 HPCS spectra, got {len(paths)}")
    names = [path.name for path in paths]
    spectra = [analysis.peak_normalize(analysis.read_ohs(path)["spectrum"]) for path in paths]
    return names, np.asarray(spectra, dtype=float)


def fix_sign(components: np.ndarray) -> np.ndarray:
    """Make the loading with the largest absolute value positive."""
    fixed = np.array(components, dtype=float, copy=True)
    for row in fixed:
        if row[np.argmax(np.abs(row))] < 0:
            row *= -1.0
    return fixed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    out = args.out.resolve()
    (out / "data").mkdir(parents=True, exist_ok=True)
    (out / "figures").mkdir(parents=True, exist_ok=True)

    names, spectra = load_spectra()
    pca = PCA(n_components=K, svd_solver="full").fit(spectra)
    mean = pca.mean_
    components = fix_sign(pca.components_)
    ev = pca.explained_variance_ratio_
    cumulative = np.cumsum(ev)
    peak_nm = float(GRID[int(np.argmax(mean))])

    with (out / "data" / "mean_spectrum.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", "mean"])
        for wavelength, value in zip(GRID, mean):
            writer.writerow([f"{float(wavelength):.1f}", f"{float(value):.8f}"])

    with (out / "data" / "pca_components_k8.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", *[f"PC{i}" for i in range(1, K + 1)]])
        for index, wavelength in enumerate(GRID):
            writer.writerow(
                [f"{float(wavelength):.1f}", *[f"{float(components[j, index]):.8f}" for j in range(K)]]
            )

    with (out / "data" / "pca_ev_k8.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["k", "ev_ratio", "cumulative_ev"])
        for j in range(K):
            writer.writerow([j + 1, f"{float(ev[j]):.12f}", f"{float(cumulative[j]):.12f}"])

    fig, axis = plt.subplots(figsize=(8.0, 4.4))
    axis.plot(GRID, mean, color="#1f77b4", lw=1.8)
    axis.axvline(peak_nm, color="#d62728", linestyle=":", lw=1)
    axis.annotate(f"peak {peak_nm:.0f} nm", (peak_nm, mean.max()), xytext=(6, -14),
                  textcoords="offset points", color="#d62728", fontsize=8)
    axis.set_xlim(400, 780)
    axis.set_xlabel("wavelength (nm)")
    axis.set_ylabel("mean (peak-normalized)")
    axis.set_title("68 HPCS spectra: mean spectrum (mu)")
    axis.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_mean_spectrum.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(2, 4, figsize=(12.0, 6.6), sharex=True)
    for j, axis in enumerate(axes.ravel()):
        axis.plot(GRID, components[j], color="#1f77b4", lw=1.5)
        axis.axhline(0.0, color="#444444", lw=0.8, linestyle="--", alpha=0.7)
        axis.set_xlim(400, 780)
        axis.set_title(f"PC{j + 1}  EV={ev[j] * 100:.2f}%", fontsize=9)
        axis.grid(alpha=0.2)
        if j % 4 == 0:
            axis.set_ylabel("loading")
        if j >= 4:
            axis.set_xlabel("wavelength (nm)")
    fig.suptitle("68 HPCS spectra: first 8 PCA components (peak-normalized)", fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_pca_bases_k8.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(8.0, 4.4))
    ks = np.arange(1, K + 1)
    axis.bar(ks, ev * 100.0, color="#1f77b4", alpha=0.85, label="individual EV")
    axis.set_xlabel("principal component")
    axis.set_ylabel("explained variance (%)")
    axis.set_xticks(ks)
    axis.grid(alpha=0.25, axis="y")
    twin = axis.twinx()
    twin.plot(ks, cumulative * 100.0, color="#d62728", marker="o", ms=3, lw=1.4,
              label="cumulative EV")
    twin.set_ylim(0, 105)
    twin.set_ylabel("cumulative explained variance (%)")
    twin.annotate(f"K=8: {cumulative[-1] * 100:.4f}%", (K, cumulative[-1] * 100.0),
                  xytext=(-70, -20), textcoords="offset points", color="#d62728", fontsize=8)
    axis.set_title("68 HPCS spectra: PCA explained variance (K=8)")
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_pca_ev_bar.png", dpi=170)
    plt.close(fig)

    readme = [
        "# 68 HPCS spectra: mean spectrum and PCA bases (K=8)",
        "",
        "Status: exploratory. Peak-normalized relative shape only; no absolute SPD claim.",
        "",
        f"- Spectra: {len(names)} HPCS files, 400-780 nm, 1 nm grid.",
        "- PCA fit on all 68 peak-normalized spectra, `svd_solver=full`.",
        "- Component sign convention: each PC is flipped so its largest-|loading| wavelength is positive.",
        f"- Mean spectrum peak: {peak_nm:.0f} nm; max {float(mean.max()):.4f}.",
        f"- Cumulative explained variance at K={K}: {float(cumulative[-1]):.8f}.",
        "",
        "## Files",
        "",
        "- `data/mean_spectrum.csv`",
        "- `data/pca_components_k8.csv`",
        "- `data/pca_ev_k8.csv`",
        "- `figures/fig_mean_spectrum.png`",
        "- `figures/fig_pca_bases_k8.png`",
        "- `figures/fig_pca_ev_bar.png`",
        "",
        "## Caveats",
        "",
        "- PCA components are statistical directions, not physical spectra; they can be negative.",
        "- Signs are an arbitrary plotting convention, not a result.",
        "- Inputs are peak-normalized, so the mean is not a physical lamp SPD.",
        "- 68 spectra are not independent; do not use as generalization evidence.",
        "",
    ]
    (out / "README.md").write_text("\n".join(readme), encoding="utf-8")

    print(f"wrote {out}")
    print(f"mean peak={peak_nm:.0f} nm max={float(mean.max()):.4f}")
    print(f"cumulative EV K={K}: {float(cumulative[-1]):.8f}")
    print("EV:", " ".join(f"{value:.6f}" for value in ev))


if __name__ == "__main__":
    main()
