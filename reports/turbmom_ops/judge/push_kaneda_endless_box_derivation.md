JUDGE REPORT (Wiltrud)  mode=DERIVATION  item="endless box, weak shear"  commit=9068cc091101e4e379157c61595739df28747319
VERDICT: SOUND WITH LIMITS
The equations, and the rates the program computes from them, held against my own full-tensor code with every term on; the limits are in what the five known answers cover, in the comparison quantities, and in several statements on the page.

FINDINGS (most serious first). PB = reports/turbmom_ops/push/kaneda-shear/endless_box.md; P = .../kaneda-shear/programs. "Made-up" = spectrum k^4 exp(-k^2), nu .05, dk .4, 16 sizes, step .025 (copy of endless.cpp; I did not run the form on the flow it is meant for).

1. [limits; fix before a run] The five known answers miss the shift of waves (and viscosity) in the EXCHANGE of the averages, X1 and X2 (PB section 4).
   Test: a mutant of endless.cpp with waves held still only inside the exchange block.
   - It passes known answer 5 (1.9e-10, unchanged), known answer 4 (misses 3.4e-4 to 1.9e-4, unchanged) and the linear run of answer 2 (.1314 .2180 .2744 .3100).
   - Answer 1 does not run the program; answer 3 is zeroth order.
   - Yet on made-up data sigma is .1359 against .1408 at t=.4 (3.5% off) and .2106 against .2406 at t=.8 (12.5% off), with u2 and v(t)v(0) identical. Its a1 and a2 rates miss mine by 6 to 66% and 22 to 78% of the largest R rate (waves 1, 3, 6).
   The real program has no such error (finding 9), but no committed check shows it.

2. [limits; fix before a run] "Sigma by size" is not what the program writes, and the page uses one symbol for two functions.
   - PB section 2 "Start, exact: a2' = k dU/dk" is the fixed-wave a2. "Which wave the functions belong to" gives the label a2' = ... + 4 nu t k^2 U, which is zero at t=0. The relation a2(fixed) = a2(label) + t k dU/dk is not written.
   - The program dumps label a1, a2, without the (1/5)tU term and without the shell conversion (endless.cpp, say()).
   - By my algebra the density at the wave of reading is -4 pi k^2 [7 a1/30 - a2/15 + tU/5] (label functions) + t d(kE)/dk /15. The page's magnitude t k E/15 is right, and it agrees with the fixed-wave form. Neither page nor program says which sign or which quantity it is added to.
   - On made-up data at t=.8 the converting term by size is as large as sigma by size (at k=.8: .041 against .025; at k=2: -.029 against .151). Its total is near zero.
   - How grid nodes (dk .45) go into "shells of width 1" is not defined. It is an unlisted choice.

3. [limits; rule 7] Known answer 3's numbers are not in the committed log.
   - PB section 4 says "Exchange sum zero ... 1e-15", log "same". logs/endless_known.log has 0.0e+00 only for mode 1 (exchange off, zero by construction). The equal-sharing block prints ratios 1.5e-1, -3.8e-1 and -6.5e-1 (rounding over rounding). "1e-15" appears nowhere.
   - No script or command line for that log is committed. nu is not recorded, and I could not reconstruct the equal-sharing arguments (u2 = 3.563152).
   - The claim itself is true: on made-up data I get an exchange sum over turnover of 1e-15 or less, and u2 constant in equal sharing.
   - tools/verify_logs.py on endless_start.py answers "SKIP: no .log" (log named differently). I re-ran the scripts directly and endless_start, endless_outside and endless_second reproduce.
   - The program tests no first-order energy sum: after the round average it vanishes by symmetry. Trio by trio it does hold: my three-leg sum at S = .1 and 1 is 2e-16 of the turnover.

4. [limits] The list of differences from Yoshida-Ishihara-Kaneda, (i) to (iii), is not complete at nu > 0.
   - Our linear memory has +2 nu t k^2 g in b2 (viscosity at the moving wave). Their (16) is (d/dt + nu k^2) G = J + L S with nothing of the kind.
   - It is not on the bent piece (ii) and not inside the integrals (iii). The outside check sets nu = 0, so it cannot see it.
   - (iii) as worded also has to carry the turning of the projectors P(t) against P(s).

5. [limits] "Equal the published equations (14) to (24)" is wider than what was compared.
   - (15), (21), (22) are not typed.
   - The k d/dk part of (20) is dropped from the comparison (endless_outside.py, K()).
   - nu = 0, the scattered part is off and the waves are still.
   What may be said: (14), (16), (18)-(20) without its k-derivative, (23), (24), at nu = 0, agree to 2e-10, with a factor 2 in (23). I checked the typed forms of (19), (20), (23), (24) against the printed page; they match. The naming table is right (also a2 = a_2, not stated).

6. [limits] PB section 5 promises things the program does not do.
   - Way (b), "exact E(k,t) put in": there is no input for it.
   - "v now with v earlier" as (2/3) int g(k;t,s) U(k,s): only s = 0 is computed or dumped (U(k,0), g(t,0)).

7. [limits] PB section 7 is not yet a criterion.
   - No band. "The draws' scatter and the box's effect" are merged, and the form's numerical error is missing.
   - Which of times, total and sizes decides is not stated. Nothing says what happens if the total agrees and the sizes don't.
   - "Pairs" is not defined or implemented for this box.
   - "The miss is Kaneda's step with its gaps" (also section 1) needs numerics, box, scatter and finite shear excluded first.
   - The page says these lines are still to be made, so this is a condition on the run and not a false claim.

8. [minor] "An endless box ... no edge" and "the two readings are one" hold in the limit only.
   - The program has a largest label |k0| <= N dk and keeps a trio only with all three legs inside (min(N, ik+iq)). That is a net moving with the labels, plus a smallest size dk.
   - On made-up data the effect is small and converges: sigma(.8) = .2392, .2406, .2407 at kmax 4.8, 6.4, 8. No such refinement is committed for the coupled run.
   - Section 8 omits: the trios-at-start gap is not exercised (they are truly zero); one moderate-viscosity decaying flow up to t=1.6 says nothing on high Reynolds number or late ages.
   - "Independent swirls" plus a mirror-symmetric (no helicity) start is what allows three functions; the helicity half is not said.

9. [support, claim 4] My own evaluation (mine.py, below).
   - What it is: (3)-(8) as printed, with the corrected first term of (7), and the exchange in the Yoshida (19) form with moving waves, on full 3x3 tensors at finite S = +-1e-5. Random gradient and direction, nu = .07 and .5, waves and viscosity and scattered part all on.
   - Result: all R and G rates equal endless_test's to 4e-10, waves 1-7 at nu .07 and waves 2, 6 at nu .5. Nothing is left outside the two and three functions.
   - Shared with the program: the size nodes, trapezoid time nodes, 8 azimuths, and the reading of which time each vertex carries. So it tests rates(), not the quadrature.
   - Time stepping: sigma(.8) = .24050, .24055, .24057, .24058 at steps .1 to .0125 (converged).

10. [support, claims 1-3, 9] By hand: 7/15, -2/15, 7/30, -1/15, tU/5, the .4 start, the linear terms of a1, a2, b1-b3, the four-test-gradient projection (it is an exact average over the turn about k), the naming table, and the k E/15 flux. All correct. Constants: none; nu and the initial spectrum are inputs.

ANSWERS TO THE OPEN QUESTIONS
- Do the steps follow? Yes.
- Unstated choices: the label cut and lowest size; the binning into width-1 shells; how E(k,t) would enter way (b). The choices of page 2.2 carry over (C = G R, bare/full answers in S and Z, no loss in B, three memories multiplied).
- Claimed exact and not: "two readings are one" for the program as run (limit only); "equal (14) to (24)"; "(i)-(iii)" as a complete list.
- Blind spots: finding 1; also nu in any exchange term, and v(t)v(s) at s > 0.

WHAT THE RESULT MAY CLAIM: the program computes the first-order rates of (1)-(8) with a largest and smallest wave (independently confirmed here, not by a committed check); linear and start values .4, .1314 .2180 .2744 .3100; agreement with the published exchange and memory integrals at nu = 0, waves still, scattered part off, with the factor 2.
WHAT IT MAY NOT CLAIM: that the five known answers cover the whole program; that the log shows exchange zero to 1e-15; that the difference list is complete; that sigma by size can be read from its output as it stands; anything about the form against the draws, strong shear, streaks, walls or a settled state.
BEFORE THE RUN, what is missing: a committed check that sees the moving waves in the exchange; the sigma-by-size formula with sign, label terms and binning; a reproducible log for answer 3; either way (b) and v(t)v(s) in the program or struck from the page; bands with scatter, box effect and numerical error kept apart; refinement in largest wave, smallest size and step.
NOT CHECKED: any value of the exact flow and all of claude/v10-gas-of-swirls (so plan_C, version 10's linear numbers and the box's effect); cost table; the factor 2 against the authors' own derivation; (3)-(8) themselves beyond typing them (judged earlier); cut.py itself beyond running it; Q2_factor_of_two beyond its conclusion as quoted; the form on the intended spectrum with exchange on.
Scripts: /tmp/claude-0/s/452970497064/scratchpad/judge_out/mine.py, trio.py, madeup.cpp (spectrum swapped), mut_test.cpp and endless.cpp there (mutant, finding 1). The worktree was not changed.
