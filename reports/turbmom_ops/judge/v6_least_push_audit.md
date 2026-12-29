JUDGE REPORT  mode=AUDIT  item=v6 least push  commit=2958342f8ced8960edcd4d75405faf2c193c0379
VERDICT: UPHELD WITH LIMITS
C1 as written does fail the second time derivative from a Gaussian start, by the stated amounts, but claim 3 is false: it has the sign reversed.

RULINGS ON THE SIX CLAIMS
1 projection, "only the quadratic part matters": UPHELD for the pair-averaged push E[a|v,w], with uniform weight over separations.
2 errors 0.91 and 1.71 (separations above 1): UPHELD.
3 "exact loses energy, C1 gains it": NOT UPHELD. False.
4 "two thirds ... product of both velocities": UPHELD WITH LIMITS. The number is mislabelled.
5 energy total undecided: UPHELD.
6 amendment fair: UPHELD WITH LIMITS.

FINDINGS (most serious first)
1. [decides claim 3] result_c1.md: "the exact flow loses energy and C1 gains it". c1.py.txt stores res = truth - projection, so er = exact - C1, and C1's value is exact MINUS error. The author's own c1.log.txt, narrow net 32, k=2: exact -1.49e5, error +2.3e5, so C1 = -3.8e5. C1 loses, 2.5 times as fast. My own fit (C1 = d2E(k)/dt2 per size shell):
     narrow, k=1..5: exact +0.50 -4.55 -8.56 +6.60 +5.23 ; C1 +0.56 -11.54 -16.71 +9.96 +8.01
     broad, k=1..7:  exact -0.95 -1.54 -0.27 +0.61 +0.85 +0.87 +0.33 ; C1 -2.82 -4.35 -1.18 +0.78 +1.91 +2.14 +1.44
   C1 has the exact sign at every size listed, in both spectra, and is 1.1 to 4.4 times too large. It moves energy too fast, not backwards. ("Most energy at k=2" is also loose: broad has more at k=1, 1.32 against 1.05; shell_energy.log.)
2. [limits claim 4] "Two thirds of the slow push depends on v times w". The 0.64 and 0.715 are the share outside ALL C1 shapes, gradient term included. The share that is not a v-part plus a w-part is 0.70 (narrow) and 0.78 (broad). The gradient term takes 0.06 to 0.07 of that; 0.64 and 0.71 remain. All are mean squares of the pair-averaged push over all separations in the box, not of the instantaneous push. "Least push sets most of it to zero" holds (about nine tenths, in mean square). "No condition fixes that part" holds only for the remainder: condition (iii) fixes a little of it.
3. [limits claim 6] The amendment removed a committed control ("total energy has zero second derivative to 1e-8, true and C1") after the trial missed it. By the first text ("a miss means no answer") there was no answer. The reason given is sound: a property of C1 can't check the program. The other change (also score r>1, take the SMALLER of B and B2) makes failing C1 harder, and the thresholds didn't move. But the replacement test ("stays below a tenth, or shrinks") did not clearly resolve, and it has no rule for B in that case. What settles it is not the amendment: the true-push checks pass, and my separate fit gives the same A, B and B2 to four figures.
4. [limits] Uniform weight over separations is a choice the card does not list. "int |a|^2 f2 dv dw least" names no measure in y, while (iii) is a y-derivative, so the minimum must be taken over y with some weight. a = phi + chi + w.grad_y mu is the form for uniform dy; a weight rho(y) would give w.grad mu / rho, which was not tested. The verdict covers the formula as written.
5. [minor, fairness otherwise upheld] The program takes mu linear in v only, and neither the lines nor the result argues that this is enough. It is. A cubic mu(v) gives a degree-2 piece that is a function of v alone, already inside phi(v); other degrees are orthogonal to a degree-2 push; the y-dependent constant it leaves is absorbed by chi. So the card allows no wider shape that lowers the misfit. The push for Gaussian fields, the second derivative and its exact value are correct (re-derived; signs, parity and Wick terms agree with the code). The program also leaves the point r=0 out of the fit and leaves mu free there; this is not stated.
6. [limits claim 5] The energy error at r=0 is not converged: narrow 0.77, 0.29, 0.32; broad 0.27, 0.30. With half the wave-number spacing it is 0.90 (net 32) and 0.45 (net 40). "Undecided" is right. It is the limit of the two-place curve as the places meet, not the one-place energy equation.
7. [minor] Replay. tools/verify_logs.py does not cover .py.txt / .log.txt files outside validation/. I ran a copy of c1.py.txt on all five cases: output identical to c1.log.txt apart from timing lines (author_rerun.log).
8. [minor] Freeze order. Lines 15:20:24, program + trial + amendment 15:21:34, result 15:23:00. The logged run times add to 115 s, more than the 86 s between amendment and result. Parallel runs would explain it; the commits can't show that all production runs started after the amendment ("before all others"). The trial already had B=1.04 against a line of 0.10.
9. [minor] The "by size k" numbers in c1.log.txt are unnormalised FFT sums (they grow with n^3); their signs and ratios are usable, their size is not.
10. [limits] No baseline row. Closures that keep the Gaussian fourth averages and the exact Gaussian push (quasi-normal type) get this derivative right by construction, so the test can fail a form but cannot show merit. No constants were fitted; C1 carries no number. Its choices: stop at pairs, least square, uniform weight, this set of identities.

INDEPENDENT CHECK (my_check.py; my_runs.log, my_box.log)
- Exact d2E/dt2 by a direct sum over wave triads (narrow and broad, net 24): equals the net-based value in every shell to the four decimals printed; total over all modes zero to 1e-14.
- C1 fit redone by per-point metric and conjugate gradients, not the author's least-squares routine:
     narrow 24/32: A 0.6400/0.6389, B 1.042/1.042, B2 0.909/0.908
     broad 24/32:  A 0.715/0.715,   B 1.890/1.889, B2 1.730/1.713
- Box doubled (wave-number spacing 1/2, not moved by the author): narrow (net 40) A 0.645, B 1.033, B2 0.910; broad (net 48) A 0.715, B 1.883, B2 1.695.
B and B2 agree between nets within 1% and between box sizes within 1.1%. The 0.10 line is passed by 9 to 17 times. My check uses the author's spectrum definitions.

WHAT THE RESULT MAY CLAIM (copy as is)
- "For round turbulence with no mean flow and no viscosity, started Gaussian, the push of C1 (least push, uniform weight over separations) is the orthogonal projection of the true pair-averaged push onto the shapes phi(v) + chi(w) + w.grad_y mu."
- "C1 gets the second time derivative of the two-point energy at t = 0 wrong: root-mean-square error over separations above 1 is 0.91 (narrow spectrum) and 1.71 (broad) of the root-mean-square exact value. It therefore fails the demand 'right at first from a Gaussian start' and is out in this form."
- "At every size C1 moves energy in the right direction but too fast: at k = 2 about 2.5 to 2.8 times the exact second time derivative."
- "Of the mean square of the pair-averaged push, 70 to 78% is not a sum of a v-part and a w-part; C1's gradient term recovers 6 to 7 points; 64 to 72% lies outside C1's shapes."
- "Whether C1 keeps the energy as the two places meet is undecided."

WHAT IT MAY NOT CLAIM
- That C1 gains energy where the exact flow loses it, or moves energy the wrong way.
- That two thirds is the share depending on the product v times w, or a share of the instantaneous push.
- Anything on shear, walls, viscosity, later times, settled flow, other weights over separations, or other pair rules. It does not show that no rule on pairs works, or that the idea behind C1 is dead in every form.
- That the run passed its lines as first committed (it rests on an amendment made after a trial).

NOT CHECKED
- hjordis.md beyond C1; C2, C3 and the Ketil card; past.md.
- The made-up-shape control beyond its replay; a non-uniform weight over separations; a continuum (unbounded) spectrum beyond one box doubling.
- Push times of the commits, or any run not committed.
- Closed material: not opened.
Nothing in the worktree was changed. All my files are in /tmp/claude-0/s/546368170825/scratchpad/ingunn_out/.
