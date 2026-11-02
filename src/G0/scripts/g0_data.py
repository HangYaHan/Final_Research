#!/usr/bin/env python
"""Shared readers and constants for the 2026-11-02 G0 archive."""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "src" / "G0" / "raw" / "20261102_G0_pairing"
PROCESSED = ROOT / "src" / "G0" / "processed"
AUDIT = PROCESSED / "20261102_g0_audit"

CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]

LABELS = {
    1: "TRIAL",
    2: "ENV",
    3: "ENV",
    4: "L1 MAX",
    5: "L2 MAX",
    6: "L2 MAX with diff GAIN/TIME",
    7: "L3 RANDOM",
    8: "L3 MAX",
    9: "L1+L2 MAX",
    10: "L2+L3 MAX",
    11: "L1+L3 MAX",
    12: "L1+L2+L3 MAX",
}

PAIRING = {
    2: "OHS-152808.csv",
    3: "OHS-152953.csv",
    4: "OHS-153128.csv",
    5: "OHS-153207.csv",
    6: "OHS-153321.csv",
    7: "OHS-153404.csv",
    8: "OHS-153511.csv",
    9: "OHS-153608.csv",
    10: "OHS-153634.csv",
    11: "OHS-153659.csv",
    12: "OHS-153723.csv",
}

VALID_IDS = list(range(3, 13))


def tcs_path(sample_id: int) -> Path:
    return RUN / "tcs" / f"S{sample_id:05d}.CSV"


def hpcs_path(name: str) -> Path:
    return RUN / "hpcs" / name


def read_tcs(path: Path) -> dict[str, str]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
    if len(rows) != 1:
        raise ValueError(f"{path.name}: expected 1 data row, got {len(rows)}")
    return rows[0]


def tcs_values(row: dict[str, str]) -> list[int]:
    return [int(row[channel]) for channel in CHANNELS]


def read_hpcs(path: Path) -> tuple[dict[str, str], list[int], list[float]]:
    lines = path.read_text(encoding="gb18030", errors="replace").splitlines()
    header_index = next((i for i, line in enumerate(lines) if "mW/m2/nm" in line), None)
    if header_index is None:
        raise ValueError(f"{path.name}: spectrum header not found")

    meta: dict[str, str] = {}
    for line in lines[:header_index]:
        if "," not in line:
            continue
        key, value = line.split(",", 1)
        meta[key.strip()] = value.strip()

    wavelengths: list[int] = []
    values: list[float] = []
    for line in lines[header_index + 1 :]:
        parts = line.split(",")
        if len(parts) < 2 or not parts[0].strip().isdigit():
            continue
        wavelengths.append(int(parts[0]))
        values.append(float(parts[1]))
    return meta, wavelengths, values


def gain_value(label: str) -> float:
    text = label.strip().lower()
    if not text.startswith("x"):
        raise ValueError(f"unexpected gain label: {label}")
    return float(text[1:])


def iso_timestamp(meta: dict[str, str]) -> str:
    date = meta.get("测试日期", "").strip()
    time = meta.get("测试时间", "").strip()
    if date and time:
        return f"{date}T{time}+08:00"
    return "unknown"


def ref_xy(meta: dict[str, str]) -> tuple[float, float]:
    return float(meta.get("CIE x", "nan")), float(meta.get("CIE y", "nan"))
