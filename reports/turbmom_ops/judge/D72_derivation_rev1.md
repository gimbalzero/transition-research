# Judge DERIVATION on D72 rev 1 (§7, at 52efdbc), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D72 rev 1 (§7)  commit=52efdbcf156725e4a95ccde262b78c75249068b2
VERDICT: SOUND WITH LIMITS
Rev 1 answers every finding from report 1 in substance. The test can be frozen. But the rule carries a second, undeclared switch (at τ̂ = 1), and the rule check shows less than the text implies. On Rkein the test cannot reach the cut-off, the jump or A72.3.

PREVIOUS FINDINGS
- 1: answered. C1 and C2 hold (derivations.md:9105-9110).
- 2: band now in separate parts. Remaining gaps are under finding 4 below.
- 3: answered (inner proxy, T2′ +40.6/+19.2 declared at :9220).
- 4: answered (same β≥1 set, minimum of 6, P72c branch, wider fail list), except that P72b is still not matched station by station to P72a. Up to a third of the passing stations can be stations that had no deficit.
- 5, 6, 7, 10, 11: answered. Rkein 7826 is dropped, the separation exclusion is added, and the baseline absence is declared.
- 8: partly answered (finding 5 below).
- 9: listed as "complete" (:9214), but it omits data/separation_bubble_coleman2018_budget (63d32aa, check_caseC.log) and cleanslate t12_synthetic_check.py. Neither computes a length or an X, so blindness is not affected.

FINDINGS
1. **Undeclared discontinuity at τ̂ = 1 (:9103).**
   - Below y_s, the Principle's length is L_P = H(y, Y−y) = y(1−η) wherever τ̂ ≈ 1. The new branch gives y√τ̂.
   - So as τ̂ → 1⁺, l jumps by 1/(1−y/Y), up to 1/(1−0.15/c) = 1.155 at y_s.
   - The rule does not take the form max(τ̂,1)^½. E3 (:8980) does not apply to it, and the round-off caveat in C3 understates a 15% flip.
   - A72.1 is in effect applied only where τ̂ > 1. In ZPG the Principle keeps ℓ_U = κyD(1−η). This conditional closure is not a row in the table (:9200-9210).
   - On Rkein at y⁺ = 100, 1−η is 0.88–0.93 (from cases.csv Re_τ and c = 1.118). That much of X_in,72 comes from dropping H, not from √τ̂.
2. **The jump at y_s (:9111-9114).**
   - What it means physically: below y_s, ℓ_U = κyD. Above y_s, ℓ_U = κD·y(1−η)/√τ̂. So A72.1 plus A72.3 assert that ℓ_U steps down by √τ̂(y_s)/(1−η_s) at y_s. No cited data shows such a step, and the table does not list it as an expected failure.
   - It is admissible as a declared defect. My own attempt: with A72.1 exact below y_s and L_P unchanged above, the two branches meet only where τ̂ ≤ (1−η)². So a continuous form needs a change to the middle layer or a blending constant. The entry argues this only by reference to Bi.
   - "1.6–2.2" is the result on two synthetic profiles, not a bound. By my hand estimate (linear τ) the jump is about √(1+0.15·f·β·δ/δ*)/(1−0.134f). That does not vanish at high Re, and stays at about 2–2.5 as τ_w → 0.
3. **On Rkein, T72′ cannot test A72.2, the jump or A72.3.**
   - From cases.csv, y_s⁺ = 0.15·Re_τ·f(β) ≥ 111 > 100 at all 11 stations, and f ≥ 0.98.
   - So the Bi cut-off (decision 2) is effectively the fixed 0.15 on Rkein. It and the jump enter X_in only at Coleman stations, whose number after the β≥1 and 2δ exclusions I did not determine.
   - Yet the P72b-fail list names A72.2 (:9193).
4. **Forks and band.**
   - u_num is never defined as a formula (raw |X_full − X_2:1| or something else).
   - u_num of X_ref is computed but enters neither band (:9158, :9181-9183).
   - P72c has two readings. Reading A: the integrand is equal where τ⁺ ≤ 1, which cannot fail except through a bug. Reading B: X_in is equal, which fails if a ZPG profile has τ⁺ > 1 at y ≤ y_s. One reading triggers "stop and re-freeze" and the other never does.
   - The "5" is a convention. No prediction uncertainty is derived from A72.1–A72.3. The measurement spread is absent (declared).
   - The proxy is not identical to the x600 premise. x600 uses U_e⁺ = U(δ99)/u_τ and no wall point (turbmom_apg_x600_apriori.py:44-46). T72′ uses the vorticity U_e and prepends a wall point.
5. **Constants.**
   - β_c = 6.2 and 0.15 (Bi eq. 17) are calibrated within Bi's model: κ = 0.45, α ≈ 0.9, a crossover, and his δ convention.
   - Bi gives β_c only as "≈ 6.2", and Bi's β definition is not verified.
   - They are external and calibrated, not "published" in the sense of derived. No project data set them. Whether the switch from the fixed 0.15 was informed by the β layout already seen is moot on Rkein (finding 3).
6. **"Internal flows have F = 1 because τ̂ ≤ 1" (:9134) contradicts E3 (:8983).** Couette–Poiseuille has τ̂ > 1, and there y_s needs δ and β, which are undefined. This does not affect T72, but it limits the "one code path" claim.
7. **No baseline.** The cited proxy script already holds the Kays–Crawford F1 damping form, which is not reported.

VERIFIED
- I ran `verify_logs` on validation/turbmom_d72_rule_check.py: OK at 52efdbc.
- C1 is tautological apart from the inequality y√τ̂ > y > H ≥ L_P, which I confirmed by hand.
- T72′ is blind with declared exposures. Nothing I found computes X_in or a length on Rkein or Coleman.
- Every outcome maps to a verdict, subject to the P72c fork.
- A two-resolution check is present (2:1 subsampling).

WHAT IT MAY CLAIM
- A frozen-stress, fixed-u_τ, screen-grade a-priori test of a published-form inner length on held-out profiles, judged against the Principle's own ZPG proxy.

WHAT IT MAY NOT CLAIM
- A derived law.
- That √τ̂ alone causes any pass (finding 1).
- Any test of the Bi cut-off, the jump or A72.3 on Rkein.
- Superiority over a standard p⁺ damping correction.
- A continuous or physically realisable ℓ_U.
- Applicability to internal flows with τ̂ > 1.
- Any solver C_f result.

NOT CHECKED
- I computed no T72 quantity, no Coleman β, δ99.5 or station count after exclusion, and no ZPG τ⁺ > 1 occurrence.
- I did not read Bi's eq. 17 or his β and δ definitions; I relied on the prior-art report.
- I did not check git branches other than main for new exposures beyond the grep above.
