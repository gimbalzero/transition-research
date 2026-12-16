# Judge report: D74 (DERIVATION), commit ac7c3c3a390ed0487f5993d24e7868298d489146

Stored verbatim.

```
JUDGE REPORT  mode=DERIVATION  item=D74  commit=ac7c3c3a390ed0487f5993d24e7868298d489146
VERDICT: UNSOUND
The oracle march does not separate R1 from R4 as claimed. A drift is expected under R1 as well, tracking can happen under R4 too, three of the four "held-out" cells start near ZPG where H1 was never shown, and no numbers are frozen.

FINDINGS (most serious first)
 1. The test is confounded in both directions (derivations.md:9994-10005, 10063).
    - R1 as stated in §1 ("a shorter local length … locally in equilibrium") does not imply a fixed r(η). D73 §4 based R1 on an l_P/l_m ratio that changes with station (1.28 and 1.45 on Bobke).
    - β rises along every cell: about 0.05 to 6.2 on Case A, and 14 to 28 on Case C. So under R1 with a β-dependent ratio, the frozen-r oracle drifts in the same direction as the Principle. That reads as R4.
    - The reverse also holds. A ratio frozen in η from x₀ is itself a crude memory of the upstream stress. Over 2.5–7 δ, slowly advected outer stress (R4) can let the oracle "track", which reads as R1.
    - The table calls the first effect a "test design" failure but does not draw this consequence.
 2. R4 has been redefined without saying so. D73 §4 (derivations.md:~9591) had R4 predict that the march's outer adjustment *disagrees* in sign with the frozen-stress excess. D74 §3:10026 has it predict an oracle drift with the *same* sign as E_P. Under D73's R4, E_P may be small or of opposite sign, and that falls into "undecided". The R4 being tested is not the one ledger #93 left open.
 3. The cells do not test the excess they are meant to explain.
    - H1 was shown only at Case B stations with β ≥ 1.
    - Case A at x₀ = −4.0 and −3.5 is near ZPG: dŨe/dx is −0.0024 at −4.0 (validation/turbmom_d70_coleman_layout.log). At −3.0, β is 0.52 (turbmom_d72_t72.log), outside the β ≥ 1 set.
    - At those starts r(η) holds no APG information, so under R1 the oracle cannot correct an APG length error.
    - The three Case A cells share x_end = −2.0 and their segments overlap, so the set rule's "3 of 4" can rest on one end station.
 4. The blindness statement is incomplete (§5:10044-10055).
    - E_m (a march quantity) has never been computed. In that narrow sense it is blind.
    - But T72′ printed W_P and X_in,P at every end and start station of A and C (t72.log, Coleman rows). X_in = −200 ΔU_I/U_e⁺ (t72.py:10) and W ≈ −200 ΔU/U_e⁺, so W − X_in gives the sign and rough size of the frozen-stress M+O excess to first order. That gives about +14 at A −2.0, about +56 at C −3.0 and about +3.8 at A −3.0.
    - So the frozen analogue of the measured quantity is effectively seen, and this is undeclared.
    - Also undeclared: cleanslate t12_thin_layer.log:14-15 grades Case C upstream FAIL (F2 0.468), and diag_t12_upstream.log:15 gives Case C F2 by x (0.013 at −3.9, 0.268 at −3.0).
    - §2:9987-9988 cites t12's failure only for Case B, as a reason to avoid B. The same failure applies to C.
    - Exposures I found by git grep that are not length or ΔU quantities on attached A/C stations: wildcard a20, a22 and a24 (bubble-region stations only), a21 and i22 (C at x = −1.4), and R108 (C upstream; it crashed). These do not break blindness.
 5. A closure assumption is presented as exact. The §2:9985 claim that the march stress equals the measured stress needs the measured state to satisfy the thin-layer balance with dp/dx from Ũ_e. On Case A this cannot be checked, because there is no P (t12 log:7, "ungraded: no P"). So "to be checked per start" (§6:10064) cannot be done on 3 of the 4 cells.
 6. Nothing is frozen. The predictions, b and its terms carry no numbers ("frozen at the next revision", 10024). There is no constants table: y⁺ = 100, the 5-point median, the ±0.05 columns and ±1% δ₉₉ are unclassified. The prediction uncertainty and the measurement spread are not separated from u_num.
 7. Forks that must be closed before freezing:
    - η: y/δ₉₉ of the LES or of the march.
    - y⁺ for the 100 switch: the march's u_τ or the LES's.
    - r jumps from 1 at y⁺ = 100.
    - r is undefined where −uv ≤ 0 or dU/dy → 0 near the edge, and above δ₉₉.
    - "DNS profile nearest the end Re_θ": the ZPG march's end or the cell's end? Case C ends at Re_θ 6253, beyond the DNS maximum of 4061, so "linear in ln Re_τ" is an extrapolation.
    - The ZPG reference runs over 6 δ while the cells run over 2.5–7 δ, so the subtraction is not matched in length.
    - 2% of C_f against E in U⁺.
    - At 10025-10027, |E_P| ≤ b together with |E_or| > b of the same sign is both "R4" and "Undecided".
 8. Undecided is likely, by the entry's own account (10031-10032). Together with finding 1, a decided outcome would still not identify the mechanism.
 9. The baselines are weak.
    - esc and cs exist in code (src/turbmom/sigma.py:789-818). They are hybrids: the Principle's inner branch and the Principle's edge Y = cδ₉₉, not standard closures.
    - They have no prediction and no role in the R1/R4 rule.
    - The S-A and k-ω marches already committed on Case C (d70_t2p.log, R4 rows) are not used.
    - §4 is report-only and on SEEN data: acceptable as labelled.
10. Labelling: ledger #94 names the assumption, which is adequate. But D74 nowhere states that an R1 outcome is no evidence for any law or outer length. The oracle uses LES data at x₀.

WHAT THE RESULT MAY CLAIM (if fixed and run): how an LES-anchored length ratio and the Principle compare along the 4 marches, as an assumption test only.
WHAT IT MAY NOT CLAIM: separation of R1 from R4, or locality or non-locality of the outer stress (finding 1); anything on Case A from β < 1 starts about H1; blindness of the frozen-stress M+O sign at the end stations.
NOT CHECKED: no script was run. That was by instruction (Coleman data), and there is no D74 script. I did not open the D70 T2′ and D73 Phase B audits in full. I did not check how far Case A x₀ is from the inflow for history effects.
```
