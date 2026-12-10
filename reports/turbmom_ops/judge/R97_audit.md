# Judge report: Result 97, audit

Run by the `turbmom-judge` subagent (fresh context). Report as returned, unedited.

```
JUDGE REPORT  mode=AUDIT  result=97  commit=7164c05
VERDICT: UPHELD WITH LIMITS
The frozen jet criterion was applied without change, reproduces, and passes on two grids. But the outcome could be predicted from jet runs committed before the freeze, a standard k-omega model in the repository passes the same criterion, and the plane wake and mixing layer now fail.

FINDINGS (most serious first)
 1. The outcome was predictable before the freeze. D29 (b56908f, derivations.md:1290) gets its prediction by scaling an earlier parent check at C×0.8 (derivations.md:827). That check gave plane jet 0.113 and round jet 0.105, both just above their bands. Scaling to 0.75 by the known power C^1.7 gives 0.101 and 0.094. The decisive rows were therefore picked when it was already expected that the jets pass and the wake fails (D29 predicts wake 0.053, below its band). The recipe's line "Not blind: nothing in Part A" (R97.md, Part A recipe) is wrong. The route is declared in D29, so this is a recorded limitation and not hidden peeking. Still, "blind" is not earned in the sense of an unknown outcome.
 2. The pass depends on choosing Φ_∞ = ½. D29 fact 2 quotes free-shear shares of 0.47–0.56 (0.52 for the round jet). I estimated with D29's own C^1.7 scaling and did not run these. Φ_∞ 0.47 gives plane jet about 0.093 (FAIL) and 0.56 gives about 0.125 (FAIL). The plane jet sits 3.1% above its lower edge (0.1031 against 0.100), well inside the input's own range.
 3. No baseline is shown. The committed validation/turbmom_scorecard_unified.log:19-20 has k-omega 2006 at plane jet 0.1069 and round jet 0.0913, both inside the same bands. Both carry the flag "stop test not met", although the drift is 0.00% (turbmom_unify_sigma.log:85). The decisive criterion does not separate K2 from a standard model. R97 compares only with K1.
 4. Regressions are reported, but not in the headline. Plane wake 0.0534 against band 0.060–0.105 fails; K1/R74 had 0.0716. Mixing-layer r_m is 0.0137 against 0.014–0.022 on both r 0.6 and 0.9, which fails; R96 had 0.0176. Plane-jet P/ε 0.818 is outside 0.79–0.80. Round wake 0.054 is outside 0.27–0.68. K2 has no adopted wall cap, so it has no complete wall model: the held-out set, scorecard, HCG profiles and MRE wake shape were not run.
 5. Overclaim in the index line and findings bullet (plan.md:111).
    - "Energy levels inside the measured bands": the q targets are single points, not bands, and plane-jet P/ε is outside its band.
    - "Without any free-shear calibration": Φ_∞ was read from free-shear DNS shares, plane wake included (the recipe admits this).
    - "The conflict is resolved for jets": walls still need different caps (ducts 1.59–1.93 W, boundary layer 0.95–1.0 T).
    - "Every number within 2% of the prediction": the plane jet is 0.10313/0.101 = +2.1%.
 6. Round-jet band. The lower edge 0.086 is Wygnanski & Fiedler, which data/round_jet_hcg1994/README.md:18 calls confined, "not a free jet". The band was inherited from R90 and is used consistently. Against the README's reference value (0.094) the result is +1.4%, so the verdict does not depend on this. scorecard.py:110 uses a round/plane band of 0.82–1.0, while R97 uses 0.78–1.02; 0.924 is inside both.
 7. Same test, checked:
    - The frozen rule and criterion text are unchanged after b56908f; the only removed lines are the header and status.
    - The freeshear, mixing and common scripts are unchanged since 28141f8, which comes before the log commit 0b3ac52.
    - The Part B scripts and the klwidth/klbl changes are unchanged since cbe5b84, which comes before ef5a46b.
    - The constants in the code (C1 = 1.5·0.5·0.1374, CD 0.8371, cn 0.37, G self, mixing layer √2C and CD/√2) match the frozen text.
    - I recomputed the decisive check from the log: 0.10313 is in [0.100, 0.110] and 0.09534 in [0.086, 0.102]. Grid changes are 0.03% and 0.21%, and all solves converged.
 8. Reproduction: I ran verify_logs --jobs 1 on apriori, freeshear, ducts and mixing, and all four were OK. This was in the working tree at 7ea4088, whose only src change is an a1 option in sigma.py that is off by default and not used by R97. Two-grid agreement in the logs: free shear ≤0.27%, mixing layer 0.58%, ducts ≤0.01 point, boundary layer ≤0.085%.
 9. Ingredients: C, C_D, σ_k, κ, A, a=1.43, plus three new ones (Φ_∞, ξ_h, the 3/2 factor), plus c_n (still-air jets only), G (round flows only) and λ (1/√2 for the mixing layer, 1 elsewhere). The outer cap Λ_c is unset and differs between families. There are flow-class switches (c_n, λ), and the model is incomplete for wall flows.

WHAT THE RESULT MAY CLAIM: With C = 0.75 × the channel constant, the free-shear solver puts both still-air jet rates inside the frozen bands on two grids (PASS on its frozen criterion). Jet q is within 1% of the point values. Part B's cap measurements and the ratio between families are as reported for both readings.

WHAT IT MAY NOT CLAIM: That the result is blind in the sense of an unknown outcome. That there was no free-shear input. That the energy levels are inside bands. That the wall/free-shear conflict is resolved. That K2 does better than a standard model on jets (k-omega passes the same rows). That the improvement holds over the free-shear set (wake and mixing layer regress).

NOT CHECKED: verify_logs on turbmom_r97_bl.py and _bl_b.py (about 12 min, skipped as instructed); pytest; the D23/D24 ratio comparison in Diagnosis item 4; the Φ_∞ sensitivity by solving (finding 2 is an estimate from D29's scaling law).
```

## Parent's reply

Accepted in full. The most important finding is 3: Wilcox's k-ω (2006) already puts both jets inside the same bands,
so the jet criterion does not separate K2 from a standard model, and finding 2: the pass sits inside the
uncertainty of its own input (Φ_∞). Result 97 is cited from now on as "passes its criterion; not blind in outcome;
no better than k-ω on jets; wake and mixing layer regress". Process change taken from it: every future decisive
criterion must name a row that the standard models in the repository fail, or it cannot count as evidence for a
new rule.
