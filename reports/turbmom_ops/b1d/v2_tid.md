# T-ID and T-ROT: which pressure constants does shear without rotation leave open, and can rotating shear set them?

**Status:** plan, 2026-12-23. [Gate](../judge/v2_tid_gate.md): **both stages GO WITH CONDITIONS;** its changes 1 to 11 are in, in its words. [Final ruling](../judge/v2_tid_gate_final.md) after the combined made-up check: **stage one GO;** its text changes A and B are in. All the data have been seen before, so this is blind to the outcome only.
Replaces T-ID on the [option page](version2_options.md), which was [NO GO](../judge/v2_options_gate.md). Code: `validation/turbmom_v2_tid_common.py`; runner, closed without a GO: [tid_run.py](screens/tid_run.py); made-up data: `validation/turbmom_v2_tid_madeup`, `turbmom_v2_trot_madeup`, `turbmom_v2_tid_rotation` (`.py` / `.log`).

> **OUTCOME OF STAGE ONE, 2026-12-23: MISFIT.** Run once at 0b6dd104, output unedited: [tid_stage1.txt](screens/tid_stage1.txt). [Audited](../judge/v2_tid_audit.md): UPHELD WITH LIMITS; section 10 is quoted only with its last paragraph. **The exception in SPEC section 9 may not be used, and T-ROT is not run.** Section 10.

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

The fit is repeated with 1/Re_λ² in the same place, scaled as (32/Re_λ)². If the two outcomes differ, the answer is UNDECIDED and the exception may not be used.

The constants are extrapolated in Re_λ by an assumed trend.

*Inputs not in the files:* Re_λ = 200 for both Tavoularis papers and HOM27; ν = 1.5e-5 for HOM20; P/ε = 1.56 for the algebra. HOM27 is run by a mapping: R = 2s/(1 - s), with s the curvature parameter and the shear reduced by 1 - s.

## 4. Fit and reading of stage one
- Least squares with the full covariance; bounds g1 0 to 10, g1\* 0 to 6, g3\* 0 to 4, g4 0 to 4, g5 0 to 2.67; four starts (SSG, LRR, two between).
- **Interval of a constant:** 95%, by profile: the others are refitted at each value until the misfit has risen by 3.84. Widened by √(χ²/dof) where that exceeds 1. Cut at the bounds. For OPEN, each width is also multiplied by √(χ²/dof) when that is below 1. The constant is open only if the narrowed width still reaches its yardstick.
- **Yardstick, from published models:** the difference between LRR and SSG. If the list can't tell those two apart in a constant, it leaves that constant open.

| | g1 | g1\* | g3\* | g4 | g5 |
|---|---|---|---|---|---|
| LRR; SSG | 3.60; 3.40 | 0; 1.80 | 0; 1.30 | 1.94; 1.25 | 1.16; 0.40 |
| difference | too small to judge by: **no verdict** | 1.80 | 1.30 | 0.69 | 0.76 |

| Outcome | When | Consequence |
|---|---|---|
| **OPEN** | χ²/dof at most 1.3, and at least one of g1\*, g3\*, g4, g5 has an interval as wide as its difference or wider | see the next lines |
| **FIXED** | χ²/dof at most 1.3, all four narrower | **the exception may not be used.** The law is then fitted on the list alone, and its answer under rotation is a prediction |
| **MISFIT** | χ²/dof above 1.3, or if the whole-list set raises the misfit of the runs whose S k/ε never exceeds 10, with the steady states, by more than 7.81 above their own best fit (95% for three numbers; limit set by the judge after made-up data) | one set can't follow the list's own shear flows. Nothing is shown to be open, so the exception may not be used |

**An OPEN counts only if,** along the interval of a constant that is open, the others refitted, the lower end of the window at P/ε 1.56 changes by at least 0.15, or b_12(R = −1/2)/b_12(0) at P/ε 1.56 changes by at least 0.15. Otherwise the outcome is OPEN, NOT COUNTED, and the exception may not be used. Limits set by the judge on 2026-12-23, after made-up widths were seen. (The changes are narrowed like the widths.)

No misfit was found. This does not show that one set holds at all shear numbers. In made-up data where the constants switch between LRR's and SSG's from slow to fast shear, the check missed 6 of 80 sets with both trend forms. With one law it raised a false alarm in 2 of 80. Smaller or other changes were not tested, and SSG's quadratic slow term is not seen at all. *(The judge's sentence, to stand beside every outcome other than MISFIT.)*

UNDECIDED always keeps the exception shut. If the two forms give FIXED and OPEN, NOT COUNTED, what may be said and done is as for OPEN, NOT COUNTED: the law may be fitted on the list alone, and the constant at its yardstick is named. If either form gives MISFIT, it is treated as MISFIT. If one gives OPEN, COUNTED and the other FIXED or OPEN, NOT COUNTED, the law may be fitted on the list alone, and the report says that the answer depends on the assumed trend.

What each outcome allows one to say: the table in section 4 of the [gate](../judge/v2_tid_gate.md).

**Printed beside, no verdict:** the fitted trend; width over yardstick for each constant; both ends of the rotation window; the pipe's share; l at P/ε 1 and 1.66, which answers to g1 against g1\*; the same fit with fixed offsets only, with shear numbers below 10 only, without the log layer, with half the time step, with the quadratic term. P1's lines L2 and L3 are dropped: they need a dissipation equation.

## 5. Can the rule return each answer? Yes, on made-up data
The complete rule, six sets per case. Times, start shear numbers and Reynolds numbers like the held sources; errors as in section 3 times f; ε/k off by 3% f.

| True law | FIXED | OPEN, not counted | OPEN, counted | MISFIT | UNDECIDED |
|---|---|---|---|---|---|
| f = 2: SSG (linear part) / LRR / between | 0 / 0 / 0 | 0 / 5 / 2 | 6 / 1 / 3 | 0 | 0 / 0 / 1 |
| f = 1 | 0 / 6 / 6 | 2 / 0 / 0 | **0** | 0 | 4 / 0 / 0 |
| f = 0.3 | 6 / 6 / 6 | 0 | 0 | 0 | 0 |
| f = 1, errors told twice too large | 0 / 6 / 6 | 3 / 0 / 0 | 0 | 0 | 3 / 0 / 0 |
| f = 1, trend 0.10, -0.06, -0.01 | 0 / 6 / 6 | 2 / 0 / 0 | 0 | 0 | 4 / 0 / 0 |
| SSG with its quadratic term | 0 | 2 | 0 | 0 | 4 |
| LRR, but SSG in the fast runs | 0 | 0 | 0 | 4 | 2 |
| SSG, but LRR in the fast runs | 0 | 0 | 0 | 5 | 1 |

- The true value lies inside its interval in 90 to 97% of the cases at the right error size. The fitted trend comes back within 0.005 of the one put in (median).
- **Two laws, one for slow and one for fast shear:** no FIXED and no counted OPEN in the twelve sets run through the complete rule. *This differed from the gate's report, so stage one waited for the final ruling.* The judge had found penalties of 8.2 to 18.6 on the slow runs for two laws, all above 7.81. Here they run from 5.0 to 22.2 and three of twelve sets stay below. With 40 sets per case (`turbmom_v2_tid_penalty.log`) two laws give MISFIT with both forms of the trend in 71 of 80, and in neither in 6 of 80; one law gives MISFIT in 2 of 80. So the check works, but about one time in thirteen it misses.
- *UNDECIDED at f = 1* is g4 sitting at its yardstick: open with one form of the trend, fixed with the other. Both forbid the exception.
- **Weak points:**
  1. *The answer turns on the size of the errors within a factor of two,* and they are chosen. That is why width over yardstick is printed.
  2. *At f = 1 "open" comes from g4 alone.* It then doesn't count, by the rule in section 4.
  3. *A law with SSG's quadratic term passes as linear.* So a good fit doesn't show that the linear form is right.
- **This corrects my own claim** that the list hardly fixes these constants. I had looked at steady states only. With the approach and the fast runs the weak direction mostly goes, with the errors chosen here.
- *What I changed after seeing made-up results, before the gate:* the drifting part of the error was added, because the judge asked for correlated times; a second verdict with fixed offsets was tried and dropped, because it returned "depends" every time; the χ² limit went from 1.5 to 1.3.

## 6. Stage two, T-ROT: frozen now, run only after an OPEN that counts, and its audit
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
3. the rms error at any one rate, **after the fitted Reynolds-number trend is taken out**, above 0.043, twice the scatter between papers;
4. All five are refitted together. Of g1\*, g3\*, g4 and g5, those not named must stay inside their stage-one 95% intervals; if one leaves, no single set fits. g1 has no yardstick and is not bound by this line; rule 2 limits it with the others. If it leaves its interval, that is reported. *(This loosens the earlier rule, which bound g1 too; ruled before any real number of T-ROT.)*

"Named" means the constants that count in stage one, with both forms of the trend. If no constant counts with both, stage two is not run. An open constant that does not count is bound by rule 4 like the others.

- **It fits** only if none holds with the middle **and** with both ends of ε/k. If they disagree, the answer is "undecided", and the exception may not be used.
- **It must also have fixed what was open:** the named constants' intervals in the joint fit must be narrower than the yardstick. If not, the exception has bought nothing and is not used.
- If no single set fits: the coordinator's stop, the class-limit report. No constant is added.
- **Beside it, as tests, never fitted:** HOM12 (b, c, d), HOM14, HOM27, for this set, SSG's linear part and LRR. A linear law can't feel HOM12's rotation at all (exact).
- *Made-up check with the final verdict and the final ruling's changes C and D* (`turbmom_v2_trot_madeup.log`): one law everywhere fits in 24 of 24, with and without the trend. Different laws with and without rotation: "no single set" in 24 of 24. g1 left its stage-one interval in 6 of the 48 sets and is reported there.
- *In that check,* where no constant counts the widest one stands in as "named"; the real runner stops instead.
- **T-ROT is closed for now:** stage one ended in MISFIT (section 10). The code is kept ready, not run.

## 7. My predictions, written before either run
| | Odds | Why |
|---|---|---|
| T-ID: MISFIT | 50% | constant coefficients over shear numbers 0.6 to 18; the fast runs behave more like linear theory |
| T-ID: OPEN | 30% | most likely through g4 |
| T-ID: FIXED | 20% | |
| **T-ROT, if run: no single set fits** | **80%** | the rotation test's check 3: no fixed set of the published rapid term fits all five rates; the misses are largest in the decaying cases. I expect rule 3 to fail at R = +1/2 and -3/2 first |

## 8. Limits
- One paper supplies all rotating data: read from figures, Re_λ 32 at the start, S k/ε 7 to 32, faster than most of our flows. Five rates of one paper are treated as separate papers.
- Nothing here tests walls, transport, the dissipation equation or friction.
- A fit that works is a calibration. The rotating and curved rows are then a transfer, labelled as SPEC asks.
- **For the register, when run:** T-ID 6 (fits that use the channel's log layer); T-ROT 4 rates × 3 values of ε/k = 12, and the tests 5 flows × 3 sets = 15. Made-up data count nothing.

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
| 10 gate | [given](../judge/v2_tid_gate.md), with changes 1 to 11 |

## 10. Outcome of stage one
**One set of this linear form can't follow the list's own shear flows within the stated errors.** (The gate's wording.)

| | trend 1/Re_λ | trend 1/Re_λ² | limit |
|---|---|---|---|
| χ²/dof, 207 numbers | 1.54 | 1.61 | 1.3 |
| penalty on the slow runs | 24.7 | 20.6 | 7.81 |
| outcome | MISFIT | MISFIT | |

- Both criteria fail, with both forms of the trend. Halving the time step changes nothing; four starts agree.
- *Printed beside, without a verdict, and not to be used as a fit:* the slow runs with the steady states alone reach 1.05. Without the log layer the misfit stays (1.54). With the quadratic slow term free it stays (1.54). With fixed offsets only it is 3.11.
- **It may not be said** that a class of laws is dead, or that any constant is open or fixed: a misfit gives no reading of the intervals.
- **It may not be done:** dropping the fast runs now and fitting again. The assumption that broke has to be named first, in a judged derivation.
- *Not known:* what broke. The fast runs differ from the slow ones in shear number, but also in paper and Reynolds number, and ε/k as measured lumps uneven dissipation into the pressure term.
- *False alarms:* on made-up data one law gave MISFIT in 2 of 80 sets.
- My odds beforehand: MISFIT 50%, OPEN 30%, FIXED 20%.

**Limits from the [audit](../judge/v2_tid_audit.md), added by the coordinator, 2026-12-23.** The headline holds only with these:
- An independent script gives the same numbers, and the shear number is S k/ε throughout. "Stated errors" means the errors *chosen on this page*: no source states one for b. χ² alone is marginal (all errors 1.1 times larger pass it); the penalty carries the verdict (1.6 to 1.8 times).
- Assumed throughout: five constants inside bounds, ε/k prescribed, a 1/Re_λ or 1/Re_λ² trend, histories from S t 0.
- **One paper carries much of it.** Without HOM25 the result sits on both limits. The two fast papers disagree with each other: b_11 at S t 12 is 0.48 and 0.33.
- **So do the first shear times.** Scored from S t 4.5 on, it passes with 1/Re_λ and fails with 1/Re_λ².
- Two input faults, neither changes the verdict: Rogers & Moin's ε/k between S t 0 and 2 is an interpolation 10 to 31% short in the energy balance, and HOM24's Re_λ formula lacks a velocity factor (48.8, not 34.1, at S t 12).
- Refuted by this: no class of laws, not SSG, LRR or SSG/LRR-ω. Shear number isn't shown to be the cause. These leave-out numbers are diagnosis and may not choose the data of a new fit.
