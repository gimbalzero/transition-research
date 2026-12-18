JUDGE REPORT  mode=DERIVATION  item=D85 rev2  commit=e220ce2d

This report replaces my earlier report at ba8981fa. It covers rev 2 plus the §12.8 amendment.

VERDICT, Part A: SOUND WITH LIMITS. P3rB is still frozen (same band, frozen_at 80b2fdc) and is honestly labelled an assumption test of A85.8. Two things in §12.8 must be dealt with at GATE:
- §12.8 adds a condition to P3rB, τ̂ ≥ 1, with no rule for how it enters the verdict. As written, a failing P3rB could be excused afterwards.
- Its claim that τ̂ < 1 would "weaken, not reverse" the sign is unproven, and false for small τ̂.
VERDICT, Part B: SOUND WITH LIMITS. Unchanged; §12.8 does not touch it.

RULING ON THE REV-1 FINDINGS
- Answered: previous 5 (relabel), N1 (recorded), N2a (two-grid table with NO VERDICT, never a hold), N2b (per reading, scored apart), N4 (S-A 6.110/6.193 and k-ω 6.698/6.284 match turbmom_scorecard_sep.log:15-30), N5, N6 (§12.2), N7 (#117), N8 (§12.6).
- Answered, but the fix opens new forks (finding 4): N2c.
- Declared OPEN, which is honest; the gap remains: N3 (item 7a off the chord).
- Partly answered: previous 7 / A5m (finding 3).
- §0: unchanged since 601e703. The only difference is one trailing blank line.

FINDINGS
1. §12.8's τ̂ condition has no defined place in the verdict.
   - "P3rB's condition is now T85.2, A85.8 and τ̂ ≥ 1 ..." (derivations.md §12.8) does not say whether τ̂ is evaluated on the data (T85.3, which "does not settle" it) or on PT's own solution.
   - It does not say what verdict follows if the condition is not met. Reading A of the fork: the verdict stands regardless. Reading B: an x_r ≥ 6 is excused when τ̂ < 1 somewhere.
   - Reading B is an escape hatch added after the freeze.
   - claims/D85.json P3rB was not updated at e220ce2d (its statement omits τ̂), so the two frozen texts now differ.
2. "That would weaken, not reverse, the sign argument" is not shown.
   - Under reading B the length is l = κ D d·min(τ̂^p, 1), with p = 0.639 (constants/principle.json:456-458, fitted).
   - Over x/H 1-4 the measured length is 0.11-0.60 κd. The sign reverses wherever τ̂ < (measured/κd)^(1/p), which is about 0.03 at x/H 1 and about 0.45 at x/H 4.
   - x/H 4 already gives τ̂ = 1.2 from crude data.
3. T85.3 cannot bear the weight put on it.
   - At x/H 1, τ̂ = 214 comes from τ_w = +0.00001. That value is a linear interpolation of C_f between +9e-5 (x/H 0.484) and −1.1e-4 (x/H 1.804), which brackets the corner-vortex sign change.
   - Given C_f's quoted uncertainty of 15-17% (cf_table3.csv), τ_w at x/H 1 is consistent with zero, so τ̂ there is undefined, not 214.
   - At x/H 1.5, 2 and 2.5, τ_w is interpolated between points 1H apart.
   - At x/H 3, τ_F (−0.00209) has the same sign as τ_w (−0.00031). Under item 4 the wall is then valid at the peak, which contradicts the §4 narrative (the traction crosses zero below the shear layer). §12.8 does not discuss this.
   - The y-grid (np.interp) clamps U, V and uv below the lowest LDV point.
   - The author's own caveats (wrong sign at x/H 1 and 3, size 0.05-0.8 of −uv) are correctly stated.
4. Reading B is not "fully defined" (§12.4). These are concrete forks:
   - (a) With the lower wall connected, the foot point near the lip is the corner. There τ_w, the normal ray and J are undefined (A85.3). This region also governs τ̂ and D early in the bubble.
   - (b) Top wall. One reading: it is invalid at the shear layer, so the lower wall owns it by the fallback. The other: it is valid there and owns it, so b− = ∞ and d_o is about 8H.
   - (c) The 1-D tie rules have no 2-D form.
   - (d) Solver, base grid, inflow and the convergence test are not named.
   - (e) Which neg→pos C_f crossing counts as x_r. The README definition (data/backstep_driver1985/README.md:19-20) is ambiguous when a corner vortex exists; k-ω shows 3 crossings (scorecard_sep.log:30).
5. A5m is still a tautology, yet it is registered as an "exact" claim.
   - With one wall, `field_owner_nodes` returns 0, and `own_code` is identically 0 (validation/turbmom_d85_tensor_form.py:299-304).
   - A5g is a real check: `code_owner` matches sigma.py:479-487, with 0 mismatches.
6. P3rA is "frozen" before its rule exists. Item 7a's off-chord definition need only precede reading A's own run, not P3rB's, so it can be chosen after P3rB's outcome is known.
7. Numerical misstatement in §12.4. It says the ratios move "to 0.05 (x/H 12)". The log shows 0.91→0.84 (Δ0.07) at x/H 12 and 1.37→1.33 at x/H 8. §11.4's "0.82-1.37 of κH" is stale (now 0.80-1.33). The signs are unchanged.
8. Minor: §12.8 cites `referee/D85_rev1.md`, which is absent at e220ce2d. It exists only at 7e4441f on another ref.

WHAT IT MAY CLAIM
- PT with item 7a reproduces today's inputs on the parallel rows and, as a witness, on one profile per marched and similarity type.
- The two-wall owner function matches sigma.parallel on 60 linear profiles.
- Both readings over-state the peak shear-layer length on the step data over x/H 1-4.
- P3rB is a frozen, sign-only assumption test of A85.8. It separates PT from S-A and k-ω, but not from the textbook mixing length.
- Part B as in rev 1.

WHAT IT MAY NOT CLAIM
- That τ̂ ≥ 1 holds in the step's shear layer (T85.3 is not evidence of it).
- That τ̂ < 1 cannot reverse the sign.
- That a failing P3rB is excused by τ̂ unless that rule is fixed before the run.
- That A5m is evidence.
- That reading B is fully specified in 2-D.
- That P3rA is blind.
- That P3rB is a law test.
- R10/R11 compliance.

NOT CHECKED
- tools/check_claims.py: it needs a git checkout. I grep-checked frozen_contains at 80b2fdc.
- The LDV y-range against the 0.02-3.0 interpolation grid, station by station.
- The 2-D sign of the top wall's traction is my reasoning only.

RAN
- `git fetch`.
- `git archive` of ba8981fa and of e220ce2d into /tmp/claude-0/s/755704392552/scratchpad/j85r2a and /tmp/claude-0/s/755704392552/scratchpad/j85r2b. No worktree.
- `tools/verify_logs.py --jobs 2 validation/turbmom_d85_tensor_form.py` at both commits: OK.
- `git diff` ab54a33..ba8981fa and ba8981fa..e220ce2d.
- The §0 extraction and diff for 601e703 against ba8981fa.
- Read the C_f table and the p entry in the constants registry.

Nothing in the repository was modified.
