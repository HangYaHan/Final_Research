#!/usr/bin/env python
"""Paired TCS3448 capture with PC-side auto exposure.

The ESP32 firmware is not reflashed. This script uses the current
storage_scan serial protocol: I / T / G / R / CLEAR.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import shutil
import sys
import time
from pathlib import Path

import numpy as np
import serial
from serial.tools import list_ports

ROOT = Path(__file__).resolve().parents[3]
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
GAIN_LABELS = ["x0.5", "x1", "x2", "x4", "x8", "x16", "x32", "x64", "x128", "x256", "x512", "x1024", "x2048"]
PRESET_ATIME = [0, 3, 9, 35, 71, 143, 255]
ASTEP = 999
SAMPLE_FIELDS = [
    "sample_id", "condition_id", "session_id", "timestamp",
    "source_id", "source_family", "source_note", "orientation", "distance_cm", "angle_deg", "nd_filter",
    "T_ms", "atime", "astep", "gain_idx", "gain_label", "integration_ms", "fullscale",
    "frames_file", "frame_count", "peak", "peak_fraction", "sat_frames",
    "dark_file", "hpcs_file", "qc_status", "notes",
]
PROBE_FIELDS = [
    "condition_id", "candidate_index", "gain_idx", "gain_label", "atime", "astep", "T_ms",
    "gain_value", "exposure", "fullscale", "peak_median", "peak_max", "peak_fraction", "sat_frames", "status",
]


def integration_ms(atime: int, astep: int = ASTEP) -> float:
    return (atime + 1) * (astep + 1) * 2.78 / 1000.0


def fullscale(atime: int, astep: int = ASTEP) -> int:
    return min(65535, (atime + 1) * (astep + 1))


def gain_value(label: str) -> float:
    return float(label.lstrip("x"))


def parse_kv(line: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for part in line.split(","):
        if "=" in part:
            key, value = part.split("=", 1)
            out[key.strip()] = value.strip()
    return out


def read_until(ser: serial.Serial, prefix: str, timeout_s: float, log: list[str]) -> list[str]:
    deadline = time.time() + timeout_s
    lines: list[str] = []
    while time.time() < deadline:
        line = ser.readline().decode("utf-8", errors="replace").strip()
        if not line:
            continue
        stamp = dt.datetime.now().astimezone().isoformat(timespec="seconds")
        log.append(f"{stamp}\t{line}")
        if line.startswith("#ERROR"):
            raise RuntimeError(line)
        lines.append(line)
        if line.startswith(prefix):
            return lines
    raise TimeoutError(f"timeout waiting for {prefix}")


def read_info(ser: serial.Serial, log: list[str]) -> dict[str, str]:
    ser.write(b"I\n")
    return parse_kv(read_until(ser, "#INFO", 5.0, log)[-1])


def send_config(ser: serial.Serial, atime: int, astep: int, gain_idx: int, log: list[str]) -> dict[str, str]:
    ser.write(f"T {atime} {astep}\n".encode("ascii"))
    read_until(ser, "#INFO", 8.0, log)
    ser.write(f"G {gain_idx}\n".encode("ascii"))
    return parse_kv(read_until(ser, "#INFO", 8.0, log)[-1])


def read_stream(ser: serial.Serial, frames: int, integration_ms_value: float, log: list[str]) -> tuple[list[str], list[list[str]]]:
    ser.write(f"R {frames}\n".encode("ascii"))
    header: list[str] | None = None
    rows: list[list[str]] = []
    deadline = time.time() + max(20.0, frames * (integration_ms_value * 2.0 + 0.5) + 15.0)
    while time.time() < deadline and len(rows) < frames:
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
        parts = line.split(",")
        if len(parts) == len(header):
            rows.append(parts)
    if header is None:
        raise TimeoutError("stream header not found")
    if len(rows) != frames:
        raise TimeoutError(f"expected {frames} frames, got {len(rows)}")
    return header, rows


def row_peak(header: list[str], row: list[str]) -> int:
    return max(int(row[header.index(channel)]) for channel in CHANNELS if channel in header)


def row_sat(header: list[str], row: list[str]) -> int:
    if "sat" not in header:
        return 0
    return int(row[header.index("sat")])


def candidate_configs() -> list[dict[str, object]]:
    candidates: list[dict[str, object]] = []
    for gain_idx, label in enumerate(GAIN_LABELS):
        for atime in PRESET_ATIME:
            candidates.append(
                {
                    "gain_idx": gain_idx,
                    "gain_label": label,
                    "gain_value": gain_value(label),
                    "atime": atime,
                    "T_ms": integration_ms(atime),
                    "exposure": gain_value(label) * integration_ms(atime),
                }
            )
    candidates.sort(key=lambda item: (float(item["exposure"]), int(item["atime"]), int(item["gain_idx"])))
    for index, item in enumerate(candidates):
        item["candidate_index"] = index
    return candidates


def probe_candidate(
    ser: serial.Serial,
    log: list[str],
    candidate: dict[str, object],
    probe_frames: int,
    condition_id: str,
) -> dict[str, object]:
    atime = int(candidate["atime"])
    gain_idx = int(candidate["gain_idx"])
    info = send_config(ser, atime, ASTEP, gain_idx, log)
    header, rows = read_stream(ser, probe_frames, integration_ms(atime, ASTEP), log)
    peaks = [row_peak(header, row) for row in rows]
    peak_median = float(np.median(peaks))
    peak_max = float(np.max(peaks))
    scale = fullscale(atime)
    sat_frames = sum(1 for row in rows if row_sat(header, row))
    fraction = peak_median / max(scale, 1)
    status = "ok"
    if peak_max <= 0:
        status = "too_dark"
    elif fraction > 0.85:
        status = "too_bright"
    return {
        "condition_id": condition_id,
        "candidate_index": int(candidate["candidate_index"]),
        "gain_idx": gain_idx,
        "gain_label": str(candidate["gain_label"]),
        "atime": atime,
        "astep": ASTEP,
        "T_ms": float(info.get("T", f"{integration_ms(atime):.2f}").replace("ms", "")),
        "gain_value": float(candidate["gain_value"]),
        "exposure": float(candidate["exposure"]),
        "fullscale": scale,
        "peak_median": peak_median,
        "peak_max": peak_max,
        "peak_fraction": fraction,
        "sat_frames": sat_frames,
        "status": status,
    }


def auto_expose(
    ser: serial.Serial,
    log: list[str],
    condition_id: str,
    probe_frames: int,
    target: float,
    target_min: float,
    target_max: float,
) -> tuple[dict[str, object], list[dict[str, object]]]:
    candidates = candidate_configs()
    low = 0
    high = len(candidates) - 1
    probes: list[dict[str, object]] = []
    best: dict[str, object] | None = None
    closest: dict[str, object] | None = None
    closest_distance = float("inf")
    while low <= high:
        middle = (low + high) // 2
        probe = probe_candidate(ser, log, candidates[middle], probe_frames, condition_id)
        probes.append(probe)
        fraction = float(probe["peak_fraction"])
        distance = abs(fraction - target)
        if distance < closest_distance:
            closest = probe
            closest_distance = distance
        if fraction < target_min:
            low = middle + 1
        elif fraction > target_max:
            high = middle - 1
        else:
            best = probe
            break
    if best is None:
        best = closest or probes[-1]
    status = "ok"
    if float(best["peak_fraction"]) < target_min:
        status = "under_target"
    if float(best["peak_fraction"]) > target_max:
        status = "over_target"
    if float(best["peak_max"]) <= 0:
        status = "too_dark"
    best["status"] = status
    send_config(ser, int(best["atime"]), int(best.get("astep", ASTEP)), int(best["gain_idx"]), log)
    return best, probes


def firmware_auto_expose(ser: serial.Serial, log: list[str]) -> dict[str, object]:
    ser.write(b"A\n")
    lines = read_until(ser, "#AE,", 30.0, log)
    ae = parse_kv(lines[-1])
    info = read_info(ser, log)
    atime = int(info.get("atime", ae.get("atime", 0)))
    astep = int(info.get("astep", ae.get("astep", ASTEP)))
    gain_idx = int(info.get("gain_idx", 0))
    return {
        "atime": atime,
        "astep": astep,
        "gain_idx": gain_idx,
        "gain_label": info.get("gain", GAIN_LABELS[gain_idx]),
        "T_ms": float(info.get("T", f"{integration_ms(atime, astep):.2f}").replace("ms", "")),
        "fullscale": fullscale(atime, astep),
        "peak_median": float(ae.get("peak", "nan")),
        "peak_max": float(ae.get("peak", "nan")),
        "peak_fraction": float(ae.get("fraction", "nan")),
        "status": ae.get("status", "unknown"),
    }


def write_csv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def append_csv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    exists = path.exists()
    with path.open("a", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        if not exists:
            writer.writeheader()
        writer.writerows(rows)


def load_settings(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise SystemExit(f"no settings in {path}")
    required = {"condition_id", "source_id", "source_family"}
    for index, row in enumerate(rows, start=1):
        missing = required - set(row)
        if missing:
            raise SystemExit(f"settings row {index} missing {sorted(missing)}")
        if not row["condition_id"].replace("-", "").replace("_", "").isalnum():
            raise SystemExit(f"bad condition_id: {row['condition_id']!r}")
    return rows


def resolve_hpcs(out: Path, settings_row: dict[str, str], sample_id: str, wait: bool) -> str:
    configured = (settings_row.get("hpcs_file") or "").strip()
    if configured:
        path = Path(configured)
        if not path.is_absolute():
            path = out / path
        if path.exists():
            return path.resolve().relative_to(out.resolve()).as_posix() if path.resolve().is_relative_to(out.resolve()) else str(path)
    candidate = out / "reference" / f"{sample_id}.csv"
    if candidate.exists():
        return candidate.relative_to(out).as_posix()
    if wait:
        print(f"Save HPCS reference as: {candidate}")
        input("Press Enter after the HPCS file is saved, or Enter to skip: ")
        if candidate.exists():
            return candidate.relative_to(out).as_posix()
    return ""


def capture_dark(ser: serial.Serial, log: list[str], out: Path, sample_id: str, integration_ms_value: float, frames: int) -> str:
    input(f"Cover the sensor for dark capture ({sample_id}), then press Enter: ")
    header, rows = read_stream(ser, frames, integration_ms_value, log)
    path = out / "dark" / f"{sample_id}_dark.csv"
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["frame_index", *header])
        for index, row in enumerate(rows, start=1):
            writer.writerow([index, *row])
    return path.relative_to(out).as_posix()


def clear_device(ser: serial.Serial, log: list[str]) -> None:
    ser.write(b"CLEAR\n")
    read_until(ser, "#CLEARED", 10.0, log)
    read_info(ser, log)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", default=None)
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--settings", type=Path)
    parser.add_argument("--frames", type=int, default=1)
    parser.add_argument("--warmup", type=int, default=0)
    parser.add_argument("--probe-frames", type=int, default=5)
    parser.add_argument("--target", type=float, default=0.45)
    parser.add_argument("--target-min", type=float, default=0.30)
    parser.add_argument("--target-max", type=float, default=0.60)
    parser.add_argument("--hpcs-wait", action="store_true")
    parser.add_argument("--firmware-ae", action="store_true", help="use firmware A command instead of PC search")
    parser.add_argument("--dark", action="store_true")
    parser.add_argument("--clear-device", action="store_true")
    parser.add_argument("--clear-only", action="store_true")
    parser.add_argument("--append", action="store_true")
    parser.add_argument("--list-ports", action="store_true")
    args = parser.parse_args()

    if args.list_ports:
        for port in list_ports.comports():
            print(f"{port.device}\t{port.description}\t{port.hwid}")
        return

    port = args.port
    if port is None:
        ports = list(list_ports.comports())
        if len(ports) != 1:
            raise SystemExit(f"specify --port; ports={[item.device for item in ports]}")
        port = ports[0].device

    log: list[str] = []
    with serial.Serial(port, args.baud, timeout=0.5) as ser:
        time.sleep(1.0)
        ser.reset_input_buffer()
        read_info(ser, log)

        if args.clear_only:
            clear_device(ser, log)
            print(read_info(ser, log))
            return

        if args.out is None or args.settings is None:
            raise SystemExit("--out and --settings are required for capture")
        out = args.out.resolve()
        settings_path = args.settings.resolve()
        (out / "frames").mkdir(parents=True, exist_ok=True)
        (out / "dark").mkdir(parents=True, exist_ok=True)
        (out / "reference").mkdir(parents=True, exist_ok=True)
        (out / "geometry").mkdir(parents=True, exist_ok=True)
        (out / "logs").mkdir(parents=True, exist_ok=True)
        shutil.copy2(settings_path, out / "settings.csv")

        if args.clear_device:
            clear_device(ser, log)

        settings = load_settings(settings_path)
        samples_path = out / "samples.csv"
        qc_path = out / "qc.csv"
        probes_path = out / "auto_exposure_probe.csv"
        if samples_path.exists() and not args.append:
            raise SystemExit(f"{samples_path} exists; use a new --out or --append")
        session_id = out.name
        all_probes: list[dict[str, object]] = []

        for row in settings:
            repeats = int(row.get("repeats") or 1)
            for repeat in range(1, repeats + 1):
                condition_id = row["condition_id"]
                sample_id = f"{condition_id}_r{repeat}"
                fixed_gain = (row.get("fixed_gain_idx") or "").strip()
                fixed_atime = (row.get("fixed_atime") or "").strip()
                fixed_astep = (row.get("fixed_astep") or str(ASTEP)).strip()
                if fixed_gain and fixed_atime:
                    atime = int(fixed_atime)
                    astep = int(fixed_astep)
                    gain_idx = int(fixed_gain)
                    info = send_config(ser, atime, astep, gain_idx, log)
                    best = {
                        "gain_idx": gain_idx,
                        "gain_label": GAIN_LABELS[gain_idx],
                        "atime": atime,
                        "astep": astep,
                        "T_ms": float(info.get("T", f"{integration_ms(atime, astep):.2f}").replace("ms", "")),
                        "fullscale": fullscale(atime, astep),
                        "peak_median": float("nan"),
                        "peak_max": float("nan"),
                        "peak_fraction": float("nan"),
                        "status": "fixed",
                    }
                    probes = []
                elif args.firmware_ae:
                    best = firmware_auto_expose(ser, log)
                    probes = []
                else:
                    best, probes = auto_expose(
                        ser, log, condition_id, args.probe_frames, args.target, args.target_min, args.target_max
                    )
                    all_probes.extend(probes)
                atime = int(best["atime"])
                astep = int(best.get("astep", ASTEP))
                gain_idx = int(best["gain_idx"])
                info = send_config(ser, atime, astep, gain_idx, log)
                header, rows = read_stream(ser, args.frames + args.warmup, integration_ms(atime, astep), log)
                rows = rows[args.warmup :]
                frame_path = out / "frames" / f"{sample_id}.csv"
                with frame_path.open("w", encoding="utf-8", newline="") as handle:
                    writer = csv.writer(handle)
                    writer.writerow(["frame_index", *header])
                    for index, frame in enumerate(rows, start=1):
                        writer.writerow([index, *frame])
                peaks = [row_peak(header, frame) for frame in rows]
                peak = max(peaks)
                sat_frames = sum(1 for frame in rows if row_sat(header, frame))
                scale = fullscale(atime, astep)
                peak_fraction = peak / max(scale, 1)
                qc_status = "ok" if sat_frames == 0 and peak > 0 else "check"
                if sat_frames:
                    qc_status = "saturated"
                dark_file = ""
                if args.dark:
                    dark_file = capture_dark(ser, log, out, sample_id, integration_ms(atime, astep), args.frames)
                hpcs_file = resolve_hpcs(out, row, sample_id, args.hpcs_wait)
                sample = {
                    "sample_id": sample_id,
                    "condition_id": condition_id,
                    "session_id": session_id,
                    "timestamp": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
                    "source_id": row.get("source_id", ""),
                    "source_family": row.get("source_family", ""),
                    "source_note": row.get("source_note", ""),
                    "orientation": row.get("orientation", ""),
                    "distance_cm": row.get("distance_cm", ""),
                    "angle_deg": row.get("angle_deg", ""),
                    "nd_filter": row.get("nd_filter", ""),
                    "T_ms": f"{integration_ms(atime, astep):.2f}",
                    "atime": atime,
                    "astep": astep,
                    "gain_idx": gain_idx,
                    "gain_label": GAIN_LABELS[gain_idx],
                    "integration_ms": f"{integration_ms(atime, astep):.2f}",
                    "fullscale": scale,
                    "frames_file": frame_path.relative_to(out).as_posix(),
                    "frame_count": len(rows),
                    "peak": peak,
                    "peak_fraction": peak_fraction,
                    "sat_frames": sat_frames,
                    "dark_file": dark_file,
                    "hpcs_file": hpcs_file,
                    "qc_status": qc_status,
                    "notes": row.get("notes", ""),
                }
                append_csv(samples_path, SAMPLE_FIELDS, [sample])
                append_csv(
                    qc_path,
                    ["sample_id", "T_ms", "gain_label", "peak", "peak_fraction", "sat_frames", "qc_status", "hpcs_file"],
                    [
                        {
                            "sample_id": sample_id,
                            "T_ms": sample["T_ms"],
                            "gain_label": sample["gain_label"],
                            "peak": sample["peak"],
                            "peak_fraction": sample["peak_fraction"],
                            "sat_frames": sample["sat_frames"],
                            "qc_status": sample["qc_status"],
                            "hpcs_file": sample["hpcs_file"],
                        }
                    ],
                )
                print(
                    f"{sample_id}: T={integration_ms(atime, astep):.2f}ms gain={GAIN_LABELS[gain_idx]} "
                    f"peak={peak} frac={peak_fraction:.3f} sat={sat_frames} {qc_status}",
                    flush=True,
                )

        if all_probes:
            write_csv(probes_path, all_probes, PROBE_FIELDS)
        (out / "meta.yaml").write_text(
            "\n".join(
                [
                    "experiment_id: E2",
                    f"run_id: {session_id}",
                    f"date: {dt.date.today().isoformat()}",
                    "operator: unknown",
                    "sensor: TCS3448",
                    "reference_instrument: HPCS-320",
                    f"port: {port}",
                    f"settings: {settings_path.name}",
                    f"auto_exposure_target: {args.target}",
                    f"auto_exposure_band: {args.target_min}-{args.target_max}",
                    "agc: off",
                    "notes: PC-side auto exposure; ESP32 storage_scan protocol",
                    "",
                ]
            ),
            encoding="utf-8",
        )
        (out / "logs" / "serial.log").write_text("\n".join(log) + "\n", encoding="utf-8")
        print(f"wrote {out}")


if __name__ == "__main__":
    main()
