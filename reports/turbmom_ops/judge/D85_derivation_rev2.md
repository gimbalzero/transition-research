JUDGE REPORT  mode=DERIVATION  item=D85 rev2  commit=ba8981fa

VERDICT, Part A: SOUND WITH LIMITS. Most of the rev-1 findings are answered. One is only partly answered: A5m is still a tautology and is now registered as an "exact" claim. P3rB is frozen and falsifiable as a sign test, and it is honestly labelled an assumption test of A85.8. Reading B is not "fully defined" in 2-D, though; the forks are in N2 below. P3rA is frozen ahead of the rule it tests.
VERDICT, Part B: SOUND WITH LIMITS. Unchanged from rev 1. N7 and N8 are answered in text and in the ledger.

RULING ON THE REV-1 FINDINGS
- Previous 5 (relabel): answered (§12.4).
- Previous 7 / A5m: partly answered. A5g is a real comparison: `code_owner` matches sigma.py:479-487 line for line, and it found 0 mismatches. A5m still cannot fail, see N1.
- N1 (P3r not blind to the step data): answered by recording it (§12.4).
- N2a (grid outcomes): answered by the two-grid outcome table.
- N2b (which reading runs): answered. Each reading is scored on its own.
- N2c (wall partition): answered, but the fix opens a corner fork (N2 below).
- N3 (item 7a off the chord): declared OPEN, which is honest. The gap itself remains.
- N4 (reference values): answered. S-A 6.110/6.193 and k-ω 6.698/6.284 match turbmom_scorecard_sep.log:15-30.
- N5 (T85.2 scope): answered (#120, item 9's edge).
- N6 (what A9 shows): answered (§12.2).
- N7 (ledger #117): answered.
- N8 (B7 scope): answered (§12.6).

§0: unchanged since 601e703. The extracted §0 differs only by one trailing blank line (it was at the end of the file at 601e703).

FINDINGS
1. A5m is still a tautology, now registered as the claim D85.A5m with kind "exact".
   - With one wall and τ_w ≠ 0, `field_owner_nodes` returns 0 on both branches.
   - `own_code = np.where(np.isfinite(dw_code), 0, -1)` is identically 0 (validation/turbmom_d85_tensor_form.py:299-304).
   - "301 of 301" therefore holds for any owner rule.
2. Reading B is not "fully defined" (§12.4), and two implementers can differ at the following points:
   - (a) Lip corner. With the lower wall connected, the nearest point near the lip is the corner. There the normal, τ_w,i, J_i and the ray integral of item 3 have no definition (A85.3, cut locus). This governs ownership and D in the early shear layer, which is exactly the "first two thirds" region.
   - (b) Top wall. Whether the top wall is valid at the shear layer depends on the 2-D ray integral of f under A85.2. Reading A of this fork: it is not valid, and the lower wall owns the layer by the fallback. Reading B: it is valid and owns the layer, so b− = ∞ and d_o is about 8H.
   - (c) Item 4's numerical tie rules exist only for 1-D nodes.
   - (d) Solver, base grid, inflow, convergence test, and which neg→pos C_f crossing is x_r are not named. The README definition (data/backstep_driver1985/README.md:19-20) is ambiguous when a corner vortex exists; k-ω shows 3 crossings (scorecard_sep.log:30).
   - These forks probably do not flip the sign, but they must be pinned at GATE.
3. P3rA is "frozen" before the rule it tests exists.
   - Item 7a's off-chord definition is to be committed "before its run" (§12.3/§12.4), not before P3rB's run.
   - So reading A's definition can be chosen after P3rB's outcome is known.
   - P3rA is therefore not blind in the sense the freeze claims.
4. Rev 2 misstates how much T85.2 moved. §12.4 says reading-A ratios "move by at most 0.02 ... to 0.05 (x/H 12)". The log shows x/H 12 at 0.91→0.84 (Δ0.07, unrounded 0.907→0.833) and x/H 8 at 1.37→1.33. Signs are unchanged, as the revision says. §11.4's "0.82-1.37 of κH" over x/H 5-12 is now stale (0.80-1.33), and §12 does not restate it.
5. It is unclear what a P3rB "hold" may be cited for.
   - §11.4 said a hold "counts against the law on that row".
   - §12.4 withdraws only "It tests the law".
   - The text does not say whether x_r < 6 may be booked as PT failing the step row, or only as consistency with A85.8.
   - A hold does not isolate A85.8 either. The l → 0 in the reversed flow, A85.2 and the forks in finding 2 can also move x_r.
6. The threshold is the widened band edge 6.0, not the measured 6.26 ± 0.10. This is conservative for a "below" claim, and the README documents it (lines 36-42). A hold at 5.99 with grids agreeing within 2% counts, and no numerical margin from 6.0 is required beyond the straddle rule.

WHAT IT MAY CLAIM
- PT with item 7a reproduces today's inputs on the parallel rows and, as a witness, on one profile per marched and similarity type.
- The two-wall owner function matches sigma.parallel on 60 linear profiles, with tie nodes excluded.
- On the step's LDV profiles, both readings over-state the peak shear-layer length over x/H 1-4.
- P3rB is a frozen, sign-only assumption test of A85.8 with a defined NO VERDICT outcome. It separates PT from S-A and k-ω, but not from the textbook mixing length.
- Part B as in rev 1.

WHAT IT MAY NOT CLAIM
- That A5m is evidence for the owner rule.
- That reading B is fully specified in 2-D.
- That P3rA is blind or frozen in any meaningful sense before §12.3 closes.
- Any field definition of l = 0 off the chord.
- That a P3rB hold confirms A85.8 uniquely, or that it is a law test.
- R10/R11 compliance.

NOT CHECKED
- tools/check_claims.py: it needs a git checkout, and I used a git archive extract. I checked by grep that frozen_contains is present once at 80b2fdc.
- The 2-D sign of the top wall's carried traction (finding 2b) is my reasoning only.
- The hill, hump and airfoil.

RAN
- `git fetch` of the branch.
- `git archive ba8981fa` into /tmp/claude-0/s/755704392552/scratchpad/j85r2a. This is a plain extract with no registered worktree.
- `tools/verify_logs.py --jobs 2 validation/turbmom_d85_tensor_form.py`: OK, about 1.5 s.
- `git diff` ab54a33..ba8981fa on the derivations file, the script, the log, the claims files and the ledger.
- The §0 extraction and diff for 601e703 against ba8981fa.
- A comparison of `code_owner` with src/turbmom/sigma.py:479-490.
- git log on the step data and on the commits after 80b2fdc.

Nothing in the repository was modified.
