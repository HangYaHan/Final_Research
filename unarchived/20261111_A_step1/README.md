# Step 1-2: 400-800 nm power curve, response matrix, and power-calibration comparison

Status: exploratory. Relative scale only; no absolute SPD claim.

## Assumptions

- TCS scan order: S00001=400 nm, S00081=800 nm, step 5 nm.
- Strict linearity assumed; dark set to 0; nominal T*g used.
- R = counts / (T * g * P); A = R * dlambda, dlambda = 5 nm.
- A keeps the cross-channel scale; R_response is raw; R_shape is row-normalized for shape only.
- Uncorrected response: R_uncorrected = R * P = counts / (T * g); it still contains the source spectrum.

## Files

- `data/power_400-800_step5.csv`
- `data/A_shape_400-800_step5.csv`
- `data/R_response_400-800_step5.csv`
- `data/R_shape_400-800_step5.csv` (power-corrected, row-normalized, row peak = 1)
- `data/R_uncorrected_response_400-800_step5.csv`
- `data/R_uncorrected_shape_400-800_step5.csv` (row-normalized, row peak = 1)
- `data/power_correction_effect.csv`
- `figures/fig_power_400-800.png`
- `figures/fig_transmission_matrix_A.png`
- `figures/fig_transmission_curves.png`
- `figures/fig_power_correction_comparison.png`

## Power-calibration effect

- `fig_power_correction_comparison.png`: grey dashed = without power calibration,
  colored = with power calibration; both row-normalized.
- Most channels keep their shape: correlation 0.966-0.999, peak shift 0 or -5 nm.
- Largest change: `vis`, peak 640 -> 695 nm, correlation 0.979, rms 0.091.
- The correction is multiplicative and common to all channels, so it mostly changes
  relative amplitude across wavelength; it does not fix the 475/790 segment jumps.

## Caveats

- 400-470 nm and 790-800 nm are marked suspect: the two auto-exposure segments
  do not stitch to the 475-785 nm segment by a single scale factor.
- Grid is 5 nm; this is not a 1 nm resolution claim.
- No repeats; no measurement-noise estimate.
- Do not use this A as a final paper result before the suspect segments are resolved.
