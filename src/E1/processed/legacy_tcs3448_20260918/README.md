# Legacy TCS3448 response with new power meter

Status: legacy/preliminary. Not the current response matrix A.

## Sources

- Old scan: `D:\Code\TCS3448\data\20260918-133220\MONO.CSV`
- Old comparison: `D:\Code\TCS3448\data\20260918-133220\absolute_response.csv`
- New power: `D:\Code\Final_Research\unarchived\200W钨灯单色光功率测量_400-1100nm.xlsx`（2026-11-10 删除；等待严格重测，派生结果仅为 legacy）

## Processing

- Old MONO: 266 rows; skip first 5 debug rows; 261 scan points, 380-900 nm, step 2 nm, gain x2048.
- New power: 400-1100 nm, step 10 nm, mW; interpolated to the 2 nm scan grid.
- Response: `R_i(lambda) = raw_i(lambda) / P_new(lambda)` at gain x2048. Integration time is not recorded in the archived scan, so this is not an absolute sensitivity in physical units.
- Comparison uses per-channel peak normalization; absolute scale between old relative P and new mW is not comparable.

## Files

- `power_new_400-1100.csv`
- `response_new_power_400-900_step2.csv`
- `response_new_power_400-900_step10.csv`
- `response_new_power_400-900_step2_norm.csv`
- `response_old_vs_new_400-900_long.csv`
- `response_summary.csv`
- `response_norm_new.png`
- `response_old_vs_new.png`
- `power_old_vs_new.png`

## Summary

- Old vs new power shape, 400-900 nm: correlation 0.833, rms(log) 0.835.
- The two power tables differ strongly; response differences here must not be read as a new sensor mismatch.

| channel | new peak nm | old peak nm | shift nm | shape corr | rms(log) >0.01 |
|---|---:|---:|---:|---:|---:|
| f1 | 404 | 400 | +4 | 0.974 | 0.805 |
| f2 | 426 | 428 | -2 | 0.995 | 0.733 |
| fz | 454 | 440 | +14 | 0.914 | 0.779 |
| f3 | 476 | 470 | +6 | 0.971 | 0.594 |
| f4 | 518 | 518 | +0 | 0.984 | 0.878 |
| fy | 562 | 570 | -8 | 0.968 | 0.859 |
| f5 | 548 | 548 | +0 | 0.981 | 0.872 |
| fxl | 602 | 608 | -6 | 0.983 | 0.810 |
| f6 | 640 | 642 | -2 | 0.995 | 0.774 |
| f7 | 690 | 400 | +290 | 0.961 | 0.548 |
| f8 | 744 | 768 | -24 | 0.985 | 0.511 |
| nir | 860 | 860 | +0 | 0.991 | 0.315 |
| vis | 732 | 400 | +332 | 0.704 | 0.702 |

`rms(log)` uses 400-900 nm and only points where both normalized curves are >0.01.

## Caveats

- Old scan has no per-wavelength repeats and no per-setting dark frame.
- Old power and new power were measured at different times and geometries.
- The current TCS3448 has a cosine corrector with unknown parameters; E2 must recalibrate A.
- Do not use this output as current A, for Lux, or for paper performance claims.
