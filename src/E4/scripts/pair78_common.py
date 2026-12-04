from __future__ import annotations

import csv
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
GRID = np.arange(400.0, 781.0, 10.0)
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
NON_NIR = [index for index, channel in enumerate(CHANNELS) if channel != "nir"]
GAINS = {
    "x0.5": 0.5, "x1": 1.0, "x2": 2.0, "x4": 4.0, "x8": 8.0,
    "x16": 16.0, "x32": 32.0, "x64": 64.0, "x128": 128.0,
    "x256": 256.0, "x512": 512.0, "x1024": 1024.0, "x2048": 2048.0,
}
EPS = 1e-12
A_FILES = {
    "R1": ROOT / "src" / "E2" / "processed" / "20261117_E2_mono_three_runs_replot" / "data" / "R1_A_shape.csv",
    "R2": ROOT / "src" / "E2" / "processed" / "20261117_E2_mono_three_runs_replot" / "data" / "R2_A_shape.csv",
    "R3": ROOT / "src" / "E2" / "processed" / "20261117_E2_mono_three_runs_replot" / "data" / "R3_A_shape.csv",
}
G0_PAIRING = ROOT / "src" / "G0" / "processed" / "20261102_pairing.csv"
G0_ROOT = ROOT / "src" / "G0" / "raw" / "20261102_G0_pairing"
E4_PAIRING = ROOT / "src" / "E4" / "processed" / "20261104_E4_pairs_68" / "68pairs_loo" / "pairing_68.csv"
E4_ROOT = ROOT / "src" / "E4" / "raw" / "20261104_E4_pairs_68"


def read_tcs(path: Path) -> dict[str, object]:
    with path.open(encoding="utf-8", newline="") as handle:
        row = next(csv.DictReader(handle))
    gain = row["gain"]
    return {
        "id": int(row["sample_id"]),
        "ms": int(row["ms"]),
        "T_ms": float(row["integration_ms"]),
        "gain": gain,
        "gain_value": GAINS[gain],
        "sat": int(row["sat"]),
        "raw": np.asarray([float(row[channel]) for channel in CHANNELS], dtype=float),
    }


def read_hpcs(path: Path) -> tuple[np.ndarray, np.ndarray]:
    text = path.read_text(encoding="gb18030", errors="replace")
    points: list[tuple[float, float]] = []
    for line in text.splitlines():
        fields = line.split(",")
        if len(fields) < 2:
            continue
        try:
            wavelength = float(fields[0])
            value = float(fields[1])
        except ValueError:
            continue
        points.append((wavelength, value))
    if not points:
        raise ValueError(f"no HPCS points: {path}")
    points.sort()
    wavelengths = np.asarray([wavelength for wavelength, _ in points], dtype=float)
    values = np.asarray([value for _, value in points], dtype=float)
    return wavelengths, values


def hpcs_on_grid(path: Path) -> np.ndarray:
    wavelengths, values = read_hpcs(path)
    return np.interp(GRID, wavelengths, values, left=0.0, right=0.0)


def peak_normalize(values: np.ndarray) -> np.ndarray:
    values = np.clip(np.asarray(values, dtype=float), 0.0, None)
    peak = float(np.max(values))
    if peak <= EPS:
        return np.zeros_like(values)
    return values / peak


def load_pairs() -> list[dict[str, object]]:
    pairs: list[dict[str, object]] = []

    g0 = pd.read_csv(G0_PAIRING, dtype=str)
    for _, row in g0.iterrows():
        if row["status"] != "paired":
            continue
        tcs_path = G0_ROOT / "tcs" / row["tcs_file"]
        hpcs_path = G0_ROOT / "hpcs" / row["hpcs_file"]
        if not tcs_path.exists() or not hpcs_path.exists():
            raise FileNotFoundError(f"missing G0 pair: {tcs_path} {hpcs_path}")
        pairs.append({
            "dataset": "G0_20261102",
            "batch": "G0",
            "label": row["label"],
            "tcs_id": int(row["tcs_id"]),
            "tcs_path": tcs_path,
            "hpcs_path": hpcs_path,
            "tcs": read_tcs(tcs_path),
            "hpcs": hpcs_on_grid(hpcs_path),
        })

    e4 = pd.read_csv(E4_PAIRING)
    for _, row in e4.iterrows():
        tcs_path = E4_ROOT / row["tcs_file"]
        hpcs_path = E4_ROOT / row["hpcs_file"]
        if not tcs_path.exists() or not hpcs_path.exists():
            raise FileNotFoundError(f"missing E4 pair: {tcs_path} {hpcs_path}")
        pairs.append({
            "dataset": "E4_20261104",
            "batch": row["batch"],
            "label": "E4_unknown",
            "tcs_id": int(row["tcs_id"]),
            "tcs_path": tcs_path,
            "hpcs_path": hpcs_path,
            "tcs": read_tcs(tcs_path),
            "hpcs": hpcs_on_grid(hpcs_path),
        })

    if len(pairs) != 78:
        raise RuntimeError(f"expected 78 pairs, got {len(pairs)}")
    for index, pair in enumerate(pairs, start=1):
        pair["pair_index"] = index
        pair["pair_id"] = f"{pair['dataset']}:{pair['batch']}:{int(pair['tcs_id']):05d}"
    return pairs


def load_A(variant: str) -> tuple[np.ndarray, np.ndarray]:
    path = A_FILES[variant]
    table = pd.read_csv(path, index_col=0)
    wavelengths = np.asarray([float(value) for value in table.columns], dtype=float)
    matrix = table.loc[CHANNELS].to_numpy(dtype=float)
    mask = np.isin(np.round(wavelengths, 6), np.round(GRID, 6))
    if int(mask.sum()) != len(GRID):
        raise RuntimeError(f"{variant}: A grid mismatch: {mask.sum()} of {len(GRID)}")
    matrix = matrix[:, mask]
    wavelengths = wavelengths[mask]
    order = np.argsort(wavelengths)
    return wavelengths[order], matrix[:, order]


def sensor_matrix(pairs: list[dict[str, object]]) -> np.ndarray:
    return np.asarray(
        [pair["tcs"]["raw"] / (pair["tcs"]["gain_value"] * pair["tcs"]["T_ms"]) for pair in pairs],
        dtype=float,
    )


def truth_matrix(pairs: list[dict[str, object]]) -> np.ndarray:
    return np.asarray([peak_normalize(pair["hpcs"]) for pair in pairs], dtype=float)


def write_pairs_csv(pairs: list[dict[str, object]], path: Path) -> None:
    fields = [
        "pair_index", "pair_id", "dataset", "batch", "label", "tcs_id",
        "tcs_rel", "hpcs_rel", "T_ms", "gain", "sat", "hpcs_peak",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for pair in pairs:
            writer.writerow({
                "pair_index": pair["pair_index"],
                "pair_id": pair["pair_id"],
                "dataset": pair["dataset"],
                "batch": pair["batch"],
                "label": pair["label"],
                "tcs_id": pair["tcs_id"],
                "tcs_rel": pair["tcs_path"].relative_to(ROOT).as_posix(),
                "hpcs_rel": pair["hpcs_path"].relative_to(ROOT).as_posix(),
                "T_ms": f"{float(pair['tcs']['T_ms']):.6f}",
                "gain": pair["tcs"]["gain"],
                "sat": pair["tcs"]["sat"],
                "hpcs_peak": f"{float(np.max(pair['hpcs'])):.10f}",
            })
