# E2 mono A self-check

Status: negative-control/tautology check. Not A accuracy validation.

## Inputs

- R1/R2/R3 10 nm monochromator scans used to build A.
- 41 points, 400-800 nm, 5-frame means.
- TCS: mean counts/(T*g); no dark subtraction.
- A: same-run A_shape matrix.

## Method

- For each run/wavelength: s = argmin ||s*A[:,j] - y_j||, residual = ||s*A[:,j]-y_j||/||y_j||.
- Self: A and y from the same run.
- Cross: A from cal_run, y from val_run; this is repeatability, not accuracy.
- Primary metric excludes NIR.

## Results

Self:

```text
run  n  rel_l2_no_nir_median  rel_l2_no_nir_max  rel_l2_all13_median  scale_min  scale_max
 R1 41          6.639171e-11       3.117719e-10         6.638876e-11    0.01289     0.0595
 R2 41          7.731312e-11       2.321792e-10         7.731321e-11    0.01289     0.0595
 R3 41          8.151820e-11       2.951417e-10         8.150087e-11    0.01289     0.0595
```

Cross-scan:

```text
cal_run val_run  n  is_self  rel_l2_no_nir_median  rel_l2_no_nir_max  cosine_no_nir_median  sam_no_nir_median
     R1      R1 41        1          6.639171e-11       3.117719e-10              1.000000           0.000000
     R1      R2 41        0          1.849209e-04       5.009454e-04              1.000000           0.010595
     R1      R3 41        0          1.812330e-03       8.279562e-03              0.999998           0.103839
     R2      R1 41        0          1.849209e-04       5.009455e-04              1.000000           0.010595
     R2      R2 41        1          7.731312e-11       2.321792e-10              1.000000           0.000000
     R2      R3 41        0          1.682878e-03       8.269374e-03              0.999999           0.096422
     R3      R1 41        0          1.812330e-03       8.279562e-03              0.999998           0.103839
     R3      R2 41        0          1.682878e-03       8.269374e-03              0.999999           0.096422
     R3      R3 41        1          8.151820e-11       2.951417e-10              1.000000           0.000000
```

## How to read

- Self residual should be near machine precision. If not, check wavelength alignment, channel order, T/g, dlambda, or CSV rounding.
- Cross residual is the useful repeatability number: R1->R2 is small; R1->R3 is larger.
- The self-check is a code/preprocessing test, not physical validation.
- The same A is used on data that produced it; a wrong calibration can still self-check perfectly.

## Outputs

- `data/mono_points.csv`
- `data/A_self_per_point.csv`
- `data/A_self_per_channel.csv`
- `data/A_self_summary.csv`
- `data/A_cross_scan.csv`
- `data/A_cross_summary.csv`
- `figures/`

## Caveats

- No dark subtraction; no independent power reference in these runs.
- Monochromator slit/bandwidth/filter state are not fully logged.
- Self residual near zero does not imply A is accurate for broadband mixtures.
- NIR is not valid for a 400-800 nm scan.
