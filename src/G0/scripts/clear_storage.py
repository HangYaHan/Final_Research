from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import serial

ROOT = Path(__file__).resolve().parents[3]


def parse_kv(line: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for part in line.split(",")[1:]:
        if "=" in part:
            key, value = part.split("=", 1)
            out[key.strip()] = value.strip()
    return out


def read_until(ser: serial.Serial, prefix: str, timeout_s: float) -> tuple[list[str], str]:
    deadline = time.time() + timeout_s
    lines: list[str] = []
    while time.time() < deadline:
        line = ser.readline().decode("utf-8", errors="replace").strip()
        if not line:
            continue
        lines.append(line)
        if line.startswith("#ERROR"):
            raise RuntimeError(line)
        if line.startswith(prefix):
            return lines, line
    raise TimeoutError(f"timeout waiting for {prefix}")


def send_and_read(ser: serial.Serial, command: str, prefix: str, timeout_s: float = 5.0) -> str:
    ser.write((command + "\n").encode("ascii"))
    return read_until(ser, prefix, timeout_s)[1]


def main() -> None:
    parser = argparse.ArgumentParser(description="Query and clear TCS3448 storage_scan samples.")
    parser.add_argument("--port", default="COM7")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--yes", action="store_true", help="actually send CLEAR")
    args = parser.parse_args()

    with serial.Serial(args.port, args.baud, timeout=0.5) as ser:
        time.sleep(2.0)
        ser.reset_input_buffer()

        info_line = send_and_read(ser, "I", "#INFO")
        info = parse_kv(info_line)
        print(info_line)
        required = {"samples", "next_id", "cap_stage", "cap_gain", "cap_T"}
        if not required.issubset(info):
            raise SystemExit(f"not a storage_scan response; missing {sorted(required - set(info))}")

        state_line = send_and_read(ser, "STATE", "#STATE")
        print(state_line)

        busy = info.get("busy", "0")
        capture = info.get("capture", "0")
        if busy != "0" or capture != "0":
            print(f"device busy: busy={busy}, capture={capture}; sending ABORT")
            for line in read_until(ser, "#ABORTED", 5.0)[0]:
                print(line)
            time.sleep(0.5)
            info_line = send_and_read(ser, "I", "#INFO")
            info = parse_kv(info_line)
            print(info_line)
            if info.get("busy", "0") != "0" or info.get("capture", "0") != "0":
                raise SystemExit("device still busy after ABORT; not clearing")

        if not args.yes:
            print("dry run only; pass --yes to send CLEAR")
            return

        print("sending CLEAR")
        cleared_line = send_and_read(ser, "CLEAR", "#CLEARED", 10.0)
        print(cleared_line)

        info_line = send_and_read(ser, "I", "#INFO")
        info = parse_kv(info_line)
        print(info_line)
        if info.get("samples") != "0" or info.get("next_id") != "1":
            raise SystemExit("CLEAR verification failed: samples != 0 or next_id != 1")
        print("CLEAR verified: samples=0, next_id=1")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)
