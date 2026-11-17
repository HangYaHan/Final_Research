#!/usr/bin/env python
"""Drive ZolixScan by UI Automation and capture TCS3448 frames per wavelength.

The monochromator is moved with the absolute target field + Go button.
The TCS3448 uses the current storage_scan serial protocol: I / AF / AE / T / G / R / STATE.
Raw counts only; no power normalization is applied here.
"""

from __future__ import annotations

import argparse
import csv
import ctypes
import datetime as dt
import re
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path

import serial
from pywinauto import Application, keyboard

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from pair_capture import (  # noqa: E402
    GAIN_LABELS,
    fullscale,
    integration_ms,
    parse_kv,
    read_info,
    read_stream,
    read_until,
    row_peak,
    row_sat,
    send_config,
)

ROOT = Path(__file__).resolve().parents[3]
LOG_PATH: Path | None = None
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
SAMPLE_FIELDS = [
    "sample_id", "run_id", "wavelength_target_nm", "wavelength_readback_nm", "repeat",
    "timestamp", "atime", "astep", "T_ms", "gain_idx", "gain_label", "fullscale",
    "frames_file", "frame_count", "peak", "peak_fraction", "sat_frames",
    "frame_sat_frames", "asat_ana_frames", "asat_dig_frames", "fd_enabled", "qc_status", "notes",
]
MANIFEST_FIELDS = [
    "asset_id", "path", "bytes", "run_id", "experiment_id", "created_at",
    "source", "qc_status", "derived_from", "notes",
]

MONO_IDS = {
    "wavelength": 1015,
    "step": 1006,
    "plus": 1023,
    "minus": 1040,
    "target": 1007,
    "go": 1024,
    "status": 59393,
}
MONO_CLASSES = {
    "wavelength": "Static",
    "step": "Edit",
    "plus": "Button",
    "minus": "Button",
    "target": "Edit",
    "go": "Button",
    "status": None,
}


def now_iso() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def log_line(lines: list[str], text: str) -> None:
    line = f"{now_iso()}\t{text}"
    lines.append(line)
    print(line)
    if LOG_PATH is not None:
        with LOG_PATH.open("a", encoding="utf-8") as handle:
            handle.write(line + "\n")


def append_csv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    exists = path.exists() and path.stat().st_size > 0
    with path.open("a", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        if not exists:
            writer.writeheader()
        writer.writerows(rows)


def send_expect(ser: serial.Serial, command: str, prefix: str, timeout: float, log: list[str]) -> list[str]:
    ser.write((command + "\n").encode("ascii"))
    return read_until(ser, prefix, timeout, log)


def read_state(ser: serial.Serial, log: list[str]) -> dict[str, str]:
    lines = send_expect(ser, "STATE", "#STATE", 5.0, log)
    return parse_kv(lines[-1])


def row_value(header: list[str], row: list[str], name: str) -> str:
    try:
        return row[header.index(name)]
    except (ValueError, IndexError):
        return ""


class MonoController:
    def __init__(self, title: str, log: list[str]) -> None:
        self.log = log
        self.app = Application(backend="win32").connect(title=title, timeout=10.0)
        self.win = self.app.window(title=title)
        self.win.wait("exists ready", timeout=10.0)
        self.els: dict[str, object] = {}
        log_line(log, f"mono window: {self.win.window_text()}")

    def element(self, key: str):
        if key in self.els:
            return self.els[key]
        control_id = MONO_IDS[key]
        class_name = MONO_CLASSES[key]
        if class_name:
            spec = self.win.child_window(control_id=control_id, class_name=class_name)
        else:
            spec = self.win.child_window(control_id=control_id)
        el = spec.wrapper_object()
        self.els[key] = el
        return el

    def forget(self, key: str) -> None:
        self.els.pop(key, None)

    def text(self, key: str) -> str:
        last: Exception | None = None
        for _ in range(3):
            try:
                return self.element(key).window_text().strip()
            except Exception as exc:  # noqa: BLE001
                last = exc
                self.forget(key)
                time.sleep(0.2)
        raise RuntimeError(f"cannot read {key}: {last}")

    def float_text(self, key: str) -> float:
        text = self.text(key)
        match = re.search(r"[-+]?\d+(?:\.\d+)?", text)
        if not match:
            raise RuntimeError(f"cannot parse {key} text: {text!r}")
        return float(match.group(0))

    def wavelength(self) -> float:
        return self.float_text("wavelength")

    def status(self) -> str:
        return self.text("status")

    def focus(self) -> None:
        try:
            self.win.set_focus()
        except Exception:  # noqa: BLE001
            pass
        for _ in range(20):
            try:
                if self.win.is_active():
                    return
            except Exception:  # noqa: BLE001
                pass
            time.sleep(0.05)
        raise RuntimeError("Zolix window did not become active (run as Administrator)")

    def rect(self, key: str):
        self.element(key).wait("exists", timeout=2.0)
        rect = self.element(key).rectangle()
        if rect.width() <= 0 or rect.height() <= 0:
            raise RuntimeError(f"empty rectangle for {key}")
        return rect

    def click(self, key: str) -> None:
        self.focus()
        for attempt in range(2):
            try:
                el = self.element(key)
                rect = el.rectangle()
                x = int((rect.left + rect.right) // 2)
                y = int((rect.top + rect.bottom) // 2)
                log_line(self.log, f"click {key} at ({x},{y})")
                el.click_input()
                time.sleep(0.15)
                return
            except Exception as exc:  # noqa: BLE001
                self.forget(key)
                if attempt == 1:
                    raise RuntimeError(f"click {key} failed: {exc}") from exc
                time.sleep(0.3)

    def set_target(self, value: int) -> None:
        try:
            self.element("target").set_edit_text(str(int(value)))
        except Exception:  # noqa: BLE001
            self.forget("target")
            self.click("target")
            keyboard.send_keys("^a")
            keyboard.send_keys("{DELETE}")
            keyboard.send_keys(str(int(value)))
        time.sleep(0.2)
        typed = self.float_text("target")
        if abs(typed - float(value)) > 0.01:
            time.sleep(0.3)
            if abs(self.float_text("target") - float(value)) > 0.01:
                raise RuntimeError(f"target field not set: wanted {value}, read {self.float_text('target')}")

    def set_step(self, value: float) -> None:
        text = f"{value:g}"
        try:
            self.element("step").set_edit_text(text)
        except Exception:  # noqa: BLE001
            self.forget("step")
            self.click("step")
            keyboard.send_keys("^a")
            keyboard.send_keys("{DELETE}")
            keyboard.send_keys(text)
        time.sleep(0.2)
        if abs(self.float_text("step") - value) > 0.01:
            time.sleep(0.3)
            if abs(self.float_text("step") - value) > 0.01:
                raise RuntimeError(f"step field not set: wanted {value}, read {self.float_text('step')}")

    def wait_wavelength(self, target: float, timeout: float) -> float:
        deadline = time.time() + timeout
        stable = 0
        last: object = (float("nan"), "")
        last_error: Exception | None = None
        while time.time() < deadline:
            try:
                current = self.wavelength()
                status = self.status()
                last = (current, status)
                last_error = None
                ready = ("ready" in status.lower()) or ("就绪" in status)
                if abs(current - target) <= 0.2 and ready:
                    stable += 1
                    if stable >= 2:
                        return current
                else:
                    stable = 0
            except Exception as exc:  # noqa: BLE001
                last_error = exc
                stable = 0
            time.sleep(0.15)
        raise TimeoutError(f"wavelength timeout target={target}, last={last}, error={last_error}")

    def move_to(self, target: float, timeout: float) -> float:
        self.set_target(int(round(target)))
        self.click("go")
        return self.wait_wavelength(target, timeout)

    def step_to(self, target: float, timeout: float) -> float:
        current = self.wavelength()
        delta = target - current
        if abs(delta) < 1e-6:
            return current
        self.click("plus" if delta > 0 else "minus")
        return self.wait_wavelength(target, timeout)


def is_admin() -> bool:
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:  # noqa: BLE001
        return False


def relaunch_as_admin() -> bool:
    params = subprocess.list2cmdline([sys.executable, str(Path(__file__).resolve()), *sys.argv[1:]])
    rc = ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, params, str(ROOT), 1)
    return rc > 32


def scan_points(start: float, stop: float, step: float) -> list[float]:
    if step <= 0:
        raise SystemExit("step must be > 0")
    if stop < start:
        raise SystemExit("stop must be >= start")
    points: list[float] = []
    value = start
    while value <= stop + 1e-9:
        points.append(round(value, 3))
        value += step
    return points


def preflight_tcs(ser: serial.Serial, args: argparse.Namespace, log: list[str]) -> dict[str, str]:
    info = read_info(ser, log)
    send_expect(ser, "AF 1", "#INFO", 5.0, log)
    send_expect(ser, "AE 0", "#INFO", 5.0, log)
    info = send_config(ser, args.atime, args.astep, args.gain, log)
    send_expect(ser, "CLR", "#STATUS_CLEARED", 5.0, log)
    time.sleep(max(0.8, args.settle))
    state = read_state(ser, log)
    bad = [
        f"{key}={state.get(key)}"
        for key in ("frame_sat", "asat", "dsat")
        if state.get(key) not in ("0", None)
    ]
    if bad:
        raise RuntimeError("TCS3448 reports saturation before scan: " + ", ".join(bad))
    return info


def capture_point(
    ser: serial.Serial,
    args: argparse.Namespace,
    log: list[str],
    frames_dir: Path,
    sample_id: str,
    target: float,
    readback: float,
    repeat: int,
) -> dict[str, object]:
    header, rows = read_stream(ser, args.frames, integration_ms(args.atime, args.astep), log)
    frames_path = frames_dir / f"{sample_id}.csv"
    with frames_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["frame_index", *header])
        for index, row in enumerate(rows, start=1):
            writer.writerow([index, *row])

    peaks = [row_peak(header, row) for row in rows]
    peak = max(peaks) if peaks else 0
    scale = fullscale(args.atime, args.astep)
    sat_frames = sum(row_sat(header, row) for row in rows)
    frame_sat_frames = sum(int(row_value(header, row, "frame_sat") or 0) for row in rows)
    asat_frames = sum(int(row_value(header, row, "asat") or 0) for row in rows)
    dsat_frames = sum(int(row_value(header, row, "dsat") or 0) for row in rows)
    qc = "ok" if sat_frames == 0 and frame_sat_frames == 0 else "sat"
    notes = ""
    if not rows:
        qc = "no_frames"
        notes = "empty stream"
    return {
        "sample_id": sample_id,
        "run_id": args.out.name,
        "wavelength_target_nm": f"{target:.3f}",
        "wavelength_readback_nm": f"{readback:.3f}",
        "repeat": repeat,
        "timestamp": now_iso(),
        "atime": args.atime,
        "astep": args.astep,
        "T_ms": f"{integration_ms(args.atime, args.astep):.2f}",
        "gain_idx": args.gain,
        "gain_label": GAIN_LABELS[args.gain],
        "fullscale": scale,
        "frames_file": frames_path.relative_to(args.out).as_posix(),
        "frame_count": len(rows),
        "peak": peak,
        "peak_fraction": f"{peak / max(scale, 1):.6f}",
        "sat_frames": sat_frames,
        "frame_sat_frames": frame_sat_frames,
        "asat_ana_frames": asat_frames,
        "asat_dig_frames": dsat_frames,
        "fd_enabled": 1,
        "qc_status": qc,
        "notes": notes or "mono scan",
    }


def write_meta(
    out: Path,
    args: argparse.Namespace,
    run_id: str,
    points: list[float],
    tcs_info: dict[str, str],
) -> None:
    text = f"""experiment_id: E2.1
run_id: {run_id}
date: {dt.date.today().isoformat()}
operator: unknown
reference_instrument: none
sensor: TCS3448
monochromator: ZolixScanBasic
monochromator_window: Zolix - ZolixScan
grating: unknown
slit_nm: unknown
bandwidth_nm: unknown
geometry: unknown
wavelength_start_nm: {args.start}
wavelength_stop_nm: {args.stop}
wavelength_step_nm: {args.step}
move_mode: {args.mode}
points: {len(points)}
atime: {args.atime}
astep: {args.astep}
gain_idx: {args.gain}
gain_label: {GAIN_LABELS[args.gain]}
integration_ms: {integration_ms(args.atime, args.astep):.2f}
fullscale: {fullscale(args.atime, args.astep)}
frames_per_point: {args.frames}
repeats: {args.repeats}
settle_s: {args.settle}
fden: 1
dark: skipped
power_reference: none
firmware_info: "{tcs_info.get('mon_T', '')} {tcs_info.get('mon_gain', '')}"
notes: >-
  ZolixScan moved through its Win32 controls (pywinauto): target edit + Go.
  TCS3448 raw counts only; no power normalization.
  This run is not a power-normalized response matrix A.
"""
    (out / "meta.yaml").write_text(text, encoding="utf-8")


def update_manifest(out: Path, run_id: str, qc_status: str) -> None:
    manifest = ROOT / "src" / "E2" / "manifest.csv"
    samples = out / "samples.csv"
    row = {
        "asset_id": f"E2-{run_id}-SAMPLES",
        "path": samples.relative_to(ROOT).as_posix(),
        "bytes": samples.stat().st_size if samples.exists() else 0,
        "run_id": run_id,
        "experiment_id": "E2",
        "created_at": now_iso(),
        "source": "serial+win32-ui",
        "qc_status": qc_status,
        "derived_from": "",
        "notes": "mono scan; raw counts only; no power normalization",
    }
    append_csv(manifest, MANIFEST_FIELDS, [row])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tcs-port", default="COM4")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--start", type=float, default=400.0)
    parser.add_argument("--stop", type=float, default=800.0)
    parser.add_argument("--step", type=float, default=10.0)
    parser.add_argument("--mode", choices=["goto", "step"], default="goto")
    parser.add_argument("--atime", type=int, default=65)
    parser.add_argument("--astep", type=int, default=999)
    parser.add_argument("--gain", type=int, default=7)
    parser.add_argument("--frames", type=int, default=5)
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--settle", type=float, default=1.0)
    parser.add_argument("--timeout-move", type=float, default=30.0)
    parser.add_argument("--title", default="Zolix - ZolixScan")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--yes", action="store_true")
    parser.add_argument("--no-elevate", action="store_true")
    parser.add_argument("--log-file", type=Path, default=None)
    parser.add_argument("--max-points", type=int, default=200)
    args = parser.parse_args()

    global LOG_PATH
    if args.log_file:
        LOG_PATH = args.log_file.resolve()
        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        LOG_PATH.write_text("", encoding="utf-8")

    if not args.dry_run and not args.no_elevate and not is_admin():
        print("ZolixScan is running with higher privileges.")
        print("Relaunching as Administrator; approve the UAC prompt.")
        print("If no UAC prompt appears, open an Administrator terminal and run this command there.")
        if not relaunch_as_admin():
            print("elevation failed; run the script from an Administrator terminal")
            return 1
        return 0

    points = scan_points(args.start, args.stop, args.step)
    if len(points) > args.max_points:
        raise SystemExit(f"too many points: {len(points)} > {args.max_points}")
    if not 0 <= args.gain < len(GAIN_LABELS):
        raise SystemExit(f"bad gain index: {args.gain}")

    args.out = args.out.resolve()
    run_id = args.out.name
    log: list[str] = []
    log_line(log, f"planned {len(points)} points: {points[0]}..{points[-1]} step {args.step}")

    mono = MonoController(args.title, log)
    current = mono.wavelength()
    status = mono.status()
    log_line(log, f"mono current={current} nm status={status!r} target={mono.text('target')} step={mono.text('step')}")

    ser: serial.Serial | None = None
    try:
        ser = serial.Serial(args.tcs_port, args.baud, timeout=0.5)
        info = read_info(ser, log)
        state = read_state(ser, log)
        log_line(log, f"TCS info={info}")
        log_line(log, f"TCS state frame_sat={state.get('frame_sat')} asat={state.get('asat')} dsat={state.get('dsat')}")

        if args.dry_run:
            for target in points:
                log_line(log, f"DRY target={target:.0f} nm (current={mono.wavelength():.0f} nm)")
            return 0

        if not args.yes:
            print("\nAbout to move the monochromator and capture TCS3448 frames.")
            print(f"range: {args.start}..{args.stop} nm, step {args.step}, points {len(points)}")
            print(f"config: atime={args.atime}, astep={args.astep}, gain={args.gain} ({GAIN_LABELS[args.gain]})")
            print(f"out: {args.out}")
            if input("Type YES to start: ").strip() != "YES":
                print("aborted")
                return 2

        if args.out.exists() and any(args.out.iterdir()):
            if not args.overwrite:
                raise SystemExit(f"output dir not empty: {args.out} (use --overwrite or a new name)")
            for name in ("samples.csv", "qc.csv", "meta.yaml"):
                path = args.out / name
                if path.exists():
                    path.unlink()
            for name in ("frames", "logs", "dark"):
                path = args.out / name
                if path.exists():
                    shutil.rmtree(path)
        (args.out / "frames").mkdir(parents=True, exist_ok=True)
        (args.out / "logs").mkdir(parents=True, exist_ok=True)
        (args.out / "dark").mkdir(parents=True, exist_ok=True)

        tcs_info = preflight_tcs(ser, args, log)
        write_meta(args.out, args, run_id, points, tcs_info)
        if args.mode == "step":
            mono.set_step(abs(args.step))
            log_line(log, f"mono step set to {abs(args.step):g} nm")

        samples_path = args.out / "samples.csv"
        qc_path = args.out / "qc.csv"
        qc_fields = ["sample_id", "wavelength_target_nm", "wavelength_readback_nm", "status", "detail"]
        all_ok = True

        for point_index, target in enumerate(points, start=1):
            log_line(log, f"[{point_index}/{len(points)}] move to {target:.0f} nm")
            if args.mode == "goto" or point_index == 1:
                readback = mono.move_to(target, args.timeout_move)
            else:
                readback = mono.step_to(target, args.timeout_move)
            log_line(log, f"[{point_index}/{len(points)}] reached {readback:.2f} nm")
            time.sleep(args.settle)
            for repeat in range(1, args.repeats + 1):
                sample_id = f"WL{int(round(target)):04d}_R{repeat}"
                row = capture_point(ser, args, log, args.out / "frames", sample_id, target, readback, repeat)
                append_csv(samples_path, SAMPLE_FIELDS, [row])
                append_csv(
                    qc_path,
                    qc_fields,
                    [{
                        "sample_id": sample_id,
                        "wavelength_target_nm": f"{target:.3f}",
                        "wavelength_readback_nm": f"{readback:.3f}",
                        "status": row["qc_status"],
                        "detail": f"peak={row['peak']} fraction={row['peak_fraction']} sat={row['sat_frames']} frame_sat={row['frame_sat_frames']}",
                    }],
                )
                log_line(
                    log,
                    f"{sample_id} frames={row['frame_count']} peak={row['peak']} "
                    f"fraction={row['peak_fraction']} sat={row['sat_frames']} "
                    f"frame_sat={row['frame_sat_frames']} qc={row['qc_status']}",
                )
                if row["qc_status"] != "ok":
                    all_ok = False
                    raise RuntimeError(f"saturation at {target} nm: {row}")

        (args.out / "logs" / "serial.log").write_text("\n".join(log) + "\n", encoding="utf-8")
        (args.out / "logs" / "mono.log").write_text("\n".join(log) + "\n", encoding="utf-8")
        update_manifest(args.out, run_id, "ok" if all_ok else "partial")
        log_line(log, "scan complete")
        return 0
    except Exception as exc:  # noqa: BLE001
        log_line(log, f"ERROR: {exc}")
        log_line(log, traceback.format_exc())
        if args.out.exists():
            (args.out / "logs").mkdir(parents=True, exist_ok=True)
            (args.out / "logs" / "serial.log").write_text("\n".join(log) + "\n", encoding="utf-8")
            (args.out / "logs" / "mono.log").write_text("\n".join(log) + "\n", encoding="utf-8")
        return 1
    finally:
        if ser is not None and ser.is_open:
            ser.close()


if __name__ == "__main__":
    raise SystemExit(main())
