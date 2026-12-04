# E2 A check: 78 pairs

Status: exploratory. Relative forward consistency only; no absolute SPD claim.

## Inputs

- 78 pairs: G0 10 + E4 68.
- A variants: 20261117 R1, R2, R3, 10 nm grid.
- Common grid: 400-780 nm, 10 nm.
- TCS: raw/(gain*T_ms), no dark subtraction.
- HPCS: per-sample peak-normalized.

## Method

- For each sample: s = argmin ||s*A*x - y||; yhat = s*A*x.
- Primary metric excludes NIR; all-13 and NIR are reported separately.
- No per-channel scale fitting.
- A is not power-normalized according to 20261117 meta; absolute scale is not interpreted.

## Outputs

- `data/pairs_78.csv`
- `data/A_check_per_sample.csv`
- `data/A_check_per_channel.csv`
- `data/A_check_per_batch.csv`
- `data/A_check_by_label.csv`
- `data/A_variants_summary.csv`
- `data/A_check_null_shuffle.csv`
- `data/A_check_null_summary.csv`
- `figures/`

## Results

```text
a_variant  n  rel_l2_no_nir_median  rel_l2_no_nir_mean  cosine_no_nir_median  sam_no_nir_median  rel_l2_all13_median  rel_l2_trunc475_median
       R1 78              0.233114            0.325169              0.972449          13.480478             0.244126                0.331841
       R2 78              0.233139            0.325171              0.972443          13.481940             0.244073                0.331645
       R3 78              0.231291            0.329103              0.972866          13.373353             0.240996                0.328676
```

R1 by batch:

```text
a_variant     dataset     batch  n  rel_l2_no_nir_median  rel_l2_no_nir_mean  cosine_no_nir_median  sam_no_nir_median  rel_l2_all13_median
       R1 E4_20261104 batch1_31 31              0.253194            0.339285              0.967415          14.666616             0.253122
       R1 E4_20261104 batch2_23 23              0.208373            0.279154              0.978049          12.027046             0.221759
       R1 E4_20261104 batch3_14 14              0.529105            0.488695              0.848429          31.948836             0.529075
       R1 G0_20261102        G0 10              0.182452            0.158307              0.983124          10.513576             0.198663
```

Null shuffle:

```text
a_variant  permutations  rel_l2_no_nir_median_mean  rel_l2_no_nir_median_min  rel_l2_no_nir_median_max
       R1           100                   0.341838                  0.287161                  0.392237
       R2           100                   0.341818                  0.286892                  0.392251
       R3           100                   0.337753                  0.278161                  0.380414
```

## Caveats

- G0 and E4 are not independent identically distributed sets.
- E4 batch3 is anomalous in this run (R1 median rel-L2 0.5291, worse than the shuffled null median 0.3418); check pairing, source, and geometry before interpreting.
- E4 pairing is by file order; physical source labels and wall clock are missing.
- G0 labels are descriptive only; no physical source split.
- NIR is not valid for a 400-800 nm monochromator scan.
- 400-470 nm and 790-800 nm were suspect in earlier A work; this run uses 400-780.
- Do not use these numbers as formal G2 or paper accuracy claims.
