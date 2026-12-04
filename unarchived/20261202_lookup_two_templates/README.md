# Two-template lookup with fallback

Source: `src/E2/processed/20261201_led_pair_mixtures/`.

- `reconstructions/` contains all 11 HPCS vs reconstruction overlays.
- `performance/` contains per-sample rel-L2, change from baseline, and wavelength-resolved residuals.
- `summary.csv` and `spectra.csv` are copies of the source tables. Selected spectrum suffix: `reconstructed`.
- Metric: 400–780 nm raw-spectrum rel-L2 with each spectrum peak-normalized.
- LED A/B/C median: 4.31%. Field median: 10.92%.
- Worst LED: LED A (6.66%). Worst field case: S00129 (22.79%).

These cases are diagnostic. Performance on new lamp models remains unverified.
