# Judge DERIVATION on D73 (+ D72 §10, #92), at 250a069, stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D73 (+ D72 §10 restatement, ledger #92 at b255b9a)  commit=250a0699876959294842c2e22747602544aae751
VERDICT: UNSOUND
E1–E3 are correct, but the test plan is not: no band is defined, two of the four rivals cannot be told apart, R3 is already settled on paper, R4 is left unseparated from R1, and the Case B exposure list is incomplete.

FINDINGS (most serious first)
1. There is no falsifiable prediction. Phase B is "frozen only after Phase A" (D73 §5) and the "(band)" in R1–R3 (§4) is never defined. R1's "<−(band)" is in ΔU units while R2's band is in W units. "Growing with β" has no statistic. No Phase B stations, minimum count or outcome mapping are given. The entry does not say that the Phase B freeze will itself go to the judge before it runs. That is the process gap the D72 T72′ audit recorded as finding 1.
2. The rivals' predictions overlap.
   - R1 and R2 can both hold. If the inner excess (ΔU_I > 0) roughly cancels the M+O excess, W − W_ref falls inside R2's band while R1's region condition still holds.
   - R2's "within band" is simply the null result; it does not single out drift.
   - R3 is settled on paper. By E1, ΔU does not depend on U_e; U_e only normalises. The Rkein README (lines 39–42) defines δ99 by U = 0.99 U_e, so taking U_e = U(δ99) rescales ΔU/U_e by 1/0.99. My hand calculation: at W = 20 that moves W by about 0.2 points.
3. R4 cannot be separated from R1. R4 is the first assumption in the §6 table, and it is deferred to D73b. Ledger #93 nevertheless reads "R1 ... rather than ... R4", and no Phase A/B result can establish that. In addition, "W_O − W_O,ref" (§4) is undefined: by E1, W does not split by region; only ΔU does. "C2" also means two different things in one entry (D72's C2 and T2′'s C2).
4. The exposures declared for Case B are incomplete. §5 lists only wildcard a22. Case B columns are also read by:
   - wildcard a24_common, a29, a32, d1 and d3 (d3 computes l_m on Case B, in the bubble region);
   - cleanslate t12_thin_layer.
   t12_thin_layer.log:10,18 grades 55 upstream Case B stations and finds the thin-layer balance FAILS there (screen-grade). That bears directly on R4. As far as I read, none of these computes S_eq, l_P or W on attached Case B stations, so I found no evidence of W exposure.
5. Committed evidence on W is not engaged. validation/turbmom_edge_cap_apriori.log (quoted in D71 §9) gives, with older constants:
   - ZPG whole-layer W from −4.3 to +3.7, rising with Re_θ, which is relevant to R2;
   - Bobke W from −3.6 to −13.6 at β 0.3–4.5 with the cap, against +28 to +49 without it.
   So the sign of W on APG profiles has depended on the outer-length form. That contradicts the general wording "on APG profiles" in ledger #93.
6. Constants are not classified. D73 has no constants table. c = 1.118 is calibrated with this same estimator on ZPG Re_θ 2001 (cfd6dbe); it is mentioned only inside R2. 0.15 and 6.2 are Bi's fitted values. y⁺ = 100, η = 0.5 and the 2-point gate are conventions. The 2-point absolute gate is not the hard rule's 2% (at W ≈ 20 that is 0.4 points), and the departure is not declared.
7. The exactness of E1 is continuum-only, which leaves an open fork.
   - Reading A is the T72′ code: ∫S_eq + (U_e − U(δ)), using trapezoid over y ≤ δ and U(δ) interpolated.
   - Reading B is Σ_r ∫_r (S_eq − S_meas) with S_meas from np.gradient.
   They differ by a discretisation residual, and only B makes the region sum exact. §3 also says np.gradient, whereas T72′'s ZPG reference used tabulated dUdy and U_e = max U⁺.
8. E3's sentence "part comes from 100 < y⁺ ≤ y_s" depends on the data, not on the algebra (it needs τ⁺ > 1 and H√τ > L_P there). The rest of E3 is close to a tautology.
9. D72 §10 and ledger #92 mostly match the audit's MAY CLAIM, with three gaps:
   - Ledger #92's Assumption column still says "within the ZPG band where the Principle's is low" without qualification (audit finding 8); only the Status column was changed.
   - The "May not claim" block under "(Superseded) May claim" is not marked as superseded.
   - The T2′ Rkein marches (+40.6/+19.2) are cited as a sign match, but those rows were UNRESOLVED by C2.

VERIFIED
- E1 algebra: W = 100[(1+ΔU/U_e)^−2 − 1], and f(x) = (1+x)^−2 is decreasing and convex.
- Convex amplification: g(a) = f(a+δ) − f(a) is decreasing in a when δ < 0.
- E2: S_eq solves S + l²S² = τ and decreases in l for τ > 0.
- E3 for the gated rule: t72.py:34 takes the max, so l72 ≥ lP everywhere and the two are equal above y_s.
- Phase A is labelled SEEN and screen-grade, with ledger #93 named. It does not state outright that it may not be cited as evidence.
- verify_logs on validation/turbmom_d72_t72.py: OK. All §1 numbers match the log; the rule increments are 9.42–13.21.
- git log: no Principle-line script reads Case B (t72 and t2p use A and C only).

WHAT THE ENTRY MAY CLAIM: E1–E3 as continuum identities within the frozen-stress, fixed-u_τ construction, plus a declared-SEEN Phase A diagnostic under ledger #93.

WHAT IT MAY NOT CLAIM:
- any rival discrimination, or a Phase B test, until bands, stations and outcome mapping are frozen and judged;
- R1 over R4;
- R3 as an open rival;
- the "+9–13" explained quantitatively (no split was computed);
- the sign of W as a property of APG profiles in general.

NOT CHECKED: no Phase B quantity was computed (as instructed). No new computation of ΔU_r was made (scripts may not be written). I did not check Case B Re_τ or β at candidate stations, the c-dependence of W with current constants, or whether wildcard/cleanslate logs print U or uv values on attached Case B profiles beyond the budget ratios.
