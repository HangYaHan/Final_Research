# Legacy 13x261 A interpolated to 381 points

Status: legacy/exploratory. Not a current response matrix and not a paper result.

## Inputs

- Legacy A: `D:\Code\TCS3448\data\20260918-133220\response_matrix.csv`
- Source scan: TCS3448 2026-09-18, 380-900 nm, step 2 nm, 261 points.
- Target grid: 400-780 nm, 1 nm, 381 points.
- Interpolation: linear, per channel; no new information is created.
- Training spectra: 228 public SPDs under `D:\Code\TCS3448\data\public`.
- Real checks: 6 old SIX/standard pairs and 10 current G0 pairs.
- Synthetic noise fraction: 0.01
- Random seed: 20261102

## Summary

| dataset | method | n | rel-L2 mean | rel-L2 median | SAM deg |
|---|---|---:|---:|---:|---:|
| synthetic_public | NNLS | 35 | 0.9834 | 0.9836 | 79.516 |
| synthetic_public | smooth | 35 | 0.1093 | 0.0906 | 4.769 |
| synthetic_public | PCA+Ridge | 35 | 0.0398 | 0.0313 | 1.969 |
| synthetic_public | PCA+MLP | 35 | 0.0447 | 0.0326 | 2.238 |
| six_legacy_real | NNLS | 6 | 0.9943 | 0.9953 | 82.956 |
| six_legacy_real | smooth | 6 | 0.6959 | 0.6766 | 40.903 |
| g0_current_real | NNLS | 10 | 0.9933 | 0.9958 | 82.984 |
| g0_current_real | smooth | 10 | 0.8078 | 0.8480 | 52.363 |

## Figures

- `figures/fig01_synthetic_examples.png`: held-out spectra, all four methods.
- `figures/fig02_synthetic_rel_l2_box.png`: rel-L2 distribution.
- `figures/fig03_real_examples.png`: old SIX and current G0 checks.
- `figures/fig04_a_interp_channels.png`: interpolated A channel curves.
- `figures/fig05_pca_variance.png`: PCA explained variance.

## Selected hyperparameters

- synthetic_public / smooth: lambda=100.0
- synthetic_public / PCA+Ridge: k=10.0, alpha=0.1
- synthetic_public / PCA+MLP: k=8.0, alpha=0.001
- PCA+Ridge validation best: k=10, alpha=0.1, rel-L2=0.0650
- PCA+MLP validation best: k=8, alpha=0.001, rel-L2=0.0709

## PCA variance

| component | explained variance ratio | cumulative |
|---:|---:|---:|
| 1 | 0.698905 | 0.698905 |
| 2 | 0.156741 | 0.855646 |
| 3 | 0.095165 | 0.950810 |
| 4 | 0.017874 | 0.968685 |
| 5 | 0.014108 | 0.982793 |
| 6 | 0.006165 | 0.988957 |
| 7 | 0.003381 | 0.992338 |
| 8 | 0.002672 | 0.995010 |
| 9 | 0.002099 | 0.997109 |
| 10 | 0.001108 | 0.998216 |
| 11 | 0.000556 | 0.998773 |
| 12 | 0.000306 | 0.999079 |

## Smooth-lambda validation

| lambda | val rel-L2 mean |
|---:|---:|
| 1.000e-08 | 0.5406 |
| 1.000e-07 | 0.5335 |
| 1.000e-06 | 0.5245 |
| 1.000e-05 | 0.5138 |
| 1.000e-04 | 0.4940 |
| 1.000e-03 | 0.4602 |
| 1.000e-02 | 0.4086 |
| 1.000e-01 | 0.3373 |
| 1.000e+00 | 0.2802 |
| 1.000e+01 | 0.2031 |
| 1.000e+02 | 0.1614 |
| 1.000e+03 | 0.1944 |
| 1.000e+04 | 0.2167 |
| 1.000e+05 | 0.2803 |

## Caveats

- NNLS alone is underdetermined here: 13 equations, 381 unknowns. It finds a sparse nonnegative solution, not the true dense spectrum; its high error is expected.
- Closed-loop synthetic results are optimistic: the same interpolated A generates y and is used for reconstruction.
- The legacy scan has no per-point dark repeats, no recorded integration time, and no geometry record.
- `six_legacy_real` uses an old device and old references; it is a legacy sanity check, not current validation.
- `g0_current_real` uses current-device y with legacy A; mismatch is expected and is not a performance claim.
- 1 nm is an evaluation grid, not true spectral resolution.
- Do not put these numbers into the manuscript as current results.

## Run

```powershell
.venv\Scripts\python src\E4\scripts\legacy_interp_381.py
```
