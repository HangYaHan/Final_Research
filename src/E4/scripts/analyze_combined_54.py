#!/usr/bin/env python
"""Combine batch1+batch2 pairs, check superposition, and infer current frame."""

from __future__ import annotations

import argparse
import csv
import importlib.util
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(r"D:\Code\Final_Research")
PAIR_ROOT = ROOT / "src" / "E4" / "raw" / "20261104_E4_pairs_68"
DEFAULT_OUT = ROOT / "src" / "E4" / "processed" / "20261104_E4_pairs_68" / "combined_54"
GRID = np.arange(400.0, 781.0, 1.0)
METHODS = ["PCA", "PCA+Ridge", "PCA+XGBoost", "PCA+MLP"]
COLORS = {
    "PCA": "#1f77b4", "PCA+Ridge": "#2ca02c", "PCA+XGBoost": "#9467bd",
    "PCA+MLP": "#d62728",
}

spec = importlib.util.spec_from_file_location(
    "analysis", ROOT / "src" / "E4" / "scripts" / "analyze_31_pca.py"
)
analysis = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analysis)


def pair_batch(tcs_dir: Path, hpcs_dir: Path, label: str):
    tcs_paths = sorted(tcs_dir.glob("S*.CSV"))
    hpcs_paths = sorted(hpcs_dir.glob("OHS-*.csv"))
    if tcs_paths and tcs_paths[-1].name == "CURRENT_S00025.CSV":
        tcs_paths = tcs_paths[:-1]
    if len(tcs_paths) != len(hpcs_paths):
        raise SystemExit(f"{label}: TCS {len(tcs_paths)} != HPCS {len(hpcs_paths)}")
    tcs = [analysis.read_tcs(path) for path in tcs_paths]
    hpcs = [analysis.read_ohs(path) for path in hpcs_paths]
    return tcs, hpcs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-root", type=Path, default=PAIR_ROOT)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    root = args.data_root.resolve()
    out = args.out.resolve()
    b1_dir = root / "batch1_31" / "tcs"
    h1_dir = root / "batch1_31" / "hpcs"
    b2_dir = root / "batch2_23" / "tcs"
    h2_dir = root / "batch2_23" / "hpcs"
    current_path = b2_dir / "CURRENT_S00025.CSV"
    out.mkdir(parents=True, exist_ok=True)
    t1, h1 = pair_batch(b1_dir, h1_dir, "batch1")
    t2, h2 = pair_batch(b2_dir, h2_dir, "batch2")
    current = analysis.read_tcs(current_path)
    all_tcs = t1 + t2
    all_hpcs = h1 + h2
    if any(item["sat"] for item in all_tcs):
        raise SystemExit("saturated training pair present; stop")

    sensor = np.asarray([item["raw"] / (item["gain_value"] * item["T_ms"]) for item in all_tcs])
    truth = np.asarray([analysis.peak_normalize(item["spectrum"]) for item in all_hpcs])

    with (out / "pairing_54.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["batch", "tcs_id", "tcs_file", "T_ms", "gain", "sat", "hpcs_file"])
        for label, tcs, hpcs, base in [("batch1", t1, h1, b1_dir), ("batch2", t2, h2, b2_dir)]:
            for t, h in zip(tcs, hpcs):
                writer.writerow([label, t["id"], f"{base.name}/S{t['id']:05d}.CSV", t["T_ms"], t["gain"], t["sat"], h["path"]])

    # Superposition is checked on batch2 after deletion, as requested.
    triples = [("1+4->10", 1, 4, 10), ("1+7->11", 1, 7, 11), ("4+7->12", 4, 7, 12)]
    srows = []
    for name, a, b, c in triples:
        ai, bi, ci = a - 1, b - 1, c - 1
        for modal, vectors in [("TCS", sensor), ("HPCS", truth)]:
            summed = analysis.peak_normalize(vectors[ai] + vectors[bi])
            target = analysis.peak_normalize(vectors[ci])
            srows.append({
                "combination": name,
                "modality": modal,
                "a_pair": a,
                "b_pair": b,
                "target_pair": c,
                "rel_l2": analysis.rel_l2(summed, target),
                "sam_deg": analysis.sam_deg(summed, target),
                "pearson": float(np.corrcoef(summed, target)[0, 1]),
            })
    with (out / "superposition_check.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(srows[0].keys()))
        writer.writeheader()
        writer.writerows(srows)

    figure, axes = plt.subplots(2, 3, figsize=(16, 8), sharey=True)
    channel_index = np.arange(len(analysis.CHANNELS))
    for column, (name, a, b, c) in enumerate(triples):
        ai, bi, ci = a - 1, b - 1, c - 1
        tcs_target = analysis.peak_normalize(sensor[ci])
        tcs_sum = analysis.peak_normalize(sensor[ai] + sensor[bi])
        hpcs_target = analysis.peak_normalize(truth[ci])
        hpcs_sum = analysis.peak_normalize(truth[ai] + truth[bi])

        axes[0, column].plot(channel_index, tcs_target, color="black", marker="o", markersize=3, label="target")
        axes[0, column].plot(channel_index, tcs_sum, color="tab:blue", marker="x", markersize=3, label="sum")
        axes[0, column].set_xticks(channel_index)
        axes[0, column].set_xticklabels(analysis.CHANNELS, rotation=45, fontsize=7)
        axes[0, column].set_title(f"TCS {name}")
        axes[0, column].set_ylim(0, 1.05)
        axes[0, column].grid(alpha=0.25)
        axes[0, column].legend(fontsize=7, frameon=False)

        axes[1, column].plot(GRID, hpcs_target, color="black", linewidth=2.0, label="target")
        axes[1, column].plot(GRID, hpcs_sum, color="tab:orange", linewidth=1.4, label="sum")
        axes[1, column].set_xlim(400, 780)
        axes[1, column].set_ylim(0, 1.05)
        axes[1, column].set_title(f"HPCS {name}")
        axes[1, column].set_xlabel("wavelength (nm)")
        axes[1, column].grid(alpha=0.25)
        axes[1, column].legend(fontsize=7, frameon=False)
    axes[0, 0].set_ylabel("TCS peak-normalized")
    axes[1, 0].set_ylabel("HPCS peak-normalized")
    figure.suptitle("Superposition check: peak-normalized shapes")
    figure.tight_layout()
    figure.savefig(out / "fig_superposition.png", dpi=170)
    plt.close(figure)

    current_sensor = current["raw"] / (current["gain_value"] * current["T_ms"])
    predictions = analysis.fit_predict_fold(sensor, truth, current_sensor)

    with (out / "current_capture.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["sample_id", "ms", "T_ms", "gain", "sat", *analysis.CHANNELS])
        writer.writerow([current["id"], current["ms"], current["T_ms"], current["gain"], current["sat"],
                         *[int(v) for v in current["raw"]]])

    with (out / "current_reconstruction.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", *METHODS])
        for index, wavelength in enumerate(GRID):
            writer.writerow([float(wavelength), *[float(predictions[method][index]) for method in METHODS]])

    figure, axis = plt.subplots(figsize=(10, 5))
    for method in METHODS:
        axis.plot(GRID, predictions[method], color=COLORS[method], linewidth=1.5, label=method)
    axis.set_xlim(400, 780)
    axis.set_ylim(0, 1.05)
    axis.set_xlabel("wavelength (nm)")
    axis.set_ylabel("peak-normalized")
    axis.set_title(f"Current capture S{current['id']:05d}: reconstructed relative spectra")
    axis.grid(alpha=0.25)
    axis.legend(fontsize=8, ncol=5, frameon=False)
    figure.tight_layout()
    figure.savefig(out / "current_reconstruction.png", dpi=170)
    plt.close(figure)

    report = [
        "# Combined 54-pair reconstruction and superposition check",
        "",
        "Status: exploratory. Relative spectral shape only; no current HPCS truth.",
        "",
        f"- Training pairs: {len(all_tcs)} (batch1 31 + batch2 23).",
        f"- Current sample: id={current['id']}, T={current['T_ms']:.2f} ms, gain={current['gain']}, sat={current['sat']}.",
        "- TCS input: raw/(gain*T); HPCS target: peak-normalized.",
        "- PCA basis: training HPCS only; current not in training.",
        "- Methods: PCA, PCA+Ridge, PCA+XGBoost, PCA+MLP.",
        "",
        "## Superposition",
        "",
        "| combination | modality | rel-L2 | SAM deg | Pearson |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in srows:
        report.append(
            f"| {row['combination']} | {row['modality']} | {row['rel_l2']:.4f} | "
            f"{row['sam_deg']:.2f} | {row['pearson']:.4f} |"
        )
    report.extend([
        "",
        "## Files",
        "",
        "- `pairing_54.csv`",
        "- `superposition_check.csv`, `fig_superposition.png`",
        "- `current_capture.csv`, `current_reconstruction.csv`, `current_reconstruction.png`",
        "- `report.md`",
        "",
        "## Caveats",
        "",
        "- 54 pairs are still small; MLP/XGBoost are exploratory.",
        "- Current frame has no paired HPCS reference; no accuracy claim.",
        "- Superposition uses peak-normalized shape, not absolute amplitude.",
        "- Pair index 7 means the 7th pair after deleting original S00007.",
        "",
    ])
    (out / "report.md").write_text("\n".join(report), encoding="utf-8")
    print(f"wrote {out}")
    print("superposition")
    for row in srows:
        print(row["combination"], row["modality"], f"rel={row['rel_l2']:.4f}", f"SAM={row['sam_deg']:.2f}")


if __name__ == "__main__":
    main()
