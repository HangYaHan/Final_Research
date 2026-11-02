#!/usr/bin/env python
"""Build 2026-11-02 G0 pairing and HPCS duplicate tables."""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "src" / "G0" / "raw" / "20261102_G0_pairing"
OUT = ROOT / "src" / "G0" / "processed"
CH = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]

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

HPCS_MAP = {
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

DUPLICATES = [
    ("OHS-152953.csv", "OHS-152946.csv", "15:29:53", "15:29:46"),
    ("OHS-153128.csv", "OHS-153120.csv", "15:31:28", "15:31:20"),
    ("OHS-153207.csv", "OHS-153200.csv", "15:32:07", "15:32:00"),
    ("OHS-153321.csv", "OHS-153317.csv", "15:33:21", "15:33:17"),
    ("OHS-153404.csv", "OHS-153359.csv", "15:34:04", "15:33:59"),
    ("OHS-153511.csv", "OHS-153507.csv", "15:35:11", "15:35:07"),
    ("OHS-153608.csv", "OHS-153602.csv", "15:36:08", "15:36:02"),
    ("OHS-153634.csv", "OHS-153629.csv", "15:36:34", "15:36:29"),
    ("OHS-153659.csv", "OHS-153655.csv", "15:36:59", "15:36:55"),
    ("OHS-153723.csv", "OHS-153719.csv", "15:37:23", "15:37:19"),
]


def hpcs_meta(path: Path) -> dict[str, str]:
    lines = path.read_text(encoding="gb18030", errors="replace").splitlines()
    data: dict[str, str] = {}
    for line in lines[:55]:
        if "," in line:
            key, value = line.split(",", 1)
            data[key.strip()] = value.strip()
    return data


def tcs_row(path: Path) -> dict[str, str]:
    with path.open(encoding="utf-8", newline="") as handle:
        return next(csv.DictReader(handle))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    with (OUT / "20261102_HPCS_duplicates.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["keep_file", "deleted_file", "keep_time", "deleted_time", "E_lx", "CCT", "reason"])
        for keep, deleted, keep_time, deleted_time in DUPLICATES:
            meta = hpcs_meta(RUN / "hpcs" / keep)
            writer.writerow([keep, deleted, keep_time, deleted_time, meta.get("照度E(lx)", ""), meta.get("相关色温(K)", ""), "exact duplicate spectrum; kept later save"])

    fields = [
        "tcs_id", "tcs_file", "label", "tcs_ms", "T_ms", "gain", "tcs_max",
        "hpcs_file", "hpcs_time", "E_lx", "CCT", "cie_x", "cie_y", "status",
        "pairing_basis", "exclude_reason",
    ]
    with (OUT / "20261102_pairing.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for sid in range(1, 13):
            tcs = tcs_row(RUN / "tcs" / f"S{sid:05d}.CSV")
            vals = [int(tcs[c]) for c in CH]
            row = {
                "tcs_id": sid,
                "tcs_file": f"S{sid:05d}.CSV",
                "label": LABELS[sid],
                "tcs_ms": tcs["ms"],
                "T_ms": tcs["integration_ms"],
                "gain": tcs["gain"],
                "tcs_max": max(vals),
                "hpcs_file": "",
                "hpcs_time": "",
                "E_lx": "",
                "CCT": "",
                "cie_x": "",
                "cie_y": "",
                "status": "trial" if sid == 1 else ("excluded" if sid == 2 else "paired"),
                "pairing_basis": "acquisition_order",
                "exclude_reason": "trial_no_reference" if sid == 1 else ("reference_zero" if sid == 2 else ""),
            }
            if sid in HPCS_MAP:
                hname = HPCS_MAP[sid]
                meta = hpcs_meta(RUN / "hpcs" / hname)
                row.update(
                    {
                        "hpcs_file": hname,
                        "hpcs_time": meta.get("测试时间", ""),
                        "E_lx": meta.get("照度E(lx)", ""),
                        "CCT": meta.get("相关色温(K)", ""),
                        "cie_x": meta.get("CIE x", ""),
                        "cie_y": meta.get("CIE y", ""),
                    }
                )
            writer.writerow(row)

    print(f"wrote {OUT / '20261102_HPCS_duplicates.csv'}")
    print(f"wrote {OUT / '20261102_pairing.csv'}")


if __name__ == "__main__":
    main()
