JUDGE REPORT D81 §10.2 728023b
mode=DERIVATION  item=D81 K2c (§10 + §10.1 as replaced by §10.2)  commit=728023b
VERDICT: UNSOUND (narrowly). §10.2 closes all six rev9 fixes: one decision, a defined row precedence, the band edge applied on the row, the time error inside U, the seed and the ν_imp controller as committed code, and the docstrings now agree. Two forks remain that can change the verdict. Rule 3 can KILL a row inside the declared error budget, and replacing "classes" in full removes the run-level VOID list.

WHAT I RAN AND READ
- `python3 tools/verify_logs.py --jobs 2 validation/turbmom_d81_k2c_pre.py` gave OK at 728023b, so P1–P5 reproduce.
- I read §10 and §10.1 in full, §10.2 (derivations.md:13372-13471), `src/turbmom/k2c.py`, `Solver.set_nu_imp`, `komega_step`/`_hz`, P5, and judge/D81_derivation_rev9.md.
- Blindness: `validation/turbmom_d81_k2c.py` does not exist on any branch, and a4ac357..728023b holds only this commit. No nonlinear state was seen.

FINDINGS
1. Rule 3 ignores the error budget (13448-13450 against 13432-13436).
   - Rule 2 KILLs only when x* is outside the band by more than U = 2SE + E_t. Rule 3 KILLs when all four x are outside by more than 2·SE each, with no E_t, even though J0, Jb and Jg all carry the dt₀ time error.
   - Channel example: J0 = Jb = 1.40, Jh = 1.15, SE 0.03 each, so E_t = 0.25 and U = 0.31.
     - If Jg = 1.40, rule 2 applies: 1.15 is outside by only 0.15 < U, so NO VERDICT.
     - If Jg = 1.60, the grid test fails (diff 0.20 > tol 0.117). Rule 3 applies: all four are outside by more than 0.06, so FAIL and KILL.
   - The first-order extrapolation 2·x(Jh) − x(J0) = 0.90 lies inside the band.
   - So a less-converged row gives a stronger verdict than a converged one. The FAIL also falls inside the time error the section itself declares.
2. The VOID definition was removed with "classes" (13378-13388 against 13429).
   - "Bad" means "VOID, or SE above bound", but §10.2 never defines VOID. It replaces §10/§10.1's classes in full (the VOID list was §10's "Classes per run", 13166-13172, and §10.1 fix 1), and keeps only the channel τ̄_w VOID rule. The controller's VOID (ν_t > 1.2ν_imp) comes from the code.
   - A positivity clip of k or ω inside W: reading A (literal) says the job is not bad and the row can PASS or FAIL. Reading B (§10's list) says it is bad, so NO VERDICT.
   - The solver clips and counts (`flow3d_rans.py:505-508`), so this case is plausible in a saturated D81 roll state.
   - Non-finite values and solver exceptions are likewise not stated as bad.
3. The start value of ν_imp is a fork (lesser).
   - §10's Base (kept) says 3× held fixed. §10.1's "Settings" bullet, which may fall under the replaced "dt settings", says start at 1.5×. NuImpController sets no start value.
   - With 3×, the first check at t = 1 resets the value (r ≈ 0.33 < 0.5). The verdict can change only through state selection in a multistable box.
4. Unstated assumptions in U (13432-13436). These are limits, not forks.
   - U contains no grid error. R1/R2 are bounded only by tol, which allows about 2%.
   - 2SE over 4 batches has 3 degrees of freedom. If batches are independent this covers about 86%, but batch independence at length 50 is not shown.
   - E_t is a difference of two noisy averages and can be small by chance. If J0 and Jh reach different states, E_t is a state difference, not a time error.
   - "Bounded by a first-order estimate" (13462) overstates "estimated, assumed".
5. Lesser points.
   - "Agreement" is never written as |x_p − x_q| ≤ tol.
   - The time-mean sampling (every step or every time unit) is not given, nor the instants of the STEADY test.
   - The seed's scale factor differs slightly between R1 and R2 (max|v| is taken per grid).

The rest checks out:
- The four-way row table is exhaustive: bad, then agree, then the PASS/FAIL/edge cases.
- Rule 1 takes precedence, and the decision is complete, with FAIL before PASS.
- The channel Jh is now on R2. The cost of about 38 CPU-h matches the log's step costs.
- The ν_imp checks fall at whole time units, and resume across resets is bit-identical (P5b).

WHAT K2c MAY CLAIM once fixed: §10.1's adopted wording plus §10.2's three qualifiers. Agreement is within 2% + 2SE.
WHAT IT MAY NOT CLAIM:
- that the time error is bounded (it is estimated and assumed);
- that grid error is included in U;
- calibrated (95%) coverage of 2SE;
- time-converged drag of unsteady states;
- stability, uniqueness, 3D flow, period selection independent of the box, or law evidence.

NOT CHECKED: nonlinear stability under the controller, hz_imp error in saturated unsteady states (no committed run), and the untracked tools/dedalus_* files.

REQUIRED FIXES
1. Make the rule-3 FAIL margin consistent with the declared error budget (the time error of every job), or state and justify why rule 3 may KILL with a margin smaller than U.
2. State the complete list of what makes a job bad: positivity clips inside W, non-finite values, solver exceptions, the controller VOID and the τ̄_w rule.
3. State the start value of ν_imp.
4. State the assumptions of U from finding 4, and change "bounded" to "estimated" in the claims.
