#!/usr/bin/env python
"""Capture TCS3448 debug frames from the G0 serial firmware."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import sys
import time
from pathlib import Path

import serial

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUT = ROOT / "src" / "G0" / "raw" / (dt.datetime.now().strftime("%Y%m%d") + "_G0_debug_001")
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]


def parse_kv(line: str) -> dict[str, str]:
    parts = line.split(",")
    out: dict[str, str] = {}
    for part in parts[1:]:
        if "=" in part:
            key, value = part.split("=", 1)
            out[key.strip()] = value.strip()
    return out


def read_until(ser: serial.Serial, prefix: str, timeout_s: float, raw_lines: list[str]) -> list[str]:
    deadline = time.time() + timeout_s
    lines: list[str] = []
    while time.time() < deadline:
        line = ser.readline().decode("utf-8", errors="replace").strip()
        if not line:
            continue
        stamp = dt.datetime.now().astimezone().isoformat(timespec="seconds")
        raw_lines.append(f"{stamp}\t{line}")
        if line.startswith("#ERROR"):
            raise RuntimeError(line)
        lines.append(line)
        if line.startswith(prefix):
            return lines
    raise TimeoutError(f"timeout waiting for {prefix}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", default="COM4")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--frames", type=int, default=30)
    parser.add_argument("--source", default="debug")
    parser.add_argument("--atime", type=int)
    parser.add_argument("--astep", type=int)
    parser.add_argument("--gain", type=int, help="gain index 0..12")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()

    out = args.out.resolve()
    (out / "frames").mkdir(parents=True, exist_ok=True)
    (out / "logs").mkdir(parents=True, exist_ok=True)
    raw_lines: list[str] = []
    info: dict[str, str] = {}
    frames: list[dict[str, str]] = []

    try:
        with serial.Serial(args.port, args.baud, timeout=0.2) as ser:
            time.sleep(2.0)
            ser.reset_input_buffer()
            # Board may have printed #READY before the port opened.
            ser.write(b"I\n")
            info_lines = read_until(ser, "#INFO", 5.0, raw_lines)
            info = parse_kv(info_lines[-1])
            if args.atime is not None or args.astep is not None:
                atime = args.atime if args.atime is not None else int(info.get("atime", "35"))
                astep = args.astep if args.astep is not None else int(info.get("astep", "999"))
                ser.write(f"T {atime} {astep}\n".encode("ascii"))
                info = parse_kv(read_until(ser, "#INFO", 5.0, raw_lines)[-1])
            if args.gain is not None:
                ser.write(f"G {args.gain}\n".encode("ascii"))
                info = parse_kv(read_until(ser, "#INFO", 5.0, raw_lines)[-1])
            ser.write(f"R {args.frames}\n".encode("ascii"))
            integration_s = float(info.get("integration_ms", "100") or 100) / 1000.0
            read_until(ser, "#DONE", max(15.0, args.frames * (integration_s * 2.0 + 0.5) + 10.0), raw_lines)
            for line in raw_lines:
                text = line.split("\t", 1)[-1]
                if text.startswith("#FRAME"):
                    frames.append(parse_kv(text))
    except Exception as exc:  # noqa: BLE001
        (out / "logs" / "serial.log").write_text("\n".join(raw_lines) + "\n", encoding="utf-8")
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)

    (out / "logs" / "serial.log").write_text("\n".join(raw_lines) + "\n", encoding="utf-8")
    columns = [
        "pc_time_iso", "device_ms", "frame", "atime", "astep", "gain_idx", "gain", "integration_ms",
        *CHANNELS, "sat_digital", "sat_analog",
    ]
    with (out / "frames" / "raw.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        for frame in frames:
            writer.writerow(
                {
                    "pc_time_iso": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
                    "device_ms": frame.get("ms", ""),
                    "frame": frame.get("frame", ""),
                    "atime": info.get("atime", ""),
                    "astep": info.get("astep", ""),
                    "gain_idx": info.get("gain_idx", ""),
                    "gain": info.get("gain", ""),
                    "integration_ms": info.get("integration_ms", ""),
                    **{ch: frame.get(ch, "") for ch in CHANNELS},
                    "sat_digital": frame.get("sat_digital", ""),
                    "sat_analog": frame.get("sat_analog", ""),
                }
            )

    sat_frames = 0
    max_raw = 0
    for frame in frames:
        values = [int(frame.get(ch, "0") or 0) for ch in CHANNELS]
        max_raw = max(max_raw, max(values, default=0))
        if frame.get("sat_digital") == "1" or frame.get("sat_analog") == "1" or max(values, default=0) >= 60000:
            sat_frames += 1
    qc_status = "ok" if len(frames) == args.frames and sat_frames == 0 else "check"
    run_id = out.name
    (out / "meta.yaml").write_text(
        "\n".join(
            [
                "experiment_id: G0",
                f"run_id: {run_id}",
                f"source: {args.source}",
                f"port: {args.port}",
                f"baud: {args.baud}",
                f"frames_requested: {args.frames}",
                f"frames_received: {len(frames)}",
                f"sensor: {info.get('sensor', '')}",
                f"sensor_id: {info.get('id', '')}",
                f"atime: {info.get('atime', '')}",
                f"astep: {info.get('astep', '')}",
                f"gain: {info.get('gain', '')}",
                f"integration_ms: {info.get('integration_ms', '')}",
                "agc: off",
                "notes: G0 TCS3448 serial debug run; no hash",
                "",
            ]
        ),
        encoding="utf-8",
    )
    with (out / "samples.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["sample_id", "run_id", "timestamp", "source", "frames_file", "atime", "astep", "gain", "integration_ms", "qc_status", "notes"])
        writer.writerow(
            [
                run_id,
                run_id,
                dt.datetime.now().astimezone().isoformat(timespec="seconds"),
                args.source,
                "frames/raw.csv",
                info.get("atime", ""),
                info.get("astep", ""),
                info.get("gain", ""),
                info.get("integration_ms", ""),
                "ok" if sat_frames == 0 else "saturated",                "G0 debug capture",            ]
        )
    with (out / "qc.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["run_id", "frames", "saturated_frames", "max_raw", "qc_status", "notes"])
        writer.writerow([run_id, len(frames), sat_frames, max_raw, qc_status, "auto summary"])

    print(f"wrote {out}")
    print(f"frames={len(frames)} saturated_frames={sat_frames}")


if __name__ == "__main__":
    main()
