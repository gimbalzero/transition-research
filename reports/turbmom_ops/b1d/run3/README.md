# Scored run 3: version 1 of our rule (principle-c1) on the wall flows (2026-12-22)

**Whole score, with free shear: [run_v1_free](../run_v1_free/README.md), 30 of 115.**

**Published once, 2026-12-22, 18:44 UTC. Quote [page.md](page.md); its tables are [scores.md](scores.md), unchanged.** [Audit](../../judge/b1d_run3_audit.md): upheld with limits. Rules: [launch3.md](../launch3.md). Incomplete until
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

Version 1's lead in total comes from the rows used to make it. The other 65 include the 13 rough-wall rows it cannot run; on the remaining 52 the counts are version 1 11,
S-A 14, k-omega 2006 9, SST 11. No ranking is claimed on differences of this size.

## Read this with page.md (the judge's audit; page.md and scores.md are not republished)

- **May be said:** "Version 1 passes 29 of 110 wall rows (S-A 26, k-omega 25, SST 18), but 18 of its passes are on its own 45 calibration rows; on the other 65 it
  passes 11, against 20, 12 and 14, and it cannot run 13 of those." **Not:** better than any standard model; blind or predictive; any success with rotation or
  curvature; a complete score.
- Most of the 11 other passes are weak tests: six Superpipe rows, all 1.3 to 4.4% low inside limits of 2.9 to 5.5%; one sink row (limit 18%); one Corenflos row (4.8% off,
  limit 5.6%). Only the three KKH passes have limits below 1%.
- Of the 23 rows passed that some standard model misses, 18 are calibration rows; of the 5 that all three miss, 4 are.
- **Two of the four unconverged rows are failures of the rule, not of the numerics.** CPQS C12000a and the fixed wall of Corenflos' intermediate case have no
  solution: the rule's switch at mid-gap makes the velocity jump past the wanted value.
- Annulus 0.99: the correction test failed on a good state. The judge's own solver confirms the values, 4.1% and 4.0% high against limits of 1.7% and 1.5%: they would
  miss anyway. The sentence in page.md was written blind, and was added to the page after `present` made it, so `present` alone doesn't reproduce it.
- scores.md calls the three standard models "not finished" because they aren't in this document: see [run 1](../run1/scores_edition2.md) and [run 2](../run2/scores.md).
