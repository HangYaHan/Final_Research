# TCS3448 gain linearity check, S00013-S00021

Status: preliminary; same T, fixed source, no AGC. This is not a formal E1 conclusion.

## Data

- Samples: S00013-S00021, device `storage_scan`, COM4.
- Integration: T=100.08 ms, astep=999.
- Gains: x1, x2, x4, x8, x16, x32, x64; x1 and x8 have two samples.
- All samples `sat=0`; max count at x64 is below fullscale 36000.
- Dark is not measured for these settings; no dark subtraction, assume negligible relative to counts above x8.

## Method

- Use mean counts per gain; duplicate x1/x8 samples averaged.
- Primary fit uses x8, x16, x32, x64 because x1/x2 counts are quantization-limited on short-wave channels.
- Ideal: `counts / gain` constant; log-log slope 1; adjacent gain ratio 1.

## Result

- Raw x8-x64 median linearity error: 68.5%; worst channel: f1 (584.0%).
- This x8-x64 number is **not a valid gain-law result**, because the response shape changed at x32/x64.
- x1 and x8 duplicates are stable (CV below about 2.3%), so the source was stable at least through x8.
- x16, x32, x64 each have one sample; no repeat at those gains yet.

### Source-shape check

| gain | sum counts | shape cosine vs x8 | source stable |
|---|---:|---:|---|
| x1 | 790 | 0.999984 | yes |
| x2 | 1571 | 0.999995 | yes |
| x4 | 3146 | 0.999997 | yes |
| x8 | 6148 | 1.000000 | yes |
| x16 | 12501 | 0.999894 | yes |
| x32 | 30273 | 0.994342 | no |
| x64 | 67380 | 0.987973 | no |

x1-x16 have shape cosine >0.9998. x32 is 0.9943 and x64 is 0.9880: short-wave fractions rise and FY/FXL/VIS fall. This can be source drift or channel-dependent gain; this batch cannot separate them.

| channel | log-log slope | max/min x8-64 | error % | x8->x16 | x16->x32 | x32->x64 | x8 counts | low signal |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| f1 | 2.007 | 6.840 | 584.0 | 1.410 | 3.349 | 1.449 | 30 | yes |
| f2 | 1.586 | 3.062 | 206.2 | 1.140 | 2.025 | 1.326 | 78 | yes |
| fz | 1.271 | 1.685 | 68.5 | 1.050 | 1.367 | 1.175 | 222 | no |
| f3 | 1.371 | 2.041 | 104.1 | 1.080 | 1.540 | 1.227 | 199 | no |
| f4 | 1.164 | 1.371 | 37.1 | 1.011 | 1.214 | 1.116 | 450 | no |
| fy | 1.085 | 1.176 | 17.6 | 1.001 | 1.105 | 1.063 | 1021 | no |
| f5 | 1.306 | 1.797 | 79.7 | 1.046 | 1.436 | 1.196 | 217 | no |
| fxl | 1.080 | 1.167 | 16.7 | 1.001 | 1.100 | 1.060 | 1170 | no |
| f6 | 1.062 | 1.129 | 12.9 | 0.997 | 1.078 | 1.047 | 1068 | no |
| f7 | 1.164 | 1.371 | 37.1 | 1.019 | 1.211 | 1.112 | 485 | no |
| f8 | 1.800 | 4.609 | 360.9 | 1.259 | 2.618 | 1.398 | 54 | yes |
| nir | 1.652 | 3.467 | 246.7 | 1.168 | 2.200 | 1.349 | 68 | yes |
| vis | 1.081 | 1.167 | 16.7 | 1.002 | 1.101 | 1.058 | 1084 | no |

## Interpretation

- x1-x8 and x8-x16 are consistent: broadband x8->x16 ratios are 1.00-1.01.
- x32/x64 shapes are bluer and FY/FXL/VIS fractions fall; this is not a valid single-gain point.
- Do not quote the x8-x64 percentages as sensor gain nonlinearity. Source drift and channel-dependent gain are confounded.
- F1, F2, F8, NIR are low-signal at x8; their large percentages are partly quantization/noise and should not be quoted as sensor nonlinearity.
- Repeat x8/x16 with source monitor, then extend to x32/x64 only after the source shape is stable.
- Dark subtraction and per-setting repeats are still required before a formal E1 claim.

## Files

- `samples.csv`
- `gain_means_long.csv`
- `gain_linearity_summary.csv`
- `gain_linearity.png`
