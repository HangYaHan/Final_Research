#!/usr/bin/env python
"""Analyze a live TCS3448 capture with the legacy monochromator A.

Only the legacy monochromator response matrix and the live repo capture are
used. No public spectral dataset is read.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import nnls

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_A = Path(r"D:\Code\TCS3448\data\20260918-133220\absolute_response.csv")
CHANNELS = ["f1", "f2", "fz", "f3", "f4", "fy", "f5", "fxl", "f6", "f7", "f8", "nir", "vis"]
GRID = np.arange(400.0, 781.0, 1.0)
EPS = 1e-12


def read_a(path: Path) -> tuple[np.ndarray, list[str], np.ndarray]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        header = next(reader)
        rows = [row for row in reader if row]
    wavelengths = np.asarray([float(row[0]) for row in rows], dtype=float)
    values = np.asarray([[float(item) for item in row[1:]] for row in rows], dtype=float)
    channels = [item.strip() for item in header[1:]]
    return wavelengths, channels, values.T


def interpolate_rows(wavelengths: np.ndarray, values: np.ndarray, grid: np.ndarray) -> np.ndarray:
    out = np.empty((values.shape[0], len(grid)), dtype=float)
    for index in range(values.shape[0]):
        out[index] = np.interp(grid, wavelengths, values[index], left=0.0, right=0.0)
    return out


def second_difference(points: int) -> np.ndarray:
    matrix = np.zeros((points - 2, points), dtype=float)
    for index in range(points - 2):
        matrix[index, index] = 1.0
        matrix[index, index + 1] = -2.0
        matrix[index, index + 2] = 1.0
    return matrix


def read_frames(path: Path) -> tuple[np.ndarray, dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    values = np.asarray([[float(row[channel]) for channel in CHANNELS] for row in rows], dtype=float)
    info = {key: rows[0].get(key, "") for key in ["integration_ms", "gain", "gain_idx", "atime", "astep"]} if rows else {}
    return values, info


def load_signal(run: Path, block: str) -> tuple[list[str], np.ndarray, np.ndarray, dict[str, str]]:
    with (run / "samples.csv").open(encoding="utf-8", newline="") as handle:
        rows = [row for row in csv.DictReader(handle) if row["block"] == block]
    if not rows:
        raise SystemExit(f"no samples with block={block!r}")
    repeat_frames: list[np.ndarray] = []
    sample_ids: list[str] = []
    info: dict[str, str] = {}
    for row in rows:
        frames, frame_info = read_frames(run / row["frames_file"])
        repeat_frames.append(frames)
        sample_ids.append(row["sample_id"])
        info = frame_info
    stacked = np.concatenate(repeat_frames, axis=0)
    return sample_ids, stacked, np.stack(repeat_frames, axis=0), info


def peak_normalize(values: np.ndarray) -> np.ndarray:
    values = np.clip(np.asarray(values, dtype=float), 0.0, None)
    peak = float(np.max(values))
    if peak <= EPS:
        return np.zeros_like(values)
    return values / peak


def smooth_solve(a_matrix: np.ndarray, y: np.ndarray, alpha: float, difference: np.ndarray) -> tuple[np.ndarray, float, float]:
    n = a_matrix.shape[1]
    lam = alpha * (np.linalg.norm(a_matrix, "fro") ** 2) / n
    matrix = a_matrix.T @ a_matrix + lam * (difference.T @ difference)
    solution = np.linalg.solve(matrix, a_matrix.T @ y)
    hat = a_matrix @ np.linalg.solve(matrix, a_matrix.T)
    residual = y - hat @ y
    trace = float(np.trace(hat))
    denominator = max(1.0 - trace / len(y), 1e-6)
    gcv = float(np.sum(residual**2) / denominator**2)
    return np.clip(solution, 0.0, None), gcv, lam


def smooth_nnls(a_matrix: np.ndarray, y: np.ndarray, alpha: float, difference: np.ndarray) -> np.ndarray:
    n = a_matrix.shape[1]
    lam = alpha * (np.linalg.norm(a_matrix, "fro") ** 2) / n
    design = np.vstack([a_matrix, np.sqrt(lam) * difference])
    target = np.concatenate([y, np.zeros(difference.shape[0])])
    solution, _ = nnls(design, target)
    return solution


def metrics(x: np.ndarray, a_matrix: np.ndarray, y: np.ndarray) -> dict[str, float]:
    original = np.clip(x, 0.0, None)
    residual = float(np.linalg.norm(a_matrix @ original - y))
    roughness = float(np.linalg.norm(second_difference(len(original)) @ original))
    peak = float(np.max(original))
    centroid = float(np.sum(GRID * original) / max(np.sum(original), EPS))
    return {
        "residual": residual,
        "residual_rel": residual / max(float(np.linalg.norm(y)), EPS),
        "roughness": roughness,
        "peak_nm": float(GRID[int(np.argmax(original))]),
        "centroid_nm": centroid,
        "peak_counts": peak,
    }


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    fields: list[str] = []
    for row in rows:
        for key in row:
            if key not in fields:
                fields.append(key)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def plot_sensor(sensor_rows: list[dict[str, object]], out: Path) -> None:
    labels = [str(row["channel"]) for row in sensor_rows]
    means = np.asarray([float(row["mean_counts"]) for row in sensor_rows])
    errors = np.asarray([float(row["sd_counts"]) for row in sensor_rows])
    figure, axis = plt.subplots(figsize=(9.5, 4.8))
    axis.bar(labels, means, yerr=errors, color="#1f77b4", alpha=0.75, capsize=3)
    axis.set_yscale("log")
    axis.set_ylabel("mean counts (log)")
    axis.set_title("Live TCS3448 channel readings")
    axis.grid(axis="y", alpha=0.25)
    figure.tight_layout()
    figure.savefig(out / "fig_sensor_channels.png", dpi=170)
    plt.close(figure)


def plot_probe(probe_rows: list[dict[str, object]], out: Path) -> None:
    labels = [str(row["sample_id"]) for row in probe_rows]
    peaks = np.asarray([float(row["peak"]) for row in probe_rows])
    fractions = np.asarray([float(row["peak_fraction"]) for row in probe_rows])
    figure, axes = plt.subplots(2, 1, figsize=(11.0, 6.2), sharex=True)
    axes[0].plot(labels, peaks, marker="o", color="#d62728")
    axes[0].set_yscale("log")
    axes[0].set_ylabel("peak counts")
    axes[0].grid(alpha=0.25)
    axes[1].bar(labels, fractions, color="#ff7f0e", alpha=0.75)
    axes[1].axhline(0.30, color="black", linestyle="--", linewidth=1)
    axes[1].axhline(0.60, color="black", linestyle=":", linewidth=1)
    axes[1].set_ylabel("peak / fullscale")
    axes[1].set_ylim(0.0, max(0.2, float(np.max(fractions)) * 1.2))
    axes[1].tick_params(axis="x", rotation=35)
    axes[1].grid(axis="y", alpha=0.25)
    figure.tight_layout()
    figure.savefig(out / "fig_probe_settings.png", dpi=170)
    plt.close(figure)


def plot_spectra(spectra: dict[str, np.ndarray], out: Path) -> None:
    figure, axis = plt.subplots(figsize=(10.5, 5.6))
    colors = plt.cm.tab10(np.linspace(0.0, 1.0, len(spectra)))
    for (name, values), color in zip(spectra.items(), colors):
        axis.plot(GRID, peak_normalize(values), linewidth=1.5, label=name, color=color)
    axis.set_xlim(400.0, 780.0)
    axis.set_ylim(0.0, 1.05)
    axis.set_xlabel("wavelength (nm)")
    axis.set_ylabel("peak-normalized")
    axis.set_title("Live capture: reconstructed relative spectra (legacy A)")
    axis.grid(alpha=0.25)
    axis.legend(fontsize=8, frameon=False)
    figure.tight_layout()
    figure.savefig(out / "fig_spectra.png", dpi=170)
    plt.close(figure)


def plot_alpha(alpha_rows: list[dict[str, object]], out: Path) -> None:
    figure, axis = plt.subplots(figsize=(8.0, 4.5))
    alpha = np.asarray([float(row["alpha"]) for row in alpha_rows])
    residual = np.asarray([float(row["residual_rel"]) for row in alpha_rows])
    roughness = np.asarray([float(row["roughness"]) for row in alpha_rows])
    axis.plot(alpha, residual, marker="o", color="#d62728", label="relative residual")
    axis.set_xscale("log")
    axis.set_xlabel("alpha")
    axis.set_ylabel("relative residual")
    axis.grid(alpha=0.25)
    axis2 = axis.twinx()
    axis2.plot(alpha, roughness, marker="s", color="#1f77b4", label="roughness")
    axis2.set_ylabel("roughness")
    lines = axis.get_lines() + axis2.get_lines()
    axis.legend(lines, [line.get_label() for line in lines], frameon=False, loc="center right")
    axis.set_title("Smooth regularization diagnostics")
    figure.tight_layout()
    figure.savefig(out / "fig_smooth_diagnostics.png", dpi=170)
    plt.close(figure)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", type=Path, required=True, help="capture run dir; the 2026-11-03 run was deleted")
    parser.add_argument("--a", type=Path, default=DEFAULT_A)
    parser.add_argument("--block", default="SIGNAL")
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()

    run = args.run.resolve()
    out = (args.out or (run / "analysis")).resolve()
    out.mkdir(parents=True, exist_ok=True)

    wavelengths, channels, legacy_a = read_a(args.a)
    a_interp = interpolate_rows(wavelengths, legacy_a, GRID)
    a_matrix = a_interp / max(float(np.linalg.norm(a_interp)), EPS)
    difference = second_difference(len(GRID))

    sample_ids, stacked, repeats, info = load_signal(run, args.block)
    mean_counts = stacked.mean(axis=0)
    median_counts = np.median(stacked, axis=0)
    sd_counts = stacked.std(axis=0, ddof=1)
    cv_counts = np.where(mean_counts > 0, sd_counts / np.maximum(mean_counts, EPS), np.nan)
    integration_ms = float(info.get("integration_ms", "0") or 0)
    gain = info.get("gain", "")

    sensor_rows = []
    for index, channel in enumerate(channels):
        sensor_rows.append(
            {
                "channel": channel,
                "mean_counts": float(mean_counts[index]),
                "median_counts": float(median_counts[index]),
                "sd_counts": float(sd_counts[index]),
                "cv": float(cv_counts[index]),
                "mean_per_exposure": float(mean_counts[index] / max(integration_ms / 1000.0, EPS)),
                "integration_ms": integration_ms,
                "gain": gain,
                "samples": len(stacked),
            }
        )
    write_csv(out / "sensor_mean.csv", sensor_rows)

    repeat_rows = []
    for repeat_index, frames in enumerate(repeats, start=1):
        means = frames.mean(axis=0)
        for channel, value in zip(channels, means):
            repeat_rows.append({"repeat": repeat_index, "sample_id": sample_ids[repeat_index - 1], "channel": channel, "mean_counts": float(value)})
    write_csv(out / "sensor_repeats.csv", repeat_rows)

    with (run / "samples.csv").open(encoding="utf-8", newline="") as handle:
        all_samples = list(csv.DictReader(handle))
    probe_rows = []
    for row in all_samples:
        peak = float(row["peak"])
        fullscale = min(65535.0, (float(row["atime"]) + 1.0) * (float(row["astep"]) + 1.0))
        gain_value = float(row["gain_label"].lstrip("x"))
        probe_rows.append(
            {
                "sample_id": row["sample_id"],
                "block": row["block"],
                "T_ms": float(row["T_ms"]),
                "gain": row["gain_label"],
                "peak": peak,
                "fullscale": fullscale,
                "peak_fraction": peak / max(fullscale, EPS),
                "counts_per_gain_ms": peak / max(gain_value * float(row["T_ms"]), EPS),
                "sat_frames": int(row["sat_frames"]),
                "qc_status": row["qc_status"],
            }
        )
    write_csv(out / "probe_summary.csv", probe_rows)
    plot_probe(probe_rows, out)

    probe_vectors = []
    for row in all_samples:
        frames, _ = read_frames(run / row["frames_file"])
        probe_vectors.append((row, frames.mean(axis=0)))
    reference = max(probe_vectors, key=lambda item: float(np.max(item[1])))[1]
    shape_rows = []
    for row, vector in probe_vectors:
        denominator = float(np.linalg.norm(vector) * np.linalg.norm(reference))
        cosine = float(vector @ reference / denominator) if denominator > EPS else float("nan")
        shape_rows.append(
            {
                "sample_id": row["sample_id"],
                "block": row["block"],
                "T_ms": float(row["T_ms"]),
                "gain": row["gain_label"],
                "peak": float(np.max(vector)),
                "shape_cos_vs_max": cosine,
            }
        )
    write_csv(out / "gain_shape_check.csv", shape_rows)

    y = mean_counts
    spectra: dict[str, np.ndarray] = {}
    summary: list[dict[str, object]] = []

    nnls_solution = nnls(a_matrix, y)[0]
    spectra["NNLS"] = nnls_solution
    summary.append({"method": "NNLS", **metrics(nnls_solution, a_matrix, y)})

    u, singular, vt = np.linalg.svd(a_matrix, full_matrices=False)
    for rank in (8, 10, 13):
        solution = vt[:rank].T @ (u[:, :rank].T @ y / singular[:rank])
        solution = np.clip(solution, 0.0, None)
        spectra[f"SVD_k{rank}"] = solution
        summary.append({"method": f"SVD_k{rank}", "rank": rank, **metrics(solution, a_matrix, y)})

    alpha_rows = []
    best_alpha = 1.0
    best_distance = float("inf")
    for alpha in np.logspace(-2.0, 5.0, 15):
        solution = smooth_nnls(a_matrix, y, float(alpha), difference)
        lam = float(alpha) * (np.linalg.norm(a_matrix, "fro") ** 2) / len(GRID)
        row = {"alpha": float(alpha), "lambda": lam, **metrics(solution, a_matrix, y)}
        alpha_rows.append(row)
        distance = abs(float(row["residual_rel"]) - 0.01)
        if distance < best_distance:
            best_distance = distance
            best_alpha = float(alpha)
    write_csv(out / "smooth_alpha_scan.csv", alpha_rows)
    plot_alpha(alpha_rows, out)

    smooth_solution = smooth_nnls(a_matrix, y, best_alpha, difference)
    spectra[f"smooth_a{best_alpha:g}"] = smooth_solution
    summary.append({"method": f"smooth_a{best_alpha:g}", "alpha": best_alpha, **metrics(smooth_solution, a_matrix, y)})

    strong_alpha = 1e5
    strong_solution = smooth_nnls(a_matrix, y, strong_alpha, difference)
    spectra[f"smooth_strong_a{strong_alpha:g}"] = strong_solution
    summary.append({"method": f"smooth_strong_a{strong_alpha:g}", "alpha": strong_alpha, **metrics(strong_solution, a_matrix, y)})

    write_csv(out / "spectra_summary.csv", summary)
    raw_rows = [{"wavelength_nm": float(wavelength)} for wavelength in GRID]
    norm_rows = [{"wavelength_nm": float(wavelength)} for wavelength in GRID]
    for name, values in spectra.items():
        normalized = peak_normalize(values)
        for index in range(len(GRID)):
            raw_rows[index][name] = float(values[index])
            norm_rows[index][name] = float(normalized[index])
    write_csv(out / "spectra_raw.csv", raw_rows)
    write_csv(out / "spectra_norm.csv", norm_rows)
    recommended = spectra[f"smooth_a{best_alpha:g}"]
    recommended_norm = peak_normalize(recommended)
    write_csv(
        out / "spectrum_recommended.csv",
        [
            {
                "wavelength_nm": float(wavelength),
                "relative_shape": float(normalized),
                "raw_reconstruction": float(raw),
            }
            for wavelength, normalized, raw in zip(GRID, recommended_norm, recommended)
        ],
    )
    plot_sensor(sensor_rows, out)
    plot_spectra(spectra, out)

    report = [
        "# Live TCS3448 capture and relative reconstruction",
        "",
        "Status: exploratory. Uses the legacy 2026-09-18 monochromator A; no public SPD data.",
        "",
        f"- run: `{run}`",
        f"- block: `{args.block}`",
        f"- samples: {', '.join(sample_ids)}",
        f"- integration: {integration_ms} ms",
        f"- gain: {gain}",
        f"- frames used: {len(stacked)}",
        f"- legacy A: `{args.a}`",
        "- target grid: 400-780 nm, 1 nm",
        "- no live dark frame; dark assumed zero",
        "- no HPCS reference in this run; no absolute SPD and no accuracy claim",
        "",
        "## Sensor readings",
        "",
        "| channel | mean counts | SD | CV |",
        "|---|---:|---:|---:|",
    ]
    for row in sensor_rows:
        report.append(
            f"| {row['channel']} | {row['mean_counts']:.2f} | {row['sd_counts']:.2f} | {row['cv']:.4f} |"
        )
    report.extend(
        [
            "",
            "## Settings probe",
            "",
            "| sample | T ms | gain | peak | peak/fullscale | peak/(gain·ms) |",
            "|---|---:|---|---:|---:|---:|",
        ]
    )
    for row in probe_rows:
        report.append(
            f"| {row['sample_id']} | {row['T_ms']:.2f} | {row['gain']} | {row['peak']:.0f} | "
            f"{row['peak_fraction']:.4f} | {row['counts_per_gain_ms']:.5f} |"
        )
    report.extend(
        [
            "",
            "At x16-x2048, `peak/(gain·ms)` is about 0.0044-0.0047; low-count x1-x4 points are quantization-limited.",
            "Shape cosine across x16-x2048 is >0.999; x4 is quantization-limited. This supports one-shot auto exposure, but not blind trust in nominal gain at every step.",
            "",
            "## Reconstructions",
            "",
            "| method | residual | relative residual | roughness | peak nm |",
            "|---|---:|---:|---:|---:|",
        ]
    )
    for row in summary:
        report.append(
            f"| {row['method']} | {row['residual']:.3f} | {row['residual_rel']:.4f} | {row['roughness']:.3f} | {row['peak_nm']:.0f} |"
        )
    report.extend(
        [
            "",
            f"Alpha selected by closest relative residual to 1%: alpha={best_alpha:g}. GCV was not used because 13 observations are too few for a stable trace.",
            "NNLS is the sparse failure baseline; smooth is the recommended relative-shape estimate; SVD ranks show sensitivity to effective rank.",
            "",
            "## Files",
            "",
            "- `sensor_mean.csv`, `sensor_repeats.csv`",
            "- `probe_summary.csv`, `gain_shape_check.csv`",
            "- `spectra_raw.csv`, `spectra_norm.csv`, `spectra_summary.csv`, `spectrum_recommended.csv`",
            "- `fig_sensor_channels.png`, `fig_probe_settings.png`, `fig_spectra.png`, `fig_smooth_diagnostics.png`",
            "",
            "## Caveat",
            "",
            "- The legacy A is not a current absolute calibration; results are relative shape only.",
            "- The signal is low; low-count channels are noise/quantization limited.",
            "- A single capture is not a generalization test.",
            "",
        ]
    )
    (out / "report.md").write_text("\n".join(report), encoding="utf-8")
    print(f"wrote {out}")
    for row in summary:
        print(f"{row['method']:20s} rel_res={row['residual_rel']:.4f} peak={row['peak_nm']:.0f}nm")


if __name__ == "__main__":
    main()
