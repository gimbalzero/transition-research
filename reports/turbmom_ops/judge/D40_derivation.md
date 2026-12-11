# Judge, DERIVATION mode: D40 (commit b628896), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D40  commit=b628896
VERDICT: SOUND WITH LIMITS
The narrow negative holds and reproduces (no single reading C1-C5 brings R61's c_eff to the fixed-profile c_req on Bobke), but the headline "A23 broken" and the "9/25 unreachable" statement go beyond what the log supports.

WHAT I RAN
- `tools/verify_logs.py --jobs 2 validation/turbmom_d40_outer_cap.py`: OK (7 s) on a `git archive` extract of b628896 at /tmp/claude-0/s/755704392552/scratchpad/wt_d40.
- Re-derived E1 by hand and checked its inviscid limit.
- Read `src/turbmom/bl.py` lines 60-98 and 264-278 against the entry's description of R61's code path: they match.
- Ran read-only inline recomputations that import the committed script's functions (combined readings, sensitivity of c_req to l, the E3 branch check). No files were written and the main checkout was not touched.

FINDINGS (most serious first)

1. **"A23 broken" is not earned at the stated strength** (status line 2132, §6 lines 2311-2313, ledger row 23 "broken in APG").
   - A23 is Y >= delta99. At eta 0.5, 16/25 stations have c_req >= 1 and the median is 1.020; at eta 0.7, 22/25 and 1.039. Most stations are consistent with A23.
   - The violations are small: c_req 0.923-0.998 at eta 0.5, which is at most about 4% in l. I recomputed dc_req/dl: 1% in l moves c_req by about 0.01.
   - Scaling l by +3% leaves 6/25 below 1 at eta 0.5 and 1/25 at eta 0.7; scaling by -3% gives 16/25. The entry states that the measurement spread is unknown (single LES, line 2294).
   - The entry's own alternative reference gives 3/25 (log line 121). All five x = 600 stations are matched at Re_tau about 310, where r_Z is steepest; their Re_theta is 1100-1250.
   - What the log robustly shows is A15's scaling failing: v_E/u_m rises to 0.33-0.53 while the needed lambda_E falls, and R61's median margin is +0.16. D38 already recorded A15 as broken.

2. **c_req rests on an unlisted closure assumption.** It is not circular, but it is only relative. It assumes R61's ZPG fixed-profile error ratio r_Z (0.75-0.88, drifting with Re) transfers to APG at matched eta and Re_tau. This is not in the §4 table or the ledger.
   - With r = 1 (no ZPG normalisation), c_req is 0.79-0.87 at eta 0.5 at every APG station.
   - On the same basis the ZPG DNS at Re_theta 2001 needs c about 0.89, also below 1.
   - So "c_req < 1" does not mean "front inside delta99". It means APG needs more shortening than removing all of ZPG's lambda_E.
   - "Unreachable for any lambda_E >= 0" (line 2257, §6 line 2308, ledger 23) is therefore conditional on this transfer and on fixed profiles. §6 and the ledger state it flatly, and state 9/25 without the 3/25 alternative.

3. **c_req differs between eta 0.5 and 0.7 at the same station by up to 0.07** (m18n x = 1797: 0.931 against 1.002). No single Y fits both, so c_req is not a surface position. This is evidence about the parabola's shape (A15), not about where a front lies.

4. **The enumeration omits combined readings.** The readings are not mutually exclusive. My recomputation from the committed functions, at eta 0.5:

   | Reading | median c_eff | median margin | min margin | stations within 0.03 of c_req |
   |---|---|---|---|---|
   | C4 alone (entry) | 1.105 | +0.083 | +0.015 | 1/25 |
   | C4 + C5 | 1.087 | +0.067 | -0.002 | 4/25 |
   | C1 + C4 + C5 | 1.083 | +0.064 | -0.005 | 7/25 |

   - The direction of the negative survives: the combined readings are still about 5-6% long at the median.
   - "Every reading stays above c_req at every station" (line 2292) holds only for the six listed singly.
   - C4's minimum margin of +0.015 is inside the 1%-of-l sensitivity, so it is not distinguishable at that station.

5. **E3's second paragraph is not exact and is not in the check script** (lines 2198-2200). It relies on R82's empirical finding and on an estimate, "0.4^0.639 ≈ 0.56", that does not match the data. From the Bobke profiles, (tau/tau_R)^p at eta 0.7 is 0.68-0.80 against a cap of 0.39-0.42. The conclusion that the branch is inactive holds, and more strongly than stated; the number is wrong and unlogged. The first paragraph (harmonic symmetry) is exact given A15's form.

6. **Part 6 is reported selectively.** The log prints eps = 0.02: ZPG 1.092-1.095, APG 1.058-1.112, so m18n, m16n and b2n lie partly inside ZPG. The entry's table omits this row and says "same position or slightly further out". Only two ZPG profiles are used. The TNTI was not measured (§8 says so), yet §6 says "not the position of any front".

7. **§6 overreaches its own scope.** "It must set... an interior limit, not an edge displacement" (lines 2315-2316) conflicts with the scope list, which leaves shape changes, history and k-closures unexamined. "The measured observation that fits it is R82's" is not tested in this script.

8. **Smaller unchecked items.**
   - E5 and C4 "identical in ZPG" are not verified on a march. On the DNS the stress peak sits at y+ 0-1.2 (my check), so this is effectively true.
   - "R61's march gives 0.302" is hard-coded as 0.118/beta in the script; it does agree with `validation/turbmom_unify_r61.log` line 2 (0.3021).
   - Kitsios beta 39: the script prints an unclipped R61 c_eff of 0.992; the code would clip it to 1.
   - E1 "exact in the march up to discretisation" ignores the one-delta99 relaxation smoothing in `bl.py` line 267.

VERIFIED WITHOUT FINDING
- E1 is correct: y99' = (aU_e' - u_x)/u_y and dQ/dx = u y99' - v, given an impermeable wall. In the inviscid limit Bernoulli gives an outward drift under deceleration, with the sign as logged.
- E2 and E4 are exact given the form Y = delta99 + lambda_E.
- The Part 2 formula v_E/u_tau = (u_tau/U_e) dQ+/dRe_theta is correct.
- Station counts are as stated: 9/25 at eta 0.5 and 3/25 at eta 0.7.
- Constants:
  - kappa 0.401, A 25.2 and c 1.118 come from the principle;
  - beta 0.3906 is calibrated on the ZPG march (R52/R61);
  - beta3 0.648 and beta5 1.609 are calibrated in this commit on the ZPG DNS profile at Re_theta 2001, and are disclosed as refits.
- No prediction is frozen and no march was run. The diagnostics are labelled as assumption tests. "Not blind" is declared. The D38 judge's "not examined" form is quoted correctly (`reports/turbmom_ops/judge/D38_derivation.md` line 17).

WHAT THE RESULT MAY CLAIM
- On fixed Bobke profiles, relative to R61's own ZPG error, each of C1-C5 taken singly leaves the outer length long: median +7% (C4) to +20% (C2).
- v_E/u_m rises in APG while the needed lambda_E falls. This is A15's lambda_E scaling failing, extending D38.
- A24 (the pressure drift) is immaterial on Bobke: v_P/v_E is 0.02-0.08, and E1's residual is about 20%.
- Kitsios beta 1 shows the same pattern.
- The tau^p branch stays inactive.

WHAT IT MAY NOT CLAIM
- That A23 (Y >= delta99) is broken, or that the front must lie inside delta99. It is at most strained at a reference-dependent minority of stations, within the unknown LES spread.
- "Unreachable for any lambda_E >= 0" without the conditions: fixed profile, r_Z transfer, matched-Re_tau reference.
- That no combination of readings does better, or that the needed Y is "not any front".
- That the replacement "must" be an interior limit, or that R82's shear thickness fits.
- Anything about the marched C_f, or about Kitsios beta 39 (delta99 ill-defined there).
- Evidence for any law.

REQUIRED BEFORE MERGE
- The status line, §6 and ledger row 23 exceed the evidence as described in findings 1-3.
- The r_Z transfer assumption is missing from the table and the ledger.
- E3's second paragraph is misfiled under exact consequences and carries a wrong number.
- The eps = 0.02 row and the combined readings are unreported.

NOT CHECKED
- The R82, R84 and R86 claims beyond R82's index line.
- arXiv 2412.10645, Head 1958 and Cazalbou 1994 (the entry itself says these are abstract-only or named only).
- The LES accuracy of l, since no committed spread exists.
- A match of r_Z by Re_theta, apart from the entry's own Re_theta-2001 alternative.
- Any march behaviour.
- `python tools/check_agent_setup.py` and pytest, which are outside this task.

Parent note: SOUND WITH LIMITS, with four fixes required before merge; sent to the D40 session. The supported negative is narrower than the session's headline: taken singly or combined, the consistent readings of Result 61's entrainment length leave the outer length about 5-20% long on fixed LES profiles relative to its own ZPG error; this is A15's scaling failing again (as in D38). It does not show that the front lies inside the layer, and it does not show that the replacement must be an interior limit.

Parent note, 07:05 UTC: the session's revision (0495c12) is limited to the judge's items; the parent checked each against the list above (headline narrowed, A25 added, combined readings and the tau^p branch in the script and log, eps = 0.02 row reported, three statements withdrawn) and merged it without a second full review.
