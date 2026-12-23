JUDGE REPORT  mode=AUDIT  item=v2/P1 p1_result.md  commit=0e0773fc

**VERDICT: UPHELD WITH LIMITS.** The five verdicts and the stop follow from the frozen lines and reproduce, also in an independent code. The section "Which assumption broke" and the lesson drawn for a successor are **NOT UPHELD**: my probes contradict both.

"Probe" below means a calculation I made after the result with my own code. Probes are screen-grade, not committed, and not proposals.

## FINDINGS

**1. The lesson from L8 has the wrong sign (decides, for the attribution).** The page says a law "needs a scrambling of the velocities that acts under *mean* rotation". I added exactly that to the model, in proportion to the mean rotation, with the published n·f·n factor and without it. The effect of rotation grows at every strength. Limits are 0.5 to 2 times the measured value.

| 'even' start | b - a | d - c |
|---|---|---|
| measured | +0.037 | +0.039 |
| model as run | +0.253 | +0.268 |
| + scrambling by mean rotation, weakest to strongest tried | +0.256 to +0.344 | +0.270 to +0.366 |
| + scrambling by eps/k, blind to rotation, 1x / 4x | +0.134 / +0.032 | +0.161 / +0.054 |

- Scrambling pushes uu/q² in the rotating ducts further up, away from the data.
- The eps/k variant narrows the difference by lifting the ducts *without* rotation. At 4x they overshoot (0.35 against 0.17 and 0.20 measured), so it is no repair either.

**2. A third to a half of the L8 miss is in the ducts that do not rotate (decides, for the attribution).** Exit uu/q²:

| Duct | measured | model, two starts | miss |
|---|---|---|---|
| a, no rotation | 0.167 | 0.098, 0.084 | 0.07 to 0.08 low |
| c, no rotation | 0.203 | 0.089, 0.074 | 0.11 to 0.13 low |
| b, rotating | 0.204 | 0.338, 0.337 | 0.13 high |
| d, rotating | 0.242 | 0.349, 0.342 | 0.10 to 0.11 high |

- Share of the excess from a: 34 to 39 %. From c: 52 to 56 %.
- "So the excess is the effect of rotation" does not follow. The rotation-off control only shows that the *inputs* of the ducts matter little.
- The page reports the poor rms of a and c, but does not connect it to L8.
- C3 is also exactly zero in plain contraction, so its absence is not special to rotation.

**3. "Follows the exact linear response too closely" is contradicted (limits).** In b and d linear theory gives 0.21 to 0.30 and the full model 0.34 to 0.35. The nonlinear part moves the state *away* from linear theory and further from the data. The page's own "worse than linear theory" says the same.

**4. L2: "C1 or C4" is not shown, and C2 is left out (decides, for the attribution).** My probes at R = -1:

| Case | k(14)/k(0) | at S t 14 | -b_12 at S t 14 |
|---|---|---|---|
| measured | 4.40 | rising | 0.066 |
| linear theory | 7.1 | rising | 0.035 |
| fitted set | 2.43 | falling | 0.027 |
| C2 off (rho = 0), C1 and C4 on | 2.90 | **rising, would pass** | 0.042 |
| C2 and C3 off | 2.85 | **rising, would pass** | 0.040 |

- C1 with C4 does not lower the stress below linear theory. The extra turning of the directions (C2) does, and it decides the letter of the line.
- Most of the missing stress (0.031 of 0.039) is already missing in linear theory. So the nonlinear part has to *add* stress, not only lose less.
- "Not the dissipation equation" **is supported** for this line: held eps/k gives 2.58, and 2.46 with series B alone.

**5. L2's failure is one of size; its "falling" is thin (limits).**
- k(14)/k(13) is 0.991. The peak lies at S t 12 to 13. The sign is numerically firm.
- I scanned rho 0.5 to 3.5 and kap 0 to 50 with Cs as frozen. Sets with rho up to about 1.5, or kap 50, pass L2 but fail L1. No scanned set passed both.
- With Cs at the edge of the measured P/eps (1.84), one set passes both (rho 2.25, kap 14, k(14)/k(13) = 1.0025).
- In the whole scan k(14)/k(0) stays between 2.2 and 2.9, against 4.40. **That shortfall is the robust result.** It lies inside the line's band.

**6. L7 is a FAIL by the rule, but not distinguishable in substance (limits).**
- "Both starts pass" was already in the first version (1943ef6f), before any code. The verdict is earned by the rule.
- The miss is 0.0022. The two starts differ by 0.011, and the data state no uncertainty.
- It depends on the constants: rho 3.5, kap 25 also passes L1 and gives 0.0557 and 0.0479, both inside. So "The failure doesn't come from our fit" is not true of L7.
- Both starts beat the published stress model (0.0661). The page does not say so in words.

**7. L8's failure is firm (supports the verdict).** None of these comes near the limits of 0.074 and 0.078; the smallest value was +0.205:
- rho 0.5 to 20, kap 0 to 500;
- C1 at 0.3 and 3 times its strength;
- eps at 0.5 to 4 times its value;
- six further starts with other direction distributions.

So L8 is a failure of the closures C1 to C4 **together**, not of the constants or of the starts I tried. It is not shown to be the form of C3 alone. That C3 is exactly zero there is right by symmetry.

**8. "Checked: no change for kap 0, 14 or 500" has no committed output (minor).** I found none in the P1 text files. I confirm the content.

**9. Process (minor; no verdict touched).**
- *The 15 changes:* 14 are in. In number 9 the gate asked for the constants registry to be committed before the fit. It first appears with the fitted values (111679f0), and the page dropped the word. The constants were still committed before the reported run.
- *Lines, limits, objective:* unchanged from 92cd8313 to the result.
- *Overflowed first fit:* harmless. My code keeps the constraint by construction and gives the same numbers.
- *Interruption and smaller pipe sets:* the code diff touches job order and pipe sets only. "Before any value was looked at" cannot be verified.
- *P/eps check:* its miss is disclosed. The fitted set has the same lag (1.622 against 1.661). Raising Cs to P/eps 1.84 leaves L1 passed and L2 failed for the fitted rho and kap.

## REPRODUCTION
- **Fit:** replayed; constants file identical.
- **Run:** every line of the output outside the pipe table is identical, both sets. For the pipe, the fitted set's working values match in all ten cases and the finer values in nine. I stopped the rest for time.
- **Independent code:** own formulation (2x2 stress in a frame carried with each direction, inertial axes, one even lattice, no joined sets).

| Line | mine | page |
|---|---|---|
| L1 b_11, b_22, b_33, b_12 | 0.202, -0.149, -0.053, -0.157 | the same |
| L2 k(14), k(13) | 2.43, 2.45 | the same |
| L3 | 0.82, 0.51 | the same |
| L7 | 0.0617, 0.0506 | the same |
| L8 | +0.240, +0.253, +0.260, +0.268 | +0.240, +0.253, +0.258, +0.268 |

- **Convergence:** from 2000 to 10000 directions and steps 0.1 to 0.03, L7 and L8 change by less than 0.0002. L2 is unchanged to 0.01.

## THE SIX QUESTIONS
1. **Process:** in order. None of the four declared events touches a verdict.
2. **Reproduction:** yes, including independently.
3. **Earned?** All three by the rule. L8: the closures together. L2: size robust over the constants scanned, "falling" depends on the set. L7: starts and constants.
4. **Attribution:** neither is shown.
   - *L8:* smallest test is to add scrambling by mean rotation and look at the sign. Done; it refutes the lesson.
   - *L2:* smallest test is to switch C2 off. Done; the line flips. Separating C1 from C4 needs a run that changes the r d r factor and keeps the loss equal to eps. I did not manage that.
5. **No-verdict lines:** nothing about the pipe. At most: "at N = 1 this homogeneous model state has a rapid share of 0.86, above the 0.655 ceiling derived for stress-linear models at N = 1". Do not apply 0.655 to other N. N = 2 and 4 are not settled. The u_theta u_z ratio supports no conclusion.
6. **Closed and open:** see below.

## WHAT THE RESULT MAY CLAIM
- "The published IPRM closures, with one set fitted on plain shear, meet plain shear and the two decaying rates. They fail the lines at R = -1, HOM14 (one of two starts) and HOM12. P1 stops."
- "The published constants fail the same three lines."
- "In HOM12 the model's effect of rotation is six to seven times the measured one, for every constant and start tried." The last part rests on my uncommitted probes.
- "At R = -1 the model makes too little shear stress; the dissipation equation is not the cause."

**Closed:** this constant set with these closures, as version 2's carrier.
**Open:** other closures that carry direction; direction-carrying models as a class; the pipe; friction; survival at R = -1. Stress-only models were not tested here. Condition 8 stands as before.

## WHAT IT MAY NOT CLAIM
- "The form of C3 broke", or "a direction-carrying law needs scrambling under mean rotation".
- "The excess is the effect of rotation."
- "Points to C1 or C4", or "one rate can't mend both", as findings.
- "The failure doesn't come from our fit", for L7.
- "Direction-carrying models fail", "the IPRM fails in the pipe", or "refuted for all constants".
- "Blind", "derived" or "independent", for the test itself.

## NOT CHECKED
- The remaining pipe jobs: linear theory, part of the published set, one finer case. No independent pipe code.
- `tools/verify_logs.py`: I ran the scripts directly in a copy.
- The published stress model's column, beyond the replay.
- The CTR briefs again; duct wall effects; the measurement uncertainty of HOM12 and HOM14, for which none is stated.
- The effect of eps errors in HOM14.

My worktree, scratch directory and processes are removed. Nothing was committed or pushed, and no closed file was opened.
