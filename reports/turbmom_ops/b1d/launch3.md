# Third scored run: version 1 of our rule (principle-c1) on the wall flows

Written before version 1 was solved on any row for a score. [SPEC.md](SPEC.md) governs, section 9 first; the rules and accepted limits of
[launch1.md](launch1.md) hold unless changed here. Version 1 is `principle-c1` as frozen in its [statement](version1_statement.md); no constant is touched.

## Why it is run although it can't pass

It has no form on the 13 rough-wall rows, and it is known not to be good enough. It is run once because every version is reported, and because its
misses, next to those of three standard models solved by the same procedure, show where version 2 must differ.

## Rules fixed before launch

1. **When.** After SST's scores are published (done: 0c739f3) and the judge has audited them, and after the judge has confirmed this page.
2. **What.** Wall rows only. Free-shear rows wait until the three standard models are scored on them: our rule is never scored on a family before
   they are. All five free-shear rows are calibration flows of version 1. They are then solved once, with the same files.
   Rows: 112 wall rows of edition 2, of which 13 "cannot run: no defined form" and 2 (injection/suction) are the final check and are not run. 97 can be solved.
   So 110 count: **x of 110**. Two more, the Corenflos Couette-type walls (`cp_corenflos.Retau_fixed`/`Retau_moving.couette_type.typcou4`), are solved and
   reported, never counted. The runner's `start --v1` ignores `--wall-only`; the launch therefore goes through `tools/b1d_launch3.py`, which filters the frozen
   runner's list to the 83 wall parts (`list` prints them) and changes nothing else. The register calls version 1 **incomplete** until free shear is run.
3. **Files.** `src/turbmom/b1d_v1.py` 743708f953fc…, `src/turbmom/sigma.py` a71047f9ad9d…; runner, adapter, publisher and scorer as in runs 1 and 2.
   The adapter reads version 1's log without checking which solver made it; so both logs are replayed at the launch commit and the judge confirms the hashes.
4. **Once.** One run, fresh directory, one machine. Repeats only for a named machine fault. No value is displayed before `scores.md` is made:
   the adapter prints pass counts for version 1, so its output goes to a file that nobody reads before publication.
5. **Held rows** are ruled by the judge from the blind file before publication. A sink row with a correction above 1e-8 is recomputed with central
   differences first (audit finding 2). "Unconverged" and "no solution" count as fail.
6. **Published once, alone,** as "version 1, x of 110 wall rows; final check not run; 13 cannot run; free shear not run". The 45 calibration wall rows and the
   other 65 are counted apart. `tools/b1d_launch3.py present` puts these above the unchanged tables, in one page, the only one quoted: both counts,
   the first edition's count, the passes on rows that a standard model misses and on rows that all three miss, the number of versions and M, and SPEC
   section 13's fixed text. The headline is named wall-only; family F4 and F7 are not in it.
7. Nothing in version 1 is changed after this run, whatever it shows. A miss goes to the derivation of version 2.

## Beside the number

- The notes of `v1_beside_score.json` that concern wall rows (its counts 117 and 50 include free shear), and SPEC section 13's fixed text.
- S-A, k-ω 2006 and SST on the same rows ([run 1](run1/scores_edition2.md), [run 2](run2/scores.md)); no ranking on small differences.
- Not blind: the rule was made by people and code that had seen most of these data, and 45 wall rows are its own calibration.
- The solver's checks show that the frozen equations are solved, not that the solution is unique.

## Tick list

- [x] SST audited ([upheld with limits](../judge/b1d_run2_audit.md)).
- [x] Both version 1 logs replayed (`verify_logs.py`, OK) on the files above; hashes and replay [confirmed by the judge](../judge/b1d_launch3_gate.md).
- [x] This page and `tools/b1d_launch3.py` confirmed by the judge ([difference check](../judge/b1d_launch3_gate.md), two wordings changed as told).
- [ ] Before publishing: the page says "of 110"; if a row is held or a machine fault left one out, that is settled first.
- [ ] Clean launch checkout; `python tools/b1d_launch3.py start --jobs 4 --out DIR --run-rows`; permission file written last, naming `v1`, the commit and the directory.
- [ ] Permission removed at the end; `SHA256SUMS` of the run directory; held rows ruled; then `scores.md` once.

## First attempt, 18:29 to 18:32 UTC: complete but not usable (written before any value was read)

- Run fec9d1a02b96 at commit 95d9e7f: 83 of 83 parts written, no failure. The adapter then refused it: eight rotating-channel rows have no solve in
  their record (Re_b 31600 at Ro 0.45 and 0.9, Re_b 30000 at Ro 1.5 and 2.1, both walls).
- **Cause, shown from the code and the records' field names, no value displayed.** Version 1's equations hold no rotation, so rows that differ only in Ro are one
  case. `tools/b1d_v1_rows.py` kept one row for each quantity, the last, and gave the others no record. A fault of the tool, not of the solver, the
  rule or a number. The off-row trials have no such group of rows, so neither they nor the judge's checks could show it.
- **Repair.** Each group of rows gets its record, solved from its own rows' start. Parts whose rows ask for each quantity once (81 of 83) are solved exactly as
  before. A new test walks every planned row on a stand-in solver; it fails on the old file.
- **What follows.** The whole run is repeated once, in a new directory, declared with `--repeat-of fec9d1a02b96`; the published file says so. The first
  attempt stays sealed (`run3/first_attempt_fec9d1a02b96.sha256`), is never scored, and is compared once after publication: every row that both hold must be
  bit-identical. The repeat stands whatever it shows; a difference is reported, and those rows are pending until the cause is found without targets.
- Also found: two tests in `tests/test_b1d_v1_tools.py` still expected the first edition's row count, and failed since edition 2, run 2's launch included. The
  code was right: one now runs on the first edition's kept files with its bytes unchanged, the other expects 102 passes of 115 instead of 104 of 117.

## Outcome

Repeat 5330a693f545 complete; 104 shared rows bit-identical, eight without an earlier value; two rows ruled blind; published once: [run3](run3/README.md).
