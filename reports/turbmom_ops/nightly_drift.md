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

## Applied on 2026-12-19 (coordinator: P0, P2, P3, P4, P6, P7, P8, P10; P1, P5, P9 held for the owner)

Every regenerated log below was replayed with `verify_logs` here and compared, line by line under verify_logs'
tolerance, with the same script run under the AVX2 emulation.

| Item | Commit | Change | Native vs AVX2 after |
|---|---|---|---|
| P2 `d83_robust` | 06a708f | Part K0 prints the largest \|dev\| and its ratio to the rounding bound eps cond(D_lam) (0.009 / 0.005), and tests ratio <= 1 instead of \|dev\| < 1e-6. D83's Part K0 sentence amended in `turbmom_derivations.md`. Only the two K0 lines change. | agree |
| P3 `marginal_curvature`, `curved_r1_marginal` | c4d619d | Inner solve checked. Where fsolve stalls, a least-squares solve in scaled variables is tried and kept only if it meets 1e-8, so every row fsolve solved is bit-identical. A cell that still fails prints "not converged" (no numbers, no residual: both are machine-dependent). Diagnosis: with the concave-side cap taken from the previous iterate, the two equations can have no root; a scan over both wall stresses finds none at r_c 1, Re_b 20000 and 40000. Making them solvable is a reformulation of the constraint, i.e. research. | agree |
| P4 `curvature_law` | 5b1b197 | `pipe().ub()`: 40 sweeps with the 1e-6 test (was 6, unchecked); the final rans1d residual is checked against 1e-8; a failing line prints "not converged". Diagnosis: with the swirl factor `rans1d.solve` itself does not converge at N 0.25-1 (it cycles; one more iteration moves U_b by up to 5% even after 20000 iterations), so more sweeps cannot help. Converged lines and the calibration are bit-identical. | agree |
| P6 `r105_s2_f`, `r105_s2_g0` | 86bd085 | `report(records=False)`: the per-record de/y_1/2 lines are left in the json (`records=True`, the default, keeps the other R105 scripts unchanged). Json bit-identical. | agree |
| P7 `r61_gridcheck_wj_dx`, `wj_dy` | a3a51ac | No observed order or Richardson value from a difference below 0.5% of the value; the split-grid change printed as a difference in S. `r61_gridcheck.md` line 44 amended. | agree |
| P8 | 78185fe, bf8c962, 4ad4943 | `tools/check_repo.py` check `inputs` (tests in `tests/test_check_repo_inputs.py`). An input is a whitespace-free string literal in the script's code (bf8c962: a printed source note in `r99_couette_decomposition` had been taken for a read); 85 pairs today, none stale; `scorecard_unified` regenerated together with the `unify_engulf` log it reads (the new check refused the one without the other). | still differs on AVX2 in cells that are not converged on any machine: Result 54's starred free-shear cells (at the iteration cap) with the ratios built on them, and the agreement lines for two wall-jet values of the unconverged march (Principle y_m/y_1/2 0.117 / 0.121; Result 54 S 0.1275 / 0.1294). Removing that needs P5 (held) or an approved class reference. |
| P10 + P6 `unify_engulf` | 4ad4943, d520bcb | The rows use R54's frozen alpha 0.286551 (`ALPHA_R54`); the calibration still runs and prints its result as a check (alpha 0.2866 here, 0.2860 on AVX2, within tolerance) without its iterations; the alpha 0.01/0.03 scan values and the Picard-cap count are not printed. Every row is bit-identical (json unchanged except run times, so the committed json is kept). d520bcb: the dx 0.02 ZPG march at the frozen alpha is computed when the calibration did not reach that exact alpha (on AVX2 the first version stopped with a KeyError; found by the emulated run). | agree everywhere except Result 54's starred similarity cells (plane jet, round jet, plane wake at n 1001-3001, at the iteration cap on both machines) and the ratio line built on them: P5 or a class reference, as for the scorecard |
| P0 | 6fd2e6f | `tools/class_reference.py` (78185fe). Of the six scripts listed, three no longer need a reference after P6 and P7 (`r105_s2_f`, `r105_s2_g0`, `r61_gridcheck_wj_dy` agree on both classes). References committed for `apg_damping_r73`, `apg_outer_r84` and `outer_screen_r84`: each differs from its `.log` only in the runner's cells (the runner's lines byte for byte). | `verify_logs` under the emulation: `OK validation/turbmom_apg_outer_r84.py [reference turbmom_apg_outer_r84.x86v3-haswell.log]` |

### Reported numbers that move (for the judge and the result owners; the result files are not edited here)

- **R30** (`curved_r1_marginal`), R1 table, column "Ri factor + marginal stability": the rows Re_b 3000 (−9% / −18%),
  10000 (−3% / −9%) and 20000 (+2% / −3.5%) are not converged solutions; 40000 (+6% / −0.6%) and 87000 (+6% / 0.0%)
  are converged and unchanged. The log's 4000, 5000, 7500 and 30000 rows with beta 2.30 are not converged either,
  and the "marginal only" variant is converged only at 3000 and 20000. The reading "predicts both walls within +6%
  at Re_b >= 20000" now rests on Re_b 40000 and 87000 alone.
- **R29** (`marginal_curvature`): (A) curved channels, r_c 3, Ri + marginal: Re_b 10000 +49.4 / +2.0 -> +41.2 / +9.0
  (now converged; before, the inner solve had failed), 40000 +16.4 / +9.3 -> +16.4 / +9.4, 87000 +13.2 / +6.0 ->
  +13.4 / +6.5; the "marginal" variant at r_c 3, Re_b 40000 and 87000 is not converged. (B) annuli: "marginal" and
  "Ri + marginal" are not converged at r_c 0.525-0.75 (all five), "Ri + marginal" also at r_c 1.25, 1.5, 2 and 3,
  "marginal" at 1.5. R29's statement "It improves only the extreme cases, r_c < gap: errors of +100% to +270%
  become −25% to −44%" rests entirely on cells that are not converged; "At r_c/H = 3, and in the azimuthal annuli,
  it lowers concave friction by 10% to 40% too much" still holds on the converged cells (−9% to −36%).
- **R21** (`curvature_law`), rotating pipe: 14 of 29 lines are not converged: every N = 0.25 and N = 0.5 line, and
  N = 1 at Re_tau 495-3020. "Drag reduction is over-predicted already at N = 0.25 (18–24% against 6–13%)" rests
  entirely on unconverged lines. "86–97% at N = 4 against 42–69%" is unchanged (N = 2 and 4 converge). The fit
  (beta 0.55, m 5.7) and the curved-channel rows are unchanged. R21 stays a negative result.
- **R54**: none. The rows keep alpha 0.286551; R54's text may add that the fourth digit of its calibrated alpha is
  machine-dependent.
- **D83**: no number; the Part K0 sentence is reworded (the identity is exact).
- **R73, R84**: none (P5 held): their machine dependence is recorded by the class references.

### After this round

On the AVX2 runner class, 11 of the 14 DIFF scripts are expected to pass, each checked here under the emulation:
`curvature_law`, `curved_r1_marginal` (P3, P4), `d83_robust` (P2), `r105_s2_f`, `r105_s2_g0` (P6),
`r61_gridcheck_wj_dx`, `wj_dy` (P7), `apg_damping_r73`, `apg_outer_r84`, `outer_screen_r84` (P0) and
`unify_length` (fixed on 12-12). Two still DIFF, only in cells already marked as at the iteration cap or not
converged: `unify_engulf` and `scorecard_unified` (P5, held, or an approved class reference). One is not known:
`sep_hill_kw_192` (P9, held; not emulated to the end). Of the three FAILs, `annulus_neighbour` and `r97_mixing`
are fixed and `r113_f3_dev` still fails (P1, held). Other runner classes (an Intel runner without AVX-512, an AVX-512 AMD) were not emulated;
the `ENV` line will name them.

## Owner decisions, 2026-12-19 (relayed by the coordinator): P1, P9 and P5

- **P1 applied.** `validation/records.txt` lists append-only development records (`turbmom_r113_f3_dev.py`);
  `verify_logs` prints `RECORD <script>` for each and never runs it, named or not; check_repo still requires the
  `.log`. The nightly summary includes RECORD lines. Test: `tests/test_verify_logs.py`.
- **P9 applied.** `turbmom_sep_hill_kw_192.py` is in `validation/long_jobs.txt` (2.6 h; replayed byte-identical on the
  AVX-512 class, `verification.md` R114 row). R114 carries a note that the `*` on hill k-ω 192 depends on the machine
  (U_b cycles at 2.5e-5 to 5.4e-5 from 1, around the 1e-5 closure test). The frozen recipe is unchanged.
- **P5 handled through P0**, no cells excluded: class references for `apg_damping_r73`, `apg_outer_r84` and
  `outer_screen_r84` (committed at 6fd2e6f). `unify_engulf` and `scorecard_unified` keep their AVX2 differences in
  capped cells; no class reference was approved for them.

## `turbmom_su2_source_check` (main CI run 50408581666, pool0: exit 1, no SU2 on the runner)

Split as `turbmom_su2_tmr_flatplate` is: `tools/su2_source_check_run.py` runs A-H with the SU2 builds and writes
`reports/turbmom_ops/solver_audit/su2_source_check/` (932 KB: history rows as SU2 wrote them, wall C_f as exact
doubles, per-field SHA-256 and maxima, per-pair restart-field statistics); the validation script reads only those
files. The builds were made again here (`/opt/su2`: patched, vanilla-haswell, conda-replica and conda-replica-haswell
with conda-forge gcc 14.3; vanilla and the conda package already present) and A-H re-run. Every stated check and
verdict is unchanged (1 not bit-identical; 1b F != A, F != B; 1c G = A bit-identical, H != A; 2 PASS; 3 PASS). Runs A, F,
G and H are bit-identical to the first run; B-E (`-march=native` builds) differ in the last digits on this host,
which is what checks 1b and 1c are about. The regenerated log agrees with the old one within verify_logs' tolerance;
wall times are labelled and not compared.

## Class references for `unify_engulf` and `scorecard_unified` (coordinator, 2026-12-19: "if they meet P0")

Both meet P0: every line that differs on the AVX2 class is a value already labelled in the log as not converged (`*`,
at the iteration cap: Result 54's free-shear similarity cells and the ratios built on them) or from the wall-jet march
that Result 105 found not converged (Principle y_m/y_1/2 0.117 / 0.121, Result 54 wall-jet S 0.1275 / 0.1294), plus the
agreement lines that report them. No pass/fail mark changes in any scorecard row. Each reference
(`validation/<stem>.x86v3-haswell.log`, written by `tools/class_reference.py`) is byte-identical to an independent
emulated run made earlier in this session. `unify_engulf`: 8 of 117 lines differ; `scorecard_unified`: 16 lines
differ and the agreement block is 6 lines longer (114 vs 120). With these, every script of the 14 DIFFs that was
replayed under the emulation has an AVX2 reference or agrees across the two classes; `sep_hill_kw_192` is a listed
long job (P9).

## Stale-log fix, r115 test, and a gap in the `inputs` check (2026-12-19, commit 1114501)

- **`unify_front`, `unify_region` regenerated** (check_repo `inputs` in a full-history clone: their logs predated
  8f7777f and 2cc8923, the 12-12/13 regenerations of `unify_engulf.json` and `unify_length.json`; this container's
  shallow clone had hidden that). Only the Result 53 comparison column moves: wall-jet S 0.1050 -> 0.1354 in both,
  y_m/y_1/2 0.085 -> 0.069 in `unify_region`, i.e. R53's machine-dependent, unconverged wall-jet values as their
  inputs now hold them; R53's plane-wake and round-jet S change in the last digit. The models' own columns (R55,
  R56) are unchanged, so no claim of Result 55 or 56 changes; R56's "0.085" (line 36) is a different quantity.
- **Regenerated, unchanged consumers.** A consumer whose regenerated log is byte-identical leaves no newer commit, so
  the check could never clear it. `validation/inputs_checked.txt` lists such pairs with the input's git blob hash
  (it covers that content only). Listed: `scorecard_unified` (reads `unify_region.json` and `.log`),
  `unify_front_diag`, `unify_region_diag`, each regenerated in this session with a byte-identical log.
- **Gap left as found.** The committed `turbmom_scorecard_unified.json` predates three diagnostic keys per
  similarity row (`S_max`, `S_min`, `n_last`) that the current script writes; its log is verified, the json was not
  changed here. Its readers (`scorecard_k`, `scorecard_mlconv`) were not re-run.
- **`tests/test_r115_apg_clip.py`** (main CI run 50444990318, AMD EPYC 7763): the option-off results are now compared
  bit for bit with a14199e's `src` (git archive with `data/apg_bl_dns`) run fresh in a subprocess on the same
  machine, not with hashes frozen on an AVX-512 host. Under the AVX2 emulation a14199e gives b1n 5336287a..., the
  runner's value, and the option-off path gives the same: the property holds on both classes. Without a14199e in the
  history the test falls back to per-class references and fails on an unknown class. Equally strict as before.
- The full test suite passes in a full-history clone (387 passed); the two failures reported earlier were the
  shallow clone.

## Main CI after the 8-lane fix (run 50652303968 at 085430b, AMD EPYC 7763, 2026-12-20)

The first main run that finished every lane (the 4-lane runs had timed out since 12-15) had four DIFF scripts. Each
replays OK natively here (Xeon, AVX-512, commit a6cce02).

| script | class | finding | action (coordinator, 2026-12-20) |
|---|---|---|---|
| `r117_identity` | (b) | the wall-jet march (R105: chaotic at rounding level) moves P86c′ wjB/wjR S_T, S_L and y_m/y_1/2 (T 0.1171 → 0.1210) and the summary line: magnitude 0.9938-0.9944 → 0.9927-0.9943, inside the frozen bound 0.982-0.996 on both classes; the sign test is PASS on both. Emulated replay equals the runner's `+` lines | P0: `turbmom_r117_identity.x86v3-haswell.log` (2 of 24 lines differ). R117 §16 records the class dependence |
| `ladder` | (b) | the same wall-jet march: the Principle's y_m/y_1/2 cell becomes 0.121†x (not grid-converged on AVX2), which changes step 3's secondary criterion (b) (median |z| 0.648 vs 0.809 yes → 0.668 vs 0.628 no) and the summary row. The step-3 verdict, "does NOT beat the textbook baseline", is the same on both classes (criterion (a), 2 vs 3, fails on both). Emulated replay equals the runner | P0: `turbmom_ladder.x86v3-haswell.log` (3 of 190 lines differ) |
| `rolls_saturation_check` | (b), round-off-limited stop | the uncapped PTC reading (no criterion) runs to Newton steps near an unstable root, where the update test upd ≤ 1e-9 sits at the round-off floor (res 7.5e-16, upd 2e-7): 94 steps natively, 197 on the runner, not within 400 under the emulation. The state is the same (max|v| 6.252e-01, Nu 1.6634880484). **Here the emulation does not reproduce the runner** (step counts differ), so a class reference would not be faithful | script fix, no solver change: the reading reads the final state back from the march checkpoint when the cap is reached and prints final res and `iters`; native and emulated logs now agree within tolerance. No reported number changes |
| `d80_class_scan_sigma` (and `d80_class_scan`) | (a) small defect | the "same/opposite directions" label compared the sign of slopes that print as ±0.00; under emulation the base scan's 20-member table also reordered, its key tying at about 6.53% | label: a slope below 0.005 is "one flat"; table ranked at the printed resolution with ties broken by the member's parameters. Both logs regenerated; native and emulated agree. D80's verdict does not use either |

### Same run, lanes pool0 and pool2 (finished 22:21-22:28)

- **`sep_step_kw_l2`** timed out after 19800 s on the runner: a single long job, not a drift. It already has a full
  byte-identical replay record (R114 row, job A2), so it is added to `validation/long_jobs.txt`.
- **`r117_ladder_step3` changes a printed verdict between machine classes.** The wall-jet y_m/y_1/2 cell is 0.118†x
  (not grid-converged) on AVX-512 and 0.122 (converged) on the runner, which moves step 3 for `principle_lea` from
  "does NOT beat the textbook baseline" (rows 4 vs 3: yes; median |z| on 9 rows 0.668 vs 0.628: no) to "BEATS" (median
  |z| on 10 rows 0.528 vs 0.809: yes). P0 does not apply (a verdict changes), so no class reference is written. The
  cell is the R105 wall-jet march, chaotic at rounding level; whether it is marked converged decides the verdict.
  R117 §15 records that its step-3 verdict is not determined. Judge ruling (`judge/R117_ladder_step3.md`): the value
  itself moves 3.4% across classes; the frozen ladder text does not decide such a row; any fix is a versioned ladder
  rule applied to every candidate, or a record-only change. Neither is applied yet (owner question raised 2026-12-20);
  the CI line stays red until one is chosen.
- **Resolved by ladder v2 (owner decision 2026-12-20; judge/ladder_v2_gate.md).** The wall-jet y_m/y_1/2 row is
  scored no value for every rule (marker §), its per-class values recorded in `nightly_drift/ladder_wj/`. Regenerated
  `turbmom_ladder.log` and `turbmom_r117_ladder_step3.log`; `tools/class_reference.py` on both: the x86v3-haswell
  output agrees with each committed `.log`, so the old `turbmom_ladder.x86v3-haswell.log` is removed and no class
  reference is needed. Consumer `turbmom_sketch_stripped_rule` regenerated byte-identical (`inputs_checked.txt`).

## AVX2 class references, CI run 50742720589 (cf87852) and nightly 2026-12-21 (coordinator approval 2026-12-21 for r105_s1, r61_free_converged, flow3d_rans_check, unify_front, d79_k2_inner, sketch_baumert_wall; d87_field_operator, d70_t2p and selfsimilar_r86 are HELD for a judge reading and have no class log)

Each row: the runner's `+` lines were reproduced byte for byte by `NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"
OPENBLAS_CORETYPE=Haswell OMP_NUM_THREADS=1` and the native (x86v4-skylakex) replay agrees with `<stem>.log`
(scripts unchanged since cf87852; emulated and native runs made here at 62c6ca1).

| script | what moves on AVX2 | verdict tokens | action |
|---|---|---|---|
| `r105_s1` | the six per-record de/y_1/2 lines of the R105 wall-jet march (chaotic at rounding level, as `r105_s2_f/g0`); S, y_m, the state agree | none | P0 reference, or the P6 precedent (`report(records=False)`) |
| `r61_free_converged` | wall-jet S step pair 0.05910/0.05970 (-1.02%) -> 0.05918/0.05961 (-0.72%); table cell 0.0591 -> 0.0592, y_m/y_1/2 +0.51% -> +0.53% (the R105 march) | none (`yes`, `x` marks unchanged) | P0 reference |
| `flow3d_rans_check` | Couette secant iteration count 15 -> 14 and the round-off-level residual columns; all PASS lines unchanged | none | P0 reference |
| `unify_front` | plane-wake cell at the iteration cap, 0.1189* -> 0.1171* (drift 17.73% -> 17.93%); R53/R54 starred cells | none (`*` on both) | P0 reference |
| `d79_k2_inner` | the step index at which each non-converging solve stops ("no damped step reduced the residual, step n"), 12 of 19 lines; every run is NOT CONVERGED on both classes | none | P0 reference; the printed step is a machine-dependent label |
| `d87_field_operator` | E4: the count of 5e5 random dU/dy where sqrt(2 S:S) != \|dU/dy\| goes 0 -> 1 (b = 2.8248311357003794e-154, whose square is subnormal; same for g) | **yes, claim D87.E4 ("exact", bit for bit, equals 0 tol 0) holds on AVX-512 and fails on AVX2** | judge reading before any reference; D87.E4's wording ("bit for bit for parallel gradients") is not machine-independent |
| `d70_t2p` | control C1 (to 0.01 points against R115's F8 rows): m18n Principle [-18.65, 2.13, -3.8] -> [-18.65, 2.08, -3.82]; C1 PASS -> FAIL, T2' not run (6 lines instead of 86) | **yes: C1 PASS/FAIL, MATCH/MISMATCH, whole T2' body absent** | judge reading; a 0.01-point control sits below the machine noise (0.05) of the m18n march; a class log would record "T2' not run" |
| `sketch_baumert_wall` | FAIL: the hard-coded pre-edit hash `d4b788274564a273` is the AVX-512 bits; at 5d25071 AVX2 gives `24eddb109393d66b` (checked on the old tree) | none after the fix; one iteration count 337 -> 236 | script fix (bit-identity claim holds on both classes), then P0 reference |

Resolved later the same day: the script now sends its round-off readings to stderr and logs only the criterion and its verdict
(native values at the change: channel 6.64e-10 against a floor of 8.13e-10, Couette 1.70e-12 against 7.24e-12; the criterion is
unchanged). Original note: `flow3d_rans_fast_check` (cpp backend is built with `-march=native` by the host's g++; numpy/OpenBLAS emulation
does not change it: with -march=znver3 the first table reproduces the runner, the second does not, 3.59e-12 vs 2.56e-12; PASS
tokens identical everywhere) and `selfsimilar_r86` (about 67 min on 4 cores; runner lines flip Y/N in principle and opt rows).

### Judge reading 2026-12-21 on the three held scripts (`judge/machine_verdicts_d87_d70_r86.md`)
- **d87_field_operator.** This was not machine drift. D87.E4 was false in IEEE arithmetic below about 3e-154. The claim, the derivation and the test are restricted to 2√DBL_MIN ≤ |dU/dy| ≤ √DBL_MAX, and the log is regenerated. The new log replays OK natively and under AVX2 emulation, so no class log is needed.
- **d70_t2p.** This is a FAILED-CONTROL class log, not P0. On AVX2 the frozen C1 fails and T2′ does not run. The class log records exactly that, and D70 §10 carries the disclosed limit that T2′ is a single-class (AVX-512) result.
- **selfsimilar_r86.** No class log. Its runner DIFF cannot be attributed to the machine, because the log was last made at 7effc88 and sigma.py and scorecard.py have changed since. Three things are owed:
  - a native replay at the current code;
  - an emulated replay matching the runner byte for byte;
  - R86 text saying that sink-flow pass membership is machine-dependent.

  **Done 2026-12-22.** Native replay at 6eb3513: every result line equals the committed log. Emulated replay at the same
  commit: all 10 `+` lines printed by CI job 156704059804 are reproduced exactly (the job reports 15 differing lines and
  prints the first 10). So the DIFF is the machine class. The class log is added by coordinator approval under the judge's
  conditions; the counts (principle 2, option set 1) and the overall FAIL are the same on both classes.


## 2026-12-22: why main has had no green run since 2026-12-15
- **`sep_step_sa_l2`** ran into the 340 minute limit of its lane in two full main runs (50808171231, 50879002998), and a third (50941253889)
  is at the limit with this script unfinished. It is one long job, not a drift. It has a full byte-identical replay record (R114 row, job A2), so it is in
  `validation/long_jobs.txt`, as `sep_step_kw_l2` was on 2026-12-20 (owner's rule on long jobs, 2026-12-18).
- Main diffs against its last green commit, so without a green run every main run replays the whole backlog since 12-15 (136 scripts), and newer
  pushes wait for hours behind it. A push to the session branch for the same commit skips its jobs, so its "success" says nothing.
- In run 50941253889 (87eb22f) every other finished lane passed.
- **`r117_mix`, `r117_supplement`** (run 50994907366 at f1912a1; `r117_identity` has the same line): only the provenance line `source hash` differs, because it hashes all of
  `src/turbmom` and tonight's merge added two modules. Every number agrees. `tools/verify_logs.py` now prints a different
  source hash as NOTE and compares the rest of the line and the log as before (test added).
- **Class references added (coordinator), for pool 2 of the same run.** Both emulated outputs reproduce every `+` line that CI printed.
  - `d55_f1_ns`: one solve (plane jet, normal stresses as traced from the Stanley DNS, n 1001) reaches S = 0.2913 "converged" on AVX-512 and
    S = 0.3942 "not converged" on AVX2; n 2001 gives 0.3942 on both. D55 already marks this case "grids disagree, not counted", so no
    claim depends on it. All other lines agree.
  - `rkein_conv`: only the position X of a largest difference moves (650 to 120, 0.189% to 0.187%; and for S-A where the difference is
    0.0000%). The place of a maximum among near-equal small values is not a result; the three-level convergence reads the same.
- **`r62_wakes`** (nightly 51029227217, pool 4, at d0b96cd; AMD EPYC runner). Full emulated run (54 min; 4 processes): every `+` line CI printed is reproduced exactly. What
  differs: Result 54's similarity cells and shape line, all starred "stop test not met" on both classes (1.2063* to 0.1651* and so on), last digits of
  the starred Result 53 and S-A cells, and k-ω's iteration count (174 to 182, same values). The verdict table is identical: Result 54, k-ω and S-A are
  judged by the march, whose numbers agree. Class reference added (coordinator).

### B1D wall sweeps, cp_cheng and rough_pipe (class references, coordinator approval, 2026-12-22)
Removed 2026-12-23: the sweep logs no longer print which start settled (`b1d/second_code_starts.md`), and both pass on the
emulated AVX2 class against the committed log. What follows is the record of why they were added.

`turbmom_b1d_sweep_cp_cheng.x86v3-haswell.log` and `turbmom_b1d_sweep_rough_pipe.x86v3-haswell.log` are the output of full
replays on the AVX2 class (emulated: numpy AVX-512 kernels off, OpenBLAS Haswell). What differs is the `@f` mark, which
start of the second code's list settled first, and one last printed digit of a code difference (rough_pipe case 10, S-A,
both starts: diff 0.19 -> 0.20, limit 1). Every status, value and verdict is the same. The lines (AVX-512, then AVX2):

```
- cp_cheng             11 sst  main   start 1: first turbulent   second turbulent   diff    0.15 PASS
+ cp_cheng             11 sst  main   start 1: first turbulent   second turbulent@0.1 diff    0.15 PASS
- cp_cheng             11 sst  main   start 2: first turbulent   second turbulent   diff    0.15 PASS
+ cp_cheng             11 sst  main   start 2: first turbulent   second turbulent@0.1 diff    0.15 PASS
- rough_pipe            5 sa   main   start 1: first turbulent   second turbulent@10 diff    0.15 PASS
+ rough_pipe            5 sa   main   start 1: first turbulent   second turbulent   diff    0.15 PASS
- rough_pipe            5 sa   main   start 2: first turbulent   second turbulent@10 diff    0.15 PASS
+ rough_pipe            5 sa   main   start 2: first turbulent   second turbulent   diff    0.15 PASS
- rough_pipe           10 sa   main   start 1: first turbulent   second turbulent   diff    0.19 PASS
+ rough_pipe           10 sa   main   start 1: first turbulent   second turbulent   diff    0.20 PASS
- rough_pipe           10 sa   main   start 2: first turbulent   second turbulent   diff    0.19 PASS
+ rough_pipe           10 sa   main   start 2: first turbulent   second turbulent   diff    0.20 PASS
```

### B1D false-convergence check, part A (class reference, coordinator approval, 2026-12-23)
`turbmom_b1d_residual_a.x86v3-haswell.log` is the output of a full replay on the AVX2 class (emulated: numpy AVX-512 kernels
off, OpenBLAS Haswell, on an Intel Xeon). CI's AMD EPYC 7763 runner reported 45 differing lines and printed 10 of them; the
replay has the same count and contains all 10. In all 45 lines the case, grid, status, Re_tau, stress ratio and grid change
are identical, the constraint residual is 0, and no verdict changes (scaled residual against 1e-4, newton_correction
against 1e-5). What differs is rounding: residuals of at most 1.4e-11, newton_correction of at most 6e-9, and which unknown
and node carry the largest of them.

### B1D k-omega sink flow K = 2.75e-06 (one log per class, 2026-12-23)
`turbmom_b1d_sink_kw_free_stream.py` records solves that differ by machine class on purpose
(`b1d/sink_kw_free_stream.md`): on AVX2 some states of one start have a non-positive omega variable and do not
satisfy the k equation; on AVX-512 none does. Its
`.x86v3-haswell.log` is a full replay on the emulated AVX2 class (Intel Xeon), for the judge's finding, not as drift.

### B1D k-epsilon sink floors (class reference from the runner, coordinator approval, 2026-12-23)
`turbmom_b1d_ke_sinkfloor.x86v3-haswell.log` is the output of GitHub's own AVX2 runner (CI run 51222857799, artifact
`replay-diffs-pool1`), not of a replay here. Against the committed log two lines differ. One is rounding (floor 1e-12,
start x10: two differences of 1e-11 % and less). The other is a status: floor 1e-14, start x1, reads "no converged
solution" on AVX-512 and converges on this runner (`b1d/baseline_ke.md`, "One floor-log line depends on the processor";
no claim rests on it).

### B1D false-convergence check, part B (class reference, coordinator approval, 2026-12-23)
`turbmom_b1d_residual_b.x86v3-haswell.log` is the output of a full replay on the emulated AVX2 class (Intel Xeon), not yet
compared with a log from GitHub's own runner. No part is reproduced bit for bit there: the records were made on AVX-512.
Scored values differ by at most 2.0 % of the step-2 limit and no step-2, -3, -4 or held verdict changes. The counts above
the criterion differ: accepted 11 of 1229 against 8 of 1231 and check 1 of 593 against 0, all four in the k-omega sink part
`kw 81` (a finding, `b1d/sink_kw_free_stream.md`, ruled on by the judge); finer solves 112 of 1577 against 112 of 1575, and
in part `sst 1` the largest is a finer solve below the criterion (2.4e-5) where AVX-512 has one above it (4.4e-4). The
earlier 2487-line output on the runner held the differing paths, which the script now prints to stderr.

### B1D k-epsilon old states (class reference, coordinator approval, 2026-12-23)
`turbmom_b1d_ke_old_states.x86v3-haswell.log` is the output of a full replay on the emulated AVX2 class (Intel Xeon), not
yet compared in full with a log from GitHub's own runner; it contains the 10 lines that runner (AMD EPYC 7763, CI run
51194479957) printed. 19 of 38 lines differ. Every "over limit" count is the same, and so are the two rows at order one
(`cp_cpqs_x`, `injection_x`); all other largest residuals are at most 1.7e-7. Differences: last digits of residuals near
1e-8, which start gives the maximum, and one state count: `sink_hi` has 10 converged states against 9. The old code's
Newton solve from start x1 on 200 intervals fails on AVX-512 (after 16 s, not the 900 s limit) and converges on AVX2; the
state is within the limit (the row's largest is 2.4e-10).

### B1D SSG/LRR-omega coarse-grid and failed solves (class references, coordinator approval, 2026-12-23)
`turbmom_b1d_ssglrr_{cpqs_starts,graded,residual,walls_near_zero,node_residual}.x86v3-haswell.log` are the outputs of full replays on the emulated AVX2
class (Intel Xeon, OpenBLAS Haswell), not yet compared with logs from GitHub's own runner. What differs is **whether a
solve converges**, and on coarse grids which state it reaches: from the same start and grid a solve converges on one class
and not the other (`cpqs_starts` 5 of 39 lines; `graded` 8 of 73, among them a converged coarse-grid state at Re_tau 351.7
on AVX2 where AVX-512 converges to 406.6; `residual` 6 of 37, one of them a status). Where both classes converge from the
same start to the common solution they agree. No benchmark row's claim rests on these off-row logs, but they show that
this model's solve status on a grid can depend on the processor; the row records were made on AVX-512. In `walls_near_zero` (near-zero stress on one wall) the tenfold start converges on 200 and 400 cells to another state than on AVX-512 (Re_tau of the near-zero wall 55 against 16.7) and returns to the common one from 800 cells; its 200 and 400 values differ by more than the pair limit. `node_residual`: on AVX2 one converged (not accepted) solve of the pipe stand-in, tenfold start on 100 cells, is a false coarse-grid state (lambda 0.00926 against 0.02082). Its node residual of 3.7e-1 is in symmetry-zero components and does not show the fault (1.4e-6 in the other equations). AVX-512 has false coarse states too, with residuals at round-off (annulus stand-in, 100 cells). The replay comparison ignores differences below 0.1, so agreement of these logs is not evidence that residuals agree.

### B1D free-shear offrow: SuperLU aborts on a runner and not on the container (2026-12-23; guard ruled go with conditions)
`turbmom_b1d_solver_free_offrow.py` exits 1 on Xeon 6975P-C (run 51263130921) and EPYC 9V45 (run 51265402635), both class
`x86v4-skylakex`: "failed to factorize matrix". Not a rounding difference in a printed number: a matrix with a column that
has no pivot puts SuperLU into memory-dependent behaviour. Cause, evidence and the guard:
`b1d/splu_breakdown.md`. A class log cannot help, and a rerun is not a repair.

### B1D curved channels, SST on grids of 800 and finer (class reference from the runner, coordinator approval, 2026-12-23)
`turbmom_b1d_solver_curved.x86v3-haswell.log` is the output of GitHub's own AVX2 runner (AMD EPYC 7763, CI run
51263130921, artifact `replay-diffs-pool6`); a replay on the emulated AVX2 class (Intel Xeon) agrees with it line for
line, 234 of 234. Against the committed log three lines differ, all SST, start 1: at Re_b 26798.8, R 3.5 (two walls) the
1600 and 3200 solves fail on AVX-512 and settle here; at Re_b 30000, R 5 the 800 value is 0.00573456 against 0.00573155
and the line gains "finer grid moved more than the limit". The accepted pairs (200, 400) are the same on both.

### B1D: three logs on the runner's AVX2 class (CI run 51300672876, EPYC 7763; 2026-12-23)
Replayed with `NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" OPENBLAS_CORETYPE=Haswell` on an Intel Xeon
(class `x86v3-haswell`). No tolerance changed and no script changed.

**`turbmom_b1d_ke_status`: class reference allowed by the judge**
([ruling](judge/b1d_class_logs_ke_residual_d.md), conditions A1 to A4). `turbmom_b1d_ke_status.x86v3-haswell.log` is the
runner's output (artifact `replay-diffs-pool0`); a complete replay of the 36 cases in a fresh tree on the emulated class
equals it line for line, and the same replay on AVX-512 equals the unchanged `.log`. First the checkpoint was fixed
(`out/b1d_ke_status` now serves its own processor class only and is ignored under `UNIFY_FRESH=1`). All 53 result lines
have the same status, value, grid pair, finer value and label. The held-row corrections differ by up to 3.8e-8 (6.4e-8
against 2.6e-8, `sink_hi`). The one other difference: on AVX-512 `sink_hi`, start 1, lists "ambient step 0 failed to
iterate at 200 intervals" (under each of its two quantities). Cause: on both classes Newton with the residual condition
gives up after 48 steps and the coupled march is tried. On AVX2 it converges in 78 steps (raw residual 3.9e-13). On
AVX-512 it hits its cap of 1500 steps at a scaled residual of 3.6e-5, inside the 1e-4 limit, with Re_theta and H equal to
the AVX2 state; only its change test is never met, because it measures `eps` relative to its local value and `eps` in the
free stream is about 1e-21 against a maximum of 0.17. The split march, tried only then, fails (it also fails when forced
on AVX2). The state is the same; AVX-512 rejects it on free-stream rounding. No status moves here: the accepted pairs
are at 400/800 and 800/1600. In general one could: a failed solve removes the pairs that use its grid. What this means
for the published run is on `b1d/baseline_ke.md`.

**`turbmom_b1d_residual_d`: the record of a ruled finding, not drift**
([ruling](judge/b1d_class_logs_ke_residual_d.md), conditions B1 to B6). The script now counts, on every converged solve
it replays, interior nodes with k <= 0 or the omega variable <= 0, and prints "INVALID STATE" with the old word beside it;
side solves with a w equation print max|w|/max|u|. Added after the ruling; the criterion, the two limits and every old
number are unchanged. The AVX-512 `.log` was remade: its old lines are identical, 0 invalid of 723 converged solves.
`turbmom_b1d_residual_d.x86v3-haswell.log` is a full replay on the emulated class whose old lines equal the runner's
artifact: 5 invalid solves (200 intervals 2, 400: 2, 800: 1), 3 of them among those the measures call harmless. The
verdicts and counts differ from AVX-512 for three causes:

1. **The solved state differs.** On AVX2, start 1 of the k-omega sink part `kw 81` has those five states with
   omega^(-1/2) <= 0 ([finding](judge/b1d_kw_sink_omega_sign.md), ruled before). This gives 11 against 8 accepted, 1
   against 0 check, 32 against 30 NOT HARMLESS.
2. **A finer residual sits near the 1e-4 line.** Three SST solves at 1600 intervals cross it (`channel.Ub.Re547` and
   `rough_channel.dU.Retau750.kplus75` start 2 on AVX-512 only; the latter's start 1 on AVX2 only). `kw 81` also gains one
   1600 solve on AVX2 with rel 0.25 and correction 1.2e290, which is not near the criterion (the sink page calls it an
   outer-edge step that no record rests on; the judge did not confirm that).
3. **The statistic is 0/0.** All 28 side-solve NOT HARMLESS lines, on both classes, are the w equation of a rotating pipe
   in the inertial-frame solve, where w is zero to rounding: rel is 1 by construction and node, sign and glob are noise.
   The old word and count stay; the line now says the measure is undefined.

**`turbmom_b1d_solver_residual`: rounding only; class reference from the runner (coordinator instruction, 2026-12-23).**
`turbmom_b1d_solver_residual.x86v3-haswell.log` is the output of GitHub's runner (artifact `replay-diffs-pool1`); the
emulated replay above equals it byte for byte, 742 lines. The same 740 states, none flagged on either class, and the
largest value of each measure over all states is the committed one. What differs is where a rounding residual is largest
(position on 271 lines, equation too on 24) and its size: up to a factor of 3000 between values of 1e-10 and below; no
value above 1e-6 differs by more than a factor of 3. The largest `newton` value is 4.2e-7 on both, 0 of 740 flagged.

The replay comparison ignores differences below 0.1, so an OK on any of these logs is no evidence that small residuals
agree. The tolerance is unchanged.

### B1D SSG/LRR-omega acceptance test (class references, on the gate's condition 3, 2026-12-23)
`turbmom_b1d_ssglrr_accept_set.x86v3-haswell.log` and `turbmom_b1d_ssglrr_accept_cases.x86v3-haswell.log` are full replays on
the emulated AVX2 class (Intel Xeon), not yet compared with GitHub's own runner. Which coarse-grid solves converge, and to
which state, depends on the class: the returned values agree within SPEC's step-2 limit, the values on 3200 cells to 2e-4
(`turbmom_b1d_ssglrr_accept_classes.log`); what differs is the list of converged solves that are not the accepted value,
which coarse pair is accepted, and on the stored cases which false states are met.

**`turbmom_b1d_v1_check`: class reference from the runner (coordinator, 2026-12-23).** `turbmom_b1d_v1_check.x86v3-haswell.log`
is the output of GitHub's runner (artifact `replay-diffs-pool7`, run 51300672876). The script compares with stored records of
the other class, for equality on that class and within 0.1 of the step-2 limit elsewhere, and says which; so 20 of its lines
are worded differently by design. No line fails on either class, all statuses are equal, and the largest difference from the
stored records is 3.0e-11 of the step-2 limit. The other differences are rounding (Newton corrections and start differences of about 1e-13).

### B1D side columns, residual check off the rows (class reference, coordinator approval, 2026-12-23)
`turbmom_b1d_rc_residual.x86v3-haswell.log` is the output of a full run on the emulated AVX2 class (Intel Xeon). Since the
fixed text for lines whose swirl is zero to rounding ([judge](judge/b1d_rc_residual.md), C1 to C5), no line of it differs
from the reference log beyond the tolerance. The raw `rel` and `glob` of those 15 measures, which are round-off and do
differ, are in `turbmom_b1d_rc_residual_raw.<class>.txt`, one file per class. The old word of such a line still comes
from that round-off `glob` against a 1e-4 threshold: if it flips on another processor, that difference must show; it is
recorded here and never exempted. `verify_logs` doesn't compare differences below 0.1, so it can't guard the small
numbers of this log. The AVX2 log comes from the emulation and hasn't been checked against CI's own runner yet.

### B1D saved-progress proof missed its own kill (CI run 51355438366, pool0; script repaired, 2026-12-23)
`turbmom_b1d_ssglrr_saved.py` printed "exit 0" where the log has "exit -9", and "passed 5 of 6": not rounding, and no fault in
the saved progress (the case still equals the uninterrupted run). The timed kill waited half of the wall time of a first,
unwrapped run. With three jobs on one runner that first run was slow, the second finished before the kill came. A rerun would
probably have passed and shown nothing. Now the clock starts as a chosen solve begins, half way through the case, and waits a
tenth of what the uninterrupted wrapped run needed from there on. The pass condition is unchanged: the kill must land and the
resumed result must equal the uninterrupted one, byte for byte. The log was remade; its three timed lines have a new label.

### B1D k-epsilon second code, altered mixing layer r = 0 (CI run 51355438366, pool6; script repaired, 2026-12-23)
`turbmom_b1d_ke_second_mixing_altered.py` differed on an Intel Xeon 8573C, class `x86v4-skylakex`, the class of the committed log: both
starts of the second code failed at level 0 where the log had an unsettled solve 4.1e-4 from the first code. So a class reference
cannot cover it. r = 0.6 agreed as before. The page had r = 0 as "does not settle" and compares nothing there; what the log printed
for it was the end point of a solve without a result. As for the floors log before, such a solve now prints no value (it goes to
stderr), and the page says that the 4e-4 was one run's. Nothing is hidden by it: "settled False; agrees False" is still compared.
Repeats here: three runs on AVX-512, each 4.1e-4 away, and one on emulated AVX2, 2.9e-2 away; settled False every time. The new log is the same on both. A second GitHub run (51386566135, AMD EPYC 9V45,
class `x86v4-skylakex`) failed on the old log in the same place.

### Screen S-ROT, rotation sweep (class reference, coordinator approval, 2026-12-24)
Main's run 51500470338 (pool6, AVX2) failed on one line of `turbmom_screen_rot.log`: the largest 400/800 difference at Re_b 20000 is 0.499 (Ro 0.35) instead of 1.8e-4.
Cause, reproduced with the emulation: on AVX2 the downward sweep on 400 cells starts at Ro 1.5 on a second, low-friction state of the published SSG/LRR-omega and stays on it down to
Ro 0 (at Ro 0.35 u 0.0242 instead of 0.0484). At Ro 0 that state gives different friction on two equal walls (0.0277 and 0.0514), so it isn't the wanted answer. On AVX2 both sweeps on 800 cells give the
normal state, and so does the upward one on 400 as far as it was repeated (Ro 0 to 0.45); all printed table values come from 800 cells and agree on both classes. No time limit or load is involved.
`turbmom_screen_rot.x86v3-haswell.log` is the emulated run; it equals GitHub's own output (artifact `replay-diffs-pool6`) byte for byte. The tolerance is unchanged.

### Version 2 screens whose numbers hung on the free sign of computed modes (CI run 51902735325, pool3 and pool5, 2026-12-26)
`turbmom_v2_plain_carrying.py` gave 1.2777 on AVX2 where the log has 0.1186. Not rounding: its test swirl is "mode 4 + half mode 5", and the relative sign of two computed modes is free, so the
processor chose between two different swirls (the judge of that form had said so in D-form 4). **Scripts repaired:** both signs are now fixed by a stated rule that keeps the committed logs. Repeated here, native and emulated
AVX2 give the logs exactly. `turbmom_v2_size_change.py` has the same swirl and the same repair. There even the word changed: demand (2), "settles within 2%", FAILS with the logged sign and holds with the
other. So that word says nothing by itself; the pages carry a note.
`turbmom_v2_plane_checks2.py` draws random fields in computed modes, so a changed sign gives another draw: 1.2 standard errors instead of 1.0, every word the same. It has a class reference,
`turbmom_v2_plane_checks2.x86v3-haswell.log`, taken from GitHub's own output; the emulation here equals it. No tolerance was changed.
The same run had 18 tests of `test_b1d_v1_free.py` red: `b1d/versions.md` said "M so far: about 5303" where the page program reads a bare number. The page is repaired, not the program.

### Result 28's variant solves that never met their conditions; Result 106, configuration R0 (coordinator approval, 2026-12-27)
The nightly 52092783840 failed on AVX2 in two lanes. No code change is behind either; both outputs were reproduced here with the emulation.
- `turbmom_rotating_channel.py` (pool7, one line): the last `fsolve` of 36 variant solves fails on each class and the script never checked it, so those printed numbers were no solutions. It now asks both
  conditions to 1e-8, retries with scaled least squares, and prints "not converged" where that fails too. The published log was made again (the main-model columns are unchanged), R28's diagnostic lines are
  corrected and say so, and `turbmom_rotating_channel.x86v3-haswell.log` is the emulated run: it differs in one cell (Re_b 5000, Ro 1.50, Ri+marginal), which converges on AVX-512 only.
- `turbmom_r106_R0.py` (three lines): both S-A jets stop at the cap of 4000 iterations, already marked NOT CONVERGED where quoted, and one k-omega row differs by 1.3e-9 against the script's own 1e-9. It gets a
  class reference from a full emulated run, as R5 did; until that is in, the R0 lane fails on AVX2 runners.
The tolerance is unchanged in both.
The reference is in (2026-12-27): `turbmom_r106_R0.x86v3-haswell.log` is the full emulated run, resumable from finished jobs saved whole; its three lines beyond the tolerance (the S-A plane-wake loop line and the k-omega and S-A comparison lines) equal those GitHub printed in that nightly.

### Result 106, configuration R1 (coordinator's task, 2026-12-28)
The nightly 52283528278 failed in `replay (R1)`: 4 of 951 lines of `turbmom_r106_R1.py`. All four come from the two S-A self-similar solves (round jet, plane wake), which end at the cap of 40000 iterations on both classes: the two
ratios printed from them and their two `spread_at_cap` values. Result 106 labels these cells NOT CONVERGED, and Result 113 (F2) replaced them by marched values, which later results take.
`turbmom_r106_R1.x86v3-haswell.log` is a full run of the unchanged script on the emulated class (4 workers, finished jobs saved whole; a restart from them gives a byte-identical log, also with four jobs solved afresh).
It differs from the `.log` beyond the tolerance in those four lines only, and they equal GitHub's printed lines character for character. No tolerance, script or ordinary log changed.

### Three old scripts met by the rotation (nightly 52950126328, pool2 and pool7, 2026-12-31)
No code change is behind them; the emulated AVX2 class repeats GitHub's printed lines character for character.
- `turbmom_bl_march.py`: nine lines of the stress-length march. The log itself says that this march is ill-posed (its values jump by tens of per cent with the step), so each class lands elsewhere; no number of it is a result.
  Class reference `turbmom_bl_march.x86v3-haswell.log`. The standard models' lines agree on both classes.
- `turbmom_lowre_damping.py` (Result 37): one cell, V0 at eps = inf, is marked "(nc)" on AVX-512 and not on AVX2, with the same printed value. Class reference `turbmom_lowre_damping.x86v3-haswell.log`.
- `turbmom_r109_rescore.py`: its first line prints the version of `progress_benchmark.json`, 7 now and 4 when the log was made. Log and json made again; that number is the only change in either.
The tolerance is unchanged.
`turbmom_r113_rescore.py` reads that json: all its 159 jobs were run again (finished 2027-01-01) and its log is identical, line for line; noted in `validation/inputs_checked.txt`.

### Result 81, one cell of the march against rising pressure (nightly 53128629951, pool1, 2027-01-01)
No code change is behind it. `turbmom_apg_lagdamp_r81.py` repeats the comparison column r73 of `apg_damping_r73`, and the same cell moves as there: m16n x = 2300 at dx 0.005, -5.74 on AVX-512 and -6.23 on AVX2
(the emulation repeats GitHub's printed line). On one machine, changing r73's constant by 1 part in 1e14 to 1e6 throws the cell between -5.72 and -6.23, while the five others tried stay within .015: the number is
settled to half a point only, and nobody should quote it closer. It fails its 5% line on both classes; counts and verdict (r73 15/20, r81 16/20, FAIL) are unchanged. Class reference
`turbmom_apg_lagdamp_r81.x86v3-haswell.log`, the full emulated run. The tolerance is unchanged.
