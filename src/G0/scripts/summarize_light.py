#!/usr/bin/env python
"""Summarize G0 flashlight validation runs."""

from __future__ import annotations

import csv
import statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "src" / "G0" / "raw"
OUT = ROOT / "src" / "G0" / "processed" / "light_summary.csv"
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]


def main() -> None:
    rows: list[dict[str, object]] = []
    for run in sorted(RAW.glob("20261029_G0_light_*")):
        frames_path = run / "frames" / "raw.csv"
        if not frames_path.exists():
            continue
        meta = {}
        for line in (run / "meta.yaml").read_text(encoding="utf-8").splitlines():
            if ": " in line:
                key, value = line.split(": ", 1)
                meta[key.strip()] = value.strip()
        with frames_path.open(encoding="utf-8", newline="") as handle:
            frames = list(csv.DictReader(handle))
        values = [float(row[ch]) for row in frames for ch in CHANNELS]
        rows.append(
            {
                "run_id": run.name,
                "integration_ms": meta.get("integration_ms", ""),
                "gain": meta.get("gain", ""),
                "frames": len(frames),
                "mean_all": f"{st.mean(values):.2f}",
                "max_all": f"{max(values):.1f}",
            }
        )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["run_id", "integration_ms", "gain", "frames", "mean_all", "max_all"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {OUT.relative_to(ROOT)} rows={len(rows)}")


if __name__ == "__main__":
    main()
