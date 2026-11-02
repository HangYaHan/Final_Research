#!/usr/bin/env python
"""Exploratory G0 checks. These outputs are preliminary, not paper results."""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

from g0_audit import write_manifest
from g0_data import AUDIT, CHANNELS, LABELS, PAIRING, VALID_IDS, gain_value, hpcs_path, read_hpcs, read_tcs, tcs_path, tcs_values
import metrics


def pearson(a: np.ndarray, b: np.ndarray) -> float:
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    if a.size < 2 or a.std() == 0.0 or b.std() == 0.0:
        return float("nan")
    return float(np.corrcoef(a, b)[0, 1])


def rankdata(values: np.ndarray) -> np.ndarray:
    values = np.asarray(values, dtype=float)
    order = np.argsort(values, kind="mergesort")
    ranks = np.empty(len(values), dtype=float)
    i = 0
    while i < len(values):
        j = i + 1
        while j < len(values) and values[order[j]] == values[order[i]]:
            j += 1
        ranks[order[i:j]] = (i + j - 1) / 2.0 + 1.0
        i = j
    return ranks


def spearman(a: np.ndarray, b: np.ndarray) -> float:
    return pearson(rankdata(a), rankdata(b))


def load_rows() -> list[dict[str, object]]:
    cmf_w, cmf_xyz = metrics.load_cie_1931()
    rows: list[dict[str, object]] = []
    for sample_id in VALID_IDS:
        tcs = read_tcs(tcs_path(sample_id))
        counts = np.asarray(tcs_values(tcs), dtype=float)
        total = float(counts.sum())
        t_ms = float(tcs["integration_ms"])
        gain = gain_value(tcs["gain"])
        hpcs_meta, wavelengths, spectrum = read_hpcs(hpcs_path(PAIRING[sample_id]))
        wavelengths_arr = np.asarray(wavelengths, dtype=float)
        spectrum_arr = np.asarray(spectrum, dtype=float)
        xyz_calc = metrics.spectrum_xyz(wavelengths_arr, spectrum_arr, cmf_w, cmf_xyz)
        calc_x, calc_y = metrics.xyz_to_xy(xyz_calc)
        ref_x = float(hpcs_meta.get("CIE x", "nan"))
        ref_y = float(hpcs_meta.get("CIE y", "nan"))
        rows.append(
            {
                "sample_id": f"S{sample_id:05d}",
                "label": LABELS[sample_id],
                "T_ms": t_ms,
                "gain": tcs["gain"],
                "gain_value": gain,
                "counts": counts,
                "tcs_sum_counts": total,
                "tcs_sum_per_exposure": total / (t_ms * gain),
                "shape": counts / total,
                "hpcs_E_lx": float(hpcs_meta.get("照度E(lx)", "nan")),
                "hpcs_CCT": float(hpcs_meta.get("相关色温(K)", "nan")),
                "hpcs_x": ref_x,
                "hpcs_y": ref_y,
                "calc_x": calc_x,
                "calc_y": calc_y,
                "delta_xy": float(np.hypot(calc_x - ref_x, calc_y - ref_y)),
                "band_400_500": metrics.band_integral(wavelengths_arr, spectrum_arr, 400.0, 500.0),
                "band_500_600": metrics.band_integral(wavelengths_arr, spectrum_arr, 500.0, 600.0),
                "band_600_700": metrics.band_integral(wavelengths_arr, spectrum_arr, 600.0, 700.0),
                "band_700_780": metrics.band_integral(wavelengths_arr, spectrum_arr, 700.0, 780.0),
                "centroid_nm": metrics.spectral_centroid(wavelengths_arr, spectrum_arr),
                "peak_nm": metrics.peak_wavelength(wavelengths_arr, spectrum_arr),
                "ref_nonzero": bool(np.any(spectrum_arr > 0)),
            }
        )
    return rows


def write_preliminary(rows: list[dict[str, object]]) -> None:
    fields = [
        "sample_id", "label", "T_ms", "gain", "tcs_sum_counts", "tcs_sum_per_exposure",
        "hpcs_E_lx", "hpcs_CCT", "hpcs_x", "hpcs_y", "calc_x", "calc_y", "delta_xy",
        "band_400_500", "band_500_600", "band_600_700", "band_700_780",
        "centroid_nm", "peak_nm", "ref_nonzero",
    ]
    with (AUDIT / "preliminary.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row[key] for key in fields})

    shape_fields = ["sample_id", "label", "tcs_sum_per_exposure"] + [f"frac_{channel}" for channel in CHANNELS]
    with (AUDIT / "preliminary_shape.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=shape_fields)
        writer.writeheader()
        for row in rows:
            out = {
                "sample_id": row["sample_id"],
                "label": row["label"],
                "tcs_sum_per_exposure": row["tcs_sum_per_exposure"],
            }
            for channel, value in zip(CHANNELS, row["shape"]):
                out[f"frac_{channel}"] = float(value)
            writer.writerow(out)


def write_correlations(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    tcs_features: dict[str, np.ndarray] = {
        f"frac_{channel}": np.asarray([row["shape"][i] for row in rows], dtype=float)
        for i, channel in enumerate(CHANNELS)
    }
    tcs_features["tcs_sum_per_exposure"] = np.asarray([row["tcs_sum_per_exposure"] for row in rows], dtype=float)
    hpcs_features = [
        "hpcs_E_lx", "hpcs_CCT", "hpcs_x", "hpcs_y",
        "band_400_500", "band_500_600", "band_600_700", "band_700_780",
        "centroid_nm", "peak_nm", "calc_x", "calc_y",
    ]
    out: list[dict[str, object]] = []
    for tcs_name, tcs_values_array in tcs_features.items():
        for hpcs_name in hpcs_features:
            hpcs_values_array = np.asarray([row[hpcs_name] for row in rows], dtype=float)
            r = pearson(tcs_values_array, hpcs_values_array)
            rho = spearman(tcs_values_array, hpcs_values_array)
            out.append(
                {
                    "tcs_feature": tcs_name,
                    "hpcs_feature": hpcs_name,
                    "n": len(rows),
                    "pearson_r": r,
                    "spearman_rho": rho,
                    "abs_pearson": abs(r) if np.isfinite(r) else float("nan"),
                    "notes": "preliminary; n=10; not a calibration result",
                }
            )
    out.sort(key=lambda row: (-row["abs_pearson"] if np.isfinite(row["abs_pearson"]) else 0.0))
    with (AUDIT / "preliminary_correlations.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["tcs_feature", "hpcs_feature", "n", "pearson_r", "spearman_rho", "abs_pearson", "notes"],
        )
        writer.writeheader()
        writer.writerows(out)
    return out


def write_pairs(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    by_id = {row["sample_id"]: row for row in rows}
    a = by_id["S00005"]
    b = by_id["S00006"]
    cosine = float(np.dot(a["shape"], b["shape"]) / (np.linalg.norm(a["shape"]) * np.linalg.norm(b["shape"])))
    rel = float(np.linalg.norm(a["shape"] - b["shape"]) / max(np.linalg.norm(b["shape"]), 1e-12))
    scale_ratio = float(a["tcs_sum_per_exposure"] / b["tcs_sum_per_exposure"])
    pair = {
        "pair_id": "PAIR-L2-MAX",
        "sample_a": a["sample_id"],
        "sample_b": b["sample_id"],
        "basis": "same L2 MAX source; different T/gain; HPCS E/CCT/xy close",
        "cosine_shape": cosine,
        "rel_l2_shape": rel,
        "scale_ratio_per_exposure": scale_ratio,
        "delta_E_pct": float(abs(a["hpcs_E_lx"] - b["hpcs_E_lx"]) / max(abs(b["hpcs_E_lx"]), 1e-12) * 100.0),
        "delta_CCT": float(abs(a["hpcs_CCT"] - b["hpcs_CCT"])),
        "delta_xy": float(np.hypot(a["hpcs_x"] - b["hpcs_x"], a["hpcs_y"] - b["hpcs_y"])),
        "notes": "sanity only; nominal gain is not an effective gain calibration",
    }
    with (AUDIT / "preliminary_pairs.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(pair.keys()))
        writer.writeheader()
        writer.writerow(pair)
    return [pair]


def write_summary(rows: list[dict[str, object]], corr: list[dict[str, object]], pairs: list[dict[str, object]]) -> None:
    max_delta_xy = max(float(row["delta_xy"]) for row in rows)
    top = [row for row in corr if np.isfinite(row["pearson_r"])][:8]
    pair = pairs[0]
    lines = [
        "# 2026-11-02 G0 preliminary note",
        "",
        "Status: exploratory only. No response matrix A, no spectral reconstruction, no paper claims.",
        "n = 10 valid pairs (S00003-S00012). S00001 trial and S00002 zero reference are excluded.",
        "",
        "## HPCS metadata vs CIE integration sanity",
        "",
        f"- Maximum |Delta xy| between HPCS metadata and CIE 1931 integration: {max_delta_xy:.4f}.",
        "- This checks parser/units, not absolute calibration.",
        "",
        "## Same-source repeat",
        "",
        f"- {pair['sample_a']} vs {pair['sample_b']}: cosine={pair['cosine_shape']:.4f}, "
        f"rel_L2={pair['rel_l2_shape']:.4f}, scale_ratio={pair['scale_ratio_per_exposure']:.4f}.",
        f"- Reference difference: E {pair['delta_E_pct']:.2f}%, CCT {pair['delta_CCT']:.1f}, xy {pair['delta_xy']:.4f}.",
        "- Shape similarity is encouraging but does not establish linearity or a usable gain model.",
        "",
        "## Strongest correlations",
        "",
        "| TCS feature | HPCS feature | Pearson r | Spearman rho |",
        "|---|---|---:|---:|",
    ]
    for row in top:
        lines.append(
            f"| {row['tcs_feature']} | {row['hpcs_feature']} | {row['pearson_r']:.3f} | {row['spearman_rho']:.3f} |"
        )
    lines.extend(
        [
            "",
            "Correlations use n=10 and are exploratory only. Do not treat them as calibration or validation.",
            "",
            "## Limits",
            "",
            "- One frame per sample; repeatability and noise are not estimated.",
            "- Samples use different T/gain; nominal gain is not an effective gain calibration.",
            "- No A matrix, no forward model, no reconstructed spectrum.",
            "- S00009/S00010 are different sources after label correction; only S00005/S00006 is a usable repeat pair.",
        ]
    )
    (AUDIT / "preliminary_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    rows = load_rows()
    write_preliminary(rows)
    corr = write_correlations(rows)
    pairs = write_pairs(rows)
    write_summary(rows, corr, pairs)
    write_manifest()
    print(f"wrote preliminary outputs to {AUDIT}")


if __name__ == "__main__":
    main()
