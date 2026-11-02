#!/usr/bin/env python
"""Unit tests for the C0/G0 metric helpers."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

import metrics  # noqa: E402


class MetricTests(unittest.TestCase):
    def test_rel_l2_zero_for_identical(self) -> None:
        x = np.array([1.0, 2.0, 3.0])
        self.assertAlmostEqual(metrics.rel_l2(x, x), 0.0)

    def test_rel_l2_scale_invariant(self) -> None:
        x = np.array([1.0, 2.0, 3.0])
        self.assertAlmostEqual(metrics.rel_l2(2.0 * x, x), 1.0)

    def test_rmse_known_value(self) -> None:
        x = np.array([1.0, 2.0, 3.0])
        x_hat = np.array([2.0, 2.0, 4.0])
        self.assertAlmostEqual(metrics.rmse(x_hat, x), np.sqrt(2.0 / 3.0))

    def test_sam_zero_for_identical_and_orthogonal(self) -> None:
        x = np.array([1.0, 2.0, 3.0])
        y = np.array([1.0, 0.0, 0.0])
        self.assertAlmostEqual(metrics.sam_rad(x, x), 0.0)
        self.assertAlmostEqual(metrics.sam_rad(y, np.array([0.0, 1.0, 0.0])), np.pi / 2.0)

    def test_sam_zero_vector_is_nan(self) -> None:
        self.assertTrue(np.isnan(metrics.sam_rad(np.zeros(3), np.ones(3))))

    def test_cie_equal_energy_white(self) -> None:
        wavelengths = np.arange(380.0, 781.0)
        spectrum = np.ones_like(wavelengths)
        x, y = metrics.xyz_to_xy(metrics.spectrum_xyz(wavelengths, spectrum))
        self.assertAlmostEqual(x, 1.0 / 3.0, places=3)
        self.assertAlmostEqual(y, 1.0 / 3.0, places=3)

    def test_delta_uv_prime_zero(self) -> None:
        self.assertAlmostEqual(metrics.delta_uv_prime(0.3127, 0.3290, 0.3127, 0.3290), 0.0)

    def test_cct_d65_mccamy(self) -> None:
        cct = metrics.cct_mccamy(0.3127, 0.3290)
        self.assertGreater(cct, 6000.0)
        self.assertLess(cct, 7000.0)

    def test_band_and_centroid(self) -> None:
        wavelengths = np.array([400.0, 500.0, 600.0])
        spectrum = np.array([0.0, 1.0, 0.0])
        self.assertAlmostEqual(metrics.band_integral(wavelengths, spectrum, 400.0, 600.0), 100.0)
        self.assertAlmostEqual(metrics.spectral_centroid(wavelengths, spectrum), 500.0)
        self.assertAlmostEqual(metrics.peak_wavelength(wavelengths, spectrum), 500.0)


if __name__ == "__main__":
    unittest.main()
