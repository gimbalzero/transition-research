JUDGE REPORT  mode=GATE  item=B1D 1-D solver, wall-bounded and transitional-roughness part  commit=2d47d89 (audited) and d9f8042 (verdict given for this one)

VERDICT: the solver as a whole is NOT TESTABLE at d9f8042. The equations are right. The status it assigns is not reliable for k-omega (every flow), for SST on the rough pipe, or for any rough-channel row.

| Flow | S-A | k-omega 2006 | SST |
|---|---|---|---|
| channel, pipe, open channel, annulus, Couette, Couette-Poiseuille (4), rotating channel, rotating pipe, injection | FROZEN WITH LIMITS | NOT TESTABLE | FROZEN WITH LIMITS |
| curved channel | FROZEN WITH LIMITS | NOT TESTABLE | FROZEN WITH LIMITS (finding 7) |
| fully rough pipe | FROZEN WITH LIMITS | NOT TESTABLE | NOT TESTABLE |
| fully rough channel, transitional channel | NOT TESTABLE until change 2 | NOT TESTABLE | NOT TESTABLE until change 2 |
| supersonic channel, pipe | NOT TESTABLE until change 4 | NOT TESTABLE | FROZEN WITH LIMITS |
| sink | FROZEN WITH LIMITS | NOT TESTABLE | FROZEN WITH LIMITS |

One-sentence reason: for k-omega the solver's own warm-up can drive a turbulent start to the zero-k solution, so it reports "laminar" (scored as a fail) where a turbulent solution exists and the second code finds it.

No benchmark row was solved. All parameters below are off-row.

FINDINGS

1. **[decides] False "laminar" for k-omega.** Smooth channel, both starts:

| Re_tau | solver | second code U_b+ |
|---|---|---|
| 120 | laminar, U_b+ 40.0 | turbulent, 13.84 |
| 160 | laminar, 53.3 | turbulent, 14.75 |
| 200 | laminar, 66.7 | turbulent, 15.43 |
| 80, 100, 140, 170, 190, 220 and above | turbulent | agrees |

   - Cause: `solve()` (src/turbmom/b1d.py:704) runs a segregated warm-up before Newton. At Re_tau 200, max mu_t/mu is 18.0 after the momentum solve and 0.0 after `warm`. Newton straight from the SPEC start, without the warm-up, converges to the turbulent answer in all three cases.
   - It is erratic. Twelve channels at Re_tau 120.0000 to 120.0011 (one start) gave 3 laminar and 9 turbulent. At 3000.0000 to 3000.0011: 2 and 10.
   - Couette at Re_c 3060.0072: laminar from both starts. Second code: C_f 0.00589, turbulent.
   - Random sweep, 12 off-row cases per flow, one start each. False laminar appeared in: channel at Re_tau 1800-4500 (3), open channel (2), pipe (2), Couette (3), rotating pipe (2), supersonic channel (1), supersonic pipe (2), and the smooth half of the transitional cases (9 of 36). None appeared in the annulus, Couette-Poiseuille, rotating channel, curved, injection or fully rough flows. They use the same warm-up, so that is no clearance.
   - One bad start of two would give a false "not unique"; two give a false "laminar".
   - Every committed verification case passed, so the committed checks do not detect this.

2. **[decides] Rough-channel status is not SPEC section 4.** SPEC says both solves must meet steps 2 to 4 and that the row takes the failing status.
   - The laminar test looks at the rough solve only (`nut_ratio`, b1d.py:922, used at 954). Grid doubling is tested only on the difference, not on each solve.
   - Demonstrated with k-omega at Re_tau 110, k_s/delta 0.2: the smooth solve is laminar (mu_t/mu = 0.0), yet the status is "turbulent" with Delta U+ = 42.6. At Re_tau 70 it is 22.9.
   - This code path serves all three models. For S-A and SST I found no wrong value.

3. **[decides] SST on the rough pipe fails where a solution exists.** At Re_D 1e6:
   - r/k 14 and 18: unconverged from both starts. r/k 16: one start unconverged, the other ends in an uncaught `RuntimeError: Factor is exactly singular` (b1d.py:552).
   - The second code converges at 14, 16 and 18 (lambda 0.02276, 0.02271, 0.02266). Its own last change at 14 is 3e-4, outside the plan's 2e-4.
   - r/k 20, 24, 29 and 33 converge. At r/k 20, Re_D 9e5 and another starting u_tau it did not.
   - The row at r/k = 15 lies inside the failing range. The only committed case is r/k = 45.

4. **[limits] Other departures from SPEC section 4.**
   - "Cannot run" does not exist. A sink ambient sequence that does not settle returns "unconverged". Both count as fail, but they are different statuses.
   - `prev = out` (b1d.py:957) is set after a failed level too. A failed level followed by one converged level can pass as "two grids agree". A stub (fail at 200, converge at 400) returned "turbulent", n = 400.
   - A solver exception is not turned into a status. One SST channel in 12 at high Re (Re_tau 2282) also crashed.
   - The ambient sequence is settled on the coarsest grid only.
   - Correct as written: doubling to 25600, the min(0.1%, w/5) limits, the tenfold tolerance test, two starts, the laminar threshold, and the domain-doubling test.

5. **[limits] Equations as coded: correct.** I checked the code line by line against SPEC section 7 and design section 6, and re-derived the sink terms, the omega^(-1/2) transform, the azimuthal momentum and the supersonic scaling.
   - S-A with f_t2, k-omega 2006 klim and SST-Vm match the published forms as I know them, including the rough-wall conditions. The TMR pages were not opened.
   - In the scored frame the rotating channel and rotating pipe reduce to the non-rotating flows for all three models, as SPEC requires.

6. **[limits] SPEC section 8 checks.**
   - Tolerances and cases were committed (b7809c3) before the solver (e0c0fc6) and were not changed later.
   - (a) Laminar: every flow passes. Replayed OK.
   - (b) Manufactured: every model, planar and in r. Replayed OK at both commits. The sink outer edge is not covered.
   - (c) Second code: all pairs pass within 0.1% except SST on the curved channel.
   - Extra off-row comparisons near the row ranges, for flows from every family, agree within 0.16% wherever both codes settle. I used the rows' looser 0.1% grid limit in several of them.
   - Independence: the discretisation, unknowns and Jacobian are truly different (spectral elements, log-omega, complex step). Both codes share one equations page, so an error there would be common to both; finding 5 covers that. The second code's curved-channel operator was corrected after the first comparison, to what section 1 of the page already said.
   - The second code has no laminar or two-start logic, so status rules are checked by nobody.

7. **[limits] SST on the curved channel.**
   - "Real curved rows may end unconverged" is too pessimistic. At Re_b 80000 to 95000 and R 3.2 to 38, all 20 off-row cases converged.
   - At Re_b 80000 the second code agrees within 0.13% at R = 3.5, 5, 7, 25 and 37. It does not converge at R = 9, 12 and 16. Rows in that range are "single-code".
   - The failing case (R = 5, Re_b 30000): continuation in Re_b converges smoothly from 80000 to 32000 and stops at 30000. With S in place of W in the limiter (diagnosis only) it converges.
   - Reading: the vorticity limiter of the specified model triggers it, and both iterations cycle at its switch. It is not a formulation error. Whether a solution exists at that point is open.
   - The author's loss-of-ellipticity cause is not supported. Only 2 of 1601 nodes of the unconverged iterate meet the condition, and a converged case (R = 80) has 4.

8. **[limits] Omega floor in the sink flow.**
   - Accept as numerical. The second code uses log-omega with no floor and agrees within 0.01% on the verification case, and also at K = 1.7e-6 and 2.6e-6.
   - The log's statement that it decides the SST status holds at the plan's 2e-4 limit. At the rows' 0.1% limit, floor 1e-8 also gave "turbulent" with the same values. No floor at all was not tried at that limit.
   - It needs a line in SPEC, and the floor sweep printed beside each SST sink row.
   - Table row 12 ("none found") contradicts `solver_verification.md` ("the floor decides the status").

9. **Choices where SPEC is silent** (`solver_equations.md` section 8)

| # | Ruling | Can the alternative change a row? |
|---|---|---|
| 1 | accept, record in SPEC | unlikely: C_f moves 0.03 to 0.10%, bands 1% or more |
| 2 | needs SPEC amendment | yes: density-weighted diffusion moves S-A C_f by -0.6% (M 1.5), -0.8% (M 2), -1.25% (M 2.8); bands 1 to 2.3% |
| 3, 5 | accept | no: 0.0000% on channel, injection, supersonic channel, sink |
| 4, 14 | accept | no |
| 6 | accept: it is the published form | not measured |
| 7 to 10 | accept as starts | only through the path; see finding 1 |
| 11 | needs SPEC amendment | yes: unconverged to a value |
| 12 | accept, record in SPEC | see finding 8 |
| 13 | accept, record in SPEC | yes, "unconverged" |
| 15 | accept | part of the definition |

   Not in the table and must be: the warm-up between the SPEC start and Newton. It decides statuses.

10. **[minor] Row mapping: correct.** All 82 cases (108 rows) and the 6 transitional cases receive their frozen inputs and map to their own scored quantity, including the corrected k_s/delta 0.0725, bulk for Barros and centre-line for the other four. Centres are read only for the starting u_tau, the sink's starting thickness and the step-2 limit. An unscored output of a case (for example the unscored Corenflos wall) is still held to 0.1% and could make a scored row "unconverged".

11. **[minor] Not produced by `run_case`:** the inertial-frame side values (the solver can compute them). The S-A rotation correction and Wilcox's mass-transfer condition are declared not done. SPEC wants these printed beside the scores.

12. **d9f8042 against 2d47d89: the author's statements hold.**
   - No file in src or tests changed. The rough-wall manufactured solutions are test side only, and all pass (lowest order 1.94). The stale "doubtful input" line is gone.
   - The k-omega branch for k_s+ <= 5 is indeed in no committed check. I compared it at k_s+ 4.2 and 4.0: the codes agree within 0.01%. No row reaches it (lowest is 5.086).
   - Findings 1 to 4 are unchanged by this commit.

WHAT MUST CHANGE FIRST
 1. k-omega: the path from the SPEC start must no longer lose an existing turbulent solution, shown on off-row cases across each flow's range and not on one case per flow.
 2. Rough channel: steps 2 to 4 applied to the smooth and the rough solve separately.
 3. SST rough pipe: the failure at low r/k resolved, with a check near r/k 15. Exceptions must become a status, and a failed level must not count as one of the two grids.
 4. SPEC amendment for choice 2 before S-A is scored on supersonic rows, and for choice 11. "Cannot run" implemented.
 Changes 1 to 3 alter the solver, so the section 8 checks must be replayed afterwards.

WHAT THE RESULT MAY CLAIM: the coded equations are the named models. Where both codes converge to the turbulent solution, their values agree within about 0.16%. The pairs marked FROZEN WITH LIMITS may be scored once the exception and failed-level faults in change 3 are fixed, because those are in shared code.

WHAT IT MAY NOT CLAIM: that a "laminar", "not unique" or "unconverged" status from this commit is a property of a model; that the two-start rule has been verified; that SST fails on the curved channel because the equations lose ellipticity.

NOT CHECKED
 - `turbmom_b1d_solver_compare`, `_status` and `_sinkfloor` were not replayed in full: a joint replay hit my time limit. `_laminar` (at 2d47d89), `_mms` (both commits) and `_f5t` (at d9f8042) replay OK.
 - SU2 source and TMR pages were not opened, so "as SU2" in the choices table is not confirmed.
 - The sweeps are samples of 12 with one start each; the absence of failures for S-A and SST is not proof.
 - Free shear, except that the exposure statement exists and is specific. I could not verify what was printed to a screen.
 - Whether any actual row fails: not run, as instructed.
 - My worktree is removed. The interrupted replay may have left an empty `/tmp/verify_logs_*` directory.
