# Judge, DERIVATION mode: D38 (commit 29caff2), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D38  commit=29caff2

VERDICT: UNSOUND. The two main negative findings stand, but several statements must be fixed before anything is frozen or cited.

One-sentence reason: The data do support the two main breaks: R61's capped buffer length leaves a gap that grows with p+, and R61's c_eff grows while the measured outer length does not. But the ZPG/APG outer-length claim is not in any log and the logged numbers contradict it, the uncertainty of the prediction is checked on a different band from the one it uses, one consequence is miscounted, and the conclusion is wider than the forms actually examined.

What I ran: I extracted the commit with `git archive 29caff2` into /tmp/claude-0/s/755704392552/scratchpad/wt_d38 and ran `tools/verify_logs.py` on validation/turbmom_d38_apg_bands.py and validation/turbmom_d38_inner_transport.py. Both reproduce (OK). I checked E1–E3 by hand, compared every number in §§3, 5 and 6 with the two logs and with turbmom_unify_r61.log, and read bl.stress_length_nut.

FINDINGS (most serious first)
 1. The ZPG outer-length claim is not supported (D38 §5 "both are flat near 0.08–0.09 δ99"; ledger row 15). Neither log prints l/δ99. I back-calculated it from the logged l_LES/l_R61 ratios with l_R61/δ99 = κη(1−η/c_eff). ZPG comes out at 0.083–0.094. APG comes out at 0.067–0.086, for example m18n at x=1504 gives 0.074 at η=0.5 and 0.067 at η=0.7. So the measured APG outer length sits below ZPG's, it is not flat across both. For the same station, c_eff growth (1.241 against 1.118) explains about a factor of 0.93 of the APG/ZPG ratio of about 0.78, so the statement that the APG-specific part "follows c_eff growth" is overstated. The log also computes c_eff from the LES (1.129–1.266), while the text quotes R61's marched values (1.13–1.21). At b2n x=1797 these are 1.266 and 1.159.
 2. The prediction's uncertainty is checked on the wrong band (§3 E4, §6). The ≤2.9-point method check covers y+<50 only. The prediction's increment covers y+<50 or η<0.3. On that band R61's proxy (−21.7/−25.0/−26.6/−29.3/−28.4) differs from the march by 2.1–5.4 points, always in the same direction. So the ±1.5 term, and the ±3 total (which is neither 1.5+2 nor their quadrature sum), have no basis.
 3. E4 is listed as an exact consequence but contains a closure assumption. "The inner band of a law can be predicted without a march" assumes that a change in the inner band carries over fully to the march. The only support is one model at one station, checked on the absolute level, never on a change. Downstream the inner-only proxy misses badly (b1n x=1504: −11.9 against −2.9 marched). This assumption needs its own ledger row.
 4. Arithmetic error in §6: "even at the edge of its interval plus 5 points, L does not reach −5% on four of five rows." b1n (−11.7+8 = −3.7) and m13n (−11.4+8 = −3.4) both reach it, so the correct count is three of five.
 5. The max in Φ is not derived. E2 is a valid identity, but only for linear stress (checked). Continuing it into g<0 in a ZPG layer would shorten l there, and the clip max(·,1) throws that away so that ZPG stays unchanged. The clip is a choice made to meet a constraint, not a consequence of E2, and A16's justification should say so. E3's "exactly R61 in ZPG, sink flows (R86)" assumes the computed g is ≤ 0 at every node. It was checked only on toy profiles, never on the ZPG DNS stress or a march. §5 and §6 drop the entry's own hedge ("whenever the computed g ≤ 0").
 6. The negative is wider than what was shown. What was actually examined: stress-gradient factors (Φ_t, Φ_f), bounded local damping (by reference to R81), and outer limits that move ZPG (by reference to R84). Not examined: a change to how c_eff responds to the gradient that keeps its ZPG value, and local p+ damping with literature constants. The script's own R61+KC rows cut the x=600 inner deficit from −19…−27 to −8…−10. That form is excluded only by the "no new constant" constraint, which the entry should state. The downstream claim "m18n stays above +5%" is a fixed-stress-type sign argument, which E4 itself rules out.
 7. Problems with the falsification statement. It adds increments to a base from R61 at dx 0.02 that is not step-converged, so R61's own step error (1–5 points) gets mixed into the test of L. "by more than the two-step change" is ambiguous. The measurement spread is "not quantified" (data/apg_bl_dns README gives none), and there is no statement of whether it cancels in the increment. No standard-model baseline is given for the x=600 rows.
 8. Minor points. I⁺ is O(y⁺³), not O(y⁺²). The "about 10%" for the A16 overlap fit is 0.89–1.15 in the log. The 648 samples are correlated stations from 5 cases, not independent. Ledger row 16 lists APG overlap data in its calibration column, so A16 is not independent of the Bobke rows.

Constants: κ, A, c (calibrated, as R61); β (calibrated on ZPG through R61); p = 0.639 (calibrated on the channel, where g ≤ 0 only, and used here for g>0, a regime it never saw). No new constant is claimed, and that is honest. The 5-point smoothing and ±1-station smoothing are choices in the test that affect Φ_t.

Diagnostics: correctly labelled as assumption tests that do not count as evidence for a law (§5 header and the script docstrings). The entry declares honestly that the prediction is not blind.

WHAT THE RESULT MAY CLAIM: R61's capped local buffer length leaves an extra 14–47% at y+ 10–20 that grows with p+, even after Φ_t. Φ_t (A16) matches the APG overlap length (y+ 30–50) within 0.89–1.15 on Bobke data. R61's outer length is longer than the LES in both ZPG and APG, and longer in APG. E2 holds as an identity for linear stress.

WHAT IT MAY NOT CLAIM: that the measured l/δ99 is flat at 0.08–0.09 in both flows; that no ZPG-preserving single change exists, beyond the stress-gradient and bounded local forms tested; that the inner increment carries over to a march (an unledgered assumption); the ±3 interval; "four of five rows".

NOT CHECKED: R73, R81 and R84 numbers quoted by reference; whether the computed g is ≤ 0 in actual ZPG or sink-flow marches (would need ad-hoc runs, which are outside this role); the literature citations; the ZPG l/δ99 profile away from η = 0.5 and 0.7.

---

# Re-review, DERIVATION mode: D38 revised (commit e35cb18), stored verbatim

JUDGE REPORT  mode=DERIVATION (re-review)  item=D38  commit=e35cb18
VERDICT: SOUND WITH LIMITS
The revision fixes all eight earlier findings, and the two negative findings (A14 broken in the APG buffer, A15 broken in the APG outer band) are now supported by printed numbers. The conditional prediction for L still has two hidden assumptions in how its interval is built, and its falsification test compares two marches, so it tests A17 rather than L against the LES.

WHAT I RAN: I extracted e35cb18 with git archive into /tmp/claude-0/s/755704392552/scratchpad/wt_d38b and ran tools/verify_logs.py on validation/turbmom_d38_apg_bands.py and validation/turbmom_d38_inner_transport.py. Both are OK. --jobs 2 fails in an archive because there is no git worktree, so I replayed each script on its own. I checked every number in §§3–6 against both logs, turbmom_unify_r61_scorecard.log and turbmom_scorecard_k.log, read both scripts, the ledger diff and src/turbmom/data.py _bl.

EARLIER FINDINGS: ALL FIXED
 - F1: l/δ99 is now printed. ZPG 0.083–0.094 and APG 0.067–0.086 at η 0.5–0.7, as stated. Edge-cap factors 1.000–1.196 (LES c_eff) and 1.006–1.125 (marched c_eff) are correct.
 - F2: f_R61 = 0.81/0.88/0.80/0.89/0.93. marched − proxy = +4.1/+3.0/+5.4/+3.2/+2.1. Intervals reproduce.
 - F3: A17 is in the table and in ledger row 17.
 - F4: the count of three of five is correct (−3.7, −6.1, −3.3, −6.4, −7.7).
 - F5: the clip is stated as a choice. On the ZPG DNS, 0/94, 0/138 and 0/206 points have g>0, using the true DNS stress S − uv.
 - F6: the claim is narrowed to the forms examined, Kays–Crawford is recorded as excluded only by the no-new-constant constraint, and the downstream sign claim is withdrawn.
 - F7 and F8: addressed.

NEW FINDINGS (most serious first)
 1. f_R61 compares two different things (inner_transport.py, PROXY61 and R61_600; bands log, "method check"). f_R61 = R61's TOTAL marched C_f error divided by its proxy on the y+<50 or η<0.3 band ONLY. Calling this a "realized fraction" of the band assumes the march's outer band adds nothing net at x=600. The same log gives R61's outer proxy as +10.8 to +16.8, and E4 says outer estimates are undefined. That hidden assumption sets the lower bound f_R61 of the interval, and neither A17 nor the text states it.
 2. A17's physics justification contradicts E1. A17 says "wall-band stress set by the wall balance (E1)". But E1 says 1+p+y+ holds only near the wall, to O(y+²). The prediction band reaches η=0.3, which is y+ 89–100 at x=600 and is the stress peak itself (log Part 3: peak η 0.28–0.32). There τ_R/τ_w is 1.4–1.9, against 1+p+y+ of about 2.2–3.5. The proxy holds the LES stress fixed there, which is a different assumption.
 3. The falsification statement does not confront data (§6 "Falsified if"). L − R61 at dx 0.0025 involves no LES quantity, so a "falsification" refutes A17 or the proxy, not L. There is a further fork in the bound. Reading A uses the frozen f_R61 (dx 0.02). Reading B recomputes f_R61 from the dx 0.0025 R61 march. The two differ by R61's own 1–5 point step error. No absolute criterion against the LES is stated, and the measurement spread is unquantified. The entry recommends not testing L, so this limits use rather than voiding the entry.
 4. The prediction uncertainty is incomplete. The term from the LES stress versus the march's lagged stress is "not quantified", so the 1–2 point intervals are lower bounds, not derived uncertainties.
 5. Some baselines are not grid-converged. The k-ω 2006 values for b2n, m13n, m16n and m18n carry † in turbmom_scorecard_k.log (coarse grid: −8.1, −9.6, −5.3, −4.5). The entry quotes them without the flag, so "L no better than k-ω" holds only at the primary grid.
 6. Minor points.
   - On the R61+KC rows, "−8…−10" is actually −7.6 to −9.6.
   - The ZPG and APG l/δ99 ranges overlap (ZPG at Re_θ 3969 gives 0.083 and APG reaches 0.086). "Below ZPG" holds at matched Re_τ (about 670: ZPG 0.087 against APG 0.070–0.083), not for every station.
   - The ZPG margin is g ≈ −3e-6 to −9e-6 at y+ 0.6, so "exactly R61 in ZPG" in a march remains unverified, as the entry admits.

CONSTANTS: none new. κ, A, c and β are calibrated as in R61. p=0.639 was calibrated on the channel (g≤0) and is used here for g>0, which the entry declares. The smoothing choices are spread ≤0.1 point (verified).

WHAT D38 MAY CLAIM:
 - A14 is broken in the APG buffer: after Φ_t, 11–47% extra length remains at y+ 10–20 and rises with p+.
 - Φ_t matches the overlap (y+ 30–50) within M/Φ_t 0.89–1.15 on Bobke data only.
 - A15 is broken in APG. R61's outer length exceeds the LES in both flows and more in APG. c_eff growth explains only part of it, and the measured l/δ99 at matched Re_τ is lower in APG than in ZPG.
 - The negative applies to the forms examined only.
 - E2 is an identity for linear stress. The ZPG DNS stress has g≤0 everywhere.

WHAT IT MAY NOT CLAIM:
 - That the [f_R61·inc, inc] intervals are derived uncertainties.
 - That the increment test would falsify L as physics.
 - That L or R61 is "exactly R61" in a ZPG or sink-flow march.
 - That no ZPG-preserving single change exists. The c_eff response and Kays–Crawford-type damping remain open.
 - Any downstream prediction.
 - That k-ω's x=600 numbers are converged.

NOT CHECKED: R73, R81, R84 and R86 numbers, which are quoted by reference. The sink-flow g≤0 claim beyond a sketch from the similarity form. The literature. git log blindness, since the entry declares itself not blind.

---

**Parent note (2026-12-11).** D38 merged with this verdict. Its claims are limited to the "MAY CLAIM" list above. The conditional prediction for L is not reserved (the entry and the judge agree). Open after D38: a gradient response of c_eff that keeps its ZPG value; local p+ damping with literature constants (excluded only by the no-new-constant rule). The new findings 1-6 are recorded here rather than re-edited into the entry, which is final as a negative.
