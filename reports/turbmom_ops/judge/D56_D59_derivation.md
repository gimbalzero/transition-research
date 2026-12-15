# Judge report: D56, D57, D58, D59 (DERIVATION mode), commit 8b5793d2

Stored verbatim (2026-12-15).

```
JUDGE REPORT  mode=DERIVATION  item=D56, D57, D58, D59  commit=8b5793d2 (origin/claude/principle-jets-derivation)
VERDICTS: D56 SOUND WITH LIMITS. D57 SOUND WITH LIMITS. D58 SOUND WITH LIMITS. D59 UNSOUND as written.
Reason: the three sketch negatives are pre-registered, reproduce byte for byte and are labelled screen-grade, but some scope words go beyond what was sampled. D59's arithmetic is right, but it states two things as exact or as following from a theorem, and both are contradicted by committed files.

WHAT I RAN
- `git show --stat` and diffs on da838a6, 24ab9ce, bef0ee4, db25c6e, 08b9846, 6f6013d, e29cdbd, 0600e88, 8b5793d.
- Each script run directly and its output diffed against its log (all five byte-identical). Then `verify_logs --jobs 2` on the same five scripts (all OK).
- Run times: D56 screen 64 s plus scan 51 s; D57 72 s; D58 102 s; D59 40 s.

(1) Prediction committed before the screen
All three hold. Each prediction and its screen script are in a commit with no log. The log arrives in the next commit, and the screen script is not changed in between. The prediction text is never edited after the outcome. The gaps between commits (2m57, 1m28, 2m40) are consistent with the run times. D59 has no prediction, and none is needed for a comparison.

(2) Logs reproduce
All five do, byte-identical. Caveat: `verify_logs` allows an absolute error of 0.1 (tools/verify_logs.py:29), so for spreading rates below 0.2 its OK is nearly empty. The byte-identical diffs are the real check.

FINDINGS (most serious first)
1. D59 X1 (derivations.md ~6655) states as exact, "for every closure", that N = S w/|f′|. K2B carries c_n in the jets (validation/turbmom_d59_compare.py sets kl["cn"]), and Result 91 gives the balance as N f′ = −S(w + c_n ξ K). So X1 is false for K2B's jets. The §3 argument that the axis N changes the shape, not the level, rests on X1.
2. D59 §5 says D45's bound "holds" for a W-based length. D45's own table (~4050) lists the stress-weighted width W as outside class C, and D59's own K2B ratio of 0.52 is above ½.
   - The ruled-out claim has partial support only: R56's a-priori length form l = ΛW_s gives about 0.44 (R56.md:29), and R58's solved family is ν_t = ΛW√τ_R F, not l = λW.
   - "0.52 at best for K2B's own level" was not computed for an algebraic λW.
3. D59 §4(v) and §6 say "one length per width, K2B 0.19 W". This contradicts D59's own §1:
   - in the mixing layer, (C√2, C_D/√2) gives (C³/C_D)^{1/4}·√2 ≈ 0.27 W;
   - in the round jet, W is multiplied by G.
4. D59 is a diagnostic, but it names no ledger assumption ("Assumptions: none new"). The hard rule requires one.
5. D59: the l_eff profiles in the script/log are printed at n 1001 only, so they have no two-grid check. Only S has one.
6. D59's causal "because" claims and the "≈0.115 without c_n" figure were not run on K2B. They are inferred from Result 91, which used a different model (R74 k-width).
   - K2B's bulk length in the plane jet, 0.23–0.25, is 10–14% above the measured 0.20–0.21 at ξ 0.8–1.3 (turbmom_jet_profiles.log).
7. D59 §6's "the data need about 0.7×" compares the inferred wake core value (ξ 0.5) with a jet bulk value.
   - R56's a-priori numbers give 0.66–0.87 depending on the wake band edge.
   - From K2B's own rates, the ratio row (0.55–1.05; K2B gives 0.52) needs only about a 5% shift in S.
   - D59 also does not mention the committed k-ω 2006 baseline: wake/jet 1.03 and round/plane 0.85, both flagged * (stop test not met), in turbmom_scorecard_k.log:92-93.
8. D56: "no single β passes both jets" rests on 13 sampled β values, and the response is non-monotone.
   - The round jet rises again at β 56.3 (0.055), and β above 56 was not sampled.
   - The bisection value β 56.3 assumes monotonicity, which fails.
   - At β 7 the plane jet is 0.1299, which is 0.0001 below 0.13. That is less than the two-grid change of 0.0005, so by the entry's own falsifier the plane jet is falsified only for β ≥ 8.
9. D58: C_needed = 12.89 and the in-band window C ≈ 10.5–15.5 lie entirely in the ξ_1% ≈ 3.00 plateau that the entry itself flags as a possible artefact. Only the grid was refined; the domain size L = 5 was not varied.
   - The upper end 15.5 is understated: S(C) is convex between C 15 and 20, so the band edge 0.086 is reached at C > 15.9.
   - The falsification of P3 is robust anyway: S(8) = 0.1084 is above the band.
   - D58 has no SEEN, Unresolved or check-script section (it jumps from §4 to §11), and the paper χ̂ values behind P3 are not in any script.
10. D57:
   - P1 is called exact, but its mixing-layer leg relies on E1 for marched layers, which is a paper statement only (§3).
   - The r = 0 factor uses 0.0769, which the scorecard flags as not grid-converged (coarse grid 0.0274; scorecard_k.log:87, 126). Part (ii) uses r = 0.6, so it is unaffected.
   - Gap (i) is 2.4% (checked: 0.929/0.907) and rests on the wake band's lower edge, as the entry states.
   - Excluding non-monotone g is a judgement, not a theorem.

CHECKED AND CORRECT
- D57: the D_L and G_L exponents and all the g-needed intervals.
- D58: χ = Ω_xr²V/r, χ̂ = χ/(4|Ω_xr|³), χ = 0 in planar flows, and the ratio 0.518.
- D59: l_eq = (C³/C_D)^{1/4} W = 0.1902 W; plane-jet W 1.241 → 0.236 and wake W 1.214 → 0.231; Principle length 0.354 at ξ 0.5 (H = ab/(a+b), x_e 1.859); ratios 0.518 and 0.383 against the committed band 0.55–1.05.

(3) Screen-grade marking
D56–D58 outcomes are marked screen-grade and say "never evidence". D59 numbers are unmarked, which is acceptable for a validation-lane diagnostic of scored models, apart from finding 6.

(4) Scope of the negatives
- D56: open members (b), (c) and (d) are listed. The "no single β" claim needs the qualifier "at the sampled β".
- D57: positional functionals are stated as outside the class.
- D58: the bounded Wilcox form is named as an open member.

WHAT THEY MAY CLAIM
- P-D56 was falsified (the round jet at both β; the plane jet at β ≥ 8).
- E1 holds to round-off on the jets.
- No g(D_L) passes the round jet and the wake given the 0.060 band edge.
- χ leaves every planar row unchanged, and R2 needs C > 8, fitted on the round jet.
- K2B's equilibrium length is 0.19 W in the jets and the wake.

WHAT THEY MAY NOT CLAIM
- "No β" in general.
- Exactness of P1 for the marched mixing layers.
- A C_needed value outside the flagged plateau.
- That D45 covers W-based lengths.
- X1 for K2B.
- "One length per width" across all of free shear.
- A measured 0.7× need.
- That transported models cannot supply the ratio, while the k-ω baseline is not cited.

NOT CHECKED
- D56's q kinematics (taken from D55).
- Result 50's claim that a wall owns every boundary-layer point.
- The cause of D58's plateau.
- Whether the D59 production term is N f′² in the code's units (supported only by l_eff ≈ l_eq).
- The prior-art content.

The scratch worktree is left at /tmp/claude-0/s/755704392552/scratchpad/judge_d56_59, and the direct-run outputs are in /tmp/claude-0/s/755704392552/scratchpad/out.
```
