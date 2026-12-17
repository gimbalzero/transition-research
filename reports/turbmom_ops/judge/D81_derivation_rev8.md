JUDGE REPORT D81 §10 daf35ac
mode=DERIVATION  item=D81 §10 (K2c)  commit=daf35ac
VERDICT: UNSOUND (narrowly). The design is a real improvement on K2b, but several class and agreement rules have forks that can change the verdict. Two rules let a failing D81 escape a KILL. All fixes are to the text; no code change is needed.

WHAT I RAN AND READ
- I re-ran three checks with `tools/verify_logs.py`, and all three reproduce at daf35ac: `validation/turbmom_flow3d_rans_check.py`, `validation/turbmom_flow3d_shear_drive_check.py` and the stage-1 `validation/turbmom_flow3d_check.py`. Stage 1 still reproduces after the shear-drive change to flow3d.py.
- I read §9–§10, the bb7acf2 diff (the Neumann mean-mode solve, and how `b` is used with ν_imp), the flow3d_rans header and set_dt, and the prior-art report.
- No K2c script exists. One file is untracked (`tools/dedalus_wall1d.py`), and I did not look at it.

FINDINGS (most serious first)
1. The ROLL and NO ROLL classes overlap, and they also leave a gap (§10 "Classes per run").
   - ROLL uses the time-mean rms of v. NO ROLL uses the rms of v at the end.
   - If the time-mean is ≥0.01 and the end value is <0.01, the run is both. Read as ROLL, it can KILL. Read as NO ROLL, D81 is VOID and there is no verdict.
   - If the time-mean is <0.01 and the end value is ≥0.01, the run is neither.
   - For a STEADY stop before t = 100, the "averaging window" is not defined.
2. The seed rule does not cover ROLL + UNRESOLVED. K2b's carry-over rule (§9.1/§9.2: "carry the ROLL seed when the other is … NO STEADY STATE") allows reading A: carry the ROLL seed, so a verdict is possible. The §10 fallback allows reading B: no verdict.
3. Under time-accurate integration, "D81 NO ROLL → VOID" no longer rests on its K2b rationale (that a capped march snaps back to the base).
   - In K2c, a state with rms v < 0.01 is a possible physical outcome: weak saturation, which would refute "rolls are the missing mixing". It is now voided instead of killing.
   - Likewise, the seeds or grids can disagree while every state reached lies outside the band. The row is then UNRESOLVED, so no KILL. A failure can escape.
4. SE is not fully defined.
   - Reading A: ddof=0. Reading B: ddof=1. They differ by a factor of 1.155, which moves both the ROLL/UNRESOLVED boundary and tol.
   - It is also unstated whether e is computed from each batch-mean profile or as the mean of instantaneous e. The carried value differs between the two readings because e is nonlinear in Ū.
5. The tolerance was loosened without a declaration.
   - tol = max(2%, 2√(SE_a²+SE_b²)) allows up to 0.85 point for Couette, against §9.1's 2% rule (with a 0.02 floor) and the AGENTS.md hard rule that two resolutions agree within 2%.
   - Neither departure is declared.
   - The decision also ignores SE at the band edges. For example, e = −2.9 ± 0.3 SURVIVES and −3.1 ± 0.3 KILLs.
6. Seed definition (§10 "Seeds").
   - Reading A: k_z is the physical wavenumber. Reading B: k_z is the mode index. They differ by e⁻⁵ versus e⁻¹⁰ at the channel's K2a period.
   - It is unstated whether the sum starts at i=0 or i=1, and whether the (0,0) and Nyquist modes are seeded.
   - "Neither seed favours a period" is false. Both seeds weight the box-scale modes most strongly, so seed agreement cannot detect a bias from that weighting. The prior art says the period changes Cf by up to 30% (Garbaruk 2015).
7. Couette U_c⁺ is ambiguous.
   - With drive='shear', both wall speeds are free (flow3d.py, the shear branch). Nothing pins the Galilean mean, so U(+1)+U(−1) can drift.
   - "The time-mean wall speed" could be U(+1), −U(−1) or ½(U(+1)−U(−1)). §9's symmetrisation formula assumes Ū(0)=0.
   - The C0 STOP check settles the composite-versus-raw reading, but not this one.
8. The solver evidence is overstated.
   - R4 checks growth for Couette at Re_τ 500 only. The flow3d_rans check log has no channel growth rate. "K2a's growth rates are reproduced" and the claim that D81 is unstable "in both rows (… R4)" therefore rest, for the channel, on rolls.Problem alone.
   - R4 used ν_imp = 1.2·max ν_t, but K2c uses 3×, which is not validated for time accuracy.
   - At the frozen dt = 0.01, the growth rate is off by 0.50% (first-order Lie splitting). This is not stated in §10, and the dt check therefore measures roughly the full error.
   - S2 (shear drive) covers only the 1D C0 steady state; S3 runs 10 steps.
   - The disclosed loosening from 1e-12 to 1e-10 is acceptable. I estimate the round-off of ν D1 U at N=192 at about 3e-13, and the speed criterion (1e-7) was not changed.
9. SEEN and blindness.
   - "No nonlinear D81 or C1 state" contradicts §9.4. There, a tiny-grid D81 Couette run sat at rolls with max|v| 0.83 that were still changing, and the A=0.5 run diverged. That observation motivated the time-accurate design.
   - §10's SEEN list cites only §9.1's list.
   - The C0 composites on the flow3d grids (−11.528, …) and the measured cost of 0.12–0.37 s per step at nx = 1 appear in no committed log or script. I grepped for them.
   - The bands predate all of this, so the verdict is still blind; the problem is incomplete disclosure.
10. The grid test is weak in y: N 160→192 for Couette is a ratio of only 1.2. R1 has about 4 harmonics per roll in the channel (6.4 points per period).
11. Minor points.
    - "C0 control failure" is listed under VOID, but the control section says STOP.
    - Rms of v: node-mean or quadrature-weighted?
    - The channel τ̄_w VOID can trip on a drift in U_b over the window (τ̄_w = 1 − ΔU_b/T). That gives no verdict rather than a wrong one.

On the dimensional limits: they are stated honestly (A-2D3C kept; results only "in the stated boxes"). Items 6 and 8 qualify "relaxes A-1P" and the solver claims.

WHAT K2c MAY CLAIM once fixed: the screen-grade time-averaged 2D-3C drag of the states reached from the two committed draws, in boxes of 4πh and πh, above y⁺ 100.

WHAT IT MAY NOT CLAIM: period selection independent of the box or the seed spectrum; stability or uniqueness; anything about 3D flow; convergence to the AGENTS 2% standard where SE sets tol; law evidence.

NOT CHECKED: the C0 composites on the flow3d grids (no script exists); nonlinear stability at ν_imp 3×; the size of the Galilean drift; the untracked file.

REQUIRED FIXES
1. Make ROLL, NO ROLL and UNRESOLVED disjoint and exhaustive, and define the window for STEADY runs.
2. State the outcome for ROLL + UNRESOLVED (and ROLL + VOID) across seeds.
3. Decide, and justify for a time-accurate run, whether a D81 rms v < 0.01 is a VOID or a KILL. State whether all-states-outside-band disagreement KILLs.
4. Define SE fully (ddof; how e is computed per batch and for the carried value).
5. Declare the tol departure from §9.1 and from the AGENTS 2% rule, and state how SE enters the band edges, or declare that it does not.
6. Define the seed exactly (k_z units, the i range, which modes), and withdraw "neither seed favours a period".
7. Define U_c⁺ under a free Galilean mean.
8. Correct the solver-evidence text: R4 covers Couette only, the 0.5% error at dt 0.01, and ν_imp 3× is unvalidated. Add the channel growth or state that it is missing.
9. Complete the SEEN list (§9.4 states, S1) and commit the source of the quoted C0 composites and costs.
