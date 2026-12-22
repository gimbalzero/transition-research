JUDGE REPORT  mode=GATE rulings  item=B1D limits  commits=b043add1, 4e242ae1

This replaces my report headed 833d4072. **No verdict or number changes.** The new page supports ruling 2a. I read its diff and log but did not re-run its script.

**RULING 1: FROZEN, 14 rows.** My sentence was badly worded; the table was right. One-input flows are interpolated linearly in ln Re, so a test in plain Re checks an interpolation nobody makes. The annulus ratio has no natural variable, so both forms are tested there.

> "An interpolated difference counts only if the interpolation's error is smaller than the limit it would replace. The error is the largest of its printed uncertainty and, where the row source spans the same points, the error of the same interpolation on the row source's own values. It is tested in the variable the interpolation uses (ln Re for flows with one input); for the annulus radius ratio, in the ratio and in its logarithm."

**RULING 2: NOT YET.** No limit from 4e242ae1 enters.

**a. Stress route: allowed in principle, but not for these rows.**
- **Weighting is not the cause.** Inside the fixed window it moves the convex figures by 0.1 to 0.2 points. The window matters far more.
- **The figures show that the profiles do not balance, not that the friction is wrong.** The mismatch is one broad hump in the core, largest near y/H 0.35 (2.1 to 4.3% of the mean wall stress for R 3, 10, 20 and 40.5). At y/H 0.05 it is 0.4 to 0.9%. The same files close to about 0.6% at Re_b 40000.
- An extrapolation of a law the data break implies no wall value, so these rows take no limit from it. Their 1% is not confirmed either.
- **Cause unproven.** Averaging time fits the shape, but the source prints none for the profiles.
- Corenflos keeps its route: the source took the fixed-wall friction from this same stress profile.
- **`stress_route.md` item 3 is wrong for pipes.** The b/r term must be zero at the axis. Without it, N 4 gives -4.4%, and N 1 and N 2 about -1.3 and -1.2%, both above their limits.
- CH15A and CH3 depend on the method; CH3 stays at 2.34%.

**b. Rough pipe: neither a nor c as computed.** The farthest point grows with the number of points, and the text-recognition check passes errors as large as the -4.3% outliers. Check the scan first.

**c. Coleman, Kim & Moser: does not count.** Its Prandtl number is 2.8% away, outside "within 2% in every input". It is still evidence that 1% may be too tight for CH15A.

**d. Timing.** The amendment can go in now; these rows wait. I cannot promise that limits change only once. Later changes must be judged without model errors in view.

**COMBINED TABLE (all changes)**

| Row | Old | New | Reason |
|---|---|---|---|
| channel 934 | 0.50% | 0.94% | b, Bernardini |
| pipe 496 | 0.50% | 0.74% | b, El Khoury |
| pipe 1132 | 0.86% | 0.95% | b, Yao |
| pipe 1972 | 0.90% | 1.60% | b, Superpipe |
| pipe 3027 | 0.50% | 1.87% | b, Superpipe |
| pipe 6008 | 0.50% | 1.98% | b, Superpipe |
| pipe 12055 | 0.50% | 1.92% | b, Superpipe |
| Superpipe 4af | 2.20% | 2.88% | b, pipe DNS |
| Superpipe 8f | 2.20% | 3.11% | b, pipe DNS |
| Superpipe 11f | 3.18% | 3.96% | b, pipe DNS |
| annulus outer 0.111 | 1.00% | 4.97% | b, Wang |
| Cheng Re4000 | 0.50% | 0.81% | b, CPQS |
| Corenflos Poiseuille-type, fixed | 1.00% | 3.92% | c, stress |
| Corenflos Poiseuille-type, moving | 1.00% | 5.63% | c, stress |
| Corenflos Couette-type, both walls | 1.00% | not scored | set aside |

**Tallies, 106 rows:** a 4, partial 2, b 27, c 6, floor 67. Scored rows: 117.

**Add to SPEC section 13:** "Limits not confirmed: curved channel convex R 3, 10, 20 and 40.5 and rotating pipe N 4 (their profiles do not close the momentum balance; cause not established); supersonic CH15A (an independent simulation differs by 3.1%); rough pipe r/k 15, 30.6 and 60 (scatter of the source's own points)."

The other wording and the contradictions from my final gate stand. Do not claim that a full pass is possible.

NOT CHECKED: source papers, the Nikuradse scan, averaging times, effect on any model. No scores, run1 or F4 results opened. My fit-window, pipe and scatter figures are uncommitted scratch calculations. An empty temporary folder of mine remains: /tmp/tmp.f4jqy2Qe9l.


---

Earlier report, replaced by the one above (kept as given):

JUDGE REPORT  mode=GATE rulings  item=B1D limits  commits=b043add1, 833d4072

**RULING 1: FROZEN, 14 rows. My sentence was badly worded; the table was right.**
One-input flows are interpolated linearly in ln Re. A test in plain Re checks an interpolation nobody makes. The annulus ratio has no natural variable, so both forms are tested there. A scratch copy tested in ln Re only (annulus keeps both) gives the 14 rows and these limits.

Final sentence:
> "An interpolated difference counts only if the interpolation's error is smaller than the limit it would replace. The error is the largest of its printed uncertainty and, where the row source spans the same points, the error of the same interpolation on the row source's own values. It is tested in the variable the interpolation uses (ln Re for flows with one input); for the annulus radius ratio, in the ratio and in its logarithm."

**RULING 2: NOT YET. No limit from 833d4072 enters.**

**a. Stress route**
- Part c may use routes the targets script does not print, once they are fixed in writing and run on every row with profiles.
- The curved-channel stress law is right, and weighting is not the cause: it moves the result by 0.1 to 0.3 points in this window.
- **Your added question: these figures are about the profiles' balance, not the friction value.**
  - Total stress near the wall agrees with the tabulated friction: within 0.6% out to y/H 0.05 for convex R 10, 20 and 40.5, 1.5% for R 3, and 0.3% for rotating pipe N 4.
  - The mismatch grows in the core, to 2.5 to 6.5% (curved) and 3.7% (N 4).
  - At Re_b 87000 the four curved profiles miss the exact law by up to 1.6 to 3.6% inside the window; at 40000, by 0.1 to 0.2%. Extrapolating a law the data break implies no wall value.
  - Short averaging is likely but unproven.
- So these rows take no limit from it. Their 1% is not confirmed either.
- Corenflos keeps its route: the source took the fixed-wall friction from this stress profile, and its centred windows agree better (2.5 to 4.2%, 5.6 to 7.2%).
- **Error in `stress_route.md` item 3:** in a pipe the b/r term must be zero at the axis. With it removed, N 4 gives -4.4% instead of -3.3%, and N 1 and N 2 about -1.3 and -1.2%, both above their limits. The choice decides rows.
- CH15A (1.6%) and CH3 (3.8%) are steadier, but the misfit is not a straight line and the method matters (CH3: 2.3, 3.2 or 3.8%). CH3 stays at 2.34%.

**b. Rough pipe: neither a nor c as computed**
- The source states no such figure, and the farthest of 6 to 40 points grows with their number.
- The text-recognition check passes errors of 0.019 in log(100λ), the size of the -4.3% outliers. That value occurs four times at r/k 15.
- Twice the standard deviation would be 2.8, 1.7, 2.6, 1.2 and 1.2%. Check the scan first.

**c. Coleman, Kim & Moser: does not count**
- Prandtl number 0.70 against 0.72 is 2.8% apart, outside "within 2% in every input"; the viscosity law differs too.
- It is still real evidence that 1% may be too tight for CH15A.

**d. Timing**
The amendment can go in now; these rows wait. I cannot promise that limits change only once. Any later change must be judged without model errors in view.

**COMBINED TABLE (all changes)**

| Row | Old | New | Reason |
|---|---|---|---|
| channel 934 | 0.50% | 0.94% | b, Bernardini |
| pipe 496 | 0.50% | 0.74% | b, El Khoury |
| pipe 1132 | 0.86% | 0.95% | b, Yao |
| pipe 1972 | 0.90% | 1.60% | b, Superpipe |
| pipe 3027 | 0.50% | 1.87% | b, Superpipe |
| pipe 6008 | 0.50% | 1.98% | b, Superpipe |
| pipe 12055 | 0.50% | 1.92% | b, Superpipe |
| Superpipe 4af | 2.20% | 2.88% | b, pipe DNS |
| Superpipe 8f | 2.20% | 3.11% | b, pipe DNS |
| Superpipe 11f | 3.18% | 3.96% | b, pipe DNS |
| annulus outer 0.111 | 1.00% | 4.97% | b, Wang |
| Cheng Re4000 | 0.50% | 0.81% | b, CPQS |
| Corenflos Poiseuille-type, fixed | 1.00% | 3.92% | c, stress |
| Corenflos Poiseuille-type, moving | 1.00% | 5.63% | c, stress |
| Corenflos Couette-type, both walls | 1.00% | not scored | set aside |

**Tallies, 106 rows:** a 4, partial 2, b 27, c 6, floor 67. Scored rows: 117.

**Add to SPEC section 13:** "Limits not confirmed: curved channel convex R 3, 10, 20 and 40.5 and rotating pipe N 4 (their profiles do not close the momentum balance); supersonic CH15A (an independent simulation differs by 3.1%); rough pipe r/k 15, 30.6 and 60 (scatter of the source's own points)."

The other wording and the contradictions from my final gate stand. Do not claim that a full pass is possible.

NOT CHECKED: source papers, the Nikuradse scan, averaging times, effect on any model. No scores, run1 or F4 results opened. My window, near-wall and scatter figures are uncommitted scratch calculations. An empty temporary folder of mine remains: /tmp/tmp.f4jqy2Qe9l.
