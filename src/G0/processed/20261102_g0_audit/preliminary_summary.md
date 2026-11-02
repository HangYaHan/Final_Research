# 2026-11-02 G0 preliminary note

Status: exploratory only. No response matrix A, no spectral reconstruction, no paper claims.
n = 10 valid pairs (S00003-S00012). S00001 trial and S00002 zero reference are excluded.

## HPCS metadata vs CIE integration sanity

- Maximum |Delta xy| between HPCS metadata and CIE 1931 integration: 0.0012.
- This checks parser/units, not absolute calibration.

## Same-source repeat

- S00005 vs S00006: cosine=1.0000, rel_L2=0.0064, scale_ratio=0.9905.
- Reference difference: E 0.38%, CCT 1.0, xy 0.0004.
- Shape similarity is encouraging but does not establish linearity or a usable gain model.

## Strongest correlations

| TCS feature | HPCS feature | Pearson r | Spearman rho |
|---|---|---:|---:|
| tcs_sum_per_exposure | band_500_600 | 0.986 | 1.000 |
| frac_fz | calc_y | -0.983 | -0.939 |
| frac_fz | hpcs_y | -0.983 | -0.939 |
| tcs_sum_per_exposure | hpcs_E_lx | 0.978 | 0.988 |
| frac_f7 | hpcs_CCT | -0.977 | -0.952 |
| frac_fz | centroid_nm | -0.972 | -0.915 |
| frac_f6 | hpcs_y | 0.969 | 0.988 |
| frac_f6 | calc_y | 0.969 | 0.988 |

Correlations use n=10 and are exploratory only. Do not treat them as calibration or validation.

## Limits

- One frame per sample; repeatability and noise are not estimated.
- Samples use different T/gain; nominal gain is not an effective gain calibration.
- No A matrix, no forward model, no reconstructed spectrum.
- S00009/S00010 are different sources after label correction; only S00005/S00006 is a usable repeat pair.
