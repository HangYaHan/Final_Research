#!/usr/bin/env python
"""Capture E1 T/gain linearity blocks from TCS3448 storage_scan over serial."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import re
import sys
import time
from pathlib import Path

import serial

ROOT = Path(__file__).resolve().parents[3]
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
GAIN_LABELS = ["x0.5", "x1", "x2", "x4", "x8", "x16", "x32", "x64", "x128", "x256", "x512", "x1024", "x2048"]
SAMPLE_FIELDS = [
    "sample_id", "run_id", "kind", "block", "setting_id", "repeat", "timestamp",
    "T_ms", "atime", "astep", "gain_idx", "gain_label", "source_level", "nd_filter",
    "frames_file", "frame_count", "peak", "sat_frames", "qc_status",
    "gain_cfg1", "gain_astatus", "notes",
]


def integration_ms(atime: int, astep: int) -> float:
    return (atime + 1) * (astep + 1) * 2.78 / 1000.0


def fullscale(atime: int, astep: int) -> int:
    return min(65535, (atime + 1) * (astep + 1))


def read_lines_until(ser: serial.Serial, prefix: str, timeout_s: float, log: list[str]) -> list[str]:
    deadline = time.time() + timeout_s
    lines: list[str] = []
    while time.time() < deadline:
        line = ser.readline().decode("utf-8", errors="replace").strip()
        if not line:
            continue
        stamp = dt.datetime.now().astimezone().isoformat(timespec="seconds")
        log.append(f"{stamp}\t{line}")
        lines.append(line)
        if line.startswith(prefix):
            return lines
    raise TimeoutError(f"timeout waiting for {prefix}")


def read_info(ser: serial.Serial, log: list[str]) -> dict[str, str]:
    ser.write(b"I\n")
    lines = read_lines_until(ser, "#INFO", 5.0, log)
    return parse_kv(lines[-1])


def parse_kv(line: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for part in line.split(","):
        if "=" in part:
            key, value = part.split("=", 1)
            out[key.strip()] = value.strip()
    return out


def send_config(ser: serial.Serial, command: str, log: list[str]) -> dict[str, str]:
    ser.write((command + "\n").encode("ascii"))
    lines = read_lines_until(ser, "#INFO", 8.0, log)
    return parse_kv(lines[-1])


def read_stream(ser: serial.Serial, total_frames: int, atime: int, astep: int, log: list[str]) -> tuple[list[str], list[list[str]]]:
    ser.write(f"R {total_frames}\n".encode("ascii"))
    header: list[str] | None = None
    rows: list[list[str]] = []
    deadline = time.time() + max(20.0, total_frames * (integration_ms(atime, astep) * 2.0 + 0.5) + 15.0)
    while time.time() < deadline and len(rows) < total_frames:
        line = ser.readline().decode("utf-8", errors="replace").strip()
        if not line:
            continue
        stamp = dt.datetime.now().astimezone().isoformat(timespec="seconds")
        log.append(f"{stamp}\t{line}")
        if line.startswith("#ERROR"):
            raise RuntimeError(line)
        if header is None:
            if line.startswith("sample_id,") and "integration_ms" in line:
                header = line.split(",")
                continue
            continue
        parts = line.split(",")
        if len(parts) != len(header):
            continue
        rows.append(parts)
    if header is None:
        raise TimeoutError("stream header not found")
    if len(rows) != total_frames:
        raise TimeoutError(f"expected {total_frames} frames, got {len(rows)}")
    return header, rows


def read_settings(path: Path, block: str | None) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if block:
        rows = [row for row in rows if row.get("block") == block]
    if not rows:
        raise SystemExit(f"no settings for block={block!r}")
    for row in rows:
        if not re.fullmatch(r"[0-9A-Za-z_.-]+", row["setting_id"]):
            raise SystemExit(f"bad setting_id: {row['setting_id']!r}")
    return rows


def append_csv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    exists = path.exists()
    with path.open("a", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        if not exists:
            writer.writeheader()
        writer.writerows(rows)


def write_meta(out: Path, run_id: str, port: str, kind: str) -> None:
    path = out / "meta.yaml"
    if path.exists():
        if kind == "dark":
            text = path.read_text(encoding="utf-8")
            path.write_text(text.replace("kind: light", "kind: mixed"), encoding="utf-8")
        return
    text = f"""experiment_id: E1
run_id: {run_id}
date: {dt.date.today().isoformat()}
operator: unknown
reference_instrument: HPCS-320
sensor: TCS3448
kind: {kind}
port: {port}
pairing_basis: serial_capture
notes: >-
  E1 T/gain linearity capture. Serial-only; no buttons.
  Source level and ND filter are recorded per sample.
  Not a formal E1 conclusion until source monitor and QC pass.
"""
    path.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", default="COM4")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--settings", type=Path, required=True)
    parser.add_argument("--block", default=None)
    parser.add_argument("--kind", choices=["light", "dark"], default="light")
    parser.add_argument("--repeat", type=int, default=2)
    parser.add_argument("--frames", type=int, default=30)
    parser.add_argument("--warmup", type=int, default=2)
    args = parser.parse_args()

    out = args.out.resolve()
    (out / "frames").mkdir(parents=True, exist_ok=True)
    (out / "dark").mkdir(parents=True, exist_ok=True)
    (out / "reference").mkdir(parents=True, exist_ok=True)
    (out / "geometry").mkdir(parents=True, exist_ok=True)
    (out / "logs").mkdir(parents=True, exist_ok=True)
    run_id = out.name
    write_meta(out, run_id, args.port, args.kind)

    settings = read_settings(args.settings, args.block)
    log: list[str] = []
    existing_ids: set[str] = set()
    samples_path = out / "samples.csv"
    qc_path = out / "qc.csv"
    samples_exists = samples_path.exists()
    qc_exists = qc_path.exists()
    if samples_exists:
        with samples_path.open(encoding="utf-8", newline="") as handle:
            existing_ids = {row["sample_id"] for row in csv.DictReader(handle)}

    samples_handle = samples_path.open("a", encoding="utf-8", newline="")
    qc_handle = qc_path.open("a", encoding="utf-8", newline="")
    samples_writer = csv.DictWriter(samples_handle, fieldnames=SAMPLE_FIELDS)
    qc_writer = csv.DictWriter(
        qc_handle,
        fieldnames=["sample_id", "block", "T_ms", "gain_idx", "frames", "peak", "sat_frames", "qc_status", "fullscale", "notes"],
    )
    if not samples_exists:
        samples_writer.writeheader()
    if not qc_exists:
        qc_writer.writeheader()

    with serial.Serial(args.port, args.baud, timeout=0.5) as ser:
        time.sleep(1.0)
        ser.reset_input_buffer()
        read_info(ser, log)

        for setting in settings:
            atime = int(setting["atime"])
            astep = int(setting["astep"])
            gain_idx = int(setting["gain_idx"])
            send_config(ser, f"T {atime} {astep}", log)
            send_config(ser, f"G {gain_idx}", log)
            info = read_info(ser, log)

            for repeat in range(1, args.repeat + 1):
                base_id = setting["setting_id"]
                sample_id = f"{base_id}_{args.kind}_r{repeat}"
                if sample_id in existing_ids:
                    raise SystemExit(f"sample_id already exists: {sample_id}")
                header, rows = read_stream(ser, args.frames + args.warmup, atime, astep, log)
                rows = rows[args.warmup :]
                frame_path = (out / ("dark" if args.kind == "dark" else "frames") / f"{sample_id}.csv")
                with frame_path.open("w", encoding="utf-8", newline="") as handle:
                    writer = csv.writer(handle)
                    writer.writerow(["frame_index", *header])
                    for index, row in enumerate(rows, 1):
                        writer.writerow([index, *row])

                peak = 0
                sat_frames = 0
                for row in rows:
                    values = [int(row[header.index(channel)]) for channel in CHANNELS if channel in header]
                    peak = max(peak, max(values, default=0))
                    if "sat" in header and row[header.index("sat")] == "1":
                        sat_frames += 1
                qc_status = "ok" if len(rows) == args.frames and sat_frames == 0 else "check"
                if sat_frames:
                    qc_status = "saturated"
                gain_label = GAIN_LABELS[gain_idx] if 0 <= gain_idx < len(GAIN_LABELS) else "?"
                sample_row = {
                    "sample_id": sample_id,
                    "run_id": run_id,
                    "kind": args.kind,
                    "block": setting["block"],
                    "setting_id": base_id,
                    "repeat": repeat,
                    "timestamp": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
                    "T_ms": info.get("T", f"{integration_ms(atime, astep):.2f}").replace("ms", ""),
                    "atime": atime,
                    "astep": astep,
                    "gain_idx": gain_idx,
                    "gain_label": gain_label,
                    "source_level": setting.get("source_level", ""),
                    "nd_filter": setting.get("nd_filter", ""),
                    "frames_file": frame_path.relative_to(out).as_posix(),
                    "frame_count": len(rows),
                    "peak": peak,
                    "sat_frames": sat_frames,
                    "qc_status": qc_status,
                    "gain_cfg1": "unknown",
                    "gain_astatus": "unknown",
                    "notes": setting.get("notes", ""),
                }
                samples_writer.writerow(sample_row)
                samples_handle.flush()
                qc_writer.writerow(
                    {
                        "sample_id": sample_id,
                        "block": setting["block"],
                        "T_ms": sample_row["T_ms"],
                        "gain_idx": gain_idx,
                        "frames": len(rows),
                        "peak": peak,
                        "sat_frames": sat_frames,
                        "qc_status": qc_status,
                        "fullscale": fullscale(atime, astep),
                        "notes": "serial capture",
                    }
                )
                qc_handle.flush()
                existing_ids.add(sample_id)
                print(f"{sample_id}: T={sample_row['T_ms']} gain={gain_label} peak={peak} sat={sat_frames} {qc_status}", flush=True)

    samples_handle.close()
    qc_handle.close()
    (out / "logs" / "serial.log").write_text("\n".join(log) + "\n", encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()


