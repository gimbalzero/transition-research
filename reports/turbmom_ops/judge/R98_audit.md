# Judge report: Result 98, audit (as returned)

```
JUDGE REPORT  mode=AUDIT  result=98  commit=5a87c93 (branch research/turbmom-r98; frozen reservation 8a8e404)
VERDICT: UPHELD WITH LIMITS
The FAIL verdict follows from the frozen criterion and reproduces exactly, and the write-up labels it "not distinguishable". The index line and findings bullet, however, make two causal statements (the deficit "is the D7 outer cap"; the remainder "sits in the core energy balance") that this test does not support.

FINDINGS (most serious first)
 1. Overclaim in the index line and findings bullet (R98.md, top lines). "Most of the Couette deficit is the D7 outer cap" and "the rest sits in the core energy balance" are stated as findings, but the test does not support them:
    (a) The oracle replaces the whole length, not only the cap. Λ_DNS/y rises above the log value up to 3.9 (log: Lam/y rows). It also falls to 1.98 at y/h 0.05 (Re_τ 509) and 0.87 (Re_τ 170), inside the frozen 0.05–0.10 blend.
    (b) At Re_τ 509 the model ν_t/DNS is 0.83 at y/h 0.1, in that blend region (y+ ≈ 25–51), so part of the residual may come from the blend rather than the core. The write-up does not consider this.
    (c) The diagnostic rows contradict a general "length" reading. At Re_τ 170 the oracle makes Couette worse (−23.13% against −14.42% for default D7), and at Re_τ 258 it barely helps (−12.34% against −14.08%). The gate allows nothing to be claimed from these rows, but the general Couette sentences leave them out.
    The body labels the core reading "not a tested claim". The index line drops that qualifier ("so the rest sits ...").
 2. The baseline makes the improvement look larger than it is. The like-for-like cpflow default D7 gives −16.02% and −14.76%. That is worse than k-ω 2006 (−13.3%/−12.5%) and about 9 points worse than the scorecard principle (−7.0%/−6.3%) on the same rows (validation/turbmom_scorecard_unified.log:55-56). So the "removes about 12 of the 15 points" figure, and the attribution to an outer cap, apply to cpflow's cap. They are not shown to apply to the principle's solver. The findings bullet's "from about −15%" does not say it is the cpflow baseline. The results section does not restate the scorecard baselines.
 3. Margins. Couette 509 fails by 0.88 points; Couette 989 passes by 0.09 points; the channel control's margin is 2.15 points. All three are below 2.4 points, and the write-up states this correctly. The two target-reading checks (−3.78%/−2.84%; channel −1.55%) do not change the verdict, but they move numbers by 0.07–0.7 points. These margins are comparable to target-reading choices and well inside the treatment difference.
 4. No measured spread. The ±3% band is the scorecard band, as declared.

CHECKS THAT PASSED
- Same test: frozen text unchanged; the script implements the frozen formula, blend, stride 1, PCHIP with mirroring, the channel hold at y/h 0.90, the computed Re_τ (509.474, 989.393, 1000.512), n 800/1600, yp1 0.3, and Couette C_f = 2/U_c+² from the DNS last row (matches scorecard/rans1d.compare).
- Recomputed verdict from the log: FAIL. Every row: 509 −3.88, 989 −2.91, channel −0.85, 170 −23.13 (diagnostic), 258 −12.34 (diagnostic).
- Grid agreement: C_f change between grids at most 0.005%; all solves met the stop test; relax 0.2 / tol 1e-12 matches to 5 decimals.
- Reproduction: verify_logs OK on a clean archive of 5a87c93.
- The default code path is untouched apart from an `if oracle is not None` branch.

INGREDIENTS: no new rule; Λ_DNS (from DNS), F = 2, the 0.05–0.10 blend and the channel hold at 0.90, all declared before the freeze.

WHAT THE RESULT MAY CLAIM: with DNS-derived dissipation lengths, cpflow's D7 energy equation gives Couette drag errors of −3.88% and −2.91% (Re_τ ≈ 509 and 989) and −0.85% for the channel, on converged grids. By the frozen test this is a FAIL, not distinguishable. Against cpflow's own default D7, Couette improves by about 12 points.

WHAT IT MAY NOT CLAIM: that the deficit "is the outer cap" of the principle or scorecard model; that the residual is located in the core; any statement from Re_τ 170/258, whose rows go against the length reading; improvement over the scorecard numbers; any rule, prediction or measured spread.

NOT CHECKED: pytest; the correctness of the ε reduction (fixed by the reservation); the full gate reports (gate 3 is a parent summary).
```
(CHECKS THAT PASSED condensed slightly by the parent; findings and claims verbatim.)

## Parent's reply
Accepted in full. The same overclaim was in the parent's own D36 entry and in its message to the owner; both are
corrected. Key correction: the default cpflow D7 Couette numbers (−16/−15%) are about 9 points worse than the
scorecard principle (−7/−6%), so "12 of 15 points" is relative to a weak baseline in one solver; and at Re_τ 170
the oracle makes Couette worse.
