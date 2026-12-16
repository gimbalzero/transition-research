# Judge report: D73 rev 1 (DERIVATION), commit 6c2c6c7d800df9c43987a8ad5995f278616afb23

Stored verbatim.

```
JUDGE REPORT  mode=DERIVATION  item=D73 rev 1  commit=6c2c6c7d800df9c43987a8ad5995f278616afb23
VERDICT: UNSOUND
E1–E3 still hold and most of report 1 is answered, but the Phase B freeze has three problems. Its decisive quantity Q carries an edge-definition bias that the band does not cover. The band's 0.5 does not follow from the source the text gives for it. And the exposure declaration is again incomplete, including a diagnostic at the exact Phase B stations.

FINDINGS (most serious first)
1. **Edge-definition bias in Q (§9, "δ = δ₉₉.₅").** On Case B, δ = δ₉₉.₅ sets both the outer boundary (η ≤ 1) and Y = c·δ. The ZPG reference uses δ₉₉: phaseA.py takes U_e at y⁺ = Re_τ. c was calibrated on δ₉₉ (cfd6dbe). On Case B, a longer Y gives a longer outer l_P, and by E2 that makes (ΔU_M + ΔU_O) more negative. This pushes Q towards R1/R4. T72′ used the same conversion, but only for y⁺ ≤ 100, where Y hardly matters. Here M+O is directly sensitive to it. The effect is not quantified, not in b, and not declared. Rkein in Phase A used δ₉₉, so Phase A and Phase B are also built on different edges.
2. **The band is not derived.** b = 0.5 + 2√Σu² (§9).
   - The 0.5 is said to be "the spread of the ZPG reference's M+O, Phase A: −0.0 to −0.8". The log gives +0.05 (Re_τ 252) to −0.80 (LES 1367), a spread of about 0.85, not 0.5.
   - A Re spread is in any case not the uncertainty of a Re_τ-matched reference.
   - The factor 2 is called "about 2σ", but u_num is a two-grid difference, not a σ.
   - The band has no term for Case B statistical spread, for the DNS-vs-LES difference at matched Re_τ (−0.31 vs −0.41 at Re_τ 493/458, phaseA.log), or for finding 1.
   - The band was set after Phase A was seen. I found no sign it was tuned on Case B.
3. **Exposures are incomplete again** (finding 4 of report 1 is partly answered). §7 lists only the items I named before and says "I have not opened these logs". Undeclared:
   - reports/turbmom_ops/lines/cleanslate/sketches/diag_t12_upstream.log:5 gives the thin-layer terms F1/F2 on Case B at x = −3.90 … −2.10, the Phase B stations themselves. This bears on R4.
   - nonlocal i22.out:378-382 (Case B, x/Y −1..0).
   - wildcard a24_h6_wallblock, a24_precondition, a27_retabulate, a28_common_density.
   - cleanslate R108 Coleman code: it crashed, and no Case B numbers were found.
   - D70 rev 3 also printed dŨ_e/dx, which §9 omits.
   - Case A is a near-twin of Case B (Re 40000; inflow Re_θ 601 vs 576). Its W_P, X_in, β and Re_τ at x/Y −3…−2 are in turbmom_d72_t72.log:40-42, and its bearing on blindness is not discussed.
   - None of these computes S_eq, l_P, Q or a region ΔU on Case B (git grep on main: no validation script reads columns_caseB). Phase B is therefore blind in Q, but the disclosure is wrong.
4. **The outcome mapping has gaps.**
   - R1/R4 and R2 are mutually exclusive per station and at set level (2/3 + 2/3 > 1). That part is correct.
   - "Neither" has no consequence stated for ledger #93.
   - The R1/R4 outcome says "the positive-W mechanism … carries over". But Q < −b does not imply W > 0: on Bobke every M+O excess is negative while W_P is −2.6 to −12.0.
   - R2 is still the null under a rival's name (report 1, finding 2, not answered).
5. **Minimum count.** "≥2/3 of ≥3" is well defined. The stations all come from one developing layer, though, so this is evidence from a single flow. On twin Case A, β < 1 at x/Y −3.0 (0.52), so NO VERDICT is a live risk. That risk is not discussed.
6. **Phase A is used as evidence.** §8 is labelled "DIAGNOSTIC, NEVER EVIDENCE", yet:
   - §8 concludes "R2 … cannot account for the positive W", which is a rival verdict;
   - ledger #93 (assumptions.md:212) lists Phase A in its Evidence column;
   - ledger #93 says "positive whole-layer W" on "Rkein; Bobke", but Bobke's W_P is negative throughout.
7. **A §8 number is misquoted.** "The rule cuts the inner excess by about 1.2–1.4 U⁺": the log gives 0.79–1.38 (Rkein rows, I_P − I_72). The middle cut of 0.1–0.6 and the other §8 ranges check out.

Report-1 items, one by one:
- 1 answered (band, stations, mapping, judge gate), subject to F2 and F4.
- 2 partly answered (R3 dropped; mutual exclusivity fixed; the null is still labelled R2).
- 3 answered.
- 4 partly answered (F3).
- 5 answered (with the new Bobke error in F6).
- 6 answered.
- 7 answered for reading B, but opens F1.
- 8 answered.
- 9 answered: D72 §10 is marked superseded, the T2′ caveat is added and #92 is restated.

Ran:
- `tools/verify_logs.py --jobs 2 validation/turbmom_d73_phaseA.py`: OK at 6c2c6c7.
- Read the log: 46 rows, no row UNRESOLVED, maximum u_num(W) 1.76.
- Re-derived E2 (S + l²S² = τ, root decreasing in l) and the sign and convexity of E1: correct.
- phaseA.py's lengths() matches turbmom_d72_t72.py.

WHAT THE ENTRY MAY CLAIM: E1–E3 as continuum identities within the frozen-stress, fixed-u_τ construction, plus a reproducing, SEEN Phase A diagnostic.

WHAT IT MAY NOT CLAIM:
- any Phase B verdict until F1–F4 are fixed and re-judged;
- an R2 refutation or an R1/R4 preference from Phase A;
- "positive W" for Bobke.

NOT CHECKED:
- No Case B quantity was computed or read beyond committed logs and text (as instructed).
- The size of the δ₉₉.₅/δ₉₉ effect (it needs a new computation).
- Whether ≥3 Case B stations have β ≥ 1.
- Remote branches other than main.
```
