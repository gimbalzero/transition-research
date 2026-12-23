# T-ID and T-ROT: which pressure constants does shear without rotation leave open, and can rotating shear set them?

**Status:** plan, 2026-12-23, for a judge's gate. **Neither stage has been run on real data.** The code refuses to without a judge report. All the data have been seen before, so this is blind to the outcome only.
Replaces T-ID on the [option page](version2_options.md), which was [NO GO](../judge/v2_options_gate.md). Code: `validation/turbmom_v2_tid.py`; made-up data: `validation/turbmom_v2_tid_madeup.py` / `.log`.

**Purpose.** SPEC section 9 (second exception) lets a stress-transport version calibrate on rotating shear only if the list without rotation leaves a *named constant* open. T-ID decides that. **No outcome says anything about a class of laws being dead.**

## 1. The law
    -(g1 ε + g1* P) b + k [(0.8 - g3* |b|) S + g4 (bS + Sb)' + g5 (bWᵀ + Wbᵀ)],    ' = without trace

**The quadratic slow term (SSG's C2) is out,** decided before any number:
- the evidence that isolates it is relaxation without shear, and none is on the list;
- a sixth constant can only leave more open, so it would make the exception easier to use. Leaving it out is the strict choice.
- *Price:* every reading holds for the linear slow term only. The fit is repeated with the term free, without a verdict.

## 2. The data of stage one: everything held on the list
| Source | Used as | S k/ε |
|---|---|---|
| Rogers & Moin u, w, x | history from isotropy, S t 0 to 16 | 1.2 to 6.3 |
| HOM24 (Sarkar) | history from isotropy, 0 to 12. **Missed on the option page** | 2.0 to 5.8 |
| HOM25 (Lee, Kim & Moin) | history from isotropy, 0 to 16 | 14 to 18 |
| Brethouwer, R = 0, A and B | history from isotropy, 0 to 8 and 12 | 12 to 18 |
| HOM20 (Leuchter) | history from its measured start, 0 to 2.25 | 0.6 to 2.6 |
| Tavoularis & Corrsin; Tavoularis & Karnik A, G | steady state | - |
| channel at Re_τ 5200, y⁺ 200 to y/h 0.15 | steady state at its own P/ε (1.07) | - |

- **Why all of them, the fast runs included:** more data can only narrow the intervals, and "fixed" keeps the exception shut. Leaving a source out would lean towards "open".
- **The log layer enters as if the wall did nothing to the pressure.** That gives the list more power than it has: again the strict side. The fit is repeated without it, no verdict.
- *Left out:* the split of Brethouwer's pressure into rapid and slow. Which part holds g1\* P is a convention.
- ε/k is measured, interpolated in its logarithm (monotone cubic). No dissipation equation, so no Cε. At these Reynolds numbers uneven dissipation is lumped into the pressure term.

## 3. Errors
No source states an uncertainty of b. These are choices, fixed now, for b_11, b_22, b_12. All but the station error grow from zero at the start as 1 - exp(-S t/3).

| Part | Size | From |
|---|---|---|
| between papers | 0.026, 0.025, 0.010 | scatter of four papers at late times (P1's page) |
| ... of which | half a fixed offset, half drifting within a run over 4 shear times | a choice: allows for correlated times |
| between runs of one paper | 0.010 | Brethouwer's A against B, at most about 0.02 |
| station | 0.010; HOM20 0.030 | reading and sampling; HOM20's visible scatter |
| **Reynolds number** | a trend in 1/Re_λ, **fitted,** one number per component | Rogers & Moin's three runs separate steadily with it. So it is not counted as scatter |

The constants then belong to high Reynolds number.

## 4. Fit and reading of stage one
- Least squares with the full covariance; bounds g1 0 to 10, g1\* 0 to 6, g3\* 0 to 4, g4 0 to 4, g5 0 to 2.67; four starts (SSG, LRR, two between).
- **Interval of a constant:** 95%, by profile: the others are refitted at each value until the misfit has risen by 3.84. Widened by √(χ²/dof) where that exceeds 1. Cut at the bounds.
- **Yardstick, from published models:** the difference between LRR and SSG. If the list can't tell those two apart in a constant, it leaves that constant open.

| | g1 | g1\* | g3\* | g4 | g5 |
|---|---|---|---|---|---|
| LRR; SSG | 3.60; 3.40 | 0; 1.80 | 0; 1.30 | 1.94; 1.25 | 1.16; 0.40 |
| difference | too small to judge by: **no verdict** | 1.80 | 1.30 | 0.69 | 0.76 |

| Outcome | When | Consequence |
|---|---|---|
| **OPEN** | χ²/dof at most 1.3, and at least one of g1\*, g3\*, g4, g5 has an interval as wide as its difference or wider | the exception may be used, **for the constants named** |
| **FIXED** | χ²/dof at most 1.3, all four narrower | **the exception may not be used.** The law is then fitted on the list alone, and its answer under rotation is a prediction |
| **MISFIT** | χ²/dof above 1.3 | one set can't follow the list's own shear flows. Nothing is shown to be open, so the exception may not be used |

**Printed beside, no verdict:** width over yardstick for each constant; both ends of the rotation window; the pipe's share; l at P/ε 1 and 1.66, which answers to g1 against g1\*; the same fit with fixed offsets only, with shear numbers below 10 only, without the log layer, with half the time step, with the quadratic term. P1's lines L2 and L3 are dropped: they need a dissipation equation.

## 5. Can the rule return each answer? Yes, on made-up data
Six sets per case; times, start shear numbers and Reynolds numbers like the held sources; errors as in section 3 times f; ε/k off by 3% f.

| True law | f = 2 | f = 1 | f = 0.3 |
|---|---|---|---|
| SSG, linear part | OPEN 6 | OPEN 6 | FIXED 6 |
| LRR | OPEN 6 | FIXED 6 | FIXED 6 |
| between them | OPEN 6 | FIXED 6 | FIXED 6 |
| LRR, but SSG in the fast runs | - | OPEN 6 | - |
| SSG, but LRR in the fast runs | - | OPEN 2, FIXED 3, MISFIT 1 | - |

- The true value lies inside its interval in 94% of the cases. Four starts agree.
- **Weak points, for the judge:**
  1. *The answer turns on the size of the errors within a factor of two,* and they are chosen. That is why width over yardstick is printed.
  2. *At f = 1 "open" comes from g4 alone or nearly.* In the audit of the rotation test, moving that constant alone hardly changed the channel. **An OPEN that names only g4 is a poor reason to use the exception;** the coordinator should decide beforehand whether it counts.
  3. *MISFIT is hard to reach.* A law with SSG's quadratic term passes as linear, and then the true value is inside its interval less often (83% at f = 1, 33% at 0.3). So a good fit doesn't show that the linear form is right.
- **This corrects my own claim** that the list hardly fixes these constants. I had looked at steady states only. With the approach and the fast runs the weak direction mostly goes.
- *What I changed after seeing made-up results:* the drifting part of the error was added, because the judge asked for correlated times; a second verdict with fixed offsets was tried and dropped, because it returned "depends" every time; the χ² limit went from 1.5 to 1.3.

## 6. Stage two, T-ROT: frozen now, run only after OPEN
**Question:** does one set fit plain shear and rotating shear together?

| Choice | Fixed |
|---|---|
| Data | all of stage one, plus Brethouwer R = -1/2, -1, -3/2, +1/2, series A and B, b_11, b_22, b_12 at **every** printed time |
| ε/k | from the file. It gives a range (energy balance) for most runs: the geometric middle decides, and both ends are run too |
| Errors | as section 3; each rotation rate counts as a paper of its own, A and B share its offset |
| Constants | the same five. All act without rotation. **No term or constant that vanishes without rotation** |
| Bounds, starts, optimiser | as section 4 |

**"No single set fits" if any of these holds:**
1. χ²/dof of the joint fit above 1.3;
2. the joint set makes the stage-one misfit worse by more than 11.07 (95% for five constants; scaled as above). So rotation may only choose among sets that plain shear allows;
3. the rms error at any one rate above 0.043, twice the scatter between papers.

- **It fits** only if none holds with the middle **and** with both ends of ε/k. If they disagree, the answer is "undecided", and the exception may not be used.
- **It must also have fixed what was open:** the named constants' intervals in the joint fit must be narrower than the yardstick. If not, the exception has bought nothing and is not used.
- If no single set fits: the coordinator's stop, the class-limit report. No constant is added.
- **Beside it, as tests, never fitted:** HOM12 (b, c, d), HOM14, HOM27, for this set, SSG's linear part and LRR. A linear law can't feel HOM12's rotation at all (exact).
- *Made-up check:* one law everywhere: fits in 12 of 12. Different laws with and without rotation: "no single set" in 12 of 12.

## 7. My predictions, written before either run
| | Odds | Why |
|---|---|---|
| T-ID: MISFIT | 50% | constant coefficients over shear numbers 0.6 to 18; the fast runs behave more like linear theory |
| T-ID: OPEN | 30% | most likely through g4 |
| T-ID: FIXED | 20% | |
| **T-ROT, if run: no single set fits** | **80%** | the rotation test's check 3: no fixed set of the published rapid term fits all five rates; the misses are largest in the decaying cases. I expect rule 3 to fail at R = +1/2 and -3/2 first |

## 8. Limits
- One paper supplies all rotating data: read from figures, Re_λ 32 at the start, S k/ε 7 to 24, faster than most of our flows.
- Nothing here tests walls, transport, the dissipation equation or friction.
- A fit that works is a calibration. The rotating and curved rows are then a transfer, labelled as SPEC asks.
- **For the register, when run:** T-ID 5 (fits that use the channel's log layer); T-ROT 4 rates × 3 values of ε/k = 12, and the tests 5 flows × 3 sets = 15. Made-up data count nothing.

## 9. The judge's ten changes
| # | Where |
|---|---|
| 1 data statement; HOM20, HOM24, HOM25, R = 0 | section 2: all in |
| 2 one error per component; Reynolds trend apart | section 3 |
| 3 a confidence rule with correlated times; both answers on made-up data | sections 3 to 5 |
| 4 log layer | in, at full strength |
| 5 upper end; a measure for g1\* | the verdict is on the constants themselves; both printed |
| 6 forks | sections 2 to 4 |
| 7 L2, L3 | dropped |
| 8 scope | section 1; no outcome reads "dead" |
| 9 source of the limits | LRR against SSG |
| 10 gate | asked for now |
