# E4 mono idempotency test

Status: negative-control/tautology test. Mono input is an A column; cycle consistency is not accuracy.

## Inputs

- R1/R2/R3 10 nm mono scans used to build A.
- 400-780 nm, 10 nm, 39 points per run; NIR excluded.
- TCS: mean counts/(T*g); no dark subtraction.
- A: same-run A matrix.
- Prior: PCA k=8 fitted on 78 HPCS pairs; mono is not used for training.

## Method

```text
x1 = R(y_j)
x2 = R(A x1)
cycle_x = ||x2 - x1|| / ||x1||
cycle_y = ||A x2 - A x1|| / ||A x1||
```

## Results

```text
          operator   n  cycle_x_median  cycle_x_mean  cycle_x_q95  cycle_x_max  cycle_y_median  fidelity_median  scale_ratio_y1_median  peak_shift_x1_median
            pca_ls 117    1.699061e-14  1.764315e-14 2.391986e-14 2.675740e-14    7.296578e-14     1.569300e+00               1.777932                -150.0
          pca_nnls 117    4.569349e-16  4.511834e-16 6.570322e-16 7.769169e-16    4.913638e-16     1.436400e+02             144.345813                -140.0
  pca_ridge_dd_raw 117    1.105674e+01  1.631470e+01 4.657938e+01 5.409189e+01    1.144897e+01     2.099963e+02             210.451996                 -30.0
pca_ridge_dd_shape 117    5.551322e-01  5.869085e-01 1.185318e+00 1.300356e+00    6.507957e-01     2.955818e+02             296.493118                 -20.0
              pinv 117    2.834750e-15  2.967196e-15 4.815703e-15 7.596983e-15    1.045587e-15     9.926384e-16               1.000000                   0.0
        ridge_1e-2 117    8.020123e-02  9.827621e-02 2.249026e-01 2.545138e-01    7.185653e-03     1.171997e-02               0.997036                   0.0
        ridge_1e-3 117    4.256591e-02  3.969825e-02 7.669133e-02 1.173090e-01    1.813677e-03     2.032518e-03               0.999675                   0.0
        ridge_1e-4 117    5.201987e-03  5.163214e-03 9.946945e-03 1.488760e-02    2.270950e-04     2.292574e-04               0.999966                   0.0
```

## How to read

- Self mono inputs are exactly A columns up to a global scale.
- pinv and pca_ls should cycle near machine precision; that is algebraic, not accuracy.
- ridge cycles shrink with lambda.
- pca_nnls may cycle exactly if the unconstrained solution is nonnegative; otherwise active-set differences appear.
- Data-driven operators are out-of-distribution on mono inputs; their large cycles are not evidence about broadband performance.
- Peak shifts are diagnostic only; single mono peaks do not measure resolution.

## Outputs

- `data/mono_idempotency_per_point.csv`
- `data/mono_idempotency_summary.csv`
- `data/mono_idempotency_by_run.csv`
- `data/operator_definitions.csv`
- `figures/`

## Caveats

- A absolute scale is not closed; do not compare fidelity across operators.
- Mono input lies in A column space; the inverse is underdetermined.
- No dark subtraction; slit/bandwidth/filter not fully logged.
- Do not present cycle consistency as method innovation or accuracy.
