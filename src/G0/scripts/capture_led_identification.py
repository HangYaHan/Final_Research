"""Capture labeled TCS monitor frames for the LED identification experiment."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
from pathlib import Path
import sys
import time

import serial

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "gui"))
from tcs_bench import DISPLAY_CHANNELS, frame_columns, parse_frame, parse_info

G0 = Path(__file__).resolve().parents[1]
EXPOSURES = ((0, 1), (0, 3), (15, 3), (65, 3), (65, 4), (65, 5), (65, 6),
             (65, 7), (65, 8), (131, 8), (131, 9), (131, 10), (131, 11))
FLAGS = ("sat", "asat", "dsat", "frame_sat")


def stamp() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="milliseconds")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lamp", choices=("A", "B", "C"))
    parser.add_argument("round", type=int, choices=(1, 2))
    parser.add_argument("--port", required=True)
    args = parser.parse_args()
    name = dt.datetime.now().strftime("%Y%m%d_%H%M%S") + f"_G0_LED_formal_{args.lamp}_round{args.round}"
    out = G0 / "raw" / name
    out.mkdir()
    report = {"lamp": args.lamp, "round": args.round, "port": args.port, "accepted": False,
              "pairing": "Operator confirmed HPCS acquired before TCS; file reference pending",
              "previews": []}
    try:
        with (out / "serial.log").open("w", encoding="utf-8") as log, serial.Serial(
            args.port, 115200, timeout=0.25, write_timeout=2
        ) as device:
            def record(direction, line):
                log.write(f"{stamp()}\t{direction}\t{line}\n")
                log.flush()

            def send(command):
                record("TX", command)
                device.write((command + "\n").encode("ascii"))

            def wait(prefix):
                deadline = time.monotonic() + 12
                while time.monotonic() < deadline:
                    line = device.readline().decode("utf-8", "replace").strip()
                    if line:
                        record("RX", line)
                    if line.startswith("#ERROR,"):
                        raise RuntimeError(line)
                    if line.startswith(prefix):
                        return line
                raise TimeoutError(prefix)

            def info(command):
                send(command)
                return parse_info(wait("#INFO,"))

            def capture(atime, gain, count, filename):
                nonlocal state
                if (state["mon_atime"], state["mon_astep"]) != (str(atime), "999"):
                    state = info(f"T {atime} 999")
                if state["mon_gain_idx"] != str(gain):
                    state = info(f"G {gain}")
                if (state["ae"], state["mon_atime"], state["mon_astep"], state["mon_gain_idx"]) != (
                    "0", str(atime), "999", str(gain)
                ):
                    raise RuntimeError("Exposure echo mismatch")
                started = stamp()
                send(f"R {count}")
                header = wait("sample_id,ms,")
                columns = frame_columns(header)
                required = {*FLAGS, "again_status"}
                if columns is None or not required.issubset(columns):
                    raise RuntimeError("Invalid or incomplete CSV header")
                frames = []
                with (out / filename).open("w", encoding="utf-8", newline="\n") as file:
                    file.write(header + "\n")
                    for _ in range(count):
                        line = wait("0,")
                        file.write(line + "\n")
                        file.flush()
                        frame = parse_frame(line, columns)
                        if frame is None:
                            raise RuntimeError("Invalid monitor frame")
                        frames.append(frame)
                peaks = [max(int(row[k]) for k in DISPLAY_CHANNELS if k in row) for row in frames]
                flags = {key: sum(row[key] != "0" for row in frames) for key in FLAGS}
                mismatches = sum(
                    (row["atime"], row["astep"], row["gain_idx"], row["again_status"])
                    != (str(atime), "999", str(gain), str(gain)) for row in frames
                )
                return {"file": filename, "frames": len(frames), "gain": state["mon_gain"],
                        "integration_ms": state["mon_T"], "peaks": [min(peaks), max(peaks)],
                        "flags": flags, "configuration_mismatches": mismatches,
                        "host_start": started, "host_end": stamp()}

            def unflagged(batch):
                return not batch["configuration_mismatches"] and not any(batch["flags"].values())

            time.sleep(0.8)
            state = info("I")
            if state.get("busy") != "0" or state.get("stream") != "0":
                raise RuntimeError("Device busy")
            if state["ae"] != "0":
                state = info("AE 0")
            index = 3
            checked = set()
            chosen = None
            while 0 <= index < len(EXPOSURES) and index not in checked:
                checked.add(index)
                atime, gain = EXPOSURES[index]
                batch = capture(atime, gain, 3, f"preview_T{atime:03d}_G{gain:02d}.csv")
                report["previews"].append(batch)
                if unflagged(batch) and batch["peaks"][0] >= 100:
                    chosen = (atime, gain)
                    break
                index += 1 if unflagged(batch) else -1
            if chosen is None:
                raise RuntimeError("No unflagged exposure reached the 100-count preview target")
            report["capture"] = capture(*chosen, 10, f"{args.lamp}_round{args.round}_frames.csv")
            report["accepted"] = unflagged(report["capture"]) and report["capture"]["peaks"][0] >= 100
            if not report["accepted"]:
                raise RuntimeError("Final frames did not pass acquisition checks")
    finally:
        (out / "diagnostic.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        with (G0 / "manifest.csv").open("a", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            for path in sorted(out.iterdir()):
                capture_file = report.get("capture", {}).get("file")
                if path.suffix == ".csv":
                    source = "serial_monitor"
                    qc = "metadata_missing" if report["accepted"] and path.name == capture_file else "excluded"
                else:
                    source = "serial_log" if path.suffix == ".log" else "derived"
                    qc = "ok"
                writer.writerow([f"G0-{name}-{path.stem.upper()}", path.relative_to(G0.parents[1]).as_posix(),
                                 path.stat().st_size, name, "G0", stamp(), source, qc, "",
                                 "Formal acquisition; HPCS file and final evaluation pending"])
        print(out, flush=True)
        print(json.dumps(report), flush=True)


if __name__ == "__main__":
    main()
