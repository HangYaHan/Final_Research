# Random 18 Gaussian LOO198 PCA+MLP examples

- Model: Gaussian-target LOO198 PCA+MLP, 5 seeds.
- Random seed: 20261125.
- Samples: 18; figures 1 and 2 contain 9 each.
- Composition: {'E4_20261104': 9, 'SUN_20261120': 2, 'NEW_20261125': 7}.
- LOO predictions come from different per-fold models, not one deployed model.

## Legend

- Black thin line: raw HPCS reference.
- Gray line: Gaussian-smoothed HPCS target; primary truth.
- Blue thick line: 5-seed mean Gaussian-target prediction.
- Light blue band: min-max range of the 5 seeds.

## Metrics

- `env rel-L2`: prediction vs Gaussian HPCS; primary.
- `raw`: prediction vs raw HPCS; detail loss only.
- `Lux`, `CCT`: HPCS metadata; not model inputs.

## Caveats

- NEW119 is same-source/session; LOO is optimistic for NEW119.
- Random split is not involved here; this is LOO198.
- No absolute SPD, Lux or CCT claim.
