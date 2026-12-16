# Judge report: D75 rev 1 (DERIVATION), commit a695778e1529df1a3972ae6a250fe4b9e82afc22

Stored verbatim.

```
JUDGE REPORT  mode=DERIVATION  item=D75 rev 1 (§6)  commit=a695778e1529df1a3972ae6a250fe4b9e82afc22
VERDICT: UNSOUND
Narrowing to one test makes findings 1–10 moot or answered. But the new R1 interval leaves out a term it needs and is not derived. The selection document exposes profile figures, and this is not declared. The history order is a fork. Neither outcome label ("R1 SUPPORTED", "R4h SUPPORTED") can be earned by two pairs that carry these confounds.

FINDINGS (most serious first)
1. **Undeclared exposure.** I fetched the registered documentation PDF (only that, into /tmp/claude-0/s/755704392552/scratchpad/gm_doc/doc.pdf, 8 pp.) and the directory indexes. No data were downloaded.
   - The PDF says it presents "figures of … inner-scaled and outer-scaled mean velocities, and Reynolds stresses at these chosen streamwise positions". These are the profiles Q is computed from, at exactly S1–S8.
   - §6.1 says "Tables 1–3", "quoted from its report". That report is not committed (git grep finds nothing).
   - There is no SEEN list for §6.
   - The PDF also says the stations were "selected … based on the shape factor".
2. **The tables predict the sign of the outcome.** They carry H and C_f.
   - In both pairs, station b has the larger H (2.65→2.88; 1.60→1.66) and the larger U_e⁺ = √(2/C_f) (82.5→94.3; 26.8→30.3, both about +13%).
   - The SEEN Rkein Q–H tracking in the design, and the A2 plus-scaling artefact, therefore both expect ΔQ > 0 in both pairs. That is exactly "R4h-consistent".
   - The entry does not state this for P3. For P1 it states it only as an R1′ caveat. The verdict label "R4h SUPPORTED" (10282) ignores it.
3. **The R1 interval leaves out β (10266-10270).**
   - R1 is Q = f(β, Re_τ), but the interval allows only for the Re_τ mismatch.
   - SEEN Case B (phaseB.log:7,9) gives dQ/dβ ≈ −0.34 near β 22–40 (my rough estimate).
   - For P1 (β_a 33.15 > β_b 30.38) that alone gives ΔQ ≈ −0.9, towards "anti-history". In P3, β_b > β_a pushes towards R4h.
4. **The band is not derived.**
   - s = −3.4 ± 1.8 is one cross-flow SEEN difference: Rkein x693 −2.69 against m16n x2105 −1.14 (phaseA.log). It is taken at β 1.7–1.8 and its ± is the discriminator's guess.
   - A cross-flow difference is itself what R4h and R5 would produce, so the R1 null absorbs a rival's signal. In P3 it sets the R1 centre at +1.23, in R4h's direction.
   - The R4h sign comes from Rkein rising against falling (−1.6/−2.5 against −4.2/−4.5). The design flags that contrast as Re-confounded (Re_τ 760–779 against 1026–1071).
5. **The test is one-sided.** R4h has no magnitude, only "above the R1 interval". A result inside the interval does not refute R4h; it only bounds a history effect below 1.88+B (P3) or B (P1). "R1 SUPPORTED" overclaims.
6. **The history order is a fork (10257).**
   - P1: "more accumulated deceleration at S5" and "lag from the β_ZS peak, stronger at S4" predict opposite signs.
   - P3: DNS16 S2 is "at or near the peak" and has the higher β_ZS (0.524 against 0.332). The claim that DNS22 S2 is more decelerated is not unambiguous from the tables or text.
   - A rival local in β_ZS (unmatched by a factor 1.6–1.7 in both pairs) is not considered.
7. **The selection rule has a fork, and P3 depends on it.** |Δβ|/β_RC = 0.49/3.19 = 15.4% (fails) or 0.49/3.68 = 13.3% (passes). The denominator is not stated.
8. **u_stat = 0.**
   - The directory listings confirm that only eight single-station files exist per database, so the omission is factual.
   - But B then understates the uncertainty, and an "above" outcome may be sampling noise. Case B had u_stat 0.36–0.86 at high β.
   - In P1, ref(714) ≈ ref(721), so u_ref and u_DL cancel in ΔQ. B = b_a + b_b counts them twice. The band is over-covered on one term and uncovered on another.
9. **P3 is confounded.** It is a cross-simulation pair: DNS16 forcing unverified, different inflow and domain, Re_τ ratio 1.44. R5 is declared only globally. The verdict mapping still lets P3 count toward "R4h SUPPORTED".
10. **Two pairs are two measurements.** Neither has replication, and their noise is not covered (see 8).
11. **Johnson–King baseline.**
    - Eqs. 1–3 match the TM, which papers.md:55 records as read in full.
    - But it is labelled the "equilibrium form (σ=1)" while it is fed the measured τ_m, which carries history.
    - Its damping D uses u_τ with A 25.2, not JK's own (declared).
    - Its ZPG reference uses δ99, while the APG stations use the Griffin δ.
    - It is report-only, so this is minor. It should be called "JK-type".
12. **Minor points.**
    - The P1 interval is printed as [−B−0.05, B+0.05], but the formula gives [0.016−B, 0.051+B].
    - arXiv:2505.10011 is cited for "Table 1", yet its register entry says abstract only.
    - §3 still reads "frozen".
    - The u_DL cut at Re_τ 458 (DNS16 S2 is 452) is not in the constants table.

ON 1–10: DR1, DR3, Cebeci–Smith and Escudier are dropped (F1–4, 6–8 moot). The constants table exists (F5, nearly complete). The assumption-test label is at 10193 and 10330 (F9). The paper fact is corrected at 10201 (F10). Ledger #94 (assumptions.md) is consistent with §6.

WHAT THE RESULT MAY CLAIM (once fixed): the signed ΔQ of two held-out pairs, against declared bands, as an assumption test of #94.
WHAT IT MAY NOT CLAIM: "R1 SUPPORTED" (the test cannot refute R4h); "history" rather than H, β_ZS, plus-scaling or forcing; blindness at the profile level; evidence for any law.
NOT CHECKED: Rendering the PDF figures, and whether the research agent viewed them (its report is not committed). The original 2016/2022/2023 papers and 2505.10011. No script exists, so nothing was run.
Files: /home/user/transition-research/reports/turbmom_derivations.md (10191-10334), /home/user/transition-research/reports/turbmom_ops/discriminator/D73_R1R4_design.md, /home/user/transition-research/validation/turbmom_d73_phaseA.log, /home/user/transition-research/validation/turbmom_d73_phaseB.log
```
