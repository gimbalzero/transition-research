JUDGE REPORT  mode=DERIVATION  item=D85 final  commit=6fa170f2

VERDICT Part A: SOUND WITH LIMITS. D85 may close. P3rB may run only after the GATE items below are pinned in the reservation.
VERDICT Part B: SOUND WITH LIMITS. Unchanged: the e220ce2..6fa170f diff touches only the D85 header and §12.9.

Reason: §12.9 answers findings 5-8 and confines τ̂ to how a fail is booked, so τ̂ no longer decides the verdict. Three things remain. The claims file and the text state P3rB differently. The false sentence "weaken, not reverse" is still in the text. T85.3's weaknesses are not addressed.

RULING ON THE e220ce2d FINDINGS
- Finding 1: partly answered.
  - §12.9.4 sets hold or fail from x_r alone. τ̂ ≥ 1 appears only as a member of the conjunction that a fail refutes. That removes the escape hatch: a fail cannot be excused, only booked against the conjunction.
  - Still open: whether τ̂ is evaluated on the data or on PT's solution. Since T85.3 "does not settle" it, a fail cannot be attributed to A85.8 alone. GATE item 3.
- Finding 2: not answered. §12.8's "That would weaken, not reverse, the sign argument" stands unretracted. It is false for small τ̂ under the fitted p = 0.639.
- Finding 3: not answered.
  - The x/H 1 τ̂ (214) is computed from a τ_w consistent with zero.
  - At x/H 3, τ_F has the same sign as τ_w.
  - §12.8's "τ̂ ≥ 1 holds at every station" stands. Deferring this is acceptable only because τ̂ no longer decides the verdict.
- Finding 4: deferred to GATE (§12.9.5 a-d; (e) is folded into d). Acceptable, because no PT run exists on any separated row. git log shows only the S-A and k-ω step runs.
- Finding 5: answered. A5m has been removed from the claims file; the index shows 14 exact claims, down from 15.
- Finding 6: answered. P3rA is OPEN, and "may be frozen only after [item 7a] is committed, and before any P3rB run" (§12.9.2).
- Finding 7: answered. The log shows x/H 12 at 0.84 and x/H 8 at 1.33. For x/H 5-12 the log gives 0.70-1.23 for reading B and 0.80-1.33 for reading A. Both match §12.9.3.
- Finding 8: answered. referee/D85_rev1.md is present at 6fa170f.

FINDINGS
1. The claims file and the derivation do not state P3rB identically.
   - claims/D85.json P3rB: "assumption test of A85.8 (with T85.2)". It has no τ̂ ≥ 1, no A85.2 and no booking of a fail.
   - §12.8: "condition is now T85.2, A85.8 and τ̂ ≥ 1 ... (with A85.2)".
   - §12.9.4: a fail refutes "T85.2 + A85.8 + τ̂ ≥ 1".
   - The two sources therefore list three different condition sets.
2. The booking is asymmetric.
   - A hold lists A85.2, the reversed-flow l → 0 and the GATE forks as possible alternative causes (§12.9.4).
   - The fail conjunction omits A85.2 and the forks, although §12.8 includes A85.2 and fork (a) governs D in the early shear layer.
3. The §12.8 "weaken, not reverse" sentence and its "Reading" line stand uncorrected (findings 2 and 3 above).
4. Stale text. §12.4 says reading B "is fully defined now", which §12.9.5 contradicts. §12.4's "at most 0.02 ... to 0.05" is corrected only by §12.9.3. The amendment style is acceptable, but GATE must cite §12.9.
5. The P3rA claim keeps frozen_at 80b2fdc and the words "frozen but not runnable" next to outcome "withdrawn". Minor.
6. §0 is unchanged since 601e703 apart from one trailing blank line (extracted at both commits and diffed).

WHAT IT MAY CLAIM
- Part A as in §12.7, with A5g, not A5m, as the evidence for the owner rule.
- P3rB is a frozen, sign-only assumption test of A85.8: threshold 6.0, the two-grid/straddle/NO VERDICT table (frozen_contains present at 80b2fdc). It is blind to PT's output only.
- A hold means PT fails the step row low under reading B.
- Part B as before.

WHAT IT MAY NOT CLAIM
- That a fail refutes A85.8 alone.
- That a hold supports the law or A85.8.
- That τ̂ ≥ 1 holds on the step.
- That τ̂ < 1 cannot reverse the sign.
- That reading B is fully specified in 2-D.
- That P3rB separates PT from the textbook mixing length (identical length, no committed baseline).
- That P3rA is frozen or blind.
- R10/R11 compliance.

GATE ITEMS (must be in the reservation before P3rB runs)
1. Forks (a) lip corner, (b) top-wall validity and ownership, (c) 2-D tie rules, each pinned to one reading.
2. Solver, base grid and refinement, inflow, convergence test, and which C_f crossing is x_r (the corner vortex can add crossings; k-ω shows three).
3. τ̂:
   - computed on PT's own solution or not computed;
   - its exact definition and stations;
   - what is recorded if τ̂ < 1.
4. One P3rB statement, identical in the claims file and the reservation, with one condition set (including or excluding A85.2) and the hold/fail booking.
5. Whether P3rA is forfeited, since it must be frozen before any P3rB run.
6. A textbook mixing-length baseline on the same grids, or an explicit statement that there is none.

NOT CHECKED
- tools/check_claims.py: it needs a git checkout, so I grep-checked instead.
- The 2-D top-wall traction sign: my reasoning only.
- Whether a PT step run exists on unfetched refs.

RAN
- `git fetch` of the branch and of main.
- `git archive 6fa170f` into /tmp/claude-0/s/755704392552/scratchpad/j85f.
- `tools/verify_logs.py --jobs 2 validation/turbmom_d85_tensor_form.py`: OK.
- `git diff` e220ce2..6fa170f.
- The §0 extraction and diff, 601e703 against 6fa170f.
- Read the log's T85.2/T85.3 lines, the claims JSON entries and the step data README.

Nothing in the repository was modified.
