# 60/40 repeat 14: PCA+MLP model export

Status: illustrative best-repeat model. Relative shape only.

## Selection

- Method: PCA+MLP.
- Ratio: 60/40 train/test.
- Repeat: `14` (0-based; 15th of 20).
- Split seed: `20321139`.
- This repeat has the lowest test median rel-L2 among the 20 repeats; it is optimistic, not an unbiased estimate.

## Split

- Train: 118.
- Test: 80.
- Test composition: {'E4_20261104': 28, 'SUN_20261120': 4, 'NEW_20261125': 48}.

## Model

- Sensor input: `raw / (gain * integration_ms)`, 13 channels.
- Target: HPCS peak-normalized, 400-780 nm, 1 nm.
- PCA: K=8.
- MLP: 13 -> 32 -> 16 -> 8, ReLU, alpha=0.01.
- Seeds: [20261125, 20261126, 20261127, 20261128, 20261129].

## Test metrics

| group | n | rel-L2 mean | rel-L2 median | rel-L2 std | SAM mean |
|---|---:|---:|---:|---:|---:|
| overall | 80 | 0.1855 | 0.0590 | 0.2197 | - |
| NEW119 | 48 | 0.0480 | 0.0319 | 0.0453 | 2.22 |
| E4 | 28 | 0.4207 | 0.3778 | 0.2141 | 16.50 |
| SUN | 4 | 0.1893 | 0.2102 | 0.0737 | 8.97 |

## Examples

| group | selection | pair_id | rel-L2 mean | seed std | Lux | CCT |
|---|---|---|---:|---:|---:|---:|
| NEW119 | best | NEW_20261125:new119:00093 | 0.0102 | 0.0060 | 3662.50 | 6554 |
| NEW119 | median | NEW_20261125:new119:00061 | 0.0266 | 0.0076 | 2540.43 | 6440 |
| NEW119 | worst | NEW_20261125:new119:00009 | 0.2460 | 0.0111 | 36407.35 | 4794 |
| E4 | best | E4_20261104:batch2_23:00016 | 0.0629 | 0.0411 | 30834.13 | 5519 |
| E4 | median | E4_20261104:batch2_23:00008 | 0.3463 | 0.1121 | 26243.63 | 6750 |
| E4 | worst | E4_20261104:batch1_31:00027 | 0.9458 | 0.0327 | 1811.39 | 7644 |
| SUN | best | SUN_20261120:sunlight_11:00004 | 0.0741 | 0.0182 | 3747.25 | 4735 |
| SUN | median | SUN_20261120:sunlight_11:00008 | 0.2469 | 0.0090 | 544.51 | 4857 |
| SUN | worst | SUN_20261120:sunlight_11:00007 | 0.2614 | 0.0084 | 408.83 | 4986 |

## Validation

- Split match: True.
- Test samples: 80.
- Train samples: 118.
- Non-finite predictions: 0.
- Zero prediction samples: 0.
- Recomputed test median: 0.0590.
- Existing repeat-14 reference median: 0.0589.
- Reloaded `.npz` vs saved prediction: max abs difference `2.07e-12` (381 points).

## Caveats

- This is the best repeat by test performance; selection bias applies.
- 119 NEW119 samples are same-source; random split is in-domain.
- No absolute SPD, Lux or CCT claim.
- This is not a cross-source generalization result.
- No commit.
