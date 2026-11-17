#!/usr/bin/env python
"""Fit PCA/Ridge/MLP on the 68 pairs and export C arrays for the firmware."""

from __future__ import annotations

import argparse
import csv
import importlib.util
from pathlib import Path

import numpy as np
from sklearn.decomposition import PCA
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler

ROOT = Path(r"D:\Code\Final_Research")
PAIR_ROOT = ROOT / "src" / "E4" / "raw" / "20261104_E4_pairs_68"
DEFAULT_OUT = ROOT / "src" / "G0" / "tcs3448" / "src" / "model_params.h"
K = 8
SEED = 20261104
DEFAULT_DATA = [
    (PAIR_ROOT / "batch1_31" / "tcs", PAIR_ROOT / "batch1_31" / "hpcs"),
    (PAIR_ROOT / "batch2_23" / "tcs", PAIR_ROOT / "batch2_23" / "hpcs"),
    (PAIR_ROOT / "batch3_14" / "tcs", PAIR_ROOT / "batch3_14" / "hpcs"),
]
DATA = DEFAULT_DATA
OUT = DEFAULT_OUT

spec = importlib.util.spec_from_file_location(
    "analysis", ROOT / "src" / "E4" / "scripts" / "analyze_31_pca.py"
)
analysis = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analysis)


def fmt(values: np.ndarray, indent: str = "    ") -> str:
    flat = np.asarray(values).reshape(-1)
    return indent + ", ".join(f"{float(v):.9g}f" for v in flat)


def c_array(name: str, values: np.ndarray, shape: str) -> str:
    return f"static const float {name}{shape} = {{\n{fmt(values)},\n}};\n"


def main() -> None:
    global DATA, OUT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-root", type=Path, default=PAIR_ROOT)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    root = args.data_root.resolve()
    DATA = [
        (root / "batch1_31" / "tcs", root / "batch1_31" / "hpcs"),
        (root / "batch2_23" / "tcs", root / "batch2_23" / "hpcs"),
        (root / "batch3_14" / "tcs", root / "batch3_14" / "hpcs"),
    ]
    OUT = args.out.resolve()
    sensors = []
    truths = []
    for tcs_dir, hpcs_dir in DATA:
        tcs_paths = sorted(tcs_dir.glob("S*.CSV"))
        hpcs_paths = sorted(hpcs_dir.glob("OHS-*.csv"))
        if len(tcs_paths) != len(hpcs_paths):
            raise SystemExit(f"{tcs_dir}: {len(tcs_paths)} != {len(hpcs_paths)}")
        for tcs_path, hpcs_path in zip(tcs_paths, hpcs_paths):
            tcs = analysis.read_tcs(tcs_path)
            hpcs = analysis.read_ohs(hpcs_path)
            sensors.append(tcs["raw"] / (tcs["gain_value"] * tcs["T_ms"]))
            truths.append(analysis.peak_normalize(hpcs["spectrum"]))
    x = np.asarray(sensors)
    spectra = np.asarray(truths)
    if len(x) != 68:
        raise SystemExit(f"expected 68, got {len(x)}")

    pca = PCA(n_components=K, random_state=SEED).fit(spectra)
    coeff = pca.transform(spectra)
    x_scaler = StandardScaler().fit(x)
    xt = x_scaler.transform(x)
    ols = LinearRegression().fit(xt, coeff)
    ridge = Ridge(alpha=0.1).fit(xt, coeff)
    y_scaler = StandardScaler().fit(coeff)
    yt = y_scaler.transform(coeff)
    mlp = MLPRegressor(
        hidden_layer_sizes=(32, 16), alpha=0.01, max_iter=5000,
        random_state=SEED, early_stopping=False,
    ).fit(xt, yt)

    arrays = [
        f"static const unsigned int EMBEDDED_PCA_K = {K};\n",
        f"static const unsigned int EMBEDDED_PCA_GRID = {len(analysis.GRID)};\n",
        c_array("EMBEDDED_PCA_MEAN", pca.mean_, "[381]"),
        c_array("EMBEDDED_PCA_BASIS", pca.components_, "[8][381]"),
        c_array("EMBEDDED_OLS_W", ols.coef_, "[8][13]"),
        c_array("EMBEDDED_OLS_B", ols.intercept_, "[8]"),
        c_array("EMBEDDED_RIDGE_W", ridge.coef_, "[8][13]"),
        c_array("EMBEDDED_RIDGE_B", ridge.intercept_, "[8]"),
        c_array("EMBEDDED_MLP_X_MEAN", x_scaler.mean_, "[13]"),
        c_array("EMBEDDED_MLP_X_SCALE", x_scaler.scale_, "[13]"),
        c_array("EMBEDDED_MLP_Y_MEAN", y_scaler.mean_, "[8]"),
        c_array("EMBEDDED_MLP_Y_SCALE", y_scaler.scale_, "[8]"),
        c_array("EMBEDDED_MLP_W0", mlp.coefs_[0], "[13][32]"),
        c_array("EMBEDDED_MLP_B0", mlp.intercepts_[0], "[32]"),
        c_array("EMBEDDED_MLP_W1", mlp.coefs_[1], "[32][16]"),
        c_array("EMBEDDED_MLP_B1", mlp.intercepts_[1], "[16]"),
        c_array("EMBEDDED_MLP_W2", mlp.coefs_[2], "[16][8]"),
        c_array("EMBEDDED_MLP_B2", mlp.intercepts_[2], "[8]"),
    ]
    header = "#pragma once\n\n" + "\n".join(arrays)
    OUT.write_text(header, encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")
    print("PCA explained", float(pca.explained_variance_ratio_.sum()))


if __name__ == "__main__":
    main()
