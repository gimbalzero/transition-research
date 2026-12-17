JUDGE REPORT D81 §10.1 a4ac357
mode=DERIVATION  item=D81 §10 + §10.1 (K2c)  commit=a4ac357
VERDICT: UNSOUND (narrowly). §10.1 closes most of rev8's fixes. Three of them (1/3, 2 and 5) now contain new forks that can change the verdict, and one rule in §10 that §10.1 does not replace contradicts it. All the fixes are to the text. The solver change itself is sound.

WHAT I RAN AND READ
- `tools/verify_logs.py --jobs 2` on four scripts, all OK at a4ac357: `turbmom_d81_k2c_pre.py`, `turbmom_flow3d_rans_check.py`, `turbmom_flow3d_shear_drive_check.py` and `turbmom_flow3d_check.py`. With hz_imp off by default, stage 1, stage 2 and the shear drive reproduce their logs.
- I read §9–§10.1, the `_hz`/`komega_step` diff, set_dt and the Douglas–Dupont notes in flow3d_rans.py, and the shear-drive mean-mode solve.

CLOSED: 4 (SE), 7 (U_c⁺ in the walls' frame; the pre-check's composite_error implements it), 8 (R4 is Couette-only; channel growth now on flow3d: extrapolated 1.2527 against K2a 1.2506; ν_imp 1.5×), 9 (SEEN is complete; the composites and costs are in a committed log), 10 and 11. The hz_imp design holds up:
- it acts on the increment only, so steady states are unchanged;
- wall-row increments are zero, so the boundary values are untouched;
- resume with it on is bit-identical (P4).

FINDINGS
1. §10's decision is not replaced and conflicts with §10.1 (derivations.md:13183-13185 against 13232-13234). Rules 1–2 still say "carried ROLL" and rule 3 says "Both rows ROLL". §10.1 says the decision is read on every resolved state.
   - If Couette is ROLL inside the band and the channel is WEAK with Δ≈0: reading §10 gives no verdict; reading §10.1 gives SURVIVES.
   - §10:13179 "same class" for grids is also not withdrawn explicitly.
2. Band-edge level (13230 against 13265). Fix 1 makes a band-edge case a per-run UNRESOLVED. Fix 5 applies it to the carried x only.
   - Example: seed a e=−2.6, seed b e=−2.85, SE 0.1 each. They agree, since tol=0.34.
   - Read per run: seed b is within 2SE of −3, so the pair is UNRESOLVED and there is no verdict.
   - Read on the carried value: Couette passes.
3. Pair structure (13241-13250).
   - "All three pairs": is the seed pair judged on R2 only, or on R1 as well?
   - No precedence is given between pairs when one pair KILLs and another is UNRESOLVED, or when a member is VOID. §9.2 fork 2 voided the row; the new text gives no rule.
   - A KILL could rest on R1-only pairs (R1 seeds; the channel dt pair is on R1) while R2 is inside the band.
   - The reference "dt 0.01" is wrong for the channel, where it is 0.005.
4. dt pair, the time error and ν_imp/hz_imp (13305-13323).
   - The pre-check's own numbers contradict "The dt pair measures about the full time error". The pair difference is half the error of the carried member: 1.58% against 3.16% in the channel. A first-order error up to about 2×tol (about 4% of x) can therefore pass undetected. The band-edge rule counts only SE, so numerical error is not separated from the decision.
   - Adaptive ν_imp is checked every 100 steps, which is every 1.0 and 0.5 time units for Couette (dt 0.01, 0.005) and every 0.5 and 0.25 for the channel (dt 0.005, 0.0025). The two pair members therefore follow different ν_imp histories and VOID checks, and the pair is not a clean refinement.
   - Steady states are unaffected by either option. For unsteady states, both options add O(dt) terms that are unmeasured nonlinearly; for hz_imp the term scales with the global Γ_max.
   - In my reading these push toward UNRESOLVED, except for the factor-2 point above, which can pass a value near a band edge.
   - The ν_imp reset (updating p.nu_imp, Solver.nu, set_dt and the cached "neu"), and resume across a reset, exist in no committed code.
5. The seed draw is not reproducible from the text (13275). "Complex standard normal … c then d" admits two draws: real and imaginary parts as separate arrays, or interleaved. Given multistability (prior art), different draws can give different verdicts.
6. Minor points.
   - The `_hz` docstring says the channel "blows up at dt 0.005". The pre-check docstring says dt 0.01 gave a LinAlgError and dt 0.005 gave g 12–14.
   - §10's header still says it "lifts A-1P", against the adopted claim wording.

WHAT K2c MAY CLAIM once fixed: as in §10.1's adopted wording, with "within 2% + 2SE, first-order time error up to about twice tol" stated.
WHAT IT MAY NOT CLAIM: everything already listed there; time-converged drag of unsteady states.
NOT CHECKED:
- nonlinear stability at ν_imp 1.1–1.2× with the D81 stress (no committed run);
- hz_imp's error size in an unsteady saturated state;
- the untracked tools/dedalus_* files.

REQUIRED FIXES
1. Restate §10's decision rules 1–3 (and the grid "same class") for resolved states, ROLL or WEAK.
2. Say whether the band edge is per run or on the carried value only.
3. Specify which seed pairs count (R1, R2), the precedence between pair outcomes (KILL, UNRESOLVED, VOID), whether R1-only pairs may KILL, and the channel's dt reference.
4. Correct the dt-pair statement. Either carry the extrapolated or fine-dt value, or bound the time error of the carried member and include it in the band-edge rule. Define the ν_imp check interval in time units, so both pair members reset at the same t.
5. Specify the random draw exactly (array calls, or a committed function).
6. Make the two docstrings agree on the failed run.
