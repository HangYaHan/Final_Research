# Continuous inversion with yellow-band smoothing

Source: `src/E2/processed/20261201_four_smoothing/`.

- `reconstructions/` contains all 11 HPCS vs reconstruction overlays.
- `performance/` contains per-sample rel-L2, change from baseline, and wavelength-resolved residuals.
- `summary.csv` and `spectra.csv` are copies of the source tables. Selected spectrum suffix: `yellow`.
- Metric: 400–780 nm raw-spectrum rel-L2 with each spectrum peak-normalized.
- LED A/B/C median: 7.73%. Field median: 11.08%.
- Worst LED: LED C (13.43%). Worst field case: S00129 (47.63%).

These cases are diagnostic. Performance on new lamp models remains unverified.
