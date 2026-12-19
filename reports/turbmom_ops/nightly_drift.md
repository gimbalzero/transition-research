# Nightly replay drift (2026-12-18/19, helper session on `claude/nightly-runner-drift`)

The nightly `replay` job (`.github/workflows/nightly.yml`) failed every night from 2026-12-12 to 2026-12-18 on 17
scripts (14 DIFF, 3 FAIL exit 1), while the same scripts replay OK in our containers. The job logs (runs
49007239237, 49140862328, 49367049883, 49668750554, 49817176676, 50023093568, 50266481449) are the evidence for
every runner line quoted below. This note gives the cause per script, the evidence, and the fix or proposal. No
tolerance was changed, no script or test was skipped or deleted, and no committed log was edited.

## How the runner was reproduced here

Our containers are Intel Xeon with AVX-512: numpy dispatches its AVX-512 SIMD kernels (`X86_V4`, `AVX512_ICL`,
`AVX512_SPR`, used for exp, power, sqrt and sums) and OpenBLAS picks its `SkylakeX` kernels. On the nights that
failed, the GitHub `ubuntu-latest` runner behaved as an AVX2 machine without AVX-512, as its AMD EPYC hosts are:
numpy runs its AVX2 (`X86_V3`) kernels and OpenBLAS its `Haswell` kernels (OpenBLAS maps Zen to Haswell). The two
round differently in the last bits. The runner logs do not name the CPU; the evidence is that this emulation
reproduces them byte for byte:

    NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" OPENBLAS_CORETYPE=Haswell python tools/verify_logs.py ...

All 13 scripts with a runner DIFF that were replayed under the emulation (every DIFF script except `unify_length`,
whose reference lines are gone, and `sep_hill_kw_192`, too long) gave `+` lines equal to the runner's byte for
byte. Without the emulation they replay OK here, except `scorecard_unified` (stale, see its row). So the drift is
deterministic per machine class: no nondeterminism, cache, order dependence or missing input, except where the
table says so. Runner hardware varies night to night (`curvature_law` DIFFed on 12-13 and replayed OK on 12-15,
presumably on an AVX-512 host). From this branch on, the replay record names the machine: `verify_logs` prints the
CPU model, numpy's active SIMD targets and the OpenBLAS kernel on its `ENV` line (`tools/verify_logs.py`,
`machine()`).

Evidence scripts are kept in `reports/turbmom_ops/nightly_drift/` (`final_ier.py`: inner `fsolve` status at each
solve's return; `fsolve_audit.py`: every `fsolve` call of a script; `curvlaw_cap.py`: the rotating-pipe fixed
point). Run them in a scratch worktree: the validation scripts they exec rewrite their own logs.

## Counts

| Cause | Scripts |
|---|---|
| (a) real defect, fixed | 2: `annulus_neighbour` (absolute path; already fixed on main, confirmed), `r97_mixing` (unpinned pandas; fixed here, also `r96_mixing`) |
| (a) real defect, proposal | 3: `r113_f3_dev` (an argument-driven append-only record replayed as a log), `curved_r1_marginal` (unchecked inner-solve failure; also in `marginal_curvature`, R29), `scorecard_unified` (stale log after `unify_length.log` was regenerated; machine-sensitive wall-jet rows on top) |
| (b) machine sensitivity | 12: `apg_damping_r73`, `apg_outer_r84`, `curvature_law` (cap-limited), `d83_robust` (threshold), `outer_screen_r84`, `r105_s2_f`, `r105_s2_g0`, `r61_gridcheck_wj_dx`, `r61_gridcheck_wj_dy`, `sep_hill_kw_192` (threshold), `unify_engulf` (threshold), `unify_length` (already handled on main) |

`curved_r1_marginal` is counted under (a) because the drift sits on solves that never converged on any machine; `scorecard_unified` because it now DIFFs natively too. Seventeen scripts in all.

## Per script

"Native" = replay here (AVX-512, OpenBLAS SkylakeX, pinned packages, commit bffefbe/e88b3c8); "emulated" = the
runner emulation above; "identical to the runner" = the emulated `+` lines equal the runner's byte for byte.

| Script | Night (run) | Cause | Evidence | Fix or proposal |
|---|---|---|---|---|
| `annulus_neighbour` | 12-12 (49007239237), FAIL exit 1 | (a) missing input: the script opened `/home/user/transition-research/validation/turbmom_annulus.py`, an absolute path that exists only in our containers | runner traceback, `FileNotFoundError` on that path | Already fixed on main (the path is `Path(__file__)`-relative since 63fa3d9). Confirmed: run from another checkout path, its output is byte-identical to the committed log. Nothing to do. |
| `r97_mixing` (and `r96_mixing`) | 12-14 (49367049883), FAIL exit 1 | (a) missing input: `import pandas`, which is not in `requirements-turbmom.txt`; our containers happen to have it, the runner does not. `r96_mixing` has the same import and had not yet come up in a shard. | runner `ModuleNotFoundError: No module named 'pandas'` | **Fixed here** (e88b3c8): both read the CSV with the standard library. `kmax_data()` returns bit-identical values (TBL 0.1695582495781317, BM 0.18027756377319948); `verify_logs` OK on both. New test `tests/test_validation_imports.py`: every `validation/turbmom*.py` and `src/turbmom` module imports only the standard library, pinned packages or repository modules (it fails on the old pandas import). |
| `r113_f3_dev` | 12-15 (49668750554), FAIL exit 1 | (a) tooling: an append-only development record (R113 condition C4) that needs command-line arguments; it has a `.log` (check_repo requires one), so `verify_logs --all` runs it with none | runner `IndexError` on `sys.argv[1]`; its docstring says "not a verify_logs target"; the R113 audit (`judge/R113_audit.md`) noted the same | Proposal P1 below. Not applied: any form of it stops one script from being replayed, which is not mine to decide. |
| `d83_robust` | 12-18 (50266481449) | (b) a threshold boolean on an ill-conditioned eigenproblem. Part K0 prints whether Phi(lam1)/(lam1^(1/2) Phi(1)) - 1 is below 1e-6 at lam1 = 1e-6, an exact scaling identity evaluated with `eigh(P, D_lam)` where one block of D_lam is scaled by 1e-6 | deviation at lam1 1e-6 (L_ev0): -7.04e-7 native, +1.74e-6 with OpenBLAS Haswell kernels (`True` -> `False`); emulated replay identical to the runner | Proposal P2. Affected: the printed boolean only; kappa_S and the verdict do not depend on it. The derivation text (D83, `turbmom_derivations.md` line 14212: "below 10⁻⁶ ... within a factor of about 1.5 of the bound") holds on AVX-512 only. |
| `curved_r1_marginal` | 12-18 (50266481449) | (a) unchecked solver failure, with machine sensitivity on top. The inner `fsolve` (no-slip at the outer wall and unit bulk velocity) returns ier 5 ("not making good progress") at the final outer iterate in **14 of 18** R1 solves, residual 3e-4 to 0.17; the outer loop then stops on its F/cap change with x not a root, so the reported wall stresses are not solutions of the stated problem. The same solver in `turbmom_marginal_curvature.py` (R29) ends with a failed inner solve in 20 of 152 solves (residual up to 0.23; two more report ier 5 at residual 1e-16) | `nightly_drift/final_ier_native.txt` (native). At Re_b 20000 / 30000 (b 2.30, concave) the final residual is 3.4e-3 / 7.2e-3 native and 2.2e-2 / 2.6e-3 emulated, and tau_o moves 2.951883e-3 -> 2.893281e-3 (concave error -3.5% -> -4.5%) and 2.617195e-3 -> 2.629180e-3 (-2.1% -> -1.9%); emulated replay identical to the runner | Proposal P3. Affected reported numbers: R30's R1 table (rows Re_b 3000-40000, both variants with the marginal constraint) and R29's rows listed by `final_ier.py`. |
| `curvature_law` | 12-13 (49140862328); OK on 12-15 | (b) a cap-limited iteration. In `pipe()`, `ub(Re)` iterates the swirl/bulk-velocity coupling at most 6 times and returns without checking; `brentq` then finds Re on that unconverged function | `nightly_drift/curvlaw_cap.py`: at Re_tau 1137, N 0.25 / 0.5 / 1, 9 / 25 / 20 of 9 / 25 / 21 `ub()` calls end at the cap still changing (relative change 1e-3 to 9e-3). The calibration (beta 0.5499178148164507, m 5.705400740905445, 39 Nelder-Mead steps) is bit-identical on both machine classes; the pipe solve at N 0.5 moves lambda 7.0245e-3 -> 7.1934e-3. Its `fsolve` calls are all converged (13678 calls, max residual 1.9e-14). Emulated replay identical to the runner | Proposal P4. Affected: R21's rotating-pipe drag-reduction values (7 lines move beyond tolerance, model DR by 0.3-1.7 points, e.g. Re_tau 3020 N 0.5: 69.2% -> 70.9%); the ranges R21 quotes may shift by up to about 2 points. R21 is a negative result and its reading does not change. |
| `apg_damping_r73`, `apg_outer_r84` | 12-16 (49817176676), 12-13 (49140862328) | (b) march not step-converged at the strongest adverse gradient: the only cell that moves is m16n x = 2300, the station R106 classed for the Principle as GRID-x (m16n 2300: 1 + e moves 1.55% with a halved step; m16n 2100 NOT CONVERGED) | r73 at dx 0.005: -5.74 native, -6.23 emulated/runner; r84b second column -4.59 -> -4.83; every other APG cell within tolerance; emulated replays identical to the runner | Proposal P5. Affected: R84's r84b m16n x 2300 cell (-5.1/-4.6 -> -5.1/-4.8) and the dx 0.005 value of R73's m16n x 2300 cell in the log (-5.74 -> -6.23; R73's text gives the x 2300 rows as -5.5 to -7%, which still holds). No pass/fail changes. |
| `outer_screen_r84` | 12-13 (49140862328) | (b) candidates c, esc and cs are unconverged at the screen's two steps (pair differences 4.8-24.8%, FAIL on both machines); the lambda bisection path is the same | only lines for c, esc and cs move; emulated replay identical to the runner | None needed for the science: every moved line is a FAIL either way, and the selection (R84 step 1) is unchanged. P5 covers the log. Affected: "c: C_f at lam 0.30 +9.32% vs P" (+8.91% on AVX2), not quoted in R84. |
| `r105_s2_f`, `r105_s2_g0` | 12-13, 12-16; 12-14 | (b) the wall-jet edge trajectory is chaotic at rounding level: run F of R105 is itself the demonstration (a 1e-13 inflow perturbation moves the per-record de/y_1/2 by up to 0.1) | only the per-record "de/y_1/2 records 1-40" lines move (by up to 0.24); S, y_m, the state, the step population and the final de/y_1/2 reproduce; emulated replays identical to the runner | Proposal P6 (the unify_length precedent). No reported number depends on the per-record lines; R105's table quotes S, y_m and the final de/y_1/2, which reproduce. |
| `r61_gridcheck_wj_dx` | 12-18 (50266481449) | (b) an ill-conditioned derived number: the observed order and Richardson value are computed from differences of 1e-4 between S values of 0.067, which is the machine-to-machine noise of this march | differences +0.00018, +0.00005 (order 1.78, Richardson 0.06734) native; +0.00011, +0.00013 (order -0.22, Richardson 0.06645) emulated/runner; every S value within 0.2% | Proposal P7. Affected: `r61_gridcheck.md` line 44 ("observed order 1.8 and a Richardson value of 0.0673"), an ops note, not a result. |
| `r61_gridcheck_wj_dy` | 12-13 (49140862328) | (b) a near-zero percentage printed with its sign: S 0.06709 vs 0.06716 gives "-0.1%" vs "+0.1%", 0.2 apart, above the absolute tolerance 0.1 | emulated replay identical to the runner | Proposal P7. Not quoted anywhere. |
| `scorecard_unified` | 12-14 (49367049883) | (a) stale log: it reads "published" values from other logs, among them `turbmom_unify_length.log`, which was regenerated on 12-12 (the unify_length fix); its own log was not, so it now DIFFs on every machine (native here: Result 53 agrees on 74/74 rows, the log says 72/74 with two wall-jet explanations). (b) on top: the AVX2 runner also moves the Principle's wall-jet y_m/y_1/2 (0.117 -> 0.121, "74/74" -> "73/74") and the starred Result 54 free-shear cells (round jet 11.5251* -> 12.1740*, plane wake 1.2063* -> 0.1651*; `*` = at the iteration cap) | native DIFF in this session (6 lines, 116 vs 114: the Result 53 agreement block); emulated replay identical to the runner (116 vs 120 lines, 18 differ) | Proposal P8. Affected: no scored verdict (every moved cell is a ✗ or a starred cap value on both machines); the Principle's wall-jet y_m/y_1/2 is a printed scorecard value (0.117) that reads 0.121 on AVX2, both outside 0.13-0.17. |
| `sep_hill_kw_192` | 12-17 (50023093568) | (b) a threshold boolean: the body-force loop closes only when \|U_b - 1\| < 1e-5 before a round, after solves at tol 1e-6; the committed run never closed in 12 rounds (U_b 0.999954), the runner's did (U_b 0.999975), so "stop test met" flips no -> yes | runner DIFF (2 lines; x_reat/H 7.5179 and every other number within tolerance). The committed run (`validation/turbmom_sep_runs/hill_kw_192.out`) shows the loop's noise floor: over rounds 2-11 U_b cycles through 0.999847, 1.000045, 0.999975, 0.999975, 1.000037, 1.000037, 0.999946, 1.000027, 1.000027, 0.999954, i.e. \|U_b - 1\| of 2.5e-5 to 5.4e-5, set by the 1e-6 inner tolerance, so the 1e-5 test passes or not by chance of rounding. The emulated run (stopped after its S-A 192 dependency, about 2 h, to free the CPU) already departs from the native one in the sixth digit of U_b at round 3 of that dependency (1.000022 vs 1.000021). The native run is recorded byte-identical in `verification.md` (R114 row) | Proposal P9. Affected: R114's mark on hill k-ω 192 (`*`, "stop test not met ... body-force loop did not end on its own test", and the "+57% from the nearest band edge: body-force loop not closed" note); the value does not change. |
| `unify_engulf` | 12-13 (49140862328) | (b) a threshold stop on a noisy objective: the alpha calibration stops when \|C_f error\| < 5e-4; on AVX2 the third iterate (alpha 0.28655) gives an error just above it, so five more iterations run and alpha freezes at 0.2860 instead of 0.2866; the scan values at alpha 0.01 and 0.03 also move (0.4 point; these marches hit the Picard cap) | runner DIFF (119 vs 124 lines: the extra iterations shift every later line); native OK here; emulated replay identical to the runner | Proposal P6 for the scan line, P10 for the calibration. Affected: R54's frozen alpha (0.2866; 0.2860 on AVX2) and the rows computed with it. |
| `unify_length` | 12-12 (49007239237) | (b) Result 53's unconverged wall-jet march and the alpha 0.01/0.03 scan | the runner's reference lines are no longer in the committed log | Already handled on main on 12-12: the script stops printing those numbers and its log was regenerated. Native OK here. Nothing to do; this regeneration is what left `scorecard_unified` stale (row above). |


## Proposals (not applied; each changes a committed log or a reported number, so it is the coordinator's call)

Applied on this branch (no committed log or reported number changes):
- `r96_mixing`, `r97_mixing`: stdlib CSV reader (bit-identical), and `tests/test_validation_imports.py`.
- `tools/verify_logs.py`: the `ENV` line names the CPU, numpy's SIMD targets and the OpenBLAS kernel (`machine()`),
  and **machine-class references** (P0 below) as an inert mechanism: no `<stem>.<class>.log` is committed, so every
  replay behaves exactly as before. Tests in `tests/test_verify_logs.py` (a class reference is used only on its own
  class, keeps the tolerance, and is never taken for a script).

- **P0 (generic, for the (b) rows whose numbers are genuine but machine-dependent).** Commit, for a script approved
  here, a second reference `validation/<stem>.x86v3-haswell.log` produced with the emulation recipe (it reproduces the
  runner byte for byte), with a line in this note. The AVX2 runner then compares against it and the AVX-512 machines
  against `<stem>.log`; neither is loosened, nothing is skipped, and the diff between the two files states exactly
  which printed numbers depend on the machine. Suited to: `r105_s2_f`, `r105_s2_g0`, `r61_gridcheck_wj_dy`,
  `outer_screen_r84`, `apg_damping_r73`, `apg_outer_r84`. Not suited where the dependence is a defect or flips a
  verdict (P1-P4, P9, P10 come first there). Caveat: other runner classes (an Intel runner without AVX-512, a Zen 4
  with it) would still DIFF until their class has a reference or the number is fixed; the ENV line will say which.
- **P1 `r113_f3_dev`.** A list `validation/records.txt` (like `long_jobs.txt`, owner-approved) of append-only
  development records: `verify_logs` prints `RECORD <script>: append-only record, not a replay target` for each and
  does not run it; check_repo keeps requiring the `.log`. Today R113's own audit already says it is not a target.
- **P2 `d83_robust`.** Print max |dev| as a labelled number (compared under the usual tolerance) and test it against
  a bound that admits the conditioning (for example 1e-4, or a multiple of eps times the condition number of D_lam
  at lam1 = 1e-6); regenerate the log; reword D83's Part K0 sentence. The identity is exact, so no conclusion moves.
- **P3 `curved_r1_marginal`, `marginal_curvature` (R29, R30).** Check the final inner solve (ier and residual) and
  print `nc` on rows that fail, as `turbmom_annulus.py` already does; regenerate both logs; then the judge re-reads
  R29 and R30 with the `nc` rows out. R30's reading ("predicts both walls within +6% at Re_b >= 20000") rests on
  Re_b 20000 and 30000 rows whose inner solve failed (residual 3.4e-3 and 7.2e-3); its 40000 and 87000 rows with
  beta 2.30 converged. A robust re-solve is research for whichever line owns curvature, not a CI change.
- **P4 `curvature_law` (R21).** Replace the 6-sweep cap in `pipe().ub()` by the existing 1e-6 test with a large cap
  and a printed flag at the cap; regenerate the log and update R21's rotating-pipe numbers (a negative result; its
  reading is expected to stand).
- **P5 `apg_damping_r73`, `apg_outer_r84`, `outer_screen_r84`.** The moving cells are step-unconverged (m16n x 2300;
  candidates c, esc, cs). Either P0, or print those cells with a `step-unconverged` mark and leave them out of the
  replay comparison only through a labelled mechanism the owner approves (the solver-path rule is the precedent).
- **P6 `r105_s2_f`, `r105_s2_g0`, `unify_engulf` scan line.** The unify_length precedent (2026-12-12): stop printing
  the per-record de/y_1/2 trajectory and the alpha 0.01/0.03 scan values, keep them in the json, regenerate. Or P0.
- **P7 `r61_gridcheck_wj_dx`, `wj_dy`.** Print the observed order and Richardson value only when both differences
  exceed a stated floor (the machine noise of this march, about 1e-4 in S), else "below the rounding floor"; print
  the split-grid change in S with three decimals or as a difference in S; amend `r61_gridcheck.md` line 44.
- **P8 `scorecard_unified`.** Regenerate its log now (it is stale on every machine since the 12-12 regeneration of
  `unify_length.log`); add a check that a log which reads another log or json as "published" is regenerated in the
  same commit as that input (a `check_repo` rule or a dependency list next to `long_jobs.txt`); the wall-jet
  comparisons then still need P0 or an EXPLAIN entry for the Principle's y_m/y_1/2 as for Result 53.
- **P9 `sep_hill_kw_192` (R114).** Its stop-test flag flips with the machine because the body-force loop closes on
  |U_b - 1| < 1e-5 after tol-1e-6 solves. Either close the loop on a test the inner tolerance can resolve (inner
  solves at 1e-8 once |U_b - 1| < 1e-4), which is a change to R114's frozen recipe (coordinator, judge), or list
  the cell in `validation/long_jobs.txt` (it is a 2.6 h cell; the R114 row already records its replay) and note in
  R114 that the `*` on this cell is machine-dependent.
- **P10 `unify_engulf` (R54).** The calibration's stop test (|error| < 5e-4) sits inside the machine noise of the
  objective. R54's alpha is frozen (0.2866); replaying the calibration re-derives it. Either read the frozen alpha
  from the committed json for the rows and keep the calibration as a printed check whose last digit is compared under
  tolerance (alpha 0.2860 vs 0.2866 is 0.2%), or P0. Either way R54 should say that its alpha's fourth digit is
  machine-dependent. The full AVX2 run (alpha 0.2860) changes no wall row beyond tolerance.


## Reported numbers that depend on machine-sensitive or unconverged output

| Reported where | Number | Native (committed) | AVX2 runner | Changes a verdict? |
|---|---|---|---|---|
| R30 R1 table | Re_b 20000 concave, Ri + marginal | -3.5% | -4.5% | no; but 14 of 18 R1 solves did not converge on any machine (P3) |
| R29 | 20 rows (`final_ier_native.txt`) | inner solve failed | inner solve failed | to be read by the judge (P3) |
| R21 rotating pipe | model drag reduction, 7 lines | e.g. 69.2% (3020, N 0.5) | 70.9% | no (negative result) |
| R73 | m16n x 2300, dx 0.005, r73 option | -5.74 | -6.23 | no (fails ±5% either way) |
| R84 | r84b m16n x 2300 | -5.1 / -4.6 | -5.1 / -4.8 | no |
| R54 | frozen alpha | 0.2866 | 0.2860 | no: with alpha 0.2860 every channel, pipe, Couette, ZPG and APG line is within tolerance (full AVX2 log: `nightly_drift/turbmom_unify_engulf.x86v3-haswell.out`); only the alpha 0.01/0.03 scan values, the Picard-cap count and R54's starred free-shear cells move, and those are values at the iteration cap (S 0.3-20 against bands near 0.1) on both machines |
| R114 | hill k-ω 192 stop-test mark | not met (`*`) | met | the `*` and the "loop not closed" note; the value 7.5179 does not change |
| D83 Part K0 | "all \|dev\| below 1e-6" | True | False | no (an exact identity) |
| scorecard (unified) | Principle wall jet y_m/y_1/2 | 0.117 | 0.121 | no (band 0.13-0.17) |
| `r61_gridcheck.md` (ops note) | observed order, Richardson S | 1.78, 0.06734 | -0.22, 0.06645 | no |

None of the moved cells changes a pass or fail on the scorecard. I did not find a README or `scoreboard.md` number
among them, but I did not trace the bar's inputs line by line.


## Not done, and suggested for the skills

- `sep_hill_kw_192` was not replayed under the emulation to the end (stopped after about 2 h, still in its S-A
  dependency); its row rests on the runner's DIFF and the committed run's U_b history.
- The native replay of `sep_hill_kw_192` was not repeated here; `verification.md` records it byte-identical.
- `tests/test_check_claims.py::test_committed_claims_pass` and
  `tests/test_constants_registry.py::test_derived_substring_report_and_old_condition_are_caught` fail in this
  container's shallow clone, at bffefbe as well; the nightly checks out full history for them. Every other test
  passes (358).
- Suggested row for `turbmom-troubleshooting` (coordinator's file): "verify_logs DIFF only on GitHub runners |
  AVX2 runner vs AVX-512 container (numpy SIMD, OpenBLAS kernel) on an ill-conditioned, cap-limited or threshold
  output | reproduce with `NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" OPENBLAS_CORETYPE=Haswell`;
  find the cause (reports/turbmom_ops/nightly_drift.md); never loosen the tolerance".
