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
3. **Files.** `src/turbmom/b1d_v1.py` 743708f953fc…, `src/turbmom/sigma.py` a71047f9ad9d…; runner, adapter, publisher and scorer as in runs 1 and 2.
   The adapter reads version 1's log without checking which solver made it; so both logs are replayed at the launch commit and the judge confirms the hashes.
4. **Once.** One run, fresh directory, one machine. Repeats only for a named machine fault. No value is displayed before `scores.md` is made.
5. **Held rows** are ruled by the judge from the blind file before publication. A sink row with a correction above 1e-8 is recomputed with central
   differences first (audit finding 2). "Unconverged" and "no solution" count as fail.
6. **Published once, alone,** as "version 1, x of 115; final check not run; 13 cannot run". Calibration rows (50 in all, 45 of them wall rows) and the rest are
   counted apart. The headline is named wall-only; family F4 and F7 are not in it.
7. Nothing in version 1 is changed after this run, whatever it shows. A miss goes to the derivation of version 2.

## Beside the number

- `v1_beside_score.json` in full, and SPEC section 13's fixed text for edition 2.
- S-A, k-ω 2006 and SST on the same rows ([run 1](run1/scores_edition2.md), [run 2](run2/scores.md)); no ranking on small differences.
- Not blind: the rule was made by people and code that had seen most of these data, and 45 wall rows are its own calibration.
- The solver's checks show that the frozen equations are solved, not that the solution is unique.

## Tick list

- [x] SST audited ([upheld with limits](../judge/b1d_run2_audit.md)).
- [ ] Both version 1 logs replayed at the launch commit's files, hashes confirmed by the judge.
- [ ] This page confirmed by the judge.
- [ ] Clean launch checkout; `start --v1 --wall-only --jobs 4 --run-rows`; permission file written last, naming `v1`, the commit and the directory.
- [ ] Permission removed at the end; `SHA256SUMS` of the run directory; held rows ruled; then `scores.md` once.
