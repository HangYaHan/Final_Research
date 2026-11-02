# 2026-11-02 G0 sanity summary

Scope: archived TCS3448 raw counts and HPCS-320 reference spectra.
Pairing basis: acquisition order. TCS `ms` is device uptime, not wall clock.

| sample | label | T ms | gain | TCS min | TCS max | HPCS E lx | HPCS CCT | HPCS nonzero | QC |
|---|---|---:|---|---:|---:|---:|---:|---|---|
| S00001 | TRIAL | 100.08 | x128 | 1 | 26 | missing | missing | n/a | excluded |
| S00002 | ENV | 27.80 | x512 | 2 | 35 | 0.00 | 0 | no | excluded |
| S00003 | ENV | 400.32 | x1024 | 90 | 1854 | 37.04 | 6520 | yes | ok |
| S00004 | L1 MAX | 11.12 | x64 | 192 | 1167 | 11420.58 | 4851 | yes | ok |
| S00005 | L2 MAX | 11.12 | x64 | 405 | 2009 | 19252.07 | 2931 | yes | ok |
| S00006 | L2 MAX with diff GAIN/TIME | 200.16 | x64 | 7400 | 36373 | 19326.13 | 2932 | yes | ok |
| S00007 | L3 RANDOM | 200.16 | x512 | 5458 | 52082 | 2364.35 | 6778 | yes | ok |
| S00008 | L3 MAX | 200.16 | x64 | 11644 | 53612 | 21837.57 | 6800 | yes | ok |
| S00009 | L1+L2 MAX | 200.16 | x64 | 15263 | 61709 | 28540.22 | 3319 | yes | ok |
| S00010 | L2+L3 MAX | 200.16 | x32 | 11428 | 43760 | 38407.47 | 4286 | yes | ok |
| S00011 | L1+L3 MAX | 200.16 | x32 | 8753 | 37004 | 28140.75 | 5729 | yes | ok |
| S00012 | L1+L2+L3 MAX | 200.16 | x32 | 14365 | 52452 | 42328.36 | 4284 | yes | ok |

## Warnings

- S00001 is a trial sample and has no reference; excluded.
- S00002 HPCS reference is all-zero, E=0, CCT=0; excluded.
- S00009 peak 61709 is below the firmware 98% threshold (about 64224) but above 90% fullscale; mark near_fullscale.
- Dark subtraction is approximated from 2026-10-29 runs; exact T/g dark is missing for this batch.
- Geometry is operator-confirmed, but no geometry photo is archived.
- Only S00005/S00006 is a usable same-source repeat pair; S00009/S00010 are different sources after label correction.

## Result

10 valid pairs (S00003-S00012). All TCS frames are nonzero and `sat=0`. All HPCS spectra have 401 points (380-780 nm, 1 nm).
