#!/usr/bin/env python
"""Summarize G0 dark runs into long-format CSV statistics."""

from __future__ import annotations

import csv
import statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "src" / "G0" / "raw"
OUT = ROOT / "src" / "G0" / "processed" / "dark_summary.csv"
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]


def read_meta(path: Path) -> dict[str, str]:
    data: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if ": " in line:
            key, value = line.split(": ", 1)
            data[key.strip()] = value.strip()
    return data


def main() -> None:
    rows: list[dict[str, object]] = []
    overall: list[dict[str, object]] = []
    for run in sorted(RAW.glob("20261029_G0_dark_T*_G*")):
        frames_path = run / "frames" / "raw.csv"
        if not frames_path.exists():
            continue
        meta = read_meta(run / "meta.yaml")
        with frames_path.open(encoding="utf-8", newline="") as handle:
            frames = list(csv.DictReader(handle))
        all_values = [float(row[ch]) for row in frames for ch in CHANNELS]
        overall.append(
            {
                "run_id": run.name,
                "integration_ms": meta.get("integration_ms", ""),
                "gain": meta.get("gain", ""),
                "frames": len(frames),
                "mean": f"{st.mean(all_values):.4f}",
                "sd": f"{st.pstdev(all_values):.4f}",
                "min": f"{min(all_values):.1f}",
                "max": f"{max(all_values):.1f}",
            }
        )
        for channel in CHANNELS:
            values = [float(row[channel]) for row in frames]
            rows.append(
                {
                    "run_id": run.name,
                    "integration_ms": meta.get("integration_ms", ""),
                    "gain": meta.get("gain", ""),
                    "frames": len(values),
                    "channel": channel,
                    "mean": f"{st.mean(values):.4f}",
                    "sd": f"{st.pstdev(values):.4f}",
                    "min": f"{min(values):.1f}",
                    "max": f"{max(values):.1f}",
                }
            )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["run_id", "integration_ms", "gain", "frames", "channel", "mean", "sd", "min", "max"],
        )
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {OUT.relative_to(ROOT)} rows={len(rows)}")

    overall_out = OUT.with_name("dark_summary_overall.csv")
    with overall_out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["run_id", "integration_ms", "gain", "frames", "mean", "sd", "min", "max"],
        )
        writer.writeheader()
        writer.writerows(overall)
    print(f"wrote {overall_out.relative_to(ROOT)} rows={len(overall)}")


if __name__ == "__main__":
    main()
