#!/usr/bin/env python
"""Plot 18 random Gaussian-target LOO198 PCA+MLP reconstructions, 9 per figure."""

from __future__ import annotations

import csv
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.ndimage import gaussian_filter1d

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src" / "E4" / "scripts"))
import run_bspline_198 as rbs
import run_split_198 as rsplit

SRC = ROOT / "unarchived" / "20261125_E4_198_gauss15_loo"
OUT = SRC / "random18_examples"
PRED = SRC / "predictions" / "predicted_spectra_loo198.npz"
INDEX = SRC / "predictions" / "prediction_index.csv"
SIGMA_NM = 15.0
RANDOM_SEED = 20261125
N_SAMPLES = 18
PER_FIGURE = 9
GROUP_LABELS = {
    "NEW_20261125": "NEW119",
    "E4_20261104": "E4",
    "SUN_20261120": "SUN",
}


def row_peak_normalize(values: np.ndarray) -> np.ndarray:
    values = np.clip(np.asarray(values, dtype=float), 0.0, None)
    peaks = np.max(values, axis=-1, keepdims=True)
    output = np.zeros_like(values)
    np.divide(values, peaks, out=output, where=peaks > 1e-12)
    return output


def write_rows(rows: list[dict[str, object]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    pairs = {pair["pair_id"]: pair for pair in rsplit.load_pairs()}
    with INDEX.open(encoding="utf-8", newline="") as handle:
        index_rows = list(csv.DictReader(handle))
    payload = np.load(PRED)
    predictions = payload["PCA+MLP"]
    seeds = payload["PCA+MLP__seeds"]
    if predictions.shape != (len(seeds), len(index_rows), len(rbs.GRID1)):
        raise RuntimeError(f"prediction shape mismatch: {predictions.shape}")

    rng = np.random.default_rng(RANDOM_SEED)
    selected = np.sort(rng.choice(len(index_rows), size=N_SAMPLES, replace=False))
    example_rows = []
    spectra_rows = []
    for draw_order, sample_index in enumerate(selected, start=1):
        index_row = index_rows[int(sample_index)]
        pair = pairs[index_row["pair_id"]]
        raw = rbs.peak_normalize(rbs.hpcs_on_grid(pair["hpcs_path"]))
        smooth = row_peak_normalize(gaussian_filter1d(raw, sigma=SIGMA_NM, mode="reflect"))
        seed_predictions = predictions[:, int(sample_index), :]
        mean_prediction = row_peak_normalize(np.mean(seed_predictions, axis=0))
        primary = rbs.metrics(mean_prediction, smooth)
        secondary = rbs.metrics(mean_prediction, raw)
        seed_rel = np.asarray([
            rbs.metrics(seed_predictions[seed_index], smooth)["rel_l2"]
            for seed_index in range(len(seeds))
        ])
        example_rows.append({
            "draw_order": draw_order,
            "sample_index": int(sample_index),
            "pair_id": pair["pair_id"],
            "dataset": pair["dataset"],
            "batch": pair["batch"],
            "E_lx": pair["E_lx"],
            "CCT": pair["CCT"],
            "gauss_rel_l2": primary["rel_l2"],
            "gauss_sam_deg": primary["sam_deg"],
            "raw_rel_l2": secondary["rel_l2"],
            "raw_sam_deg": secondary["sam_deg"],
            "seed_rel_l2_mean": float(np.mean(seed_rel)),
            "seed_rel_l2_std": float(np.std(seed_rel)),
            "seed_rel_l2_min": float(np.min(seed_rel)),
            "seed_rel_l2_max": float(np.max(seed_rel)),
        })
        for wavelength_index, wavelength in enumerate(rbs.GRID1):
            row = {
                "draw_order": draw_order,
                "sample_index": int(sample_index),
                "pair_id": pair["pair_id"],
                "dataset": pair["dataset"],
                "batch": pair["batch"],
                "wavelength_nm": f"{float(wavelength):.1f}",
                "raw_truth": f"{float(raw[wavelength_index]):.12g}",
                "gauss_truth": f"{float(smooth[wavelength_index]):.12g}",
                "pred_mean": f"{float(mean_prediction[wavelength_index]):.12g}",
            }
            for seed, values in zip(seeds, seed_predictions):
                row[f"pred_seed_{int(seed)}"] = f"{float(values[wavelength_index]):.12g}"
            spectra_rows.append(row)

    write_rows(example_rows, OUT / "random18_examples.csv")
    write_rows(spectra_rows, OUT / "random18_spectra.csv")

    for figure_index in range(2):
        subset = example_rows[figure_index * PER_FIGURE:(figure_index + 1) * PER_FIGURE]
        fig, axes = plt.subplots(3, 3, figsize=(16, 11), squeeze=False)
        for panel_index, (axis, example) in enumerate(zip(axes.flat, subset)):
            sample_index = int(example["sample_index"])
            pair = pairs[example["pair_id"]]
            raw = rbs.peak_normalize(rbs.hpcs_on_grid(pair["hpcs_path"]))
            smooth = row_peak_normalize(gaussian_filter1d(raw, sigma=SIGMA_NM, mode="reflect"))
            seed_predictions = predictions[:, sample_index, :]
            mean_prediction = row_peak_normalize(np.mean(seed_predictions, axis=0))
            low = np.min(seed_predictions, axis=0)
            high = np.max(seed_predictions, axis=0)
            axis.fill_between(rbs.GRID1, low, high, color="#1f77b4", alpha=0.18, linewidth=0, label="5-seed range")
            axis.plot(rbs.GRID1, raw, color="black", lw=1.0, alpha=0.55, label="raw HPCS")
            axis.plot(rbs.GRID1, smooth, color="#7f7f7f", lw=1.7, label="Gaussian HPCS")
            axis.plot(rbs.GRID1, mean_prediction, color="#1f77b4", lw=1.8, label="Gaussian LOO pred")
            axis.set_title(
                f"#{example['draw_order']:02d} {example['pair_id']}\n"
                f"env rel-L2={float(example['gauss_rel_l2']):.3f}, raw={float(example['raw_rel_l2']):.3f}\n"
                f"Lux={example['E_lx']}, CCT={example['CCT']}",
                fontsize=8,
            )
            axis.set_xlim(400, 780)
            axis.set_ylim(0, 1.05)
            axis.set_xlabel("wavelength (nm)", fontsize=8)
            axis.set_ylabel("relative", fontsize=8)
            axis.tick_params(labelsize=7)
            if panel_index == 0:
                axis.legend(fontsize=7)
        fig.suptitle(
            f"Random 18 Gaussian LOO198 PCA+MLP — figure {figure_index + 1}/2\n"
            f"each panel: raw HPCS, Gaussian HPCS, 5-seed mean prediction, 5-seed range",
            fontsize=11,
        )
        fig.tight_layout(rect=[0, 0, 1, 0.96])
        fig.savefig(OUT / f"fig_random18_gauss15_pca_mlp_{figure_index + 1}.png", dpi=180)
        plt.close(fig)

    composition: dict[str, int] = {}
    for row in example_rows:
        composition[row["dataset"]] = composition.get(row["dataset"], 0) + 1
    lines = [
        "# Random 18 Gaussian LOO198 PCA+MLP examples",
        "",
        f"- Model: Gaussian-target LOO198 PCA+MLP, 5 seeds.",
        f"- Random seed: {RANDOM_SEED}.",
        f"- Samples: {N_SAMPLES}; figures 1 and 2 contain {PER_FIGURE} each.",
        f"- Composition: {composition}.",
        "- LOO predictions come from different per-fold models, not one deployed model.",
        "",
        "## Legend",
        "",
        "- Black thin line: raw HPCS reference.",
        "- Gray line: Gaussian-smoothed HPCS target; primary truth.",
        "- Blue thick line: 5-seed mean Gaussian-target prediction.",
        "- Light blue band: min-max range of the 5 seeds.",
        "",
        "## Metrics",
        "",
        "- `env rel-L2`: prediction vs Gaussian HPCS; primary.",
        "- `raw`: prediction vs raw HPCS; detail loss only.",
        "- `Lux`, `CCT`: HPCS metadata; not model inputs.",
        "",
        "## Caveats",
        "",
        "- NEW119 is same-source/session; LOO is optimistic for NEW119.",
        "- Random split is not involved here; this is LOO198.",
        "- No absolute SPD, Lux or CCT claim.",
    ]
    (OUT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT} composition={composition}", flush=True)


if __name__ == "__main__":
    main()
