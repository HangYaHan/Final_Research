# E4 idempotency test: 78 pairs

Status: exploratory. Cycle consistency is not accuracy.

## Inputs

- 78 pairs: G0 10 + E4 68.
- A variants: 20261117 R1, R2, R3, 10 nm grid.
- TCS: raw/(gain*T_ms), no dark subtraction.
- HPCS: per-sample peak-normalized, 400-780 nm, 10 nm.
- Reconstruction excludes NIR; 12 channels are used.

## Operators

| operator | class | uses A |
|---|---|---|
| pinv | exact linear | yes |
| ridge_1e-4/1e-3/1e-2 | regularized linear | yes |
| pca_ls | physical prior | yes |
| pca_ridge_dd_raw | data-driven, raw y | no |
| pca_ridge_dd_shape | data-driven, L2-normalized y | no |
| pca_nnls | constrained prior | yes |

PCA k=8. Every fold excludes the test pair from PCA training and the data-driven Ridge fit.

## Cycle

```text
x1 = R(y)
x2 = R(A x1)
cycle_x = ||x2 - x1|| / ||x1||
cycle_y = ||A x2 - A x1|| / ||A x1||
fidelity = ||A x1 - y|| / ||y||
```

No per-pass normalization is applied, so the pinv control remains an exact projection.

## Expected

- pinv: cycle_x near machine precision; otherwise code bug.
- pca_ls: cycle_x near zero if unconstrained and AB has full column rank.
- ridge: nonzero; regularization shrinks the cycle.
- pca_nnls: exact if the unconstrained PCA-LS solution is nonnegative; otherwise active-set differences appear.
- pca_ridge_dd_raw: nonzero; raw-y data-driven mapping does not use A in reconstruction and is sensitive to A scale.
- pca_ridge_dd_shape: scale-aware data-driven control; use it to separate A-scale effects from non-idempotency.
- cycle_x small does not imply rel-L2 small; use `idempotency_vs_truth.csv`.

## Outputs

- `data/pairs_78.csv`
- `data/idempotency_per_sample.csv`
- `data/idempotency_summary.csv`
- `data/idempotency_by_batch.csv`
- `data/idempotency_vs_truth.csv`
- `data/operator_definitions.csv`
- `figures/`

## Results

R1:

```text
a_variant           operator  n  cycle_x_median  cycle_x_mean  cycle_x_q95  cycle_x_max  cycle_y_median  fidelity_median  scale_ratio_y1_median  rel_l2_x1_median  rel_l2_x2_median  delta_rel_l2_median
       R1             pca_ls 78    1.357740e-14  1.526494e-14 2.993451e-14 5.019392e-14    4.175594e-14     1.145094e+00               1.300880          0.883493          0.883493         3.330669e-16
       R1           pca_nnls 78    3.753263e-16  4.033761e-16 7.112909e-16 9.556522e-16    4.473376e-16     7.055049e+01              71.199437          0.924386          0.924386         0.000000e+00
       R1   pca_ridge_dd_raw 78    8.248779e+00  1.036445e+01 2.341552e+01 4.113900e+01    9.478159e+00     1.013669e+02             102.280913          0.257397          0.821451         5.651475e-01
       R1 pca_ridge_dd_shape 78    1.186724e-01  1.615186e-01 3.992868e-01 8.544473e-01    8.525274e-02     9.368872e+01              94.674905          0.126727          0.195050         5.205928e-02
       R1               pinv 78    1.104370e-15  1.392089e-15 3.470061e-15 4.840483e-15    7.122674e-16     7.246783e-16               1.000000          0.883892          0.883892         0.000000e+00
       R1         ridge_1e-2 78    4.069874e-01  3.766436e-01 4.763273e-01 5.237182e-01    2.495258e-02     5.218845e-02               0.994824          0.814847          0.715424        -7.298602e-02
       R1         ridge_1e-3 78    1.157831e-01  1.062945e-01 1.288362e-01 1.440005e-01    9.562576e-03     1.109305e-02               0.998903          0.877252          0.871904        -1.136661e-02
       R1         ridge_1e-4 78    1.421140e-02  1.299951e-02 1.580041e-02 1.734234e-02    1.252163e-03     1.273387e-03               0.999874          0.882887          0.881694        -1.200715e-03
```

Cycle vs truth:

```text
a_variant           operator  n  spearman_cycle_x_vs_rel_l2_x1      p_value  cycle_x_median  rel_l2_x1_median
       R1             pca_ls 78                       0.529180 6.325664e-07    1.357740e-14          0.883493
       R1           pca_nnls 78                       0.032132 7.800328e-01    3.753263e-16          0.924386
       R1   pca_ridge_dd_raw 78                      -0.391874 3.880337e-04    8.248779e+00          0.257397
       R1 pca_ridge_dd_shape 78                       0.334868 2.728704e-03    1.186724e-01          0.126727
       R1               pinv 78                      -0.419618 1.311754e-04    1.104370e-15          0.883892
       R1         ridge_1e-2 78                       0.549236 1.917898e-07    4.069874e-01          0.814847
       R1         ridge_1e-3 78                       0.099306 3.870247e-01    1.157831e-01          0.877252
       R1         ridge_1e-4 78                       0.074065 5.192830e-01    1.421140e-02          0.882887
```

## Caveats

- A absolute scale is not calibrated; x is compared after peak normalization only.
- `pca_ridge_dd_raw` sees A*x1 outside its training scale; `pca_ridge_dd_shape` is the scale-aware control.
- The same A is used in forward and inverse steps; a wrong A can still cycle.
- A has rank at most 12 on 39 wavelengths; the nullspace is large.
- 78 pairs are not independent; G0 and E4 have different acquisition conditions.
- Do not present cycle consistency as method innovation or accuracy.
