JUDGE REPORT D81 §10.3 404043e
mode=DERIVATION  item=D81 K2c (§10 + §10.1 as kept, §10.2 as amended by §10.3)  commit=404043e
VERDICT: SOUND WITH LIMITS. §10.3 closes all four rev10 fixes. It opens no new fork that two implementers would read differently. K2c may run, screen-grade, under the limits below.

WHAT I RAN AND READ
- I read `git diff 6f1e90b 404043e`: only `reports/turbmom_derivations.md` changed, with the §10.3 block and the header line. `src/`, `validation/` and `tools/` are unchanged since 728023b.
- I read §10.2 in full (derivations.md:13372-13471), §10's run classes (13160-13180), §10's Base bullet (about 13129-13133), `k2c.seed_modes`, `k2c.NuImpController`, and the clip counters in `flow3d_rans.py` (lines 184-185 and 508).
- `python3 tools/verify_logs.py --jobs 2 validation/turbmom_d81_k2c_pre.py` gave OK.
  - The checkout had moved on to main at 551f48c during the session. `git diff 404043e HEAD` touches none of k2c.py, flow3d_rans.py, the pre-check script and log, or the derivation log.
- Blindness: `validation/turbmom_d81_k2c.py` exists on no branch (`git log --all`). No nonlinear state was seen.

THE FOUR REQUIRED FIXES
1. Rule 3 margin: CLOSED.
   - Each job now needs a margin of 2·SE_j + E_t. Jh is one of the four jobs, so a rule-3 FAIL implies that x* also meets rule 2's FAIL margin U. A less converged row can therefore never give a stronger verdict.
   - The rev10 example now gives NO VERDICT: Jh is outside by 0.15, less than 0.31.
2. Complete list of what makes a job bad: CLOSED.
   - Items 1-6 cover everything I asked for. Clip counters exist and are cumulative, so "increase inside W" can be implemented.
   - Compared with §10's VOID list, two items are no longer on it:
     - C0 failure, which now STOPs the script (§10, kept);
     - D81 NO ROLL, which became a reading only in §10.2 and was not asked for in rev10. See limit 2.
3. Start value of ν_imp: CLOSED.
   - The start is 1.5 max ν_t of the base, and §10's base is the one 1D C0 state for every model.
   - The start ratio is therefore 1/1.5 = 0.67. That lies inside [0.5, 1.1], so the controller does not reset at t = 1.
   - "3×, held fixed" is withdrawn.
4. Assumptions of U, and "bounded": CLOSED.
   - I checked the 86% figure: P(|t₃| < 2) ≈ 0.861.
   - The word "bounded" is replaced, and the three may-not-claim items are added.
   - The lesser points (agreement written as ≤ tol, equal-weight time mean, STEADY tested at whole time units, per-grid seed scale disclosed) are all stated.

FINDINGS (limits, not forks)
1. A rule-3 KILL rests on a grid test that has failed.
   - Fix 4 says grid error enters only through the grid test's tol. Rule 3 fires precisely when that test has failed, so in a rule-3 FAIL the grid error is shown to be above tol and is unbounded.
   - Example (channel): J0 = Jh = Jb = 1.40, SE 0.03, E_t = 0, Jg = 2.40. Rule 3 gives FAIL and KILL. Yet a second-order extrapolation in grid (refinement ratio 1.5) gives 1.40 − 1.0/1.25 = 0.60, which is inside the band.
   - This is not an ambiguity, and there is no inversion against rule 2. The KILL is unambiguous at R2 but not grid-converged, which conflicts with the hard rule that every reported number needs a two-grid check.
2. D81 NO ROLL is no longer bad.
   - A Couette job that loses its rolls through a numerical fault would give e ≈ −11.5% (the base value), so FAIL and KILL. Under §10 it would have been VOID.
   - K2a's linear instability on flow3d makes this unlikely, but nothing in the procedure catches it.
3. The controller VOID is checked only at whole time units, so excursions between checks go undetected.
4. For a STEADY job, "inside W" for clips means the final state. This is unambiguous but degenerate.

WHAT K2c MAY CLAIM
- §10.1's adopted wording, with §10.2's and §10.3's qualifiers: agreement within 2% plus 2SE, and the time error estimated, not bounded.

WHAT IT MAY NOT CLAIM
- that a rule-3 KILL is grid-converged. It must be reported as "KILL at R2; grid test failed", with the R1 to R2 trend;
- that a Couette KILL reflects roll physics when a_v < 0.01 in that row. The ROLL/WEAK reading must be reported beside it;
- that the time error is bounded;
- that grid error is included in U;
- calibrated 95% coverage;
- time-converged drag of unsteady states;
- stability or uniqueness;
- 3D flow;
- period selection independent of the box;
- law evidence.

NOT CHECKED
- Nonlinear behaviour under the controller and the hz_imp error in saturated states: no committed run exists.
- The 53 files added between 404043e and 551f48c, apart from confirming that none touches the K2c code, its log or the derivation.

REQUIRED FIXES: none.
