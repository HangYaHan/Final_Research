#!/usr/bin/env python
"""Export /Sxxxxx.CSV files from the storage_scan firmware over serial."""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
import time
from pathlib import Path

import serial

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUT = ROOT / "src" / "G0" / "raw" / (dt.datetime.now().strftime("%Y%m%d") + "_G0_export")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", default="COM4")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--timeout", type=float, default=120.0)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()

    out = args.out.resolve()
    (out / "logs").mkdir(parents=True, exist_ok=True)
    (out / "DATA").mkdir(parents=True, exist_ok=True)
    raw: list[str] = []

    try:
        with serial.Serial(args.port, args.baud, timeout=0.5) as ser:
            time.sleep(2.0)
            ser.reset_input_buffer()
            ser.write(b"I\n")
            ser.write(b"EXPORT\n")

            deadline = time.time() + args.timeout
            in_export = False
            current: str | None = None
            buffer: list[str] = []
            files = 0

            while time.time() < deadline:
                raw_line = ser.readline().decode("utf-8", errors="replace").strip()
                if not raw_line:
                    continue
                stamp = dt.datetime.now().astimezone().isoformat(timespec="seconds")
                raw.append(f"{stamp}\t{raw_line}")

                if raw_line == "#EXPORT_BEGIN":
                    in_export = True
                    continue
                if raw_line == "#EXPORT_END":
                    if current:
                        (out / "DATA" / current).write_text("\n".join(buffer).strip() + "\n", encoding="utf-8")
                        files += 1
                    break
                if not in_export:
                    continue
                if raw_line.startswith("#FILE,"):
                    if current:
                        (out / "DATA" / current).write_text("\n".join(buffer).strip() + "\n", encoding="utf-8")
                        files += 1
                    current = re.sub(r"[^0-9A-Za-z._-]+", "_", raw_line.split(",", 1)[1])
                    buffer = []
                else:
                    buffer.append(raw_line)

            if not in_export:
                raise TimeoutError("did not see #EXPORT_BEGIN")
            (out / "logs" / "serial.log").write_text("\n".join(raw) + "\n", encoding="utf-8")
            print(f"wrote {out} files={files}")
    except Exception as exc:  # noqa: BLE001
        (out / "logs" / "serial.log").write_text("\n".join(raw) + "\n", encoding="utf-8")
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
