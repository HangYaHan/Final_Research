from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LogNorm

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src" / "E2" / "scripts"))
import mono_common as common

OUT = ROOT / "src" / "E2" / "processed" / "20261118_E2_mono_A_selfcheck"
RUNS = common.RUNS
CHANNELS = common.CHANNELS
NON_NIR = common.NON_NIR
EPS = common.EPS


def main() -> None:
    (OUT / "data").mkdir(parents=True, exist_ok=True)
    (OUT / "figures").mkdir(parents=True, exist_ok=True)
    for old_figure in (OUT / "figures").glob("*.png"):
        old_figure.unlink()

    runs = common.load_all()

    point_rows = []
    for run in RUNS:
        data = runs[run]
        samples = data["samples"]
        for index, wavelength in enumerate(data["wavelengths"]):
            row = {
                "run": run,
                "wavelength_nm": float(wavelength),
                "T_ms": float(data["T_ms"][index]),
                "gain": data["gain_label"][index],
                "counts_peak": float(np.max(data["counts"][index])),
            }
            for channel in CHANNELS:
                row[f"counts_{channel}"] = float(samples.iloc[index][channel])
                row[f"y_{channel}"] = float(data["y"][index, CHANNELS.index(channel)])
            point_rows.append(row)
    pd.DataFrame(point_rows).to_csv(OUT / "data" / "mono_points.csv", index=False)

    self_rows = []
    self_channel_rows = []
    self_residuals = {}
    for run in RUNS:
        data = runs[run]
        A = data["A"]
        y = data["y"]
        matrix = np.zeros((len(data["wavelengths"]), len(CHANNELS)), dtype=float)
        for index, wavelength in enumerate(data["wavelengths"]):
            y_non_nir = y[index, NON_NIR]
            predicted = A[NON_NIR, index]
            scale = common.fit_scale(y_non_nir, predicted)
            predicted_full = scale * A[:, index]
            metrics = common.vector_metrics(y_non_nir, scale * predicted)
            all_metrics = common.vector_metrics(y[index], predicted_full)
            residual = np.abs(predicted_full - y[index]) / np.maximum(np.abs(y[index]), EPS)
            matrix[index] = residual
            self_rows.append({
                "run": run,
                "wavelength_nm": float(wavelength),
                "scale_no_nir": scale,
                "rel_l2_no_nir": metrics["rel_l2"],
                "cosine_no_nir": metrics["cosine"],
                "sam_no_nir_deg": metrics["sam_deg"],
                "rel_l2_all13": all_metrics["rel_l2"],
            })
            for channel_index, channel in enumerate(CHANNELS):
                self_channel_rows.append({
                    "run": run,
                    "wavelength_nm": float(wavelength),
                    "channel": channel,
                    "relative_residual": float(residual[channel_index]),
                })
        self_residuals[run] = matrix

    self_points = pd.DataFrame(self_rows)
    self_channels = pd.DataFrame(self_channel_rows)
    self_points.to_csv(OUT / "data" / "A_self_per_point.csv", index=False)
    self_channels.to_csv(OUT / "data" / "A_self_per_channel.csv", index=False)

    self_summary = (
        self_points.groupby("run", as_index=False)
        .agg(
            n=("wavelength_nm", "size"),
            rel_l2_no_nir_median=("rel_l2_no_nir", "median"),
            rel_l2_no_nir_max=("rel_l2_no_nir", "max"),
            rel_l2_all13_median=("rel_l2_all13", "median"),
            scale_min=("scale_no_nir", "min"),
            scale_max=("scale_no_nir", "max"),
        )
    )
    self_summary.to_csv(OUT / "data" / "A_self_summary.csv", index=False)

    cross_rows = []
    for cal_run in RUNS:
        A = runs[cal_run]["A"]
        for val_run in RUNS:
            y = runs[val_run]["y"]
            wavelengths = runs[val_run]["wavelengths"]
            for index, wavelength in enumerate(wavelengths):
                y_non_nir = y[index, NON_NIR]
                predicted = A[NON_NIR, index]
                scale = common.fit_scale(y_non_nir, predicted)
                metrics = common.vector_metrics(y_non_nir, scale * predicted)
                predicted_full = scale * A[:, index]
                all_metrics = common.vector_metrics(y[index], predicted_full)
                cross_rows.append({
                    "cal_run": cal_run,
                    "val_run": val_run,
                    "is_self": int(cal_run == val_run),
                    "wavelength_nm": float(wavelength),
                    "scale_no_nir": scale,
                    "rel_l2_no_nir": metrics["rel_l2"],
                    "cosine_no_nir": metrics["cosine"],
                    "sam_no_nir_deg": metrics["sam_deg"],
                    "rel_l2_all13": all_metrics["rel_l2"],
                })
    cross = pd.DataFrame(cross_rows)
    cross.to_csv(OUT / "data" / "A_cross_scan.csv", index=False)
    cross_summary = (
        cross.groupby(["cal_run", "val_run"], as_index=False)
        .agg(
            n=("wavelength_nm", "size"),
            is_self=("is_self", "first"),
            rel_l2_no_nir_median=("rel_l2_no_nir", "median"),
            rel_l2_no_nir_max=("rel_l2_no_nir", "max"),
            cosine_no_nir_median=("cosine_no_nir", "median"),
            sam_no_nir_median=("sam_no_nir_deg", "median"),
        )
    )
    cross_summary.to_csv(OUT / "data" / "A_cross_summary.csv", index=False)

    for run in RUNS:
        matrix = self_residuals[run]
        positive = matrix[matrix > 0]
        if positive.size == 0:
            vmax = 1e-9
        else:
            vmax = max(1e-9, float(np.quantile(positive, 0.99)))
        floor = max(1e-16, float(np.min(positive)) if positive.size else 1e-16)
        fig, axis = plt.subplots(figsize=(10.0, 5.8))
        image = axis.imshow(
            np.maximum(matrix, floor), aspect="auto", origin="lower",
            extent=[400 - 5, 800 + 5, -0.5, len(CHANNELS) - 0.5],
            norm=LogNorm(vmin=floor, vmax=vmax), cmap="magma",
        )
        axis.set_xticks(np.arange(400, 801, 20))
        axis.set_yticks(range(len(CHANNELS)))
        axis.set_yticklabels(CHANNELS, fontsize=8)
        axis.set_xlabel("wavelength (nm)")
        axis.set_ylabel("channel")
        axis.set_title(f"{run} self-check: A column vs same-run mono response")
        fig.colorbar(image, ax=axis, label="relative residual (log)")
        fig.tight_layout()
        fig.savefig(OUT / "figures" / f"fig_self_residual_heatmap_{run}.png", dpi=170)
        plt.close(fig)

    fig, axis = plt.subplots(figsize=(12.0, 5.2))
    labels = [f"{row.cal_run}->{row.val_run}" for row in cross_summary.itertuples()]
    values = [
        cross[(cross["cal_run"] == cal) & (cross["val_run"] == val)]["rel_l2_no_nir"].to_numpy(dtype=float)
        for cal, val in zip(cross_summary["cal_run"], cross_summary["val_run"])
    ]
    floor = 1e-16
    axis.boxplot([np.maximum(value, floor) for value in values], tick_labels=labels, showfliers=False)
    axis.set_yscale("log")
    axis.set_ylabel("relative L2, no NIR")
    axis.set_title("Mono A check: self vs cross-scan")
    axis.tick_params(axis="x", rotation=30)
    axis.grid(axis="y", alpha=0.25, which="both")
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_self_vs_cross.png", dpi=170)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(9.0, 4.5))
    for run in RUNS:
        subset = self_points[self_points["run"] == run]
        axis.plot(subset["wavelength_nm"], subset["scale_no_nir"], marker="o", ms=3, label=run)
    axis.set_xlabel("wavelength (nm)")
    axis.set_ylabel("fitted scale")
    axis.set_title("Self-check scale vs wavelength: scale ~ P/dlambda")
    axis.grid(alpha=0.25)
    axis.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(OUT / "figures" / "fig_scale_vs_wavelength.png", dpi=170)
    plt.close(fig)

    readme = [
        "# E2 mono A self-check",
        "",
        "Status: negative-control/tautology check. Not A accuracy validation.",
        "",
        "## Inputs",
        "",
        "- R1/R2/R3 10 nm monochromator scans used to build A.",
        "- 41 points, 400-800 nm, 5-frame means.",
        "- TCS: mean counts/(T*g); no dark subtraction.",
        "- A: same-run A_shape matrix.",
        "",
        "## Method",
        "",
        "- For each run/wavelength: s = argmin ||s*A[:,j] - y_j||, residual = ||s*A[:,j]-y_j||/||y_j||.",
        "- Self: A and y from the same run.",
        "- Cross: A from cal_run, y from val_run; this is repeatability, not accuracy.",
        "- Primary metric excludes NIR.",
        "",
        "## Results",
        "",
        "Self:",
        "",
        "```text",
        self_summary.to_string(index=False),
        "```",
        "",
        "Cross-scan:",
        "",
        "```text",
        cross_summary.to_string(index=False),
        "```",
        "",
        "## How to read",
        "",
        "- Self residual should be near machine precision. If not, check wavelength alignment, channel order, T/g, dlambda, or CSV rounding.",
        "- Cross residual is the useful repeatability number: R1->R2 is small; R1->R3 is larger.",
        "- The self-check is a code/preprocessing test, not physical validation.",
        "- The same A is used on data that produced it; a wrong calibration can still self-check perfectly.",
        "",
        "## Outputs",
        "",
        "- `data/mono_points.csv`",
        "- `data/A_self_per_point.csv`",
        "- `data/A_self_per_channel.csv`",
        "- `data/A_self_summary.csv`",
        "- `data/A_cross_scan.csv`",
        "- `data/A_cross_summary.csv`",
        "- `figures/`",
        "",
        "## Caveats",
        "",
        "- No dark subtraction; no independent power reference in these runs.",
        "- Monochromator slit/bandwidth/filter state are not fully logged.",
        "- Self residual near zero does not imply A is accurate for broadband mixtures.",
        "- NIR is not valid for a 400-800 nm scan.",
        "",
    ]
    (OUT / "README.md").write_text("\n".join(readme), encoding="utf-8")
    print(f"wrote {OUT}")
    print(self_summary.to_string(index=False))
    print(cross_summary.to_string(index=False))


if __name__ == "__main__":
    main()
