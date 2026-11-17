#!/usr/bin/env python
"""Preliminary T/gain linearity analysis for an E1-TG capture run."""

from __future__ import annotations

import argparse
import csv
import statistics as st
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
LABELS = ["F1", "F2", "FZ", "F3", "F4", "FY", "F5", "FXL", "F6", "F7", "F8", "NIR", "VIS"]
GAIN_VALUES = [0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048]


def read_frames(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def mean_counts(path: Path) -> np.ndarray:
    rows = read_frames(path)
    return np.asarray([st.mean(float(row[channel]) for row in rows) for channel in CHANNELS])


def loglog_slope(x: np.ndarray, y: np.ndarray) -> float:
    mask = (x > 0) & (y > 0)
    if np.count_nonzero(mask) < 2:
        return float("nan")
    return float(np.polyfit(np.log(x[mask]), np.log(y[mask]), 1)[0])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", type=Path, default=ROOT / "src" / "E1" / "raw" / "20261102_E1_TG_S1")
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()
    run = args.run.resolve()
    out = (args.out or (ROOT / "src" / "E1" / "processed" / run.name)).resolve()
    out.mkdir(parents=True, exist_ok=True)

    with (run / "samples.csv").open(encoding="utf-8", newline="") as handle:
        samples = [row for row in csv.DictReader(handle) if row["kind"] == "light"]
    for sample in samples:
        sample["frame_path"] = run / sample["frames_file"]
        sample["T_ms_f"] = float(sample["T_ms"])
        sample["gain_idx_i"] = int(sample["gain_idx"])
        sample["gain_value"] = GAIN_VALUES[sample["gain_idx_i"]]
        sample["means"] = mean_counts(sample["frame_path"])

    # Dark is zero until dark files exist. The capture layout matches by setting_id.
    dark_dir = run / "dark"
    dark_means: dict[str, np.ndarray] = {}
    if dark_dir.exists():
        with (run / "samples.csv").open(encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle):
                if row["kind"] != "dark":
                    continue
                dark_means[row["setting_id"]] = mean_counts(run / row["frames_file"])
    for sample in samples:
        dark = dark_means.get(sample["setting_id"], np.zeros(len(CHANNELS)))
        sample["z"] = sample["means"] - dark

    mean_fields = ["sample_id", "block", "T_ms", "gain_idx", "gain_label", "repeat"] + [f"mean_{c}" for c in CHANNELS]
    with (out / "samples_mean.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=mean_fields)
        writer.writeheader()
        for sample in samples:
            row = {key: sample[key] for key in ["sample_id", "block", "T_ms", "gain_idx", "gain_label", "repeat"]}
            for channel, value in zip(CHANNELS, sample["means"]):
                row[f"mean_{channel}"] = f"{value:.6f}"
            writer.writerow(row)

    # T linearity: block T, all samples share one gain.
    t_rows = [sample for sample in samples if sample["block"] == "T"]
    t_table: list[dict[str, object]] = []
    if t_rows:
        gains = sorted({sample["gain_idx_i"] for sample in t_rows})
        for gain_idx in gains:
            group = [sample for sample in t_rows if sample["gain_idx_i"] == gain_idx]
            t_values = sorted({sample["T_ms_f"] for sample in group})
            means = []
            for t_value in t_values:
                selected = [sample["z"] for sample in group if sample["T_ms_f"] == t_value]
                means.append(np.mean(np.stack(selected), axis=0))
            means_arr = np.stack(means)
            for ci, channel in enumerate(CHANNELS):
                values = means_arr[:, ci]
                normalized = values / np.asarray(t_values)
                ref_index = int(np.argmin(np.abs(np.asarray(t_values) - 100.08)))
                ref = normalized[ref_index]
                ratios = normalized / ref if ref > 0 else np.full_like(normalized, np.nan)
                t_table.append(
                    {
                        "block": "T",
                        "gain_idx": gain_idx,
                        "channel": channel,
                        "T_values": ";".join(f"{value:g}" for value in t_values),
                        "slope_loglog": loglog_slope(np.asarray(t_values), values),
                        "max_over_min_z_over_T": float(np.nanmax(ratios) / np.nanmin(ratios)),
                        "min_counts_at_min_T": float(values[0]),
                        "low_signal": "yes" if values[0] < 10 else "no",
                    }
                )
        with (out / "t_linearity.csv").open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(t_table[0].keys()))
            writer.writeheader()
            writer.writerows(t_table)

        fig, ax = plt.subplots(figsize=(11, 6))
        colors = plt.get_cmap("turbo")(np.linspace(0, 1, len(CHANNELS)))
        for ci, (channel, label) in enumerate(zip(CHANNELS, LABELS)):
            values = []
            for t_value in t_values:
                selected = [sample["z"][ci] for sample in group if sample["T_ms_f"] == t_value]
                values.append(float(np.mean(selected)))
            values = np.asarray(values)
            normalized = values / np.asarray(t_values)
            ref = normalized[ref_index]
            ax.plot(t_values, normalized / ref, marker="o", color=colors[ci], label=label)
        ax.axhline(1.0, color="black", lw=0.8, ls="--")
        ax.set_xscale("log", base=2)
        ax.set(xlabel="integration time (ms)", ylabel="z/T normalized at 100.08 ms", title="E1-TG T linearity")
        ax.grid(alpha=0.3, which="both")
        ax.legend(fontsize=7, ncol=2)
        fig.tight_layout()
        fig.savefig(out / "t_linearity.png", dpi=160)
        plt.close(fig)

    # Gain linearity: block G1, all samples share one T.
    g_rows = [sample for sample in samples if sample["block"] == "G1"]
    g_table: list[dict[str, object]] = []
    if g_rows:
        gains = sorted({sample["gain_idx_i"] for sample in g_rows})
        gain_values = np.asarray([GAIN_VALUES[index] for index in gains], dtype=float)
        means = []
        dup_cv = []
        for gain_idx in gains:
            selected = [sample["z"] for sample in g_rows if sample["gain_idx_i"] == gain_idx]
            stack = np.stack(selected)
            means.append(stack.mean(axis=0))
            dup_cv.append(stack.std(axis=0, ddof=1) / np.maximum(stack.mean(axis=0), 1e-12) if len(stack) > 1 else np.zeros(len(CHANNELS)))
        means_arr = np.stack(means)
        dup_arr = np.stack(dup_cv)
        ref_index = int(np.argmin(np.abs(gain_values - 8.0)))
        for ci, channel in enumerate(CHANNELS):
            values = means_arr[:, ci]
            normalized = values / gain_values
            ref = normalized[ref_index]
            ratios = normalized / ref if ref > 0 else np.full_like(normalized, np.nan)
            adjacent = []
            for i in range(1, len(gain_values)):
                nominal = gain_values[i] / gain_values[i - 1]
                adjacent.append(float((values[i] / values[i - 1]) / nominal))
            g_table.append(
                {
                    "block": "G1",
                    "T_ms": sorted({sample["T_ms_f"] for sample in g_rows})[0],
                    "channel": channel,
                    "gains": ";".join(f"x{value:g}" for value in gain_values),
                    "slope_loglog": loglog_slope(gain_values, values),
                    "max_over_min_z_over_g": float(np.nanmax(ratios) / np.nanmin(ratios)),
                    "adjacent_ratio_min": float(np.nanmin(adjacent)),
                    "adjacent_ratio_max": float(np.nanmax(adjacent)),
                    "dup_cv_max": float(np.nanmax(dup_arr[:, ci])),
                    "low_signal": "yes" if values[0] < 10 else "no",
                }
            )
        with (out / "gain_linearity.csv").open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(g_table[0].keys()))
            writer.writeheader()
            writer.writerows(g_table)

        fig, ax = plt.subplots(figsize=(11, 6))
        colors = plt.get_cmap("turbo")(np.linspace(0, 1, len(CHANNELS)))
        for ci, (channel, label) in enumerate(zip(CHANNELS, LABELS)):
            values = means_arr[:, ci]
            normalized = values / gain_values
            ref = normalized[ref_index]
            ax.plot(gain_values, normalized / ref, marker="o", color=colors[ci], label=label)
        ax.axhline(1.0, color="black", lw=0.8, ls="--")
        ax.set_xscale("log", base=2)
        ax.set(xlabel="nominal gain", ylabel="z/gain normalized at x8", title="E1-TG gain linearity")
        ax.grid(alpha=0.3, which="both")
        ax.legend(fontsize=7, ncol=2)
        fig.tight_layout()
        fig.savefig(out / "gain_linearity.png", dpi=160)
        plt.close(fig)

    lines = [
        "# E1-TG preliminary analysis",
        "",
        f"Run: `{run.relative_to(ROOT).as_posix()}`",
        "",
        f"- Light samples: {len(samples)}",
        f"- Dark files found: {len(dark_means)}",
        "- Dark subtraction applied." if dark_means else "- No dark files; z = y (zero-dark placeholder).",
        "",
    ]
    if t_table:
        worst = max(t_table, key=lambda row: row["max_over_min_z_over_T"])
        lines += [
            "## T",
            "",
            f"- Worst T max/min: {worst['channel']} {worst['max_over_min_z_over_T']:.4f}",
            "- See `t_linearity.csv`; low-signal channels are flagged.",
            "",
        ]
    if g_table:
        worst = max(g_table, key=lambda row: row["max_over_min_z_over_g"])
        lines += [
            "## Gain",
            "",
            f"- Worst gain max/min: {worst['channel']} {worst['max_over_min_z_over_g']:.4f}",
            "- See `gain_linearity.csv`; source must be checked for gain blocks.",
            "",
        ]
    (out / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
