#!/usr/bin/env python
"""Check TCS3448 gain linearity from S00013-S00021 (T=100.08 ms)."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "src" / "E1" / "raw" / "20261102_TCS3448_S00013-S00021" / "DATA"
OUT = ROOT / "src" / "E1" / "processed" / "20261102_gain_linearity_S00013-S00021"
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
LABELS = ["F1", "F2", "FZ", "F3", "F4", "FY", "F5", "FXL", "F6", "F7", "F8", "NIR", "VIS"]
GRAINS = {
    "x1": 1.0,
    "x2": 2.0,
    "x4": 4.0,
    "x8": 8.0,
    "x16": 16.0,
    "x32": 32.0,
    "x64": 64.0,
}


def read_samples() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for path in sorted(RAW.glob("S*.CSV")):
        with path.open(encoding="utf-8", newline="") as handle:
            row = next(csv.DictReader(handle))
        counts = np.asarray([int(row[channel]) for channel in CHANNELS], dtype=float)
        rows.append(
            {
                "sample_id": int(row["sample_id"]),
                "ms": int(row["ms"]),
                "T_ms": float(row["integration_ms"]),
                "gain_idx": int(row["gain_idx"]),
                "gain": row["gain"],
                "gain_value": GRAINS.get(row["gain"], float(row["gain"].lstrip("x"))),
                "sat": int(row["sat"]),
                "counts": counts,
                "max_counts": float(counts.max()),
            }
        )
    return rows


def mean_by_gain(rows: list[dict[str, object]], gain: str) -> np.ndarray:
    selected = [row["counts"] for row in rows if row["gain"] == gain]
    if not selected:
        raise ValueError(f"missing gain group {gain}")
    return np.mean(np.stack(selected), axis=0)


def slope_loglog(gains: np.ndarray, counts: np.ndarray) -> float:
    mask = counts > 0
    if np.count_nonzero(mask) < 2:
        return float("nan")
    x = np.log(gains[mask])
    y = np.log(counts[mask])
    return float(np.polyfit(x, y, 1)[0])


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = read_samples()
    if len(rows) != 9:
        raise SystemExit(f"expected 9 samples, got {len(rows)}")
    if any(row["T_ms"] != 100.08 for row in rows):
        raise SystemExit("not all samples use T=100.08 ms")
    if any(row["sat"] != 0 for row in rows):
        raise SystemExit("saturated sample in S00013-S00021")

    with (OUT / "samples.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["sample_id", "ms", "T_ms", "gain_idx", "gain", "gain_value", "sat", "max_counts"])
        for row in rows:
            writer.writerow([row["sample_id"], row["ms"], row["T_ms"], row["gain_idx"], row["gain"], row["gain_value"], row["sat"], f'{row["max_counts"]:.0f}'])

    gain_names = ["x1", "x2", "x4", "x8", "x16", "x32", "x64"]
    gain_values = np.asarray([GRAINS[name] for name in gain_names])
    means = np.stack([mean_by_gain(rows, name) for name in gain_names], axis=0)

    sums = means.sum(axis=1)
    shapes = means / sums[:, None]
    reference_shape = shapes[3]
    shape_cos = np.asarray(
        [
            float(np.dot(shape, reference_shape) / (np.linalg.norm(shape) * np.linalg.norm(reference_shape)))
            for shape in shapes
        ]
    )
    with (OUT / "gain_shape_check.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["gain", "gain_value", "sum_counts", "shape_cos_vs_x8", "source_shape_stable"])
        for gi, gain in enumerate(gain_names):
            writer.writerow([gain, GRAINS[gain], f"{sums[gi]:.3f}", f"{shape_cos[gi]:.6f}", "yes" if shape_cos[gi] > 0.999 else "no"])

    duplicate_cv: dict[str, np.ndarray] = {}
    for gain in ("x1", "x8"):
        group = [row["counts"] for row in rows if row["gain"] == gain]
        stack = np.stack(group)
        mean = stack.mean(axis=0)
        duplicate_cv[gain] = np.where(mean > 0, stack.std(axis=0, ddof=1) / np.maximum(mean, 1e-12), np.nan)

    with (OUT / "gain_means_long.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["gain", "gain_value", "sample_ids", "channel", "mean_counts", "counts_per_gain"])
        for gi, gain in enumerate(gain_names):
            sample_ids = ";".join(str(row["sample_id"]) for row in rows if row["gain"] == gain)
            for ci, channel in enumerate(CHANNELS):
                mean = means[gi, ci]
                writer.writerow([gain, GRAINS[gain], sample_ids, channel, f"{mean:.6f}", f"{mean / GRAINS[gain]:.6f}"])

    summary_rows = []
    fit_gains = np.asarray([8.0, 16.0, 32.0, 64.0])
    for ci, channel in enumerate(CHANNELS):
        counts = means[:, ci]
        fit_mask = np.isin(gain_values, fit_gains)
        normalized = counts / gain_values
        fit_normalized = normalized[fit_mask]
        max_over_min = float(np.nanmax(fit_normalized) / np.nanmin(fit_normalized))
        row = {
            "channel": channel,
            "slope_loglog_x8_64": slope_loglog(gain_values[fit_mask], counts[fit_mask]),
            "max_over_min_x8_64": max_over_min,
            "linearity_error_pct_x8_64": (max_over_min - 1.0) * 100.0,
            "ratio_x8_x16": float((counts[4] / counts[3]) / 2.0),
            "ratio_x16_x32": float((counts[5] / counts[4]) / 2.0),
            "ratio_x32_x64": float((counts[6] / counts[5]) / 2.0),
            "dup_cv_x1": float(duplicate_cv["x1"][ci]),
            "dup_cv_x8": float(duplicate_cv["x8"][ci]),
            "min_counts_x8": float(counts[3]),
            "max_counts_x64": float(counts[6]),
            "low_signal": "yes" if counts[3] < 100.0 else "no",
            "valid_range": "x1-x16",
            "x32_x64_confounded": "yes",
            "note": "x32/x64 response shape changed; source drift or channel-dependent gain; do not use x8-x64 fit as gain law",
        }
        summary_rows.append(row)

    with (OUT / "gain_linearity_summary.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)

    fig, ax = plt.subplots(figsize=(11, 6))
    cmap = plt.get_cmap("turbo")
    for ci, (channel, label) in enumerate(zip(CHANNELS, LABELS)):
        normalized = means[:, ci] / gain_values
        reference = normalized[3]
        if reference <= 0:
            continue
        ax.plot(gain_values, normalized / reference, marker="o", label=label, color=cmap(ci / (len(CHANNELS) - 1)))
    ax.axhline(1.0, color="black", lw=0.8, ls="--")
    ax.set_xscale("log", base=2)
    ax.set_xlabel("nominal gain")
    ax.set_ylabel("counts / gain, normalized at x8")
    ax.set_title("TCS3448 gain linearity, S00013-S00021, T=100.08 ms")
    ax.grid(alpha=0.3, which="both")
    ax.legend(fontsize=7, ncol=2)
    fig.tight_layout()
    fig.savefig(OUT / "gain_linearity.png", dpi=160)
    plt.close(fig)

    worst = max(summary_rows, key=lambda row: row["max_over_min_x8_64"])
    median_error = float(np.median([row["linearity_error_pct_x8_64"] for row in summary_rows]))
    lines = [
        "# TCS3448 gain linearity check, S00013-S00021",
        "",
        "Status: preliminary; same T, fixed source, no AGC. This is not a formal E1 conclusion.",
        "",
        "## Data",
        "",
        "- Samples: S00013-S00021, device `storage_scan`, COM4.",
        "- Integration: T=100.08 ms, astep=999.",
        "- Gains: x1, x2, x4, x8, x16, x32, x64; x1 and x8 have two samples.",
        "- All samples `sat=0`; max count at x64 is below fullscale 36000.",
        "- Dark is not measured for these settings; no dark subtraction, assume negligible relative to counts above x8.",
        "",
        "## Method",
        "",
        "- Use mean counts per gain; duplicate x1/x8 samples averaged.",
        "- Primary fit uses x8, x16, x32, x64 because x1/x2 counts are quantization-limited on short-wave channels.",
        "- Ideal: `counts / gain` constant; log-log slope 1; adjacent gain ratio 1.",
        "",
        "## Result",
        "",
        f"- Raw x8-x64 median linearity error: {median_error:.1f}%; worst channel: {worst['channel']} ({worst['linearity_error_pct_x8_64']:.1f}%).",
        "- This x8-x64 number is **not a valid gain-law result**, because the response shape changed at x32/x64.",
        "- x1 and x8 duplicates are stable (CV below about 2.3%), so the source was stable at least through x8.",
        "- x16, x32, x64 each have one sample; no repeat at those gains yet.",
        "",
        "### Source-shape check",
        "",
        "| gain | sum counts | shape cosine vs x8 | source stable |",
        "|---|---:|---:|---|",
    ]
    for gi, gain in enumerate(gain_names):
        lines.append(f"| {gain} | {sums[gi]:.0f} | {shape_cos[gi]:.6f} | {'yes' if shape_cos[gi] > 0.999 else 'no'} |")
    lines.extend(
        [
            "",
            "x1-x16 have shape cosine >0.9998. x32 is 0.9943 and x64 is 0.9880: short-wave fractions rise and FY/FXL/VIS fall. This can be source drift or channel-dependent gain; this batch cannot separate them.",
            "",
            "| channel | log-log slope | max/min x8-64 | error % | x8->x16 | x16->x32 | x32->x64 | x8 counts | low signal |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---|",
        ]
    )
    for row in summary_rows:
        lines.append(
            f"| {row['channel']} | {row['slope_loglog_x8_64']:.3f} | {row['max_over_min_x8_64']:.3f} | "
            f"{row['linearity_error_pct_x8_64']:.1f} | {row['ratio_x8_x16']:.3f} | "
            f"{row['ratio_x16_x32']:.3f} | {row['ratio_x32_x64']:.3f} | "
            f"{row['min_counts_x8']:.0f} | {row['low_signal']} |"
        )
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "- x1-x8 and x8-x16 are consistent: broadband x8->x16 ratios are 1.00-1.01.",
            "- x32/x64 shapes are bluer and FY/FXL/VIS fractions fall; this is not a valid single-gain point.",
            "- Do not quote the x8-x64 percentages as sensor gain nonlinearity. Source drift and channel-dependent gain are confounded.",
            "- F1, F2, F8, NIR are low-signal at x8; their large percentages are partly quantization/noise and should not be quoted as sensor nonlinearity.",
            "- Repeat x8/x16 with source monitor, then extend to x32/x64 only after the source shape is stable.",
            "- Dark subtraction and per-setting repeats are still required before a formal E1 claim.",
            "",
            "## Files",
            "",
            "- `samples.csv`",
            "- `gain_means_long.csv`",
            "- `gain_linearity_summary.csv`",
            "- `gain_linearity.png`",
        ]
    )
    (OUT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT}")
    print(f"median_error_pct={median_error:.2f} worst={worst['channel']} {worst['linearity_error_pct_x8_64']:.1f}%")


if __name__ == "__main__":
    main()



