from __future__ import annotations

import csv
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
GRID = np.arange(400.0, 781.0, 10.0)
GRID1 = np.arange(400.0, 781.0, 1.0)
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
SUN_TCS_ROOT = ROOT / "unarchived" / "20261118_TCS3448_storage_export" / "DATA"
SUN_HPCS_ROOT = ROOT / "unarchived" / "20261120-00"
SUN_DATASET = "SUN_20261120"
SUN_BATCH = "sunlight_11"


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
        "frame_sat": int(row.get("frame_sat", 0) or 0),
        "raw": np.asarray([float(row[channel]) for channel in CHANNELS], dtype=float),
    }


def read_hpcs(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="gb18030", errors="replace")
    lines = text.splitlines()
    meta = {"date": "", "time": "", "lux": "", "cct": ""}
    if len(lines) >= 8:
        fields = [item.strip() for item in lines[4].split(",")]
        if len(fields) >= 2:
            meta["time"] = fields[1]
        fields = [item.strip() for item in lines[3].split(",")]
        if len(fields) >= 2:
            meta["date"] = fields[1]
        fields = [item.strip() for item in lines[5].split(",")]
        if len(fields) >= 2:
            meta["lux"] = fields[1]
        fields = [item.strip() for item in lines[7].split(",")]
        if len(fields) >= 2:
            meta["cct"] = fields[1]
    points: list[tuple[float, float]] = []
    for line in lines:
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
    wavelengths = np.asarray([point[0] for point in points], dtype=float)
    values = np.asarray([point[1] for point in points], dtype=float)
    return {"wavelengths": wavelengths, "values": values, "meta": meta}


def hpcs_on_grid(path: Path, grid: np.ndarray = GRID) -> np.ndarray:
    data = read_hpcs(path)
    return np.interp(grid, data["wavelengths"], data["values"], left=0.0, right=0.0)


def peak_normalize(values: np.ndarray) -> np.ndarray:
    values = np.clip(np.asarray(values, dtype=float), 0.0, None)
    peak = float(np.max(values))
    if peak <= EPS:
        return np.zeros_like(values)
    return values / peak


def rel_l2(prediction: np.ndarray, truth: np.ndarray) -> float:
    return float(np.linalg.norm(prediction - truth) / max(float(np.linalg.norm(truth)), EPS))


def sam_deg(prediction: np.ndarray, truth: np.ndarray) -> float:
    denominator = float(np.linalg.norm(prediction) * np.linalg.norm(truth))
    if denominator <= EPS:
        return float("nan")
    cosine = float(np.clip(np.dot(prediction, truth) / denominator, -1.0, 1.0))
    return float(np.degrees(np.arccos(cosine)))


def metrics(prediction: np.ndarray, truth: np.ndarray, grid: np.ndarray = GRID1) -> dict[str, float]:
    prediction = peak_normalize(prediction)
    truth = peak_normalize(truth)
    return {
        "rel_l2": rel_l2(prediction, truth),
        "sam_deg": sam_deg(prediction, truth),
        "peak_truth_nm": float(grid[int(np.argmax(truth))]),
        "peak_pred_nm": float(grid[int(np.argmax(prediction))]),
        "centroid_truth_nm": float(np.sum(grid * truth) / max(float(np.sum(truth)), EPS)),
        "centroid_pred_nm": float(np.sum(grid * prediction) / max(float(np.sum(prediction)), EPS)),
    }


def _pair_record(
    dataset: str,
    batch: str,
    label: str,
    tcs_path: Path,
    hpcs_path: Path,
    tcs: dict[str, object] | None = None,
    hpcs: dict[str, object] | None = None,
) -> dict[str, object]:
    tcs = tcs or read_tcs(tcs_path)
    hpcs = hpcs or read_hpcs(hpcs_path)
    meta = hpcs["meta"]
    return {
        "dataset": dataset,
        "batch": batch,
        "label": label,
        "tcs_id": int(tcs["id"]),
        "tcs_path": tcs_path,
        "hpcs_path": hpcs_path,
        "tcs": tcs,
        "hpcs": hpcs,
        "hpcs_date": str(meta["date"]),
        "hpcs_time": str(meta["time"]),
        "E_lx": str(meta["lux"]),
        "CCT": str(meta["cct"]),
    }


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
        pairs.append(_pair_record("G0_20261102", "G0", row["label"], tcs_path, hpcs_path))

    e4 = pd.read_csv(E4_PAIRING)
    for _, row in e4.iterrows():
        tcs_path = E4_ROOT / row["tcs_file"]
        hpcs_path = E4_ROOT / row["hpcs_file"]
        if not tcs_path.exists() or not hpcs_path.exists():
            raise FileNotFoundError(f"missing E4 pair: {tcs_path} {hpcs_path}")
        pairs.append(_pair_record("E4_20261104", str(row["batch"]), "E4_unknown", tcs_path, hpcs_path))

    sun_tcs = sorted(SUN_TCS_ROOT.glob("S*.CSV"))
    sun_hpcs = sorted(SUN_HPCS_ROOT.glob("OHS-*.csv"))
    if len(sun_tcs) != 11 or len(sun_hpcs) != 11:
        raise RuntimeError(f"expected 11 sunlight pairs, got {len(sun_tcs)} and {len(sun_hpcs)}")
    for tcs_path, hpcs_path in zip(sun_tcs, sun_hpcs):
        pairs.append(_pair_record(SUN_DATASET, SUN_BATCH, "SUN", tcs_path, hpcs_path))

    if len(pairs) != 89:
        raise RuntimeError(f"expected 89 pairs, got {len(pairs)}")
    for index, pair in enumerate(pairs, start=1):
        pair["pair_index"] = index
        pair["pair_id"] = f"{pair['dataset']}:{pair['batch']}:{int(pair['tcs_id']):05d}"
    return pairs


def train_pairs(pairs: list[dict[str, object]]) -> list[dict[str, object]]:
    result = [pair for pair in pairs if pair["dataset"] != "G0_20261102"]
    if len(result) != 79:
        raise RuntimeError(f"expected 79 training pairs, got {len(result)}")
    return result


def sensor_matrix(pairs: list[dict[str, object]]) -> np.ndarray:
    return np.asarray(
        [pair["tcs"]["raw"] / (pair["tcs"]["gain_value"] * pair["tcs"]["T_ms"]) for pair in pairs],
        dtype=float,
    )


def truth_matrix(pairs: list[dict[str, object]], grid: np.ndarray = GRID) -> np.ndarray:
    return np.asarray([peak_normalize(hpcs_on_grid(pair["hpcs_path"], grid)) for pair in pairs], dtype=float)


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


def write_pairs_csv(pairs: list[dict[str, object]], path: Path) -> None:
    fields = [
        "pair_index", "pair_id", "dataset", "batch", "label", "tcs_id",
        "tcs_rel", "hpcs_rel", "T_ms", "gain", "sat", "frame_sat",
        "tcs_ms", "hpcs_date", "hpcs_time", "E_lx", "CCT",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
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
                "frame_sat": pair["tcs"]["frame_sat"],
                "tcs_ms": pair["tcs"]["ms"],
                "hpcs_date": pair["hpcs_date"],
                "hpcs_time": pair["hpcs_time"],
                "E_lx": pair["E_lx"],
                "CCT": pair["CCT"],
            })
