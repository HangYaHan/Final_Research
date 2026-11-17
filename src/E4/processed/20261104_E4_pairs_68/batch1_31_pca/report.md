# 31 paired TCS3448 / HPCS: PCA reconstruction comparison

Status: exploratory. Relative spectral shape only; no absolute SPD claim.

- TCS: `src/E4/raw/20261104_E4_pairs_68/batch1_31/tcs/S00001..S00031.CSV`
- HPCS: `src/E4/raw/20261104_E4_pairs_68/batch1_31/hpcs/OHS-122226..OHS-122757.csv`
- Pairing: file order only; no per-sample wall clock.
- Input: raw counts / (gain 脳 integration_ms).
- Target: peak-normalized HPCS SPD on 400鈥?80 nm, 1 nm.
- PCA components: k=8.
- Validation: leave-one-out (no independent source groups available).
- Legacy A: `absolute_response.csv` for PCA+NN only.

## Summary

| method | n | rel-L2 mean | rel-L2 median | SAM mean | SAM median |
|---|---:|---:|---:|---:|---:|
| PCA | 31 | 0.3428 | 0.2786 | 16.14 | 12.96 |
| PCA+Ridge | 31 | 0.3301 | 0.2150 | 11.93 | 11.08 |
| PCA+XGBoost | 31 | 0.3735 | 0.2617 | 13.28 | 10.97 |
| PCA+MLP | 31 | 0.2968 | 0.2472 | 11.52 | 10.71 |
| PCA+NN | 31 | 0.4781 | 0.4572 | 21.82 | 23.43 |

## Method definitions

- PCA: PCA basis on training HPCS + OLS mapping from 13 normalized sensor channels to PCA coefficients.
- PCA+Ridge: same PCA basis + Ridge mapping.
- PCA+XGBoost: same PCA basis + one XGBoost regressor per PCA coefficient.
- PCA+MLP: same PCA basis + sklearn MLPRegressor.
- PCA+NN: solve nonnegative PCA coefficients `c>=0` against legacy A, minimizing `||A B c - y||`.

## Caveats

- 31 samples are insufficient for a reliable generalization estimate.
- Leave-one-out is not a substitute for physical-source-grouped validation.
- PCA+NN constrains coefficients, not necessarily every reconstructed spectral point.
- The legacy A is not a current absolute calibration.
- Do not put these numbers in the manuscript as a current result.

## Files

- `pairing.csv`, `preprocess.csv`, `pca_variance.csv`
- `metrics_pca.csv`, `summary.csv`, `recon_pca.csv`
- `fig_metrics.png`

## Added comparison figures

- `fig_recon_grid.png`: 31 panels, HPCS truth + all five PCA methods.
- `fig_recon_methods.png`: best/median/worst samples, HPCS truth + all methods.
- `fig_recon_metrics_by_sample.png`: per-sample relative L2 and SAM.
- `recon_truth.csv`: truth + reconstruction long table.
