from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "src" / "E2" / "processed" / "20261117_E2_mono_three_runs_replot" / "data"
RUNS = ("R1", "R2", "R3")
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
NON_NIR = [index for index, channel in enumerate(CHANNELS) if channel != "nir"]
GAINS = {
    "x0.5": 0.5, "x1": 1.0, "x2": 2.0, "x4": 4.0, "x8": 8.0,
    "x16": 16.0, "x32": 32.0, "x64": 64.0, "x128": 128.0,
    "x256": 256.0, "x512": 512.0, "x1024": 1024.0, "x2048": 2048.0,
}
EPS = 1e-12


def load_run(run: str) -> dict[str, object]:
    samples = pd.read_csv(BASE / f"{run}_samples_mean.csv")
    table = pd.read_csv(BASE / f"{run}_A_shape.csv", index_col=0)
    a_wavelengths = np.asarray([float(value) for value in table.columns], dtype=float)
    matrix = table.loc[CHANNELS].to_numpy(dtype=float)
    indices = []
    for wavelength in samples["wavelength_nm"].to_numpy(dtype=float):
        found = np.where(np.isclose(a_wavelengths, wavelength, atol=1e-9))[0]
        if len(found) != 1:
            raise RuntimeError(f"{run}: A missing column for {wavelength}")
        indices.append(int(found[0]))
    indices = np.asarray(indices, dtype=int)
    wavelengths = samples["wavelength_nm"].to_numpy(dtype=float)
    if len(wavelengths) != 41:
        raise RuntimeError(f"{run}: expected 41 points, got {len(wavelengths)}")
    if np.any(np.diff(wavelengths) <= 0):
        raise RuntimeError(f"{run}: wavelengths not increasing")
    gain = np.asarray([GAINS[value] for value in samples["gain"]], dtype=float)
    t_ms = samples["T_ms"].to_numpy(dtype=float)
    counts = samples[CHANNELS].to_numpy(dtype=float)
    y = counts / (t_ms[:, None] * gain[:, None])
    return {
        "run": run,
        "samples": samples,
        "wavelengths": wavelengths,
        "A": matrix[:, indices],
        "y": y,
        "counts": counts,
        "T_ms": t_ms,
        "gain": gain,
        "gain_label": samples["gain"].to_numpy(),
    }


def load_all() -> dict[str, dict[str, object]]:
    return {run: load_run(run) for run in RUNS}


def fit_scale(y: np.ndarray, predicted: np.ndarray) -> float:
    denominator = float(np.dot(predicted, predicted))
    if denominator <= EPS:
        return float("nan")
    return float(np.dot(y, predicted) / denominator)


def vector_metrics(y: np.ndarray, predicted: np.ndarray) -> dict[str, float]:
    rel = float(np.linalg.norm(predicted - y) / max(np.linalg.norm(y), EPS))
    denominator = float(np.linalg.norm(predicted) * np.linalg.norm(y))
    if denominator <= EPS:
        return {"rel_l2": rel, "cosine": float("nan"), "sam_deg": float("nan")}
    cosine = float(np.clip(np.dot(predicted, y) / denominator, -1.0, 1.0))
    return {
        "rel_l2": rel,
        "cosine": cosine,
        "sam_deg": float(np.degrees(np.arccos(cosine))),
    }
