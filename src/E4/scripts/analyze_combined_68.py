#!/usr/bin/env python
"""Train PCA methods on batch1+batch2+batch3 and infer the current capture."""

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
DEFAULT_OUT = ROOT / "src" / "E4" / "processed" / "20261104_E4_pairs_68" / "combined_68"

spec = importlib.util.spec_from_file_location(
    "analysis", ROOT / "src" / "E4" / "scripts" / "analyze_31_pca.py"
)
analysis = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analysis)

METHODS = ["PCA", "PCA+Ridge", "PCA+XGBoost", "PCA+MLP"]
COLORS = {
    "PCA": "#1f77b4", "PCA+Ridge": "#2ca02c", "PCA+XGBoost": "#9467bd",
    "PCA+MLP": "#d62728",
}


def pairs(tcs_dir: Path, hpcs_dir: Path, label: str):
    tcs_paths = sorted(tcs_dir.glob("S*.CSV"))
    hpcs_paths = sorted(hpcs_dir.glob("OHS-*.csv"))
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
    b3_dir = root / "batch3_14" / "tcs"
    h3_dir = root / "batch3_14" / "hpcs"
    current_path = b3_dir / "CURRENT_S00015.CSV"
    out.mkdir(parents=True, exist_ok=True)
    t1, h1 = pairs(b1_dir, h1_dir, "batch1")
    t2, h2 = pairs(b2_dir, h2_dir, "batch2")
    t3, h3 = pairs(b3_dir, h3_dir, "batch3")
    all_tcs = t1 + t2 + t3
    all_hpcs = h1 + h2 + h3
    current = analysis.read_tcs(current_path)
    if len(all_tcs) != 68:
        raise SystemExit(f"expected 68 training pairs, got {len(all_tcs)}")
    if any(item["sat"] for item in all_tcs):
        raise SystemExit("saturated training pair present; stop")

    sensor = np.asarray([item["raw"] / (item["gain_value"] * item["T_ms"]) for item in all_tcs])
    truth = np.asarray([analysis.peak_normalize(item["spectrum"]) for item in all_hpcs])

    with (out / "pairing_68.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["batch", "tcs_id", "T_ms", "gain", "sat", "hpcs_file"])
        for label, tcs, hpcs in [("batch1", t1, h1), ("batch2", t2, h2), ("batch3", t3, h3)]:
            for t, h in zip(tcs, hpcs):
                writer.writerow([label, t["id"], t["T_ms"], t["gain"], t["sat"], h["path"]])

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
        for index, wavelength in enumerate(analysis.GRID):
            writer.writerow([float(wavelength), *[float(predictions[method][index]) for method in METHODS]])

    figure, axis = plt.subplots(figsize=(10, 5))
    for method in METHODS:
        axis.plot(analysis.GRID, predictions[method], color=COLORS[method], linewidth=1.5, label=method)
    axis.set_xlim(400, 780)
    axis.set_ylim(0, 1.05)
    axis.set_xlabel("wavelength (nm)")
    axis.set_ylabel("peak-normalized")
    axis.set_title(f"Current capture S{current['id']:05d}: reconstruction trained on 68 pairs")
    axis.grid(alpha=0.25)
    axis.legend(fontsize=8, ncol=5, frameon=False)
    figure.tight_layout()
    figure.savefig(out / "current_reconstruction.png", dpi=170)
    plt.close(figure)

    report = [
        "# Combined 68-pair training and current reconstruction",
        "",
        "Status: exploratory relative-shape output. No current HPCS truth.",
        "",
        f"- Training pairs: {len(all_tcs)} = batch1 31 + batch2 23 + batch3 14.",
        f"- Current sample: id={current['id']}, T={current['T_ms']:.2f} ms, gain={current['gain']}, sat={current['sat']}.",
        "- TCS input: raw/(gain*T).",
        "- HPCS target: peak-normalized, 400–780 nm, 1 nm.",
        "- PCA basis: 68 training HPCS only.",
        "- Current sample excluded from training.",
        "- Methods: PCA, PCA+Ridge, PCA+XGBoost, PCA+MLP.",
        "",
        "## Files",
        "",
        "- `pairing_68.csv`",
        "- `current_capture.csv`",
        "- `current_reconstruction.csv`",
        "- `current_reconstruction.png`",
        "- `report.md`",
        "",
        "## Caveats",
        "",
        "- 68 pairs remain small for MLP/XGBoost; exploratory.",
        "- Current frame has no HPCS reference; no accuracy claim.",
        "- Batch3 is included in file order as requested; timing was not used.",
        "",
    ]
    (out / "report.md").write_text("\n".join(report), encoding="utf-8")
    print(f"wrote {out}")
    print(f"current id={current['id']} T={current['T_ms']:.2f} gain={current['gain']}")


if __name__ == "__main__":
    main()
