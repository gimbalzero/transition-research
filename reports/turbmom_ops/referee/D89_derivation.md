REFEREE D89
REFEREE REPORT  item=D89 (sections 1-11, predictions P89a''-P89e)  commit=901c531198cac506c145c189efd8f1441db99e9a  judge_report=reports/turbmom_ops/judge/D89_derivation_rev1.md (and D89_derivation.md)
VERDICT: CONCUR WITH ADDITIONS
Reason: the algebra, c_q and the QCR equivalence all reproduce, and section 11 meets the judge's required changes 1, 2, 3, 5 and 6. Required change 4 is only partly met: topology test P89b'' (iii), as written, cannot be evaluated in the way it is meant to work.

OWN READING (written before I read the judge's reports)
1. c_q from committed data, computed with my own script on data/channel_dns/*.prof. Grid-point means of the ratio 4(w²−v²)/|uv| reproduce the committed values: 2.098 / 1.883 / 1.743 / 1.832, and 3.507 for the near-wall window. Averaging over y with the trapezoid rule instead gives 1.843 (central value) and 3.382 (upper end). "Mean" in the frozen rule was therefore read as a mean over grid points on a stretched grid, and the upper end of the interval depends on that reading by about 4%. Inside the 0.2-0.7 window at Re_τ 550, the ratio itself ranges from 1.25 to 2.51.
2. Algebra, checked by hand and with numpy:
   - In parallel shear, the explicit cofactor gives R_yy − R_zz = 0.25·c_q·ν_t|U'|.
   - QCR, built from its own definition, gives 0.6·ν_t|U'|, so the equivalent c_q is 2.40 with the same sign.
   - Near the round-jet axis, |S| = √12·V/r ≈ 3.46·V/r.
   - E89.7 bound: 2.08e-4.
   - The check script replays: `verify_logs` reports OK.
3. Topology test P89b'' (iii) does not work as written. After the field is folded with the diagonal reflection (y↔z, V↔W), the stream function satisfies ψ(y,z) = −ψ(z,y). ψ is also constant (zero) on the wall-bisector symmetry lines and on the walls. So ψ is identically zero on "the segment from the centre to each wall midpoint", and the corner bisector does not cross that segment except at the centre. The pass rule is "(i)-(iii) hold for the model wherever they hold for the DNS". Under that rule (iii) drops out, and P89b'' reduces to two point-sign checks, (i) and (ii). Folding also makes all quadrants identical, and the DNS (data/square_duct_dns/duct_Retau227.npz) holds one 72×72 quadrant only.

JUDGE FINDINGS CHECKED (report on revision 1)
1. Bit-identity depends on the implementation: CONFIRMED. Over 10,000 random planar S, the formula S² − I₁S + I₂I gives nonzero in-plane components in 8,636 cases; the explicit cofactors give 0 in all cases. Answered by section 11 F1.
2. 3-D SU2 runs are not bit-identical: CONFIRMED. The 193d58e log shows Cf differing from 2-D by −2.03e-08 %. Answered by P89a''(ii).
3. Pipe clause did not name the scored quantity: CONFIRMED. Answered: C_f, 1e-3.
4. No constants registry: CONFIRMED. Answered by the draft registry: 7 fitted, 5 chosen, nothing labelled derived.
5. P89c'/P89b' definition forks: CONFIRMED. Re, folding and row combination are answered. The operational topology test is defective (own point 3).
6. Measurement band is screen-grade: CONFIRMED. Section 11 labels it a declared choice.
7. Weak discrimination: CONFIRMED. 2.40 lies inside 1.74-3.51.
8. Freeze order: CONFIRMED. No QCR or secondary-flow duct log exists at 901c531, and the duct files on origin/claude/3d-baselines are input data only (no results).
9. E89.3 wording: wording fix CONFIRMED; the reflection proof itself is UNCHECKED.
10. Round jet c_q/7: CONFIRMED.

MISSED BY THE JUDGE (additions to what may be claimed)
a. P89b'' as written tests only the corner-directed sign, (i), and the flow away from the wall on the wall bisector, (ii). A pass may not be cited as confirming "eight cells" or the absence of extra cells. If a path for (iii) is chosen after the solves, that choice is post hoc.
b. P89a'' and E89.7 cover only the low-Mach pipe (M_b ≤ 0.2). The held-out supersonic pipe (data/compressible_dns/suppipe, M_b 1.5 and 3) is not covered. By the E89.7 formula, the density change there reaches about 1%. No invisibility claim may be made for it, nor for any compressible row above M_b 0.2.
c. The 1e-8 tolerance in P89a''(ii) rests on one attached flat-plate extrusion run with KW2006/SST, not with PT2. A failure on a separated row would be an implementation finding; it would not count against E89.6r.
d. The "mean" in the c_q rule is read as a grid-point mean (own point 1). Under y-averaging the interval would be 1.71-3.38 rather than 1.74-3.51. This must not be presented as an independent second derivation of c_q.

STORAGE: ok. Both reports open with a title line ("JUDGE DERIVATION D89 [rev1]") and then the standard header, as other stored reports in this repo do. The rev1 header names f0613e6, which is the revision-1 commit judged. I found no text mixed in from report 1. Note that section 11 (901c531) has not itself been judged; this concurrence covers it.

NOT CHECKED: the E89.3 reflection proof in general; the content of Spalart 2000 and the TMR QCR pages; the PT2 corner treatment and any duct solver path (neither exists yet). DNS secondary-flow values were deliberately not printed.

RULING: CONCUR WITH ADDITIONS. The freeze may proceed only with limits a-d attached to P89a'' and P89b''.

Files: /home/user/transition-research/reports/turbmom_derivations.md (D89), /home/user/transition-research/reports/turbmom_ops/judge/D89_derivation_rev1.md, /home/user/transition-research/reports/turbmom_ops/constants/drafts/d89_principle_pt2q.json. Scratch checks: /tmp/claude-0/s/755704392552/scratchpad/cq.py and /tmp/claude-0/s/755704392552/scratchpad/cof.py.