# Judge report: D75 (DERIVATION), commit 01ae3690823bd0bd615b64e4d5c35be639b085de

Stored verbatim.

```
JUDGE REPORT  mode=DERIVATION  item=D75  commit=01ae3690823bd0bd615b64e4d5c35be639b085de
VERDICT: UNSOUND
DR1 is close to testable, but its outcome mapping claims more than the control can show. The baselines and DR3 still have open forks. There is no constants table, and the entry nowhere says it is an assumption test and not evidence for a law. Both of the last two points repeat findings from the D74 judge report.

FINDINGS (most serious first)
 1. The DR1 outcome mapping overreaches (derivations.md:10113-10115).
    - The A4 prediction "−2 ± 1, as at Case B −4.0" borrows a station where β is 6.56 (phaseB.log:3). Any β-free part of the Case B excess is at most that value and could be smaller.
    - So N0 rules out only a β-independent artefact larger than b (about 1). An artefact tied to forcing, such as top transpiration, grows with β like the physics rivals do and also gives N0.
    - H1 would show only that some part is an artefact. It would not make "Case B H1 not attributable to APG physics", because the Case B Q values run from −2 to −13 and grow with β.
    - Ledger #94 (assumptions.md:218) states "is APG physics, not a Coleman artefact", which DR1 cannot establish.
 2. Exposure and how much DR1 can tell us.
    - git grep finds no Q, l_P or ΔU computed on Case A x/Y −4.00…−3.55. Scripts that read Case A and are not bubble-only: the layout (dUe/dx at −4.0 only), t12 (F1 median over 62 upstream stations, a balance residual, not a ΔU) and t72 (−3.0…−1.5).
    - The wildcard sketches a20, a22, a24, a29, d1 and d3 sample only xs to xs+lb, the bubble region.
    - But t72.log:40 prints W_P −1.87 and X_in,P −5.67 against ref −5.63 at A −3.003 (β 0.52), the adjacent near-ZPG station. D74 judge F4 used exactly these numbers to read off the frozen M+O excess. D75 §2 does not mention this.
    - The design itself expects "DR1 is decided (null)".
 3. β ≲ 0.2 has no committed number behind it. The layout gives dUe/dx only at −4.0 (−0.0024) and −3.0 (−0.0227), and t72 gives β 0.52 at −3.0. A linear interpolation of dUe/dx (mine, rough) puts β near 0.25 at −3.55. There is no β filter, so this is a limit on the premise, not a gate.
 4. DR1 has two forks and an independence problem.
    - Phase B marks N0 as "not resolved" when b is dominated by u_stat, u_ref or u_match (phaseB.py:107-109). D75 does not say whether such N0 rows count toward the 2/3.
    - The 10 columns sit 0.05 apart, about 0.2 δ99, and the data are x-averaged. They are not independent, so "7 of 10" is about one measurement.
    - Below Re_τ 458 only the DNS reference applies, so u_DL is 0. The DNS/LES spread drops out of b, as it did in Phase B.
 5. No constants table, as D74 F6 required. Unclassified: 2/3, 6, u_num(W) > 2, κ 0.40 and 0.41, A⁺ 26, 0.0168, 5.5, η⁶, 0.09, 0.5 and 1.5, the dx pair, 2%, the Re_θ 2001 start, and 3 of 4.
 6. The Cebeci–Smith baseline has forks (10088-10091).
    - η in γ_K is undefined: y/δ99, y/δ99.5 (Coleman supplies δ995), or something else.
    - δ* is not specified: from the surface file (based on Ũe) or integrated on the column.
    - The crossing point: is the inner ν_t taken at S_eq or at S_meas?
    - The standard model's pressure-gradient correction of A⁺ is omitted. At Case B −4.0 it matters near y⁺ 100, where region M begins. So does its low-Re_θ correction of α, and Re_θ here is 1100–3500.
    - Calling this "literature Cebeci–Smith" needs these omissions declared.
    - 0.0168 U_e δ* and Escudier's 0.09 δ99 match the usual textbook values. But papers.md:134 and :187 list both papers as "details? doi?". Cebeci–Smith is also marked "named only, not read", so nothing committed backs the citation.
 7. Specificity rule. Blindness is adequate: the baseline Q values are unseen, and the 3-of-4 threshold does not use them. If both baselines give H2 at 3 or more stations, that reads as "mixed" and loses information.
 8. DR3 is neither derived nor decidable.
    - The discriminator called [0.5, 1.5] "my estimate", and its only stated basis is a mapping of about 10%. D75 calls them "the design's numbers".
    - Under R4h, the march's own stress history (a ZPG start at Re_θ 2001) differs from the data's. So the ratio for R4h is not implied to lie in [0.5, 1.5]. DR3 does not separate R4m from R4h.
    - Open forks: y⁺ = 100 on the model's u_τ or the data's; δ99 of the model or the data; how the ZPG model term is built; and "within 2% of the gap", where the gap is undefined.
    - The comparison basis changed from the design's Re_θ to Re_δ* (10059) without saying so.
    - No rule covers |Q| ≤ b, where the ratio is unstable, and no uncertainty is given for the ratio.
    - Pozuelo data: the commit after this one (060a69c, papers.md) records "no open data… authors by email only".
    - DR3 cannot be applied later without choices still to be made.
 9. Labelling. Nowhere does D75 say that DR1, DR3 or the baselines are assumption tests that are never evidence for a law. grep finds no "assumption" or "evidence" in 10067-10190. This repeats D74 F10.
10. The paper fact is called exact but is only approximately right (10071).
    - The integrand sign follows exactly from l_P against ℓ pointwise.
    - The integral's sign does not. The weighting is S²/(1+2ℓ²S) only to first order, not "stress".
    - The clipping of τ at ≥ 0 and the region near the edge where ℓ is undefined are not covered.

WHAT THE RESULT MAY CLAIM (once fixed): DR1 can show whether Case A near-ZPG columns carry a β-free frozen M+O offset larger than b, as an assumption test. The baselines can show whether algebraic outer closures share the sign of the frozen-stress excess on Case B.
WHAT IT MAY NOT CLAIM: that the excess "is APG physics"; anything about β-dependent artefacts; R4m excluded on the basis of Kitsios; separation of R1 from R4h; evidence for any law.
NOT CHECKED: Nothing was run. The task forbids runs on Coleman, Pozuelo and Kitsios data, and D75 has no script. I did not compute β or Re_τ on the DR1 columns, and I did not read the Cebeci–Smith or Escudier originals. Files: /home/user/transition-research/reports/turbmom_derivations.md, /home/user/transition-research/validation/turbmom_d72_t72.log, /home/user/transition-research/validation/turbmom_d73_phaseB.py, /home/user/transition-research/reports/turbmom_ops/discriminator/assumptions.md
```
