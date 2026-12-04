#!/usr/bin/env python
"""Plot and compare three 2026-11-17 monochromator response scans."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import cm

import power_xlsx

ROOT = Path(__file__).resolve().parents[3]
POWER_XLSX = ROOT / "unarchived" / "400-1100nm光功率数据汇总.xlsx"
DEFAULT_OUT = ROOT / "src" / "E2" / "processed" / "20261117_E2_mono_three_runs_replot"
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
RUNS = [
    ("R1", "20261117_E2_mono_400-800", "goto"),
    ("R2", "20261117_E2_mono_400-800_R2_goto", "goto"),
    ("R3", "20261117_E2_mono_400-800_R3_step", "step"),
]
WL_START = 400.0
WL_STEP = 10.0
N_POINTS = 41
MOVE_RE = re.compile(r"\[(\d+)/(\d+)\] move to ([\d.]+) nm")
REACH_RE = re.compile(r"\[(\d+)/(\d+)\] reached ([\d.]+) nm")


def load_run(path: Path) -> dict[str, object]:
    with (path / "samples.csv").open(encoding="utf-8", newline="") as handle:
        samples = list(csv.DictReader(handle))
    if len(samples) != N_POINTS:
        raise SystemExit(f"{path}: expected {N_POINTS} samples, got {len(samples)}")
    mean_counts = []
    frame_cv = []
    sample_rows = []
    for sample in samples:
        with (path / sample["frames_file"]).open(encoding="utf-8", newline="") as handle:
            frames = list(csv.DictReader(handle))
        matrix = np.asarray([[float(frame[channel]) for channel in CHANNELS] for frame in frames])
        mean = matrix.mean(axis=0)
        cv = float(np.mean(matrix.std(axis=0) / np.maximum(mean, 1.0)))
        mean_counts.append(mean)
        frame_cv.append(cv)
        sample_rows.append({
            "wavelength_nm": f"{float(sample['wavelength_target_nm']):.1f}",
            "readback_nm": f"{float(sample['wavelength_readback_nm']):.1f}",
            "timestamp": sample["timestamp"],
            "T_ms": sample["T_ms"],
            "gain": sample["gain_label"],
            "peak": f"{int(float(sample['peak']))}",
            "frame_cv": f"{cv:.6f}",
            **{channel: f"{float(value):.6f}" for channel, value in zip(CHANNELS, mean)},
        })
    return {
        "dir": path,
        "samples": samples,
        "mean_counts": np.asarray(mean_counts),
        "frame_cv": np.asarray(frame_cv, dtype=float),
        "sample_rows": sample_rows,
    }


def parse_timing(path: Path) -> list[dict[str, object]]:
    log = path / "logs" / "mono.log"
    moves: dict[int, dt.datetime] = {}
    reached: dict[int, dt.datetime] = {}
    for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.strip():
            continue
        stamp_text, _, message = line.partition("\t")
        try:
            stamp = dt.datetime.fromisoformat(stamp_text)
        except ValueError:
            continue
        match = MOVE_RE.search(message)
        if match:
            moves[int(match.group(1))] = stamp
            continue
        match = REACH_RE.search(message)
        if match:
            reached[int(match.group(1))] = stamp
    rows = []
    for index in sorted(set(moves) & set(reached)):
        rows.append({
            "point_index": index,
            "move_start": moves[index].isoformat(timespec="seconds"),
            "reached": reached[index].isoformat(timespec="seconds"),
            "move_s": f"{(reached[index] - moves[index]).total_seconds():.3f}",
        })
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    out = args.out.resolve()
    (out / "data").mkdir(parents=True, exist_ok=True)
    (out / "figures").mkdir(parents=True, exist_ok=True)

    power_map = {
        round(float(wavelength)): float(power)
        for wavelength, power, _note in power_xlsx.read_power_xlsx(POWER_XLSX)
    }
    wavelengths = WL_START + WL_STEP * np.arange(N_POINTS)
    power = np.asarray([power_map[int(w)] for w in wavelengths], dtype=float)

    loaded = {}
    per_run_samples = {}
    timing_rows = []
    summary_rows = []
    for label, dirname, mode in RUNS:
        path = ROOT / "src" / "E2" / "raw" / dirname
        data = load_run(path)
        loaded[label] = data
        per_run_samples[label] = np.asarray(
            [[float(row[channel]) for channel in CHANNELS] for row in data["sample_rows"]]
        )
        integration = float(data["samples"][0]["T_ms"]) / 1000.0
        gain = float(data["samples"][0]["gain_label"].lstrip("x"))
        response = per_run_samples[label] / (integration * gain * power[:, None])
        shape = response / np.maximum(response.max(axis=0, keepdims=True), 1e-12)
        matrix = (response * WL_STEP).T

        with (out / "data" / f"{label}_samples_mean.csv").open("w", encoding="utf-8", newline="") as handle:
            fields = ["wavelength_nm", "readback_nm", "timestamp", "T_ms", "gain", "peak", "frame_cv", *CHANNELS]
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(data["sample_rows"])

        def write_matrix(name: str, values: np.ndarray) -> None:
            with (out / "data" / name).open("w", encoding="utf-8", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(["wavelength_nm", *CHANNELS])
                for index, wavelength in enumerate(wavelengths):
                    writer.writerow([
                        f"{float(wavelength):.1f}",
                        *[f"{float(values[index, j]):.10g}" for j in range(len(CHANNELS))],
                    ])

        write_matrix(f"{label}_R_response.csv", response)
        write_matrix(f"{label}_R_shape.csv", shape)
        with (out / "data" / f"{label}_A_shape.csv").open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["channel", *[f"{float(w):.1f}" for w in wavelengths]])
            for j, channel in enumerate(CHANNELS):
                writer.writerow([channel, *[f"{float(matrix[j, i]):.10g}" for i in range(N_POINTS)]])

        data["response"] = response
        data["shape"] = shape
        data["matrix"] = matrix

        timing = parse_timing(path)
        moves = [float(row["move_s"]) for row in timing]
        timestamps = [dt.datetime.fromisoformat(s["timestamp"]) for s in data["samples"]]
        interval = np.diff(timestamps) / dt.timedelta(seconds=1)
        duration = (timestamps[-1] - timestamps[0]).total_seconds()
        for row in timing:
            timing_rows.append({"run": label, "mode": mode, **row})
        summary_rows.append({
            "run": label,
            "mode": mode,
            "points": len(data["samples"]),
            "duration_s": f"{duration:.1f}",
            "mean_interval_s": f"{float(np.mean(interval)):.3f}",
            "median_interval_s": f"{float(np.median(interval)):.3f}",
            "mean_move_s": f"{float(np.mean(moves)):.3f}" if moves else "nan",
            "max_move_s": f"{float(np.max(moves)):.3f}" if moves else "nan",
            "mean_frame_cv": f"{float(np.mean(data['frame_cv'])):.6f}",
            "max_peak": f"{int(per_run_samples[label].max())}",
            "sat_frames": f"{sum(int(s['sat_frames']) for s in data['samples'])}",
            "frame_sat_frames": f"{sum(int(s['frame_sat_frames']) for s in data['samples'])}",
        })

    with (out / "data" / "timing.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["run", "mode", "point_index", "move_start", "reached", "move_s"])
        writer.writeheader()
        writer.writerows(timing_rows)
    with (out / "data" / "run_summary.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)

    comparison_rows = []
    for i, (label_a, _, mode_a) in enumerate(RUNS):
        for label_b, _, mode_b in RUNS[i + 1:]:
            A = loaded[label_a]["shape"]
            B = loaded[label_b]["shape"]
            counts_a = per_run_samples[label_a]
            counts_b = per_run_samples[label_b]
            for j, channel in enumerate(CHANNELS):
                a = A[:, j]
                b = B[:, j]
                mask = (a > 0.01) & (b > 0.01)
                comparison_rows.append({
                    "run_a": label_a,
                    "run_b": label_b,
                    "mode_a": mode_a,
                    "mode_b": mode_b,
                    "channel": channel,
                    "corr": f"{float(np.corrcoef(a[mask], b[mask])[0, 1]):.6f}",
                    "rms": f"{float(np.sqrt(np.mean((a - b) ** 2))):.6f}",
                    "counts_ratio_mean": f"{float(np.mean(counts_b[:, j] / counts_a[:, j])):.6f}",
                    "peak_a_nm": f"{float(wavelengths[int(np.argmax(a))]):.0f}",
                    "peak_b_nm": f"{float(wavelengths[int(np.argmax(b))]):.0f}",
                    "peak_shift_nm": f"{float(wavelengths[int(np.argmax(b))] - wavelengths[int(np.argmax(a))]):.0f}",
                })
    with (out / "data" / "run_comparison.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(comparison_rows[0].keys()))
        writer.writeheader()
        writer.writerows(comparison_rows)

    colors = [cm.tab20(index % 20) for index in range(len(CHANNELS))]
    fig, axes = plt.subplots(1, 3, figsize=(16.0, 5.0), sharex=True, sharey=True)
    for axis, (label, _, mode) in zip(axes, RUNS):
        shape = loaded[label]["shape"]
        for j, channel in enumerate(CHANNELS):
            axis.plot(wavelengths, shape[:, j], color=colors[j], lw=1.2, label=channel)
        axis.set_xlim(400, 800)
        axis.set_ylim(0, 1.05)
        axis.set_title(f"{label} ({mode})")
        axis.set_xlabel("wavelength (nm)")
        axis.grid(alpha=0.2)
    axes[0].set_ylabel("R / peak")
    axes[-1].legend(frameon=False, fontsize=6.5, ncol=2, loc="upper right")
    fig.suptitle("Three monochromator scans: power-corrected response", fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_three_runs_response_curves.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(4, 4, figsize=(13.0, 10.0), sharex=True, sharey=True)
    for j, channel in enumerate(CHANNELS):
        axis = axes.ravel()[j]
        for label, _, mode in RUNS:
            axis.plot(wavelengths, loaded[label]["shape"][:, j], lw=1.2, label=f"{label} ({mode})")
        axis.set_xlim(400, 800)
        axis.set_ylim(0, 1.05)
        axis.set_title(channel, fontsize=9)
        axis.grid(alpha=0.2)
        if j == 0:
            axis.legend(frameon=False, fontsize=6.5, loc="upper right")
    for axis in axes.ravel()[len(CHANNELS):]:
        axis.axis("off")
    for axis in axes[-1, :]:
        axis.set_xlabel("wavelength (nm)")
    for axis in axes[:, 0]:
        axis.set_ylabel("R / peak")
    fig.suptitle("R1/R2 goto vs R3 step: normalized response", fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_three_runs_overlay.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(1, 3, figsize=(15.0, 4.2))
    counts_a = per_run_samples["R1"]
    counts_b = per_run_samples["R3"]
    axes[0].plot(wavelengths, counts_b.mean(axis=1) / counts_a.mean(axis=1), color="#1f77b4")
    axes[0].axhline(1.0, color="#777777", linestyle="--", lw=0.8)
    axes[0].set_xlim(400, 800)
    axes[0].set_xlabel("wavelength (nm)")
    axes[0].set_ylabel("R3 / R1 counts")
    axes[0].set_title("R3 step vs R1 goto: count ratio")
    axes[0].grid(alpha=0.2)
    pair_labels = ["R1-R2", "R1-R3", "R2-R3"]
    pair_values = []
    for a, b in (("R1", "R2"), ("R1", "R3"), ("R2", "R3")):
        A = loaded[a]["shape"]
        B = loaded[b]["shape"]
        pair_values.append(float(np.sqrt(np.mean((A - B) ** 2))))
    axes[1].bar(pair_labels, pair_values, color="#ff7f0e")
    axes[1].set_ylabel("RMS shape difference")
    axes[1].set_title("Pairwise RMS")
    axes[1].grid(alpha=0.2, axis="y")
    summary_by_run = {row["run"]: row for row in summary_rows}
    durations = [float(summary_by_run[label]["duration_s"]) for label, _, _ in RUNS]
    axes[2].bar([f"{label}\n{mode}" for label, _, mode in RUNS], durations, color="#2ca02c")
    axes[2].set_ylabel("scan duration (s)")
    axes[2].set_title("Goto vs step duration")
    axes[2].grid(alpha=0.2, axis="y")
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_run_differences.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(1, 3, figsize=(15.0, 5.5))
    extent = [WL_START - WL_STEP / 2, wavelengths[-1] + WL_STEP / 2, -0.5, len(CHANNELS) - 0.5]
    for axis, (label, _, mode) in zip(axes, RUNS):
        matrix = loaded[label]["matrix"]
        positive = matrix[matrix > 0]
        image = axis.imshow(
            np.ma.masked_less_equal(matrix, 0.0), aspect="auto", origin="lower", extent=extent,
            norm=matplotlib.colors.LogNorm(vmin=float(positive.min()), vmax=float(positive.max())),
            cmap="viridis",
        )
        axis.set_yticks(range(len(CHANNELS)))
        axis.set_yticklabels(CHANNELS, fontsize=7)
        axis.set_xlabel("wavelength (nm)")
        axis.set_title(f"{label} ({mode})")
    axes[0].set_ylabel("channel")
    fig.suptitle("A = R * 10 nm", fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "figures" / "fig_A_heatmaps.png", dpi=170)
    plt.close(fig)

    readme = [
        "# 2026-11-17 three monochromator scans",
        "",
        "Status: exploratory. Relative shape only; no absolute SPD claim.",
        "",
        "## Inputs",
        "",
        "- 41 points per run, 400-800 nm, step 10 nm, 5 frames/point.",
        "- All runs: 183.48 ms, gain x64.",
        "- R1: `20261117_E2_mono_400-800` (goto per user; meta has no move_mode).",
        "- R2: `20261117_E2_mono_400-800_R2_goto` (meta move_mode=goto).",
        "- R3: `20261117_E2_mono_400-800_R3_step` (meta move_mode=step).",
        "- P from `unarchived/400-1100nm光功率数据汇总.xlsx`.",
        "",
        "## Calculation",
        "",
        "- Per point: mean of 5 frames.",
        "- R = mean_counts / (T * g * P); A = R * 10 nm.",
        "- R_shape is row-normalized per channel.",
        "",
        "## Findings",
        "",
        "- R1 and R2 (both goto) are nearly identical: mean shape correlation 0.99999,",
        "  RMS 0.0008.",
        "- R3 (step) differs from R1/R2: mean shape correlation 0.9987, RMS 0.0165.",
        "- R3 counts are higher by roughly 14% overall, with steps at 450 nm and 650 nm:",
        "  400-440 ~1.01, 450-640 ~1.20-1.23, 650-760 ~1.10, 800 ~1.14.",
        "- Peak positions mostly agree; fz shifts 440 -> 450 nm in R3.",
        "- R3 scan is faster (about 155 s vs 191-192 s).",
        "- Meta does not record slit/bandwidth/order-sorting filter; the 450/650 steps",
        "  are consistent with an optical/filter state difference, not solely move mode.",
        "",
        "## QC",
        "",
        "- All runs report 0 sat_frames and 0 frame_sat_frames.",
        "- Mean frame CV is about 0.1%.",
        "- Dark was skipped in all runs.",
        "",
        "## Files",
        "",
        "- `data/R1_*`, `data/R2_*`, `data/R3_*`",
        "- `data/run_summary.csv`, `data/timing.csv`, `data/run_comparison.csv`",
        "- `figures/fig_three_runs_response_curves.png`",
        "- `figures/fig_three_runs_overlay.png`",
        "- `figures/fig_run_differences.png`",
        "- `figures/fig_A_heatmaps.png`",
        "",
    ]
    (out / "README.md").write_text("\n".join(readme), encoding="utf-8")

    print(f"wrote {out}")
    for row in summary_rows:
        print(row)
    for a, b in (("R1", "R2"), ("R1", "R3"), ("R2", "R3")):
        values = [row for row in comparison_rows if row["run_a"] == a and row["run_b"] == b]
        print(a, b, "corr", np.mean([float(row["corr"]) for row in values]),
              "rms", np.mean([float(row["rms"]) for row in values]))


if __name__ == "__main__":
    main()
