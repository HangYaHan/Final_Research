#!/usr/bin/env python
"""Step 1: plot the 400-800 nm power curve and the raw/normalized response matrix."""

from __future__ import annotations

import argparse
import csv
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LogNorm

ROOT = Path(__file__).resolve().parents[3]
XLSX = ROOT / "unarchived" / "400-1100nm光功率数据汇总.xlsx"
EXPORT = ROOT / "unarchived" / "20261110_TCS3448_export" / "DATA"
DEFAULT_OUT = ROOT / "unarchived" / "20261111_A_step1"
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
WL_START = 400.0
WL_STEP = 5.0
N_POINTS = 81
SUSPECT = ((400.0, 470.0), (790.0, 800.0))
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def col_index(ref: str) -> int:
    letters = "".join(ch for ch in ref if ch.isalpha())
    value = 0
    for ch in letters:
        value = value * 26 + (ord(ch.upper()) - ord("A") + 1)
    return value - 1


def read_power_xlsx(path: Path) -> list[tuple[float, float, str]]:
    with zipfile.ZipFile(path) as archive:
        sheet = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
    rows: list[tuple[float, float, str]] = []
    for row in sheet.findall(".//m:row", NS):
        values: dict[int, str] = {}
        for cell in row.findall("m:c", NS):
            index = col_index(cell.attrib["r"])
            kind = cell.attrib.get("t")
            if kind == "inlineStr":
                node = cell.find("m:is/m:t", NS)
                values[index] = node.text if node is not None else ""
            else:
                node = cell.find("m:v", NS)
                values[index] = node.text if node is not None else ""
        if 0 not in values or 1 not in values:
            continue
        try:
            wavelength = float(values[0])
            power = float(values[1])
        except ValueError:
            continue
        rows.append((wavelength, power, values.get(2, "")))
    return rows


def load_export() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    paths = sorted(EXPORT.glob("S*.CSV"))
    if len(paths) != N_POINTS:
        raise SystemExit(f"expected {N_POINTS} TCS files, got {len(paths)}")
    rows = []
    for path in paths:
        with path.open(encoding="utf-8", newline="") as handle:
            rows.append(next(csv.DictReader(handle)))
    counts = np.asarray([[float(row[ch]) for ch in CHANNELS] for row in rows], dtype=float)
    exposure = np.asarray([float(row["integration_ms"]) / 1000.0 for row in rows], dtype=float)
    gain = np.asarray([float(row["gain"][1:]) for row in rows], dtype=float)
    return counts, exposure, gain


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    out = args.out.resolve()
    (out / "data").mkdir(parents=True, exist_ok=True)
    (out / "figures").mkdir(parents=True, exist_ok=True)

    wavelengths = WL_START + WL_STEP * np.arange(N_POINTS)
    power_rows = read_power_xlsx(XLSX)
    power_map = {
        round(wavelength): (power, note)
        for wavelength, power, note in power_rows
    }
    missing = [float(w) for w in wavelengths if round(float(w)) not in power_map]
    if missing:
        raise SystemExit(f"missing power points: {missing[:5]}")
    power = np.asarray([power_map[round(float(w))][0] for w in wavelengths], dtype=float)
    notes = [power_map[round(float(w))][1] for w in wavelengths]

    counts, exposure, gain = load_export()
    response = counts / (exposure[:, None] * gain[:, None] * power[:, None])
    matrix = (response * WL_STEP).T

    with (out / "data" / "power_400-800_step5.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", "power_uW", "note"])
        for wavelength, value, note in zip(wavelengths, power, notes):
            writer.writerow([f"{float(wavelength):.1f}", f"{float(value):.4f}", note])

    normalized = response.T / np.maximum(response.T.max(axis=1, keepdims=True), 1e-12)
    for name, data in (
        ("A_shape_400-800_step5.csv", matrix),
        ("R_response_400-800_step5.csv", response.T),
        ("R_shape_400-800_step5.csv", normalized),
    ):
        with (out / "data" / name).open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["wavelength_nm", *CHANNELS])
            for index, wavelength in enumerate(wavelengths):
                writer.writerow([f"{float(wavelength):.1f}", *[f"{float(data[j, index]):.10g}" for j in range(len(CHANNELS))]])

    fig, axis = plt.subplots(figsize=(8.2, 4.5))
    axis.plot(wavelengths, power, color="#1f77b4", lw=1.6, marker="o", ms=2.6)
    peak_index = int(np.argmax(power))
    axis.axvline(wavelengths[peak_index], color="#d62728", linestyle=":", lw=1)
    axis.annotate(
        f"peak {wavelengths[peak_index]:.0f} nm, {power[peak_index]:.1f} uW",
        (wavelengths[peak_index], power[peak_index]),
        xytext=(8, 10), textcoords="offset points", color="#d62728", fontsize=8,
    )
    axis.set_xlim(400, 800)
    axis.set_ylim(0, power.max() * 1.08)
    axis.set_xlabel("wavelength (nm)")
    axis.set_ylabel("optical power (uW)")
    axis.set_title("Monochromator output power, 400-800 nm, step 5 nm")
    axis.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_power_400-800.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(13.0, 5.2))
    extent = [WL_START - WL_STEP / 2, wavelengths[-1] + WL_STEP / 2, -0.5, len(CHANNELS) - 0.5]
    positive = matrix[matrix > 0]
    image_a = axes[0].imshow(
        np.ma.masked_less_equal(matrix, 0.0),
        aspect="auto", origin="lower", extent=extent,
        norm=LogNorm(vmin=float(positive.min()), vmax=float(positive.max())),
        cmap="viridis",
    )
    axes[0].set_title("Raw response matrix A = R * 5 nm")
    fig.colorbar(image_a, ax=axes[0], label="A (arb.)")

    image_r = axes[1].imshow(
        normalized, aspect="auto", origin="lower", extent=extent,
        vmin=0.0, vmax=1.0, cmap="magma",
    )
    axes[1].set_title("Row-normalized response R / peak")
    fig.colorbar(image_r, ax=axes[1], label="R / peak")

    for axis in axes:
        for lo, hi in SUSPECT:
            axis.axvspan(lo, hi, color="#888888", alpha=0.18)
        for boundary in (475, 790):
            axis.axvline(boundary, color="white", linestyle="--", lw=1.0, alpha=0.9)
        axis.set_xlabel("wavelength (nm)")
        axis.set_yticks(range(len(CHANNELS)))
        axis.set_yticklabels(CHANNELS, fontsize=8)
        axis.set_ylabel("channel")
        axis.set_xlim(397.5, 802.5)
    fig.suptitle("TCS3448 response matrix, 400-800 nm (grey = suspect segment)", fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_transmission_matrix_A.png", dpi=170)
    plt.close(fig)

    readme = [
        "# Step 1: 400-800 nm power curve and response matrix",
        "",
        "Status: exploratory. Relative scale only; no absolute SPD claim.",
        "",
        "## Assumptions",
        "",
        "- TCS scan order: S00001=400 nm, S00081=800 nm, step 5 nm.",
        "- Strict linearity assumed; dark set to 0; nominal T*g used.",
        "- R = counts / (T * g * P); A = R * dlambda, dlambda = 5 nm.",
        "- A keeps the cross-channel scale; R_response is raw; R_shape is row-normalized for shape only.",
        "",
        "## Files",
        "",
        "- `data/power_400-800_step5.csv`",
        "- `data/A_shape_400-800_step5.csv`",
        "- `data/R_response_400-800_step5.csv`",
        "- `data/R_shape_400-800_step5.csv` (row-normalized, row peak = 1)",
        "- `figures/fig_power_400-800.png`",
        "- `figures/fig_transmission_matrix_A.png`",
        "",
        "## Caveats",
        "",
        "- 400-470 nm and 790-800 nm are marked suspect: the two auto-exposure segments",
        "  do not stitch to the 475-785 nm segment by a single scale factor.",
        "- Grid is 5 nm; this is not a 1 nm resolution claim.",
        "- No repeats; no measurement-noise estimate.",
        "- Do not use this A as a final paper result before the suspect segments are resolved.",
        "",
    ]
    (out / "README.md").write_text("\n".join(readme), encoding="utf-8")

    print(f"wrote {out}")
    print(f"P: n={len(wavelengths)} peak={wavelengths[int(np.argmax(power))]:.0f} nm {power.max():.1f} uW")
    print(f"A shape={matrix.shape} R shape={response.T.shape}")
    print(f"A min/max={matrix.min():.4g}/{matrix.max():.4g}")


if __name__ == "__main__":
    main()
