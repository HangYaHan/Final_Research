#!/usr/bin/env python
"""Metric implementations used by the C0/G0 checks."""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
CIE_1931 = ROOT / "docs" / "refs" / "open" / "CIE_xyz_1931_2deg.csv"


def rel_l2(x_hat: np.ndarray, x: np.ndarray, eps: float = 1e-12) -> float:
    x_hat = np.asarray(x_hat, dtype=float)
    x = np.asarray(x, dtype=float)
    if x_hat.shape != x.shape:
        raise ValueError("x_hat and x must have the same shape")
    return float(np.linalg.norm(x_hat - x) / max(np.linalg.norm(x), eps))


def rmse(x_hat: np.ndarray, x: np.ndarray) -> float:
    x_hat = np.asarray(x_hat, dtype=float)
    x = np.asarray(x, dtype=float)
    if x_hat.shape != x.shape:
        raise ValueError("x_hat and x must have the same shape")
    return float(np.sqrt(np.mean((x_hat - x) ** 2)))


def sam_rad(x_hat: np.ndarray, x: np.ndarray, eps: float = 1e-12) -> float:
    x_hat = np.asarray(x_hat, dtype=float)
    x = np.asarray(x, dtype=float)
    if x_hat.shape != x.shape:
        raise ValueError("x_hat and x must have the same shape")
    denominator = np.linalg.norm(x_hat) * np.linalg.norm(x)
    if denominator < eps:
        return float("nan")
    cosine = float(np.dot(x_hat, x) / denominator)
    return float(np.arccos(np.clip(cosine, -1.0, 1.0)))


def sam_deg(x_hat: np.ndarray, x: np.ndarray) -> float:
    return float(np.degrees(sam_rad(x_hat, x)))


def load_cie_1931(path: Path = CIE_1931) -> tuple[np.ndarray, np.ndarray]:
    wavelengths: list[float] = []
    xyz: list[list[float]] = []
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.reader(handle):
            if len(row) < 4:
                continue
            try:
                wavelengths.append(float(row[0]))
                xyz.append([float(row[1]), float(row[2]), float(row[3])])
            except ValueError:
                continue
    return np.asarray(wavelengths), np.asarray(xyz)


def _interp_cmf(wavelengths: np.ndarray, cmf_w: np.ndarray, cmf_xyz: np.ndarray) -> np.ndarray:
    out = np.empty((len(wavelengths), 3), dtype=float)
    for i in range(3):
        out[:, i] = np.interp(wavelengths, cmf_w, cmf_xyz[:, i], left=0.0, right=0.0)
    return out


def _trapezoid(values: np.ndarray, wavelengths: np.ndarray) -> float:
    fn = getattr(np, "trapezoid", None)
    if fn is None:
        fn = np.trapz
    return float(fn(values, wavelengths))


def spectrum_xyz(
    wavelengths: np.ndarray,
    spectrum: np.ndarray,
    cmf_w: np.ndarray | None = None,
    cmf_xyz: np.ndarray | None = None,
) -> np.ndarray:
    wavelengths = np.asarray(wavelengths, dtype=float)
    spectrum = np.asarray(spectrum, dtype=float)
    if wavelengths.shape != spectrum.shape:
        raise ValueError("wavelengths and spectrum must have the same shape")
    if cmf_w is None or cmf_xyz is None:
        cmf_w, cmf_xyz = load_cie_1931()
    cmf = _interp_cmf(wavelengths, cmf_w, cmf_xyz)
    return np.asarray([_trapezoid(spectrum * cmf[:, i], wavelengths) for i in range(3)])


def xyz_to_xy(xyz: np.ndarray, eps: float = 1e-12) -> tuple[float, float]:
    xyz = np.asarray(xyz, dtype=float)
    total = float(np.sum(xyz))
    if abs(total) < eps:
        return float("nan"), float("nan")
    return float(xyz[0] / total), float(xyz[1] / total)


def xy_to_uv_prime(x: float, y: float, eps: float = 1e-12) -> tuple[float, float]:
    denominator = -2.0 * x + 12.0 * y + 3.0
    if abs(denominator) < eps:
        return float("nan"), float("nan")
    return 4.0 * x / denominator, 9.0 * y / denominator


def delta_uv_prime(x1: float, y1: float, x2: float, y2: float) -> float:
    u1, v1 = xy_to_uv_prime(x1, y1)
    u2, v2 = xy_to_uv_prime(x2, y2)
    return float(np.hypot(u1 - u2, v1 - v2))


def cct_mccamy(x: float, y: float, eps: float = 1e-12) -> float:
    denominator = 0.1858 - y
    if abs(denominator) < eps:
        return float("nan")
    n = (x - 0.3320) / denominator
    return float(437.0 * n**3 + 3601.0 * n**2 + 6861.0 * n + 5517.0)


def band_integral(wavelengths: np.ndarray, spectrum: np.ndarray, low: float, high: float) -> float:
    wavelengths = np.asarray(wavelengths, dtype=float)
    spectrum = np.asarray(spectrum, dtype=float)
    mask = (wavelengths >= low) & (wavelengths <= high)
    if np.count_nonzero(mask) < 2:
        return float("nan")
    return _trapezoid(spectrum[mask], wavelengths[mask])


def spectral_centroid(wavelengths: np.ndarray, spectrum: np.ndarray) -> float:
    wavelengths = np.asarray(wavelengths, dtype=float)
    spectrum = np.asarray(spectrum, dtype=float)
    total = _trapezoid(spectrum, wavelengths)
    if abs(total) == 0.0:
        return float("nan")
    return _trapezoid(wavelengths * spectrum, wavelengths) / total


def peak_wavelength(wavelengths: np.ndarray, spectrum: np.ndarray) -> float:
    wavelengths = np.asarray(wavelengths, dtype=float)
    spectrum = np.asarray(spectrum, dtype=float)
    return float(wavelengths[int(np.argmax(spectrum))])
