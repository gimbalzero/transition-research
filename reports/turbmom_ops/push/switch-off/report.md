# Switching off one class of swirl interactions at a time: report (Calliope, 27 December 2026)

## The answer in five lines
1. **No class comes first.** The plan's question, which class sets the shape of the mean flow near the wall, isn't answered: five of seven classes end at "can't tell" on two grids.
2. **SS (streaks and rolls among themselves) shapes U' between y+ 5 and 100 in this box**, on both grids. In a box twice as long the same class is "small here", so the word holds **for this box** only.
3. **like_fine (neighbouring bands, one wave under 35 wall units) is small here**, on both grids. That doesn't make it unimportant.
4. **In strength X, exchange and carrying between streaks and waves have opposite signs** on both grids, for weights between 0.7 and 1.3 (no word; the pairing was noticed after reading). No run weakened both. If responses added up, their
   strengths would largely cancel: +0.13 [0.00, 0.25] on A, +0.18 [0.00, 0.35] on B would be left. This doesn't carry over to removal.
5. **For idea teams:** this test gives no order in which to work, no form to prefer and no class to leave out. Judged: upheld with limits (Ferdinand, `judge/push_switch_off_audit.md`; C1 to C5 entered 27 December).

*Beside every result:* in the flow in this box (565 x 339 wall units, Re_tau 150). Long motions are held by the box, and swirls near its wall may be weaker or stronger than in a larger box; how much isn't measured. Whether the response is
the same in a larger box isn't known.

## What was done
Exact equations, fixed force, own program ([checks](check_program.log)). One class of trios at a time gets the weight 0.7 or 1.3; energy stays exact for every weight. The stress is nearly pinned by the force, so all news is in the mean
shear U'. The response of a class, G = d ln U'/d ln(weight), is split into X times the response S to *all* classes together (a change of strength) and the rest Q (a change of shape). Lines, words and order were frozen before the runs:
[plan](plan.md), judged by Evadne ([E1 to E5](gate.md)). Two grids, A (0..15 x ±17 waves, 73 heights) and B (0..23 x ±23, 97), other seeds. All 34 marked runs lived; none is off balance by more than 0.009 (limit 0.03).

| Class | Trio, and who carries | A: strength X | A: shape Q | B: strength X | B: shape Q | Word, both grids |
|---|---|---|---|---|---|---|
| **SS** | three streaks/rolls | +0.11 [+0.03, +0.20] | 0.29 [0.21, 0.36] | -0.03 [-0.12, +0.07] | 0.28 [0.20, 0.35] | **shapes, for this box** |
| SWx | streak + two waves, a wave carries (exchange) | +0.76 [+0.64, +0.87] | 0.20 [0, 0.34] | +0.79 [+0.65, +0.93] | 0.31 [0, 0.54] | can't tell |
| SWc | the same, the streak carries | -0.63 [-0.72, -0.53] | 0 [0, 0.18] | -0.61 [-0.75, -0.48] | 0 [0, 0.13] | can't tell |
| like_long | three waves, neighbouring bands, none under 35 | +0.53 [+0.44, +0.63] | 0.14 [0, 0.27] | +0.43 [+0.35, +0.52] | 0.14 [0, 0.25] | can't tell |
| **like_fine** | the same, one under 35 | 0 [-0.09, +0.08] | 0 [0, 0.13] | -0.01 [-0.08, +0.07] | 0 [0, 0.08] | **small here** |
| far_x | bands two or more apart, a short one carries | +0.06 [-0.04, +0.17] | 0.06 [0, 0.15] | -0.06 [-0.14, +0.04] | 0 [0, 0.13] | can't tell |
| far_c | the same, the longest carries | +0.02 [-0.06, +0.09] | 0.03 [0, 0.12] | +0.11 [+0.04, +0.17] | 0.10 [0, 0.17] | can't tell |

95% intervals; the line is 0.15. Log: [both grids](read_switch_AB.log). SS has more shape than SWc, like_fine, far_x and far_c on both grids, but not surely more than SWx or like_long, so it isn't "first".
- **What SS does here:** more weight raises U' at y+ 22 to 37 by 0.32 [0.24, 0.40] at y+ 22 and 0.39 [0.30, 0.49] at y+ 37 on A, 0.30 [0.24, 0.38] and 0.27 [0.17, 0.38] on B, per unit of ln(weight). With SS taken out (grid A, not a true flow) U' at y+ 22 is lower by 0.28 [0.24, 0.32] in ln.
- **"Can't tell" is mostly a matter of error bars on shape.** For SWx, SWc and like_long the strength X is far from 0 on both grids, with the same sign. The line for a word was on shape, and 80 time units don't settle it.
- **Adding up:** the seven responses minus S have R 0 [0, 0.42] on A and 0.36 [0, 0.63] on B. The plan's line for "not additive" isn't crossed, but on B the sum falls short in strength by 0.37 [0.13, 0.63]. No shares are quoted. So additivity isn't shown.

## What else could give the same picture
| Rival | What the controls say |
|---|---|
| The box ("kx = 0" is all that is longer than 565) | **It does for SS:** R 0.04 [0, 0.08] in the box twice as long, against 0.31 on A. Why isn't known. One possible reason, not tested: motions between one and two box lengths leave the class. The undisturbed flow differs too. SWx keeps its word ("can't tell"). The undisturbed U' at y+ 37 is itself 15% [11, 21] higher in the longer box |
| Where I drew the bands | edges 1.5 times longer: like_long and far_x keep their word ("can't tell"), so little is learnt |
| Broken carrying | carrying and exchange were weighted apart; SWc has no word on shape. A weight on carrying breaks the common carrying of swirls, which no true flow does |
| Strength mistaken for shape | X against Q, above |
| The program or the grid | base U+ differs by at most 1.8% between the grids (limit 2%) and by at most 1.7% from Bertrand's large box, another program, at y+ 30 to 60 (3% expected; [log](base_check.log)). Theirs: "A: not converged, not settled; near-wall values open (M3 fail and M4 undecided at y+ 5)" |
| Correlated blocks | r = 0.03 (A), 0 (B). At r = 0.4, put in by hand, SS would lose its word on B ([side checks](side_checks.log)) |

## Removals (grid A only; ln of U' without the class over U' of the base; not a true flow, no word, no ranking)
| y+ | 14 | 22 | 37 | 61 | 100 |
|---|---|---|---|---|---|
| SS | -0.14 ± 0.02 | -0.28 ± 0.04 | -0.09 ± 0.06 | +0.12 ± 0.05 | +0.10 ± 0.06 |
| SWc | -0.12 ± 0.02 | +0.05 ± 0.04 | +0.38 ± 0.05 | +0.47 ± 0.04 | +0.36 ± 0.06 |
| like_long | +0.02 ± 0.03 | +0.02 ± 0.06 | -0.03 ± 0.09 | -0.32 ± 0.12 | -0.54 ± 0.08 |
| all wave-only trios (restricted model, published before) | +0.02 ± 0.04 | +0.03 ± 0.10 | -0.04 ± 0.15 | -0.37 ± 0.10 | -0.61 ± 0.17 |

The other five, and all heights: [curves](removals.log). The drain row (finest band held at zero, like_fine out, far_x out) stands there side by side, without a word.
**SWx out:** the planned run blew up after 12 units. The weighted equations can't run to infinity, so the program lost them. It lived with half the step and 97 heights together ([log](blowup.log)). Its long run is off balance by 0.043 (limit 0.03), so
it isn't steady: its curve is in the log, marked, and isn't quoted here. The blow-up says nothing on how large the effect is.

## Energy
All 34 marked runs, each carried on for 10 time units from its last field, lose at most 0.23% in total and 0.27% in the worst unit on A, 0.12% and 0.17% on B (line 1%; [log](energy_marked.log)). No word needs a mark.
The nine removals that lived and all nine controls: within 0.3% ([removals](blowup.log), [controls](energy_controls.log)). True flow, for comparison: 0.14%.

## Always to be said with these results
- Each word is for a whole class. The number of trios in it isn't divided out. The line 0.15 is a choice made before the runs.
- like_long and like_fine contain carrying as well as exchange, and like_long waves up to 8 times as long as others. Q is what isn't proportional to S. The finest band holds more waves on B than on A. The split belongs to the form (u.grad)u; another form shares carrying and exchange out differently.
- A response isn't a cause. Nothing here speaks on the log slope, on higher speeds, on shares of the stress, on what an equation must have or may leave out, or on which form is better. No number from here enters, sets, checks or chooses an equation.

## What went differently from the plan
- Grid B took about 17 h, not 14. The 19 controls and removals ran on a second machine (Ludovic; [page](second_machine.md)), program and start state checked bit for bit.
- The plan didn't say what happens after a blow-up at weight 0; ruled before anything was read ([B1 to B5](blowup.md), Eluned).
- Grid B: one 5-unit block (SWx x 0.7, y+ 88 and 100) had negative shear, whose logarithm doesn't exist, and the program printed r = 0.00 out of "not a number". Three other ways give r = 0 too, and no word moves ([side checks](side_checks.log)).
- The wording limits L1 to L4 were added after grid A and before grid B was read ([plan](plan.md), end).

**Not checked:** a box larger than twice the length, or wider; grid B for controls and removals; why SS loses its word in the longer box; swirl strength at the wall against a larger box; other speeds.
**What would settle more:** SS and SWx in a box four times as long, with classes set by a fixed wavelength instead of "kx = 0", and runs about four times as long for the shape of SWx and like_long.
**Papers to register** (from [prior_art.md](prior_art.md)): the arXiv papers listed there; Jimenez & Pinelli 1999; Doohan, Willis & Hwang 2021.
