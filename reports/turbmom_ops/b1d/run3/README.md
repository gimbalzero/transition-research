# Scored run 3: version 1 of our rule (principle-c1) on the wall flows (2026-12-22)

**Published once, 2026-12-22, 18:44 UTC. Quote [page.md](page.md); its tables are [scores.md](scores.md), unchanged.** Audit: pending. Rules: [launch3.md](../launch3.md). Incomplete until
free shear is run with the same files. The final check (injection/suction) is not run.

- First attempt fec9d1a02b96 (95d9e7f): complete, unusable, never scored (eight rows without a record, a tool fault). Repeat 5330a693f545 (19a3702): 83 of 83 parts,
  18:39 to 18:42 UTC, no failed part, no machine fault. Of the 112 rows, 104 are in both runs and **bit-identical**; eight have no earlier value.
- Two rows were held and ruled "unconverged" [blind](../../judge/b1d_v1_held_rows.md), and the ruling was committed (3cfe973) before any value was read. The judge showed off the rows
  that the correction test can give no number on a good state (its linear solve stops). The rows stay as ruled for version 1.
- `SHA256SUMS` was made in the run directory before the ruling (`m1/` there is this directory here; `answers*` and `adapter.txt` are the versions before the ruling).

## Beside the score (from the frozen scorer on the three answer files; 110 wall rows)

| | Version 1 | S-A | k-omega 2006 | SST |
|---|---|---|---|---|
| Version 1's 45 calibration rows | 18 | 6 | 13 | 4 |
| The other 65 | 11 | 20 | 12 | 14 |
| Smooth pipes, channels, annuli (35) | 21 | 16 | 19 | 6 |
| Moving walls (22) | 5 | 1 | 3 | 8 |
| Rotation and curvature (27) | 0 | 0 | 0 | 0 |
| Rough walls (13) | cannot run | 6 | 3 | 3 |
| Supersonic (7) | 2 | 2 | 0 | 0 |
| Sink flow (6) | 1 | 1 | 0 | 1 |

Version 1's lead in total comes from the rows used to make it. On the other 65 it is behind S-A and SST and level with k-omega 2006.
