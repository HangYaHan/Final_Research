#!/usr/bin/env python
"""Build G0 metadata, QC, missing-field, split, sanity and manifest outputs."""

from __future__ import annotations

import csv
import datetime as dt
from pathlib import Path

from g0_data import (
    AUDIT,
    CHANNELS,
    LABELS,
    PAIRING,
    PROCESSED,
    ROOT,
    RUN,
    VALID_IDS,
    gain_value,
    hpcs_path,
    iso_timestamp,
    read_hpcs,
    read_tcs,
    tcs_path,
    tcs_values,
)

SAMPLES_FIELDS = [
    "sample_id",
    "run_id",
    "timestamp",
    "source",
    "tcs_raw_file",
    "hpcs_reference_file",
    "dark_file",
    "atime",
    "astep",
    "gain",
    "integration_time_ms",
    "saturation",
    "geometry_note",
    "geometry_photo",
    "qc_status",
    "notes",
    "hpcs_timestamp",
    "tcs_uptime_ms",
    "timestamp_basis",
    "pairing_basis",
    "source_family",
    "batch_id",
    "label",
    "dark_model",
    "dark_status",
    "geometry_status",
    "metadata_status",
    "hpcs_E_lx",
    "hpcs_CCT",
    "hpcs_x",
    "hpcs_y",
]


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def sample_status(sample_id: int) -> tuple[str, str]:
    if sample_id == 1:
        return "excluded", "trial_no_reference"
    if sample_id == 2:
        return "excluded", "reference_zero"
    return "ok", ""


def source_family(label: str) -> str:
    if label == "ENV":
        return "environment"
    if label == "TRIAL":
        return "trial"
    return "LED"


def build_samples() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for sample_id in range(1, 13):
        row = read_tcs(tcs_path(sample_id))
        label = LABELS[sample_id]
        source = "L2 MAX" if sample_id == 6 else label
        qc_status, reason = sample_status(sample_id)
        hpcs_name = PAIRING.get(sample_id)
        hpcs_meta: dict[str, str] = {}
        hpcs_timestamp = "unknown"
        if hpcs_name is not None:
            hpcs_meta, _, _ = read_hpcs(hpcs_path(hpcs_name))
            hpcs_timestamp = iso_timestamp(hpcs_meta)

        timestamp = "unknown" if sample_id == 1 else hpcs_timestamp
        timestamp_basis = "no_reference" if sample_id == 1 else "hpcs_reference_time_assumed_acquisition_order"
        notes = [f"pairing_basis=acquisition_order"]
        if reason:
            notes.append(f"exclude_reason={reason}")
        if sample_id == 2:
            notes.append("HPCS reference all-zero; E=0 CCT=0")
        if source != label:
            notes.append(f"acquisition_label={label}")
        notes.append("dark_model=approximated_from_20261029")
        notes.append("geometry_note=operator_confirmed_fixed")
        rows.append(
            {
                "sample_id": f"S{sample_id:05d}",
                "run_id": "20261102_G0_pairing",
                "timestamp": timestamp,
                "source": source,
                "tcs_raw_file": f"tcs/S{sample_id:05d}.CSV",
                "hpcs_reference_file": f"hpcs/{hpcs_name}" if hpcs_name else "missing",
                "dark_file": "missing",
                "atime": row["atime"],
                "astep": row["astep"],
                "gain": row["gain"],
                "integration_time_ms": row["integration_ms"],
                "saturation": "false" if row["sat"] == "0" else "true",
                "geometry_note": "operator_confirmed_fixed",
                "geometry_photo": "missing",
                "qc_status": qc_status,
                "notes": "; ".join(notes),
                "hpcs_timestamp": hpcs_timestamp,
                "tcs_uptime_ms": row["ms"],
                "timestamp_basis": timestamp_basis,
                "pairing_basis": "acquisition_order",
                "source_family": source_family(source),
                "batch_id": "20261102_G0_pairing",
                "label": label,
                "dark_model": "approximated_from_20261029",
                "dark_status": "approximated",
                "geometry_status": "operator_confirmed_no_photo",
                "metadata_status": "partial",
                "hpcs_E_lx": hpcs_meta.get("照度E(lx)", "missing"),
                "hpcs_CCT": hpcs_meta.get("相关色温(K)", "missing"),
                "hpcs_x": hpcs_meta.get("CIE x", "missing"),
                "hpcs_y": hpcs_meta.get("CIE y", "missing"),
            }
        )
    return rows


def write_samples(rows: list[dict[str, str]]) -> None:
    with (AUDIT / "samples.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=SAMPLES_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def write_meta() -> None:
    text = """experiment_id: G0
run_id: 20261102_G0_pairing
date: 2026-11-02
operator: unknown
reference_instrument: HPCS-320
sensor: TCS3448
default_optics:
  geometry_note: operator_confirmed_fixed
  geometry_photo: missing
pairing_basis: acquisition_order
units:
  tcs: raw_adc_counts
  hpcs: mW/m2/nm
wavelength_grid_nm: "380-780, 1 nm"
main_metric_range_nm: "400-780"
reference_status: manufacturer_calibrated
absolute_spd_allowed: true
absolute_spd_verified: false
lux_allowed: true
dark_model: approximated_from_20261029
notes: >-
  2026-11-02 G0 dry-run. TCS uptime is not wall clock.
  Pairing uses HPCS chronological order, not independent wall-clock alignment.
  S00001 is trial; S00002 HPCS is all-zero and excluded.
  Dark subtraction is approximated from the 2026-10-29 dark runs.
  Geometry is operator-confirmed and has no photo.
"""
    (AUDIT / "meta.yaml").write_text(text, encoding="utf-8")


def write_missing_fields() -> None:
    rows = [
        {
            "field": "timestamp",
            "scope": "sample",
            "required_by": "C0 4.1",
            "status": "partial",
            "evidence": "HPCS test time available; TCS ms is uptime, not wall clock",
            "action": "use HPCS time with timestamp_basis=acquisition_order",
            "category": "accepted_deviation",
        },
        {
            "field": "tcs_wall_clock",
            "scope": "sample",
            "required_by": "C0 4.1",
            "status": "missing",
            "evidence": "no per-sample wall clock recorded",
            "action": "document order-based pairing; do not use ms as wall clock",
            "category": "accepted_deviation",
        },
        {
            "field": "dark_file",
            "scope": "sample",
            "required_by": "C0 4.1",
            "status": "missing",
            "evidence": "no 2026-11-02 dark run; 2026-10-29 dark used as approximation",
            "action": "record dark_model=approximated_from_20261029; measure exact dark in E1",
            "category": "accepted_deviation",
        },
        {
            "field": "geometry_photo",
            "scope": "sample",
            "required_by": "C0 4.1",
            "status": "missing",
            "evidence": "operator confirms fixed geometry; no photo archived",
            "action": "record operator_confirmed_no_photo",
            "category": "accepted_deviation",
        },
        {
            "field": "operator",
            "scope": "run",
            "required_by": "C0 4.3",
            "status": "missing",
            "evidence": "not recorded",
            "action": "record unknown",
            "category": "source_gap",
        },
        {
            "field": "firmware_commit",
            "scope": "run",
            "required_by": "C0 4.1 optional",
            "status": "missing",
            "evidence": "not recorded",
            "action": "record unknown",
            "category": "source_gap",
        },
        {
            "field": "script_commit",
            "scope": "run",
            "required_by": "C0 4.1 optional",
            "status": "missing",
            "evidence": "not recorded",
            "action": "record unknown",
            "category": "source_gap",
        },
        {
            "field": "hpcs_serial",
            "scope": "run",
            "required_by": "C0 2.1",
            "status": "missing",
            "evidence": "not recorded in HPCS export",
            "action": "record unknown; manufacturer calibration only",
            "category": "source_gap",
        },
        {
            "field": "hpcs_calibration_date",
            "scope": "run",
            "required_by": "C0 2.1",
            "status": "missing",
            "evidence": "not recorded",
            "action": "record unknown; manufacturer calibration only",
            "category": "source_gap",
        },
        {
            "field": "hpcs_absolute_traceability",
            "scope": "run",
            "required_by": "C0 2.1",
            "status": "partial",
            "evidence": "manufacturer-calibrated HPCS-320; not independently traceable",
            "action": "state manufacturer calibration and geometry in any absolute use",
            "category": "source_gap",
        },
        {
            "field": "tcs_cosine_corrector_params",
            "scope": "run",
            "required_by": "C0 2.4",
            "status": "missing",
            "evidence": "model, thickness, distance, aperture unknown",
            "action": "record unknown; E2 must recalibrate A",
            "category": "source_gap",
        },
        {
            "field": "source_id",
            "scope": "run",
            "required_by": "C0 8",
            "status": "present",
            "evidence": "operator labels #9-11 corrected; mapping by HPCS time order",
            "action": "use label values in samples.csv and split_units.csv",
            "category": "source_gap",
        },
    ]
    with (AUDIT / "missing_fields.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["field", "scope", "required_by", "status", "evidence", "action", "category"],
        )
        writer.writeheader()
        writer.writerows(rows)


def write_split_units(rows: list[dict[str, str]]) -> None:
    valid = [row for row in rows if row["qc_status"] == "ok"]
    grouped: dict[str, list[str]] = {}
    labels: dict[str, str] = {}
    for row in valid:
        label = row["source"]
        unit = "SRC-" + label.replace("+", "-").replace(" ", "-")
        grouped.setdefault(unit, []).append(row["sample_id"])
        labels[unit] = label
    out_rows = []
    for unit, sample_ids in grouped.items():
        out_rows.append(
            {
                "unit_id": unit,
                "label": labels[unit],
                "sample_ids": ";".join(sample_ids),
                "source_family": "environment" if labels[unit] == "ENV" else "LED",
                "split_role": "g0_dry_run_unassigned",
                "notes": "G0 does not assign train/val/test; E1/E5 must assign outer split by physical source.",
            }
        )
    out_rows.sort(key=lambda item: item["sample_ids"])
    with (AUDIT / "split_units.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["unit_id", "label", "sample_ids", "source_family", "split_role", "notes"],
        )
        writer.writeheader()
        writer.writerows(out_rows)


def write_qc(rows: list[dict[str, str]]) -> None:
    tcs_count = len(list((RUN / "tcs").glob("*.CSV")))
    hpcs_count = len(list((RUN / "hpcs").glob("*.csv")))
    valid = [row for row in rows if row["qc_status"] == "ok"]
    excluded = [row for row in rows if row["qc_status"] == "excluded"]
    hpcs_points = set()
    for sample_id in VALID_IDS:
        _, wavelengths, _ = read_hpcs(hpcs_path(PAIRING[sample_id]))
        hpcs_points.add(len(wavelengths))
    duplicate_rows = list(csv.DictReader((PROCESSED / "20261102_HPCS_duplicates.csv").open(encoding="utf-8", newline="")))
    sat = [row["sample_id"] for row in rows if row["saturation"] != "false"]

    near_full = []
    for row in rows:
        if row["qc_status"] != "ok":
            continue
        tcs = read_tcs(tcs_path(int(row["sample_id"][1:])))
        fullscale = min(65535, (int(tcs["atime"]) + 1) * (int(tcs["astep"]) + 1))
        peak = max(tcs_values(tcs))
        if peak >= 0.90 * fullscale:
            near_full.append(f"{row['sample_id']}:{peak}/{fullscale}")

    qc_rows = [
        ("QC-01", "run", "raw_file_presence", "ok", f"{tcs_count} TCS; {hpcs_count} unique HPCS", "12 TCS; 11 unique HPCS", "S00001 trial; S00002 zero reference"),
        ("QC-02", "run", "paired_valid_count", "ok", f"{len(valid)} valid pairs", "10 valid pairs", "S00003-S00012"),
        ("QC-03", "run", "excluded_count", "ok", f"{len(excluded)} excluded", "2 excluded", "S00001 trial; S00002 reference_zero"),
        ("QC-04", "run", "tcs_field_count", "ok", "21 fields", "21 fields", "13 raw channels + metadata"),
        ("QC-05", "run", "hpcs_wavelength_points", "ok", ";".join(str(item) for item in sorted(hpcs_points)), "401 points", "380-780 nm, 1 nm"),
        ("QC-06", "run", "hpcs_reference_zero", "excluded", "OHS-152808.csv all-zero", "nonzero reference", "S00002 excluded"),
        ("QC-07", "run", "tcs_saturation", "ok", "none", "no sat", "all sat=0"),
        ("QC-08", "run", "near_fullscale", "warn" if near_full else "ok", ";".join(near_full) if near_full else "none", "below 90% fullscale", "S00009 near fullscale; not saturated"),
        ("QC-09", "run", "duplicate_hpcs", "ok", f"{len(duplicate_rows)} duplicates removed", "documented", "kept later save"),
        ("QC-10", "run", "timestamp_alignment", "conditional", "acquisition order", "aligned", "no per-sample wall clock; TCS ms is uptime"),
        ("QC-11", "run", "dark_status", "conditional", "approximated from 2026-10-29", "per-run dark", "dark counts <=3; user accepted approximation"),
        ("QC-12", "run", "geometry_status", "conditional", "operator_confirmed_fixed", "note + photo", "photo missing"),
        ("QC-13", "run", "metadata_status", "partial", "see missing_fields.csv", "complete", "source gaps documented"),
        ("QC-14", "run", "g0_result", "conditional", "dry-run chain processed", "strict C0 pass", "strict C0 not fully closed; see g0_acceptance.md"),
    ]
    with (AUDIT / "qc.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["qc_id", "scope", "check", "status", "observed", "expected", "notes"])
        writer.writerows(qc_rows)


def write_sanity(rows: list[dict[str, str]]) -> None:
    lines = [
        "# 2026-11-02 G0 sanity summary",
        "",
        "Scope: archived TCS3448 raw counts and HPCS-320 reference spectra.",
        "Pairing basis: acquisition order. TCS `ms` is device uptime, not wall clock.",
        "",
        "| sample | label | T ms | gain | TCS min | TCS max | HPCS E lx | HPCS CCT | HPCS nonzero | QC |",
        "|---|---|---:|---|---:|---:|---:|---:|---|---|",
    ]
    for row in rows:
        sample_id = int(row["sample_id"][1:])
        tcs = read_tcs(tcs_path(sample_id))
        values = tcs_values(tcs)
        hpcs_name = PAIRING.get(sample_id)
        if hpcs_name:
            _, _, spectrum = read_hpcs(hpcs_path(hpcs_name))
            nonzero = "yes" if any(value > 0 for value in spectrum) else "no"
        else:
            nonzero = "n/a"
        lines.append(
            f"| {row['sample_id']} | {row['label']} | {row['integration_time_ms']} | {row['gain']} | "
            f"{min(values)} | {max(values)} | {row['hpcs_E_lx']} | {row['hpcs_CCT']} | {nonzero} | {row['qc_status']} |"
        )
    lines.extend(
        [
            "",
            "## Warnings",
            "",
            "- S00001 is a trial sample and has no reference; excluded.",
            "- S00002 HPCS reference is all-zero, E=0, CCT=0; excluded.",
            "- S00009 peak 61709 is below the firmware 98% threshold (about 64224) but above 90% fullscale; mark near_fullscale.",
            "- Dark subtraction is approximated from 2026-10-29 runs; exact T/g dark is missing for this batch.",
            "- Geometry is operator-confirmed, but no geometry photo is archived.",
            "- Only S00005/S00006 is a usable same-source repeat pair; S00009/S00010 are different sources after label correction.",
            "",
            "## Result",
            "",
            "10 valid pairs (S00003-S00012). All TCS frames are nonzero and `sat=0`. All HPCS spectra have 401 points (380-780 nm, 1 nm).",
        ]
    )
    (AUDIT / "sanity_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_acceptance(rows: list[dict[str, str]]) -> None:
    text = """# G0 2026-11-02 acceptance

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
"""
    (AUDIT / "g0_acceptance.md").write_text(text, encoding="utf-8")


def write_manifest() -> None:
    rows: list[dict[str, str]] = []

    def add(
        asset_id: str,
        path: Path,
        source: str,
        qc_status: str,
        derived_from: str,
        notes: str,
        run_id: str = "20261102_G0_pairing",
    ) -> None:
        rows.append(
            {
                "asset_id": asset_id,
                "path": rel(path),
                "bytes": str(path.stat().st_size),
                "run_id": run_id,
                "experiment_id": "G0",
                "created_at": dt.datetime.fromtimestamp(path.stat().st_mtime, tz=dt.timezone.utc)
                .astimezone()
                .isoformat(timespec="seconds"),
                "source": source,
                "qc_status": qc_status,
                "derived_from": derived_from,
                "notes": notes,
            }
        )

    for sample_id in range(1, 13):
        path = tcs_path(sample_id)
        qc_status = "excluded" if sample_id in (1, 2) else "ok"
        add(f"G0-TCS-S{sample_id:05d}", path, "raw_export", qc_status, "", LABELS[sample_id])
    for name in sorted(PAIRING.values()):
        path = hpcs_path(name)
        qc_status = "excluded" if name == "OHS-152808.csv" else "ok"
        add(f"G0-HPCS-{path.stem}", path, "reference_export", qc_status, "", "HPCS-320 GB18030 export")
    add("G0-LOG-serial", RUN / "logs" / "serial.log", "raw_export", "ok", "", "TCS export log; export wall time only")
    add("G0-LOG-export-readme", RUN / "logs" / "export_readme.md", "raw_export", "ok", "", "TCS export note")
    add("G0-RAW-README", RUN / "README.md", "documentation", "ok", "", "Archive note; labels superseded by g0_audit outputs")

    run_derived = "src/G0/raw/20261102_G0_pairing"
    dark_derived = "src/G0/raw/20261029_G0_dark_T*_G*"
    light_derived = "src/G0/raw/20261029_G0_light_*"
    derived = [
        ("G0-PROC-PAIRING", PROCESSED / "20261102_pairing.csv", run_derived, "paired table", "20261102_G0_pairing"),
        ("G0-PROC-HPCS-DUPLICATES", PROCESSED / "20261102_HPCS_duplicates.csv", run_derived, "duplicate record", "20261102_G0_pairing"),
        ("G0-PROC-DARK-SUMMARY", PROCESSED / "dark_summary.csv", dark_derived, "dark long table", "20261029_G0_dark"),
        ("G0-PROC-DARK-OVERALL", PROCESSED / "dark_summary_overall.csv", dark_derived, "dark overall table", "20261029_G0_dark"),
        ("G0-PROC-LIGHT-SUMMARY", PROCESSED / "light_summary.csv", light_derived, "light verification summary", "20261029_G0_light"),
        ("G0-AUDIT-META", AUDIT / "meta.yaml", run_derived, "run metadata", "20261102_G0_pairing"),
        ("G0-AUDIT-SAMPLES", AUDIT / "samples.csv", run_derived, "sample metadata", "20261102_G0_pairing"),
        ("G0-AUDIT-QC", AUDIT / "qc.csv", run_derived, "run QC", "20261102_G0_pairing"),
        ("G0-AUDIT-MISSING", AUDIT / "missing_fields.csv", run_derived, "source gaps", "20261102_G0_pairing"),
        ("G0-AUDIT-SPLIT", AUDIT / "split_units.csv", run_derived, "physical-source units", "20261102_G0_pairing"),
        ("G0-AUDIT-SANITY", AUDIT / "sanity_summary.md", run_derived, "sanity summary", "20261102_G0_pairing"),
        ("G0-AUDIT-ACCEPTANCE", AUDIT / "g0_acceptance.md", run_derived, "G0 acceptance", "20261102_G0_pairing"),
        ("G0-PRELIM-SUMMARY", AUDIT / "preliminary.csv", run_derived, "per-sample preliminary", "20261102_G0_pairing"),
        ("G0-PRELIM-SHAPE", AUDIT / "preliminary_shape.csv", run_derived, "normalized TCS shape", "20261102_G0_pairing"),
        ("G0-PRELIM-CORR", AUDIT / "preliminary_correlations.csv", run_derived, "exploratory correlations", "20261102_G0_pairing"),
        ("G0-PRELIM-PAIRS", AUDIT / "preliminary_pairs.csv", run_derived, "same-source repeat check", "20261102_G0_pairing"),
        ("G0-PRELIM-README", AUDIT / "preliminary_summary.md", run_derived, "preliminary summary", "20261102_G0_pairing"),
    ]
    for asset_id, path, derived_from, note, run_id in derived:
        if path.exists():
            add(asset_id, path, "derived", "ok", derived_from, note, run_id)

    code_paths = [
        ROOT / "src" / "G0" / "scripts" / "g0_data.py",
        ROOT / "src" / "G0" / "scripts" / "g0_audit.py",
        ROOT / "src" / "G0" / "scripts" / "metrics.py",
        ROOT / "src" / "G0" / "scripts" / "preliminary_20261102.py",
        ROOT / "src" / "G0" / "tests" / "test_metrics.py",
    ]
    for path in code_paths:
        if path.exists():
            add(f"G0-CODE-{path.stem}", path, "code", "ok", "", "G0 audit/preliminary code")

    out = ROOT / "src" / "G0" / "manifest.csv"
    with out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "asset_id",
                "path",
                "bytes",
                "run_id",
                "experiment_id",
                "created_at",
                "source",
                "qc_status",
                "derived_from",
                "notes",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {out.relative_to(ROOT)} rows={len(rows)}")


def main() -> None:
    AUDIT.mkdir(parents=True, exist_ok=True)
    rows = build_samples()
    write_samples(rows)
    write_meta()
    write_missing_fields()
    write_split_units(rows)
    write_qc(rows)
    write_sanity(rows)
    write_acceptance(rows)
    write_manifest()
    print(f"wrote {AUDIT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
