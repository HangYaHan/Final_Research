# G0 2026-11-02 acceptance

## C0 section 10 checklist

| item | result | evidence |
|---|---|---|
| One sample traceable to acquisition parameters, units, raw file, reference | pass | S00005: `samples.csv`, `tcs/S00005.CSV`, `hpcs/OHS-153207.csv`, `meta.yaml` |
| `meta.yaml` and `samples.csv` fields complete | partial | created in `processed/20261102_g0_audit/`; source gaps in `missing_fields.csv` |
| `qc_status` has a clear conclusion | pass | `qc.csv`; S00001/S00002 excluded, S00003-S00012 ok |
| Reference and sensor time aligned | conditional | acquisition order; no per-sample wall clock; see `timestamp_basis` |
| Metric code passes toy unit tests | pass | 9 unittest cases pass; `src/G0/scripts/metrics.py`, `src/G0/tests/test_metrics.py`; see VERIFY |
| Split table defined; test set not used for tuning | partial | `split_units.csv` defines physical-source units; G0 assigns no train/test |
| HPCS absolute values note manufacturer calibration and geometry; TCS modification recorded | partial | HPCS manufacturer calibration noted; geometry photo missing; cosine corrector parameters unknown |

## Verdict

G0 dry-run chain: **pass with documented deviations**.

Strict C0 metadata completeness: **conditional, not fully closed**.

Accepted deviations:

- Dark subtraction approximated from 2026-10-29; exact 2026-11-02 dark is missing.
- Geometry is operator-confirmed but has no photo.
- Per-sample wall clock is missing; pairing uses acquisition order.
- HPCS absolute values remain manufacturer-calibrated, not independently traceable.
- TCS cosine corrector parameters remain `unknown`.

Do not write G0 as a fully closed formal experiment. Do not use this batch for E1/E2 calibration or paper performance claims.
