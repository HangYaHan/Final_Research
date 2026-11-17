#!/usr/bin/env python
"""Tkinter panel: scan/connect TCS3448, live counts, manual/auto exposure, reset."""

from __future__ import annotations

import csv
import datetime as dt
import queue
import threading
import time
import tkinter as tk
from pathlib import Path
from tkinter import ttk

import serial
from serial.tools import list_ports

CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
GAIN_LABELS = [
    "x0.5", "x1", "x2", "x4", "x8", "x16", "x32", "x64",
    "x128", "x256", "x512", "x1024", "x2048",
]
INTEGRATION_PRESETS = [
    ("2.78 ms", 0, 999),
    ("5.56 ms", 1, 999),
    ("8.34 ms", 2, 999),
    ("11.12 ms", 3, 999),
    ("16.68 ms", 5, 999),
    ("22.24 ms", 7, 999),
    ("33.36 ms", 11, 999),
    ("44.48 ms", 15, 999),
    ("66.72 ms", 23, 999),
    ("100.08 ms", 35, 999),
    ("133.44 ms", 47, 999),
    ("183.48 ms", 65, 999),
    ("266.88 ms", 95, 999),
    ("366.96 ms", 131, 999),
    ("500.40 ms", 179, 999),
    ("711.68 ms", 255, 999),
    ("[exp] 996.15 ms", 50, 7025),
    ("[exp] 1503.99 ms", 76, 7025),
    ("[exp] 2011.82 ms", 102, 7025),
    ("[exp] 3007.97 ms", 153, 7025),
    ("[exp] 4004.12 ms", 204, 7025),
    ("[exp] 5000.26 ms", 255, 7025),
    ("[exp] 8000.00 ms", 255, 11240),
]
GAIN_MAX_INDEX = len(GAIN_LABELS) - 1
HW_STATE_LABELS = {
    "INIT": "初始化",
    "SLEEP": "休眠",
    "IDLE": "空闲",
    "ACTIVE_WAIT": "测量中·自动节拍",
    "ACTIVE_FREE": "测量中·连续",
    "SLEEP_SAI": "中断休眠",
}
APP_STATE_LABELS = {
    "MON": "监视",
    "SETTLE": "等待稳定",
    "STREAM": "流式输出",
    "ADJ_STAGE": "自动换档",
    "AGC": "自动增益",
    "SAT": "饱和重试",
    "BUSY": "采集中",
}
BAUD = 115200
INFO_TIMEOUT_S = 1.5
STREAM_TIMEOUT_S = 3.0
COMMAND_TIMEOUT_S = 2.0
POLL_MS = 120
STALE_S = 3.0
RESET_WAIT_S = 2.5


def parse_info(line: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for part in line.split(",")[1:]:
        if "=" in part:
            key, value = part.split("=", 1)
            values[key.strip()] = value.strip()
    return values


def port_rank(port: object) -> tuple[int, str]:
    hwid = str(getattr(port, "hwid", "") or "").upper()
    device = str(getattr(port, "device", "") or "")
    if "1A86" in hwid and "7523" in hwid:
        return (0, device)
    if device.upper() == "COM6":
        return (1, device)
    return (2, device)


def try_handshake(port: str) -> tuple[serial.Serial | None, dict[str, str] | None]:
    try:
        ser = serial.Serial(port, BAUD, timeout=0.3)
    except Exception:
        return None, None
    try:
        time.sleep(1.2)
        ser.reset_input_buffer()
        for _ in range(2):
            ser.write(b"I\n")
            deadline = time.time() + INFO_TIMEOUT_S
            while time.time() < deadline:
                line = ser.readline().decode("utf-8", errors="replace").strip()
                if line.startswith("#INFO"):
                    return ser, parse_info(line)
        ser.close()
        return None, None
    except Exception:
        try:
            ser.close()
        except Exception:
            pass
        return None, None


class TcsLiveApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("TCS3448 Live Monitor")
        self.root.geometry("1020x620")
        self.root.minsize(800, 500)

        self.ser: serial.Serial | None = None
        self.current_port = ""
        self.worker: threading.Thread | None = None
        self.stop_event = threading.Event()
        self.single_request = threading.Event()
        self.paused = threading.Event()
        self.interrupt_read = threading.Event()
        self.readings: queue.Queue[tuple[dict[str, str], bool]] = queue.Queue(maxsize=1)
        self.events: queue.Queue[tuple] = queue.Queue()
        self.scanning = False
        self.settings_available = False
        self.continuous_enabled = True
        self.command_busy = False
        self.resetting = False
        self.stale = False
        self.last_reading_time = 0.0
        self.integration_ms = 183.48
        self.current_atime = 0
        self.current_astep = 999
        self.current_gain_idx = 0
        self.fullscale = 65535
        self.pending_restore: tuple[bool, int, int, int] | None = None
        self.restore_in_progress = False
        self.io_lock = threading.Lock()
        self.last_values: list[int] | None = None
        self.read_count = 0
        self.single_read_count = 0
        self.state_request_busy = False
        self.last_state_request = 0.0
        self.last_single_data: dict[str, str] | None = None
        self.last_single_port = ""
        self.last_single_timestamp = ""

        self.status_var = tk.StringVar(value="disconnected")
        self.info_var = tk.StringVar(value="port: - | gain: - | T: - | peak: - | sat: -")
        self.last_single_var = tk.StringVar(value="Last single read: none")
        self.device_state_var = tk.StringVar(value="设备: -")
        self.firmware_state_var = tk.StringVar(value="固件: -")
        self.aux_state_var = tk.StringVar(value="辅助: -")
        self.auto_var = tk.BooleanVar(value=True)
        self.continuous_var = tk.BooleanVar(value=True)
        self.integration_var = tk.StringVar(value="183.48 ms")
        self.gain_var = tk.StringVar(value="x128")

        top = ttk.Frame(root, padding=(10, 8))
        top.pack(fill="x")
        self.button = ttk.Button(top, text="Scan & Connect", command=self.on_button)
        self.button.pack(side="left")
        self.reset_button = ttk.Button(top, text="Reset", command=self.on_reset)
        self.reset_button.pack(side="left", padx=(8, 0))
        ttk.Label(top, textvariable=self.status_var, padding=(12, 0)).pack(side="left")
        ttk.Label(top, textvariable=self.info_var).pack(side="right")

        settings = ttk.Frame(root, padding=(10, 0, 10, 8))
        settings.pack(fill="x")
        self.auto_button = ttk.Button(
            settings, text="Auto exposure: ON", command=self.toggle_auto
        )
        self.auto_button.pack(side="left")
        self.continuous_button = ttk.Button(
            settings, text="Continuous: ON", command=self.toggle_continuous
        )
        self.continuous_button.pack(side="left", padx=(16, 0))
        ttk.Label(settings, text="Integration:").pack(side="left", padx=(20, 4))
        self.integration_combo = ttk.Combobox(
            settings, textvariable=self.integration_var, state="readonly", width=18,
            values=[item[0] for item in INTEGRATION_PRESETS],
        )
        self.integration_combo.pack(side="left")
        ttk.Label(settings, text="Gain:").pack(side="left", padx=(16, 4))
        self.gain_combo = ttk.Combobox(
            settings, textvariable=self.gain_var, state="readonly", width=8,
            values=GAIN_LABELS,
        )
        self.gain_combo.pack(side="left")
        self.apply_button = ttk.Button(settings, text="Apply settings", command=self.on_apply)
        self.apply_button.pack(side="left", padx=(14, 0))
        self.read_once_button = ttk.Button(settings, text="Read once", command=self.on_read_once)
        self.read_once_button.pack(side="left", padx=(8, 0))
        self.save_button = ttk.Button(
            settings, text="Save last single", command=self.on_save_single
        )
        self.save_button.pack(side="left", padx=(8, 0))
        self.device_state_label = tk.Label(
            root, textvariable=self.device_state_var, anchor="w", justify="left", fg="#333333"
        )
        self.device_state_label.pack(fill="x", padx=12)
        self.firmware_state_label = tk.Label(
            root, textvariable=self.firmware_state_var, anchor="w", justify="left", fg="#333333"
        )
        self.firmware_state_label.pack(fill="x", padx=12)
        self.aux_state_label = tk.Label(
            root, textvariable=self.aux_state_var, anchor="w", justify="left", fg="#333333"
        )
        self.aux_state_label.pack(fill="x", padx=12, pady=(0, 6))
        self.last_single_label = tk.Label(
            root, textvariable=self.last_single_var, anchor="w", justify="left", fg="#333333"
        )
        self.last_single_label.pack(fill="x", padx=12, pady=(0, 6))

        self.canvas = tk.Canvas(root, background="white", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.canvas.bind("<Configure>", lambda _event: self.draw_bars(self.last_values))

        self.update_control_states()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.root.after(POLL_MS, self.poll)

    def update_control_states(self) -> None:
        connected = self.ser is not None
        busy = self.command_busy or self.resetting
        manual = connected and self.settings_available and not self.auto_var.get() and not busy
        self.auto_button.configure(
            state="normal" if connected and self.settings_available and not busy else "disabled"
        )
        self.continuous_button.configure(state="disabled" if busy else "normal")
        self.integration_combo.configure(state="readonly" if manual else "disabled")
        self.gain_combo.configure(state="readonly" if manual else "disabled")
        self.apply_button.configure(state="normal" if manual else "disabled")
        self.read_once_button.configure(state="normal" if connected and not busy else "disabled")
        self.save_button.configure(state="normal" if self.last_single_data is not None else "disabled")
        self.reset_button.configure(state="normal" if connected and not busy else "disabled")
        self.update_toggle_labels()

    def update_toggle_labels(self) -> None:
        self.auto_button.configure(
            text=f"Auto exposure: {'ON' if self.auto_var.get() else 'OFF'}"
        )
        self.continuous_button.configure(
            text=f"Continuous: {'ON' if self.continuous_var.get() else 'OFF'}"
        )

    def toggle_auto(self) -> None:
        self.auto_var.set(not self.auto_var.get())
        self.update_toggle_labels()
        self.on_auto_toggle()

    def toggle_continuous(self) -> None:
        self.continuous_var.set(not self.continuous_var.get())
        self.on_continuous_toggle()

    def request_state_async(self) -> None:
        if self.ser is None or self.resetting or self.command_busy:
            return
        if self.state_request_busy:
            return
        self.state_request_busy = True
        threading.Thread(target=self.state_worker, daemon=True).start()

    def state_worker(self) -> None:
        acquired = False
        try:
            acquired = self.io_lock.acquire(timeout=0.05)
            if not acquired:
                return
            ser = self.ser
            if ser is None or not ser.is_open:
                return
            ser.reset_input_buffer()
            ser.write(b"STATE\n")
            deadline = time.time() + 0.6
            while time.time() < deadline:
                raw = ser.readline()
                if not raw:
                    continue
                line = raw.decode("utf-8", errors="replace").strip()
                if line.startswith("#STATE"):
                    self.events.put(("state", parse_info(line)))
                    return
            self.events.put(("state_unavailable",))
        except Exception:  # noqa: BLE001
            self.events.put(("state_unavailable",))
        finally:
            if acquired:
                self.io_lock.release()
            self.state_request_busy = False

    def update_state(self, info: dict[str, str]) -> None:
        hw = info.get("hw", "?")
        app = info.get("app", "?")
        hw_text = HW_STATE_LABELS.get(hw, hw)
        app_text = APP_STATE_LABELS.get(app, app)
        valid = info.get("als_valid", "0") == "1"
        trig = info.get("als_trig", "0") == "1"
        asat = info.get("asat", "0") == "1"
        dsat = info.get("dsat", "0") == "1"
        frame_sat = info.get("frame_sat", "0") == "1"
        wen = info.get("wen", "0") == "1"
        wtime = info.get("wtime", "-")
        wt_ms = info.get("wt_ms", "-")
        sat_text = "帧饱和" if frame_sat else "无"
        debug_text = f"STATUS2 ASAT/DSAT={int(asat)}/{int(dsat)}"
        data_text = "就绪" if valid else "未就绪"
        self.device_state_var.set(
            f"设备: {hw_text} ({hw}) | 数据: {data_text} (ALS_VALID={info.get('als_valid', '-')}) | "
            f"饱和: {sat_text} (frame_sat={info.get('frame_sat', '-')}) | {debug_text}"
        )
        if wen:
            period_text = f"测量周期: {wt_ms} ms (WTIME={wtime})"
        else:
            period_text = "测量周期: 连续测量 (WEN=0)"
        self.firmware_state_var.set(
            f"固件: {app_text} ({app}) | {period_text} | "
            f"节拍错误: {'是' if trig else '否'} (ALS_TRIG={info.get('als_trig', '-')})"
        )
        try:
            vis2 = int(info.get("vis2", "0"))
            vis3 = int(info.get("vis3", "0"))
            astatus_raw = int(info.get("astatus_raw", "0"))
            again_status = int(info.get("again_status", "0"))
        except ValueError:
            vis2 = vis3 = astatus_raw = again_status = 0
        scale = max(self.fullscale, 1)
        gain_text = GAIN_LABELS[again_status] if 0 <= again_status <= GAIN_MAX_INDEX else str(again_status)
        self.aux_state_var.set(
            f"辅助: VIS2={vis2}/{scale} ({vis2 / scale * 100:.1f}%) | "
            f"VIS3={vis3}/{scale} ({vis3 / scale * 100:.1f}%) | "
            f"ASTATUS=0x{astatus_raw:02X} | AGAIN={gain_text}"
        )
        color = "#c00000" if (trig or frame_sat) else "#333333"
        aux_color = "#c00000" if (vis2 >= scale or vis3 >= scale) else "#333333"
        self.device_state_label.configure(fg=color)
        self.firmware_state_label.configure(fg=color)
        self.aux_state_label.configure(fg=aux_color)

    def on_button(self) -> None:
        if self.scanning:
            return
        if self.ser is not None:
            self.disconnect("disconnected")
            return
        self.start_scan()

    def start_scan(self) -> None:
        self.scanning = True
        self.button.configure(text="Scanning...", state="disabled")
        self.status_var.set("scanning serial ports...")
        threading.Thread(target=self.scan_worker, daemon=True).start()

    def scan_worker(self) -> None:
        ports = sorted(list_ports.comports(), key=port_rank)
        if not ports:
            self.events.put(("error", "no serial ports found"))
            return
        for port in ports:
            name = str(getattr(port, "device", ""))
            self.events.put(("status", f"trying {name}..."))
            ser, info = try_handshake(name)
            if ser is not None and info is not None:
                self.events.put(("connected", name, info, ser))
                return
        self.events.put(("error", "no TCS3448 found"))

    def connect_success(self, port: str, info: dict[str, str], ser: serial.Serial) -> None:
        self.ser = ser
        self.current_port = port
        self.stop_event.clear()
        self.paused.clear()
        self.single_request.clear()
        self.interrupt_read.clear()
        self.stale = False
        self.last_reading_time = time.time()
        self.last_state_request = 0.0
        self.continuous_enabled = bool(self.continuous_var.get())
        self.scanning = False
        self.button.configure(text="Disconnect", state="normal")
        self.status_var.set(f"connected: {port}")
        self.apply_info(info, initial=True)
        self.worker = threading.Thread(target=self.worker_loop, args=(ser,), daemon=True)
        self.worker.start()
        self.update_control_states()
        if self.pending_restore is not None:
            was_auto, atime, astep, gain_idx = self.pending_restore
            self.pending_restore = None
            self.restore_in_progress = True
            if was_auto:
                self.auto_var.set(True)
                self.update_toggle_labels()
                self.run_commands(["AE 1"])
            else:
                self.auto_var.set(False)
                self.update_toggle_labels()
                self.run_commands(["AE 0", f"T {atime} {astep}", f"G {gain_idx}"])
            self.status_var.set("restoring pre-reset AE/T/g...")

    def apply_info(self, info: dict[str, str], initial: bool = False) -> None:
        required = {"ae", "mon_atime", "mon_astep", "mon_gain_idx"}
        self.settings_available = required.issubset(info)
        if not self.settings_available:
            gain = info.get("mon_gain", "-")
            integration = info.get("mon_T", "-")
            self.info_var.set(
                f"port: {self.current_port} | gain: {gain} | T: {integration} | firmware update required"
            )
            self.status_var.set(f"connected: {self.current_port} (manual controls unavailable)")
            self.update_control_states()
            return

        auto_on = info.get("ae", "1") == "1"
        self.auto_var.set(auto_on)
        try:
            atime = int(info.get("mon_atime", "0"))
            astep = int(info.get("mon_astep", "999"))
            gain_index = int(info.get("mon_gain_idx", "0"))
        except ValueError:
            atime, astep, gain_index = 0, 999, 0
        self.current_atime = atime
        self.current_astep = astep
        self.current_gain_idx = gain_index
        label = next(
            (name for name, a, s in INTEGRATION_PRESETS if a == atime and s == astep),
            f"{info.get('mon_T', '?')}",
        )
        self.integration_var.set(label)
        if 0 <= gain_index <= GAIN_MAX_INDEX:
            self.gain_var.set(GAIN_LABELS[gain_index])
        gain = info.get("mon_gain", "-")
        integration = info.get("mon_T", "-")
        try:
            self.integration_ms = float(str(integration).replace("ms", ""))
        except ValueError:
            pass
        fullscale = info.get("fullscale", "-")
        try:
            self.fullscale = int(float(fullscale))
        except ValueError:
            self.fullscale = min(65535, (atime + 1) * (astep + 1))
        busy = info.get("busy", "0")
        capture = info.get("capture", "0")
        stream = info.get("stream", "0")
        self.info_var.set(
            f"port: {self.current_port} | gain: {gain} | T: {integration} | "
            f"fullscale: {fullscale} | AE: {'auto' if auto_on else 'manual'} | "
            f"busy/cap/stream: {busy}/{capture}/{stream}"
        )
        if initial:
            self.status_var.set(f"connected: {self.current_port}")
        self.update_control_states()

    def on_auto_toggle(self) -> None:
        if self.ser is None or not self.settings_available:
            self.update_control_states()
            return
        command = "AE 1" if self.auto_var.get() else "AE 0"
        self.update_control_states()
        self.run_commands([command])

    def on_continuous_toggle(self) -> None:
        self.continuous_enabled = bool(self.continuous_var.get())
        if self.continuous_enabled:
            self.single_request.set()
        self.update_control_states()

    def on_apply(self) -> None:
        if self.ser is None or not self.settings_available or self.auto_var.get():
            return
        mapping = {name: (a, s) for name, a, s in INTEGRATION_PRESETS}
        if self.integration_var.get() not in mapping:
            self.status_var.set("unknown integration preset")
            return
        atime, astep = mapping[self.integration_var.get()]
        if self.gain_var.get() not in GAIN_LABELS:
            self.status_var.set("unknown gain")
            return
        gain_index = GAIN_LABELS.index(self.gain_var.get())
        if self.integration_var.get().startswith("[exp]"):
            self.status_var.set("experimental: WEN=0, not for A calibration")
        self.run_commands(["AE 0", f"T {atime} {astep}", f"G {gain_index}"])

    def on_read_once(self) -> None:
        if self.ser is None or self.command_busy or self.resetting:
            return
        if self.continuous_var.get():
            self.continuous_var.set(False)
            self.on_continuous_toggle()
        self.interrupt_read.set()
        self.single_request.set()
        self.status_var.set("continuous off; reading once...")

    def on_save_single(self) -> None:
        data = self.last_single_data
        if not data:
            self.status_var.set("no single read to save")
            return
        out_dir = Path(__file__).resolve().parent / "data"
        out_dir.mkdir(parents=True, exist_ok=True)
        stamp = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
        path = out_dir / f"tcs_single_{stamp}.csv"
        suffix = 1
        while path.exists():
            path = out_dir / f"tcs_single_{stamp}_{suffix}.csv"
            suffix += 1
        fields = [
            "timestamp", "port", "read_index", "sample_id", "ms", "atime", "astep",
            "integration_ms", "gain_idx", "gain", "sat", "asat", "dsat",
            "als_valid", "als_trig", "frame_sat", "vis2", "vis3",
            "astatus_raw", "again_status", *CHANNELS,
        ]
        row = {
            "timestamp": self.last_single_timestamp,
            "port": self.last_single_port,
            "read_index": self.single_read_count,
        }
        for key in fields:
            if key not in row:
                row[key] = data.get(key, "")
        try:
            with path.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields)
                writer.writeheader()
                writer.writerow(row)
        except Exception as exc:  # noqa: BLE001
            self.status_var.set(f"save failed: {exc}")
            return
        self.status_var.set(f"saved: {path}")

    def run_commands(self, commands: list[str]) -> None:
        if self.command_busy or self.resetting:
            self.status_var.set("busy")
            return
        self.command_busy = True
        self.update_control_states()
        threading.Thread(target=self.command_worker, args=(commands,), daemon=True).start()

    def command_worker(self, commands: list[str]) -> None:
        self.paused.set()
        self.interrupt_read.set()
        info: dict[str, str] | None = None
        try:
            time.sleep(0.05)
            with self.io_lock:
                self.interrupt_read.clear()
                ser = self.ser
                if ser is None or not ser.is_open:
                    raise RuntimeError("not connected")
                for command in commands:
                    info = self.send_command_locked(ser, command)
            if info is not None:
                self.events.put(("info", info))
            self.events.put(("apply_done",))
        except Exception as exc:  # noqa: BLE001
            self.events.put(("command_error", str(exc)))
        finally:
            self.paused.clear()

    def send_command_locked(
        self, ser: serial.Serial, command: str, timeout: float = COMMAND_TIMEOUT_S
    ) -> dict[str, str]:
        ser.reset_input_buffer()
        ser.write((command + "\n").encode("ascii"))
        deadline = time.time() + timeout
        while time.time() < deadline:
            raw = ser.readline()
            if not raw:
                continue
            line = raw.decode("utf-8", errors="replace").strip()
            if not line:
                continue
            if line.startswith("#ERROR"):
                raise RuntimeError(line)
            if line.startswith("#INFO"):
                return parse_info(line)
        raise TimeoutError(f"timeout after {command}")

    def worker_loop(self, ser: serial.Serial) -> None:
        while not self.stop_event.is_set():
            if self.paused.is_set():
                self.stop_event.wait(0.05)
                continue
            if not self.continuous_enabled and not self.single_request.is_set():
                self.stop_event.wait(0.05)
                continue
            self.single_request.clear()
            single = not self.continuous_enabled
            try:
                data = self.read_once(ser)
                if data is not None:
                    self.put_reading(data, single)
            except Exception as exc:  # noqa: BLE001
                message = str(exc)
                if "#ERROR" in message and "SENSOR_BUSY" in message:
                    self.events.put(("stale", message))
                    self.stop_event.wait(0.5)
                    continue
                if isinstance(exc, TimeoutError):
                    if single:
                        self.events.put(("single_error", message))
                    else:
                        self.events.put(("stale", "stream timeout"))
                        self.stop_event.wait(0.5)
                    continue
                if single:
                    self.events.put(("single_error", message))
                else:
                    self.events.put(("error", f"serial error: {message}"))
                    break
            delay = 0.15 if self.continuous_enabled else 0.05
            self.stop_event.wait(delay)

    def read_once(self, ser: serial.Serial) -> dict[str, str] | None:
        with self.io_lock:
            if not ser.is_open:
                raise RuntimeError("serial closed")
            self.interrupt_read.clear()
            ser.reset_input_buffer()
            ser.write(b"R 1\n")
            header: list[str] | None = None
            row: list[str] | None = None
            timeout = max(STREAM_TIMEOUT_S, self.integration_ms / 1000.0 * 2.0 + 2.0)
            deadline = time.time() + timeout
            while (
                time.time() < deadline
                and not self.stop_event.is_set()
                and not self.interrupt_read.is_set()
            ):
                raw = ser.readline()
                if not raw:
                    continue
                line = raw.decode("utf-8", errors="replace").strip()
                if not line:
                    continue
                if line.startswith("#ERROR"):
                    raise RuntimeError(line)
                if line.startswith("sample_id,") and "integration_ms" in line:
                    header = line.split(",")
                    continue
                if header is not None:
                    parts = line.split(",")
                    if len(parts) == len(header):
                        row = parts
                        break
            if self.interrupt_read.is_set():
                return None
            if header is None or row is None:
                raise TimeoutError("no stream row")
            return dict(zip(header, row))

    def on_reset(self) -> None:
        if self.ser is None or self.resetting or self.command_busy:
            return
        self.pending_restore = (
            bool(self.auto_var.get()), self.current_atime, self.current_astep, self.current_gain_idx
        )
        self.resetting = True
        self.update_control_states()
        self.status_var.set("resetting device...")
        threading.Thread(target=self.reset_worker, daemon=True).start()

    def reset_worker(self) -> None:
        port = self.current_port
        self.paused.set()
        self.interrupt_read.set()
        time.sleep(0.05)
        try:
            with self.io_lock:
                self.interrupt_read.clear()
                ser = self.ser
                if ser is not None and ser.is_open:
                    try:
                        self.send_command_locked(ser, "ABORT", timeout=1.0)
                    except Exception:
                        pass
                    try:
                        ser.reset_input_buffer()
                        ser.write(b"RESET\n")
                        time.sleep(0.2)
                    except Exception:
                        pass
                self.stop_event.set()
                if ser is not None:
                    try:
                        ser.close()
                    except Exception:
                        pass
        except Exception:
            pass
        worker = self.worker
        if worker is not None and worker.is_alive():
            worker.join(timeout=1.5)
        self.pulse_reset(port)
        time.sleep(RESET_WAIT_S)
        self.events.put(("reset_done", port))

    def pulse_reset(self, port: str) -> None:
        time.sleep(0.2)
        try:
            with serial.Serial(port, BAUD, timeout=0.3) as ser:
                ser.dtr = False
                ser.rts = True
                time.sleep(0.12)
                ser.rts = False
                time.sleep(0.05)
        except Exception:
            pass

    def put_reading(self, data: dict[str, str], single: bool) -> None:
        try:
            self.readings.get_nowait()
        except queue.Empty:
            pass
        try:
            self.readings.put_nowait((data, single))
        except queue.Full:
            pass

    def poll(self) -> None:
        while True:
            try:
                event = self.events.get_nowait()
            except queue.Empty:
                break
            kind = event[0]
            if kind == "status":
                self.status_var.set(event[1])
            elif kind == "connected":
                self.connect_success(event[1], event[2], event[3])
            elif kind == "info":
                self.apply_info(event[1])
            elif kind in ("apply_done", "command_error"):
                self.command_busy = False
                self.last_state_request = 0.0
                if kind == "command_error":
                    self.status_var.set(f"command error: {event[1]}")
                elif self.restore_in_progress:
                    self.status_var.set(f"connected: {self.current_port}")
                self.restore_in_progress = False
                self.update_control_states()
            elif kind == "stale":
                self.stale = True
                self.status_var.set(f"stale: {event[1]}; press Reset")
            elif kind == "single_error":
                stamp = time.strftime("%H:%M:%S", time.localtime())
                self.status_var.set(f"single read error: {event[1]}")
                self.last_single_var.set(f"Last single read: error at {stamp} | {event[1]}")
            elif kind == "reset_done":
                self.handle_reset_done()
            elif kind == "state":
                if self.ser is not None:
                    self.update_state(event[1])
            elif kind == "state_unavailable":
                if self.ser is not None:
                    self.device_state_var.set("设备: 状态不可用 (需更新固件)")
                    self.firmware_state_var.set("固件: -")
                    self.aux_state_var.set("辅助: -")
            elif kind == "error":
                if self.ser is not None:
                    self.disconnect(str(event[1]))
                else:
                    self.scanning = False
                    self.button.configure(text="Scan & Connect", state="normal")
                    self.status_var.set(str(event[1]))
                    self.update_control_states()

        stale_limit = max(STALE_S, self.integration_ms / 1000.0 * 2.0 + 2.0)
        if (
            self.ser is not None
            and self.continuous_enabled
            and not self.stale
            and (time.time() - self.last_reading_time) > stale_limit
        ):
            self.stale = True
            self.status_var.set(f"stale: no data for >{stale_limit:.1f} s; press Reset")

        latest: tuple[dict[str, str], bool] | None = None
        while True:
            try:
                latest = self.readings.get_nowait()
            except queue.Empty:
                break
        if latest is not None and self.ser is not None:
            self.update_reading(*latest)

        now = time.time()
        if (
            self.ser is not None
            and not self.resetting
            and not self.command_busy
            and not self.state_request_busy
            and (now - self.last_state_request) >= 1.0
        ):
            self.last_state_request = now
            self.request_state_async()
        self.root.after(POLL_MS, self.poll)

    def handle_reset_done(self) -> None:
        self.ser = None
        self.worker = None
        self.command_busy = False
        self.resetting = False
        self.stale = False
        self.last_state_request = 0.0
        self.stop_event.clear()
        self.paused.clear()
        self.single_request.clear()
        self.interrupt_read.clear()
        self.last_values = None
        self.device_state_var.set("设备: -")
        self.firmware_state_var.set("固件: -")
        self.aux_state_var.set("辅助: -")
        self.draw_bars(None)
        self.start_scan()

    def update_reading(self, data: dict[str, str], single: bool) -> None:
        try:
            values = [int(float(data.get(channel, "0"))) for channel in CHANNELS]
        except ValueError:
            return
        peak = max(values)
        sat = data.get("sat", "0")
        frame_sat = data.get("frame_sat", "-")
        gain = data.get("gain", "-")
        integration = data.get("integration_ms", "-")
        try:
            self.integration_ms = float(integration)
        except ValueError:
            pass
        try:
            self.current_atime = int(data.get("atime", self.current_atime))
            self.current_astep = int(data.get("astep", self.current_astep))
            self.current_gain_idx = int(data.get("gain_idx", self.current_gain_idx))
        except ValueError:
            pass
        self.read_count += 1
        stamp = time.strftime("%H:%M:%S", time.localtime()) + f".{int(time.time() * 1000) % 1000:03d}"
        mode = "auto" if self.auto_var.get() else "manual"
        cont = "on" if self.continuous_var.get() else "off"
        fraction = peak / max(self.fullscale, 1) * 100.0
        self.info_var.set(
            f"read #{self.read_count} | {stamp} | gain: {gain} | T: {integration} ms | "
            f"peak: {peak}/{self.fullscale} ({fraction:.1f}%) | sat: {sat} | "
            f"frame_sat: {frame_sat} | AE: {mode} | continuous: {cont}"
        )
        if single:
            self.single_read_count += 1
            asat = data.get("asat", "-")
            dsat = data.get("dsat", "-")
            self.last_single_data = dict(data)
            self.last_single_port = self.current_port
            self.last_single_timestamp = dt.datetime.now().astimezone().isoformat(timespec="seconds")
            self.last_single_var.set(
                f"Last single read: #{self.single_read_count} | {stamp} | peak={peak}/{self.fullscale} | "
                f"gain={gain} | T={integration} ms | sat={sat} | frame_sat={frame_sat} | "
                f"ASAT/DSAT={asat}/{dsat} (STATUS2 debug)"
            )
            self.last_single_label.configure(fg="#c00000" if frame_sat == "1" else "#333333")
            self.status_var.set(f"single read #{self.single_read_count} done")
            self.last_state_request = 0.0
            self.update_control_states()
        self.last_values = values
        self.last_reading_time = time.time()
        self.stale = False
        self.draw_bars(values)

    def draw_bars(self, values: list[int] | None) -> None:
        self.canvas.delete("all")
        width = max(self.canvas.winfo_width(), 400)
        height = max(self.canvas.winfo_height(), 260)
        left, right, top, bottom = 52, 18, 28, 52
        plot_width = width - left - right
        plot_height = height - top - bottom
        peak = max(values) if values else 0
        maximum = max(100.0, peak * 1.15)
        count = len(CHANNELS)
        slot = plot_width / count
        bar_width = slot * 0.62

        self.canvas.create_line(left, top, left, top + plot_height, fill="#888888")
        self.canvas.create_line(
            left, top + plot_height, left + plot_width, top + plot_height, fill="#888888"
        )
        self.canvas.create_text(
            left, top - 12, anchor="w", text="counts", fill="#444444", font=("Segoe UI", 9)
        )

        for index, channel in enumerate(CHANNELS):
            center = left + slot * (index + 0.5)
            value = values[index] if values else 0
            bar_height = plot_height * min(value / maximum, 1.0)
            x0 = center - bar_width / 2
            x1 = center + bar_width / 2
            y0 = top + plot_height - bar_height
            y1 = top + plot_height
            color = "#d62728" if (value >= 65535) else "#1f77b4"
            self.canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="")
            self.canvas.create_text(
                center, y0 - 9, text=str(value), fill="#222222", font=("Segoe UI", 8)
            )
            self.canvas.create_text(
                center, top + plot_height + 14, text=channel, fill="#222222",
                font=("Segoe UI", 9),
            )

        if values is None:
            self.canvas.create_text(
                left + plot_width / 2, top + plot_height / 2,
                text="Scan & Connect to start live readings", fill="#777777",
                font=("Segoe UI", 12),
            )

    def disconnect(self, message: str) -> None:
        self.stop_event.set()
        self.continuous_enabled = False
        self.single_request.clear()
        self.paused.clear()
        self.interrupt_read.set()
        self.resetting = False
        self.command_busy = False
        self.stale = False
        ser = self.ser
        self.ser = None
        if ser is not None:
            try:
                with self.io_lock:
                    ser.close()
            except Exception:
                pass
        worker = self.worker
        self.worker = None
        if worker is not None and worker.is_alive():
            worker.join(timeout=1.0)
        self.scanning = False
        self.settings_available = False
        self.current_port = ""
        self.pending_restore = None
        self.restore_in_progress = False
        self.button.configure(text="Scan & Connect", state="normal")
        self.status_var.set(message)
        self.info_var.set("port: - | gain: - | T: - | peak: - | sat: -")
        self.device_state_var.set("设备: -")
        self.firmware_state_var.set("固件: -")
        self.aux_state_var.set("辅助: -")
        self.device_state_label.configure(fg="#333333")
        self.firmware_state_label.configure(fg="#333333")
        self.aux_state_label.configure(fg="#333333")
        self.auto_var.set(True)
        self.continuous_var.set(True)
        self.continuous_enabled = True
        self.last_values = None
        self.draw_bars(None)
        self.update_control_states()

    def on_close(self) -> None:
        self.disconnect("closing")
        self.root.destroy()


def main() -> None:
    root = tk.Tk()
    try:
        ttk.Style(root).theme_use("clam")
    except Exception:
        pass
    TcsLiveApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
