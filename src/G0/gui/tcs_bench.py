"""Desktop bench console for the TCS3448 storage_scan firmware."""

from __future__ import annotations

import csv
import datetime as dt
import queue
import re
import threading
import time
import tkinter as tk
from dataclasses import dataclass, field
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

import serial
from serial.tools import list_ports

from tcs_live_gui import CHANNELS, GAIN_LABELS, parse_info


DISPLAY_CHANNELS = [*CHANNELS, "vis2", "vis3"]
RAW_ROOT = Path(__file__).resolve().parents[1] / "raw"
FILE_NAME = re.compile(r"S(\d{5,})\.CSV", re.IGNORECASE)
BG = "#edf2f5"
INK = "#172d3c"
TEAL = "#087e79"


def host_stamp() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="milliseconds")


def frame_columns(line: str) -> list[str] | None:
    if line.startswith("sample_id,ms,"):
        columns = next(csv.reader([line]))
        if len(columns) == len(set(columns)) and {"gain_idx", "atime", "astep", *CHANNELS} <= set(columns):
            return columns
    return None


def parse_frame(line: str, columns: list[str]) -> dict[str, str] | None:
    if not columns or not line.partition(",")[0].isdigit():
        return None
    values = next(csv.reader([line]))
    if len(values) != len(columns):
        return None
    row = dict(zip(columns, values))
    try:
        int(row["sample_id"])
        int(row["gain_idx"])
        full_scale(row)
        for channel in DISPLAY_CHANNELS:
            if channel in row and not 0 <= int(row[channel]) <= 65535:
                return None
    except ValueError:
        return None
    return row


def full_scale(row: dict[str, str]) -> int:
    atime, astep = int(row["atime"]), int(row["astep"])
    if not (0 <= atime <= 255 and 0 <= astep <= 65535):
        raise ValueError("Invalid exposure registers")
    return min(65535, (atime + 1) * (astep + 1))


@dataclass
class DeviceExport:
    started: bool = False
    name: str | None = None
    lines: list[str] = field(default_factory=list)
    files: dict[str, str] = field(default_factory=dict)

    def finish_file(self) -> None:
        if self.name is None:
            return
        columns = frame_columns(self.lines[0]) if len(self.lines) == 2 else None
        row = parse_frame(self.lines[1], columns) if columns else None
        expected = int(FILE_NAME.fullmatch(self.name)[1])
        if row is None or int(row["sample_id"]) != expected:
            raise ValueError(f"文件 {self.name} 的样本 ID 或 CSV 内容无效")
        self.files[self.name] = "\n".join(self.lines) + "\n"

    def feed(self, line: str) -> bool:
        if line == "#EXPORT_BEGIN":
            if self.started:
                raise ValueError("重复的导出开始标记")
            self.started = True
        elif self.started and line.startswith("#FILE,"):
            self.finish_file()
            self.name = line.split(",", 1)[1].upper()
            if not FILE_NAME.fullmatch(self.name) or self.name in self.files:
                raise ValueError(f"无效或重复的文件名 {self.name}")
            self.lines = []
        elif self.started and line == "#EXPORT_END":
            self.finish_file()
            return True
        elif self.started and self.name is not None and not line.startswith("#"):
            self.lines.append(line)
        return False


def serial_worker(port, outgoing, incoming, stop):
    """Own the serial port on a separate thread. Tk never waits on the device."""
    try:
        with serial.Serial(port, 115200, timeout=0.08, write_timeout=1) as device:
            incoming.put(("connected", port))
            pending = b""
            while not stop.is_set():
                try:
                    while True:
                        command = outgoing.get_nowait()
                        device.write((command + "\n").encode("ascii"))
                        incoming.put(("tx", command))
                except queue.Empty:
                    pass
                pending += device.read_until()
                while b"\n" in pending:
                    raw, pending = pending.split(b"\n", 1)
                    line = raw.decode("utf-8", errors="replace").strip()
                    if line:
                        incoming.put(("rx", line))
                if len(pending) > 65536:
                    raise ValueError("串口数据缺少换行")
    except (OSError, ValueError) as exc:
        incoming.put(("failed", str(exc)))
    finally:
        incoming.put(("closed", port))


class BenchApp:
    def __init__(self, root):
        self.root = root
        self.root.title("TCS3448 台架工作台")
        self.root.geometry("1180x820")
        self.root.minsize(970, 700)
        self.root.configure(bg=BG)
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.outgoing = queue.Queue()
        self.incoming = queue.Queue()
        self.stop = threading.Event()
        self.thread = None
        self.ready = False
        self.operation = ""
        self.deadline = 0.0
        self.info = {}
        self.columns = []
        self.frames = []
        self.transcript = []
        self.remaining = 0
        self.sample_id = 0
        self.last_frame = None
        self.export = None
        self.export_parent = None
        self.export_start = 0
        self.expected_files = 0
        self.commands = []
        self.device_state = {}
        self.attempt = {}
        self.build()
        self.refresh_ports()
        self.update_controls()
        self.root.after(60, self.drain)

    def build(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure(".", font=("Microsoft YaHei UI", 10))
        style.configure("TFrame", background=BG)
        style.configure("TLabel", background=BG, foreground=INK)
        style.configure("TLabelframe", background=BG)
        style.configure("TLabelframe.Label", background=BG, foreground=INK)
        style.configure("Accent.TButton", foreground="white", background=TEAL)
        style.map("Accent.TButton", background=[("disabled", "#97afaf"), ("active", "#096d69")])
        wrap = ttk.Frame(self.root, padding=16)
        wrap.pack(fill="both", expand=True)
        ttk.Label(wrap, text="TCS3448 台架工作台", font=("Microsoft YaHei UI", 21, "bold")).pack(anchor="w")
        self.status = tk.StringVar(value="选择串口并连接 storage_scan")
        ttk.Label(wrap, textvariable=self.status, foreground=TEAL).pack(anchor="w", pady=(2, 10))

        connection = ttk.LabelFrame(wrap, text="串口 · 115200 8N1", padding=8)
        connection.pack(fill="x")
        self.port = ttk.Combobox(connection, width=14)
        self.port.pack(side="left", padx=(0, 5))
        self.button(connection, "刷新", self.refresh_ports)
        self.connect_button = self.button(connection, "连接", self.toggle_connection, accent=True)
        self.actions = [
            self.button(connection, "刷新设备信息", lambda: self.request("info", "I", 5)),
            self.button(connection, "读取状态", lambda: self.request("state", "STATE", 5)),
        ]
        self.abort = self.button(connection, "中止采集", self.abort_capture)

        exposure = ttk.LabelFrame(wrap, text="曝光与采集", padding=8)
        exposure.pack(fill="x", pady=8)
        first = ttk.Frame(exposure)
        first.pack(fill="x")
        self.atime = self.entry(first, "ATIME", "65")
        self.astep = self.entry(first, "ASTEP", "999", 7)
        ttk.Label(first, text="增益").pack(side="left", padx=(9, 4))
        self.gain = ttk.Combobox(first, values=GAIN_LABELS, width=8, state="readonly")
        self.gain.set("x64")
        self.gain.pack(side="left", padx=(0, 5))
        self.actions.extend([
            self.button(first, "应用手动曝光", self.manual),
            self.button(first, "开启自动曝光", lambda: self.request("configure", "AE 1", 5)),
        ])
        second = ttk.Frame(exposure)
        second.pack(fill="x", pady=(5, 0))
        self.count = self.entry(second, "监视帧数", "10")
        self.actions.extend([
            self.button(second, "读取帧", self.read_frames),
            self.button(second, "拍摄并存入设备", lambda: self.request("capture", "S", 900), accent=True),
        ])
        self.sample = self.entry(second, "样本 ID", "1", 7)
        self.actions.append(self.button(second, "查看设备样本", self.read_sample))
        self.actions.append(self.button(second, "导出设备样本", self.begin_export, accent=True))

        pane = ttk.Panedwindow(wrap, orient="horizontal")
        pane.pack(fill="both", expand=True)
        signal = ttk.LabelFrame(pane, text="最近一帧", padding=8)
        details = ttk.LabelFrame(pane, text="设备与曝光诊断", padding=8)
        pane.add(signal, weight=3)
        pane.add(details, weight=2)
        self.frame_note = tk.StringVar(value="等待通道数据")
        ttk.Label(signal, textvariable=self.frame_note, wraplength=540).pack(anchor="w")
        self.chart = tk.Canvas(signal, background="#ffffff", highlightthickness=0, height=270)
        self.chart.pack(fill="both", expand=True, pady=(5, 0))
        self.chart.bind("<Configure>", lambda _: self.draw_chart())
        telemetry_pane = ttk.Frame(details)
        telemetry_pane.pack(fill="both", expand=True)
        self.telemetry = tk.Text(telemetry_pane, background="#ffffff", foreground=INK, wrap="word",
                                 height=13, width=40, font=("Consolas", 10), relief="flat", padx=8, pady=7)
        self.telemetry.pack(side="left", fill="both", expand=True)
        telemetry_scroll = ttk.Scrollbar(telemetry_pane, command=self.telemetry.yview)
        telemetry_scroll.pack(side="right", fill="y")
        self.telemetry.configure(state="disabled", yscrollcommand=telemetry_scroll.set)

        report = ttk.LabelFrame(wrap, text="串口记录", padding=7)
        report.pack(fill="both", pady=(8, 0))
        tools = ttk.Frame(report)
        tools.pack(fill="x")
        self.saved_note = tk.StringVar(value="会话帧数 0")
        ttk.Label(tools, textvariable=self.saved_note).pack(side="left", padx=(0, 8))
        self.button(tools, "保存会话帧 CSV", self.save_frames)
        self.button(tools, "保存串口日志", self.save_log)
        log_frame = ttk.Frame(report)
        log_frame.pack(fill="both", pady=(5, 0))
        self.log = tk.Text(log_frame, background="#152b39", foreground="#e0eef3", height=7,
                           wrap="none", font=("Consolas", 9), relief="flat", padx=8, pady=5)
        self.log.pack(side="left", fill="both", expand=True)
        scrollbar = ttk.Scrollbar(log_frame, command=self.log.yview)
        scrollbar.pack(side="right", fill="y")
        self.log.configure(yscrollcommand=scrollbar.set, state="disabled")

    @staticmethod
    def button(parent, text, callback, accent=False):
        widget = ttk.Button(parent, text=text, command=callback,
                            style="Accent.TButton" if accent else "TButton")
        widget.pack(side="left", padx=(0, 5))
        return widget

    @staticmethod
    def entry(parent, label, default, width=5):
        ttk.Label(parent, text=label).pack(side="left", padx=(0, 4))
        value = tk.StringVar(value=default)
        ttk.Entry(parent, textvariable=value, width=width).pack(side="left", padx=(0, 6))
        return value

    def refresh_ports(self):
        ports = [port.device for port in list_ports.comports()]
        self.port.configure(values=ports)
        if len(ports) == 1 and not self.port.get():
            self.port.set(ports[0])

    def toggle_connection(self):
        if self.thread is not None:
            self.stop.set()
            self.status.set("断开串口中")
            self.connect_button.configure(state="disabled")
            return
        port = self.port.get().strip()
        if not port:
            messagebox.showinfo("串口", "请选择或输入串口。")
            return
        self.stop = threading.Event()
        self.outgoing = queue.Queue()
        self.columns = []
        self.info.clear()
        self.device_state.clear()
        self.attempt.clear()
        self.render_telemetry()
        self.thread = threading.Thread(target=serial_worker,
                                       args=(port, self.outgoing, self.incoming, self.stop), daemon=True)
        self.status.set(f"正在连接 {port}")
        self.thread.start()
        self.update_controls()

    def update_controls(self):
        self.connect_button.configure(text="断开" if self.thread is not None else "连接", state="normal")
        self.port.configure(state="disabled" if self.thread is not None else "normal")
        for button in self.actions:
            button.configure(state="normal" if self.ready and not self.operation else "disabled")
        self.abort.configure(state="normal" if self.operation in {"read", "capture"} else "disabled")

    def request(self, operation, command, timeout, *, note=None):
        self.operation = operation
        self.deadline = time.monotonic() + timeout
        self.status.set(note or f"等待设备响应 · {command}")
        self.outgoing.put(command)
        self.update_controls()

    def finish(self, note):
        self.operation = ""
        self.commands.clear()
        self.export = None
        self.status.set(note)
        self.update_controls()

    def manual(self):
        try:
            atime, astep = int(self.atime.get()), int(self.astep.get())
            gain = GAIN_LABELS.index(self.gain.get())
            integration = (atime + 1) * (astep + 1) * 0.00278
            if not (0 <= atime <= 255 and 1 <= astep <= 65535 and integration <= 8000.26):
                raise ValueError
        except ValueError:
            messagebox.showerror("曝光参数", "ATIME 需在 0–255，ASTEP 需在 1–65535，积分时间不得超过 8000.26 ms。")
            return
        self.commands = [f"T {atime} {astep}", f"G {gain}"]
        self.request("configure", "AE 0", 5)

    def read_frames(self):
        try:
            self.remaining = int(self.count.get())
            if not 1 <= self.remaining <= 500:
                raise ValueError
        except ValueError:
            messagebox.showerror("帧数", "请输入 1–500 帧。")
            return
        self.columns = []
        self.request("read", f"R {self.remaining}", 95)

    def read_sample(self):
        try:
            self.sample_id = int(self.sample.get())
            if not 1 <= self.sample_id <= 4294967295:
                raise ValueError
        except ValueError:
            messagebox.showerror("样本 ID", "请输入有效的设备样本 ID。")
            return
        self.columns = []
        self.request("sample", f"V {self.sample_id}", 5)

    def abort_capture(self):
        self.request("abort", "ABORT", 5)

    def begin_export(self):
        parent = filedialog.askdirectory(title="选择导出位置，新建独立采集目录",
                                         initialdir=RAW_ROOT if RAW_ROOT.exists() else Path.cwd())
        if parent:
            self.export_parent = Path(parent)
            self.export_start = len(self.transcript)
            self.request("export_info", "I", 5, note="正在核对设备样本数")

    def complete_export(self):
        export = self.export
        if len(export.files) != self.expected_files:
            self.finish(f"导出数量不符 · 设备报告 {self.expected_files}，收到 {len(export.files)}")
            return
        name = dt.datetime.now().strftime("%Y%m%d_%H%M%S_%f") + "_TCS3448_export"
        folder = self.export_parent / name
        staging = self.export_parent / (name + ".partial")
        try:
            (staging / "DATA").mkdir(parents=True, exist_ok=False)
            (staging / "logs").mkdir()
            for basename, contents in export.files.items():
                (staging / "DATA" / basename).write_text(contents, encoding="utf-8", newline="\n")
            (staging / "logs" / "serial.log").write_text(
                "\n".join(self.transcript[self.export_start:]) + "\n", encoding="utf-8"
            )
            staging.rename(folder)
        except OSError as exc:
            self.finish(f"导出写盘失败，检查 {staging}")
            messagebox.showerror("导出失败", str(exc))
            return
        self.finish(f"已导出 {len(export.files)} 个样本 · {folder}")

    def save_frames(self):
        if not self.frames:
            messagebox.showinfo("会话帧", "当前会话尚无通道帧。")
            return
        path = filedialog.asksaveasfilename(title="保存会话帧", defaultextension=".csv",
                                           filetypes=[("CSV", "*.csv")])
        if not path:
            return
        columns = list(dict.fromkeys(key for row in self.frames for key in row))
        try:
            with open(path, "w", encoding="utf-8-sig", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=columns)
                writer.writeheader()
                writer.writerows(self.frames)
            self.status.set(f"已保存 {len(self.frames)} 帧 · {path}")
        except OSError as exc:
            messagebox.showerror("保存失败", str(exc))

    def save_log(self):
        path = filedialog.asksaveasfilename(title="保存串口日志", defaultextension=".log")
        if path:
            try:
                Path(path).write_text("\n".join(self.transcript) + "\n", encoding="utf-8")
                self.status.set(f"已保存日志 · {path}")
            except OSError as exc:
                messagebox.showerror("保存失败", str(exc))

    def log_line(self, direction, line):
        record = f"{host_stamp()}\t{direction.upper()}\t{line}"
        self.transcript.append(record)
        if self.operation == "export" and direction == "rx" and not line.startswith("#"):
            return
        self.log.configure(state="normal")
        self.log.insert("end", record + "\n")
        if int(self.log.index("end-1c").split(".")[0]) > 650:
            self.log.delete("1.0", "101.0")
        self.log.see("end")
        self.log.configure(state="disabled")

    def receive(self, line):
        if line.startswith("#ERROR,"):
            if self.operation:
                self.finish(f"设备报错 · {line}")
            else:
                self.status.set(f"设备报错 · {line}")
            return
        if self.operation == "export":
            try:
                complete = self.export.feed(line)
            except ValueError as exc:
                self.ready = False
                self.stop.set()
                self.finish(f"串口错误 · 导出校验失败 · {exc}")
                return
            if complete:
                self.complete_export()
            else:
                self.deadline = time.monotonic() + 120
                if line.startswith("#FILE,"):
                    self.status.set(f"已接收 {len(self.export.files)} 个设备文件")
            return
        if line.startswith(("#INFO,", "#STATE,", "#CAPTURE_DONE,")):
            self.receive_status(line)
            return
        if line == "#ABORTED" and self.operation == "abort":
            self.finish("已中止采集")
            return
        if line.startswith("#STORED,") and self.operation == "capture":
            stored = parse_info(line).get("id", "待核")
            self.sample.set(stored)
            self.finish(f"样本 {stored} 已保存到设备")
            return
        columns = frame_columns(line)
        if columns is not None:
            self.columns = columns
            return
        row = parse_frame(line, self.columns)
        if row is None:
            return
        self.show_frame(row)
        if self.operation == "read" and row["sample_id"] == "0":
            self.remaining -= 1
            self.deadline = time.monotonic() + 95
            self.status.set(f"监视采集 · 剩余 {self.remaining} 帧")
            if self.remaining == 0:
                self.finish("监视采集完成")
        elif self.operation == "sample" and int(row["sample_id"]) == self.sample_id:
            self.finish(f"已读取设备样本 {self.sample_id}")

    def receive_status(self, line):
        values = parse_info(line)
        if line.startswith("#INFO,"):
            self.info = values
            self.ready = "mon_gain_idx" in values and "cap_stage" in values
            if self.operation == "configure" and self.commands:
                self.request("configure", self.commands.pop(0), 5)
            elif self.operation == "export_info":
                samples = values.get("samples", "")
                if not samples.isdecimal():
                    self.finish("设备没有返回有效的样本数")
                elif values.get("busy") == "1" or values.get("stream", "0") != "0":
                    self.finish("设备采集中，等待空闲后再导出")
                else:
                    self.expected_files = int(samples)
                    self.export = DeviceExport()
                    self.request("export", "EXPORT", 120, note="正在接收设备文件")
            elif self.operation in {"connect", "configure", "info"}:
                self.finish("设备已就绪" if self.ready else "固件协议不匹配，需要 storage_scan")
        elif line.startswith("#STATE,"):
            self.device_state = values
            if self.operation == "state":
                self.finish("已读取设备状态")
        else:
            self.attempt = values
        self.render_telemetry()

    def render_telemetry(self):
        sections = [
            ("设备信息", self.info, ("ae", "mon_gain", "mon_T", "mon_atime", "mon_astep",
                                    "cap_stage", "cap_gain", "cap_T", "samples", "next_id")),
            ("状态查询", self.device_state, ("app", "hw", "als_valid", "asat", "dsat", "frame_sat",
                                           "astatus_raw", "again_status")),
            ("最近一次曝光试探", self.attempt, ("attempt", "elapsed_ms", "attempt_elapsed_ms",
                                               "integration_ms", "peak", "fullscale",
                                               "gain_idx", "again_status", "asat", "dsat",
                                               "frame_sat", "fd_sat", "accepted")),
        ]
        content = []
        for name, values, fields in sections:
            content.append(name)
            content.extend(f"  {key:<15} {values[key]}" for key in fields if key in values)
            if not values:
                content.append("  等待读取")
            content.append("")
        self.telemetry.configure(state="normal")
        self.telemetry.delete("1.0", "end")
        self.telemetry.insert("1.0", "\n".join(content))
        self.telemetry.configure(state="disabled")

    def show_frame(self, row):
        self.last_frame = row
        self.frames.append({"host_time": host_stamp(), "port": self.port.get(), **row})
        self.saved_note.set(f"会话帧数 {len(self.frames)}")
        peak = max(int(row[channel]) for channel in DISPLAY_CHANNELS if channel in row)
        fraction = peak / full_scale(row)
        source = "监视" if row["sample_id"] == "0" else f"样本 {row['sample_id']}"
        gain = row.get("gain_idx", "—")
        actual_gain = row.get("again_status", "—")
        saturated = row.get("sat") == "1" or row.get("frame_sat") == "1"
        warning = " · 饱和" if saturated else ""
        if actual_gain != "—" and gain != actual_gain:
            warning += " · 增益不一致"
        self.frame_note.set(
            f"{source} · {row.get('integration_ms', '—')} ms · {row.get('gain', '—')} · "
            f"峰值 {peak} / {full_scale(row)} ({fraction:.1%})\n"
            f"增益码 {gain} / 帧 {actual_gain} · ASTATUS {row.get('astatus_raw', '—')}{warning}"
        )
        self.draw_chart()

    def draw_chart(self):
        self.chart.delete("all")
        row = self.last_frame
        if row is None:
            return
        width, height = self.chart.winfo_width(), self.chart.winfo_height()
        if width < 100 or height < 65:
            return
        base, top = height - 28, 24
        ceiling = full_scale(row)
        cell = (width - 26) / len(DISPLAY_CHANNELS)
        self.chart.create_line(10, base, width - 10, base, fill="#c8d7df")
        safety = base - 0.90 * (base - top)
        self.chart.create_line(10, safety, width - 10, safety, fill="#c56c3a", dash=(4, 3))
        self.chart.create_text(width - 12, safety - 4, anchor="se", text="90% FS", fill="#9d4c27")
        for index, channel in enumerate(DISPLAY_CHANNELS):
            raw = int(row[channel]) if channel in row else None
            x = 13 + cell * (index + 0.5)
            if raw is not None:
                y = base - min(raw / ceiling, 1) * (base - top)
                color = "#b44c38" if raw / ceiling >= 0.90 else TEAL
                self.chart.create_rectangle(x - cell * 0.30, y, x + cell * 0.30, base,
                                            fill=color, outline="")
                self.chart.create_text(x, y - 6, text=str(raw), font=("Consolas", 8), fill=INK)
            self.chart.create_text(x, base + 12, text=channel.upper(), font=("Consolas", 9), fill=INK)

    def drain(self):
        for _ in range(300):
            try:
                event, value = self.incoming.get_nowait()
            except queue.Empty:
                break
            if event in {"tx", "rx"}:
                self.log_line(event, value)
            if event == "rx":
                self.receive(value)
            elif event == "connected":
                self.request("connect", "I", 10, note=f"正在验证 {value} 固件")
                self.root.after(2200, self.retry_handshake)
            elif event == "failed":
                self.ready = False
                self.finish(f"串口错误 · {value}")
            elif event == "closed":
                self.thread = None
                self.ready = False
                self.finish(self.status.get() if self.status.get().startswith("串口错误") else "串口已断开")
        if self.operation and time.monotonic() > self.deadline:
            if self.operation in {"capture", "read"}:
                self.request("abort", "ABORT", 5, note="等待超时，正在中止")
            else:
                operation = self.operation
                if operation in {"abort", "export", "configure"}:
                    self.ready = False
                    self.stop.set()
                    self.finish("串口错误 · 响应超时，已请求断开")
                else:
                    self.finish("等待设备响应超时")
        self.root.after(60, self.drain)

    def retry_handshake(self):
        if self.operation == "connect" and not self.stop.is_set():
            self.outgoing.put("I")

    def close(self):
        self.stop.set()
        self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    BenchApp(window)
    window.mainloop()
