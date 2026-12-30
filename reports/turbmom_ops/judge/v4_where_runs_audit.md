JUDGE REPORT  mode=AUDIT  item=v4 where runs  commit=d11f716a149e5f89d3b9e78138cf5c7e1ea6dcb1   (judge: Signhild)
VERDICT: UPHELD WITH LIMITS
The runs, numbers, bars, words and step reproduce and follow the frozen lines; some sentences of the result page are wrong or leave out what the reader printed.
Paths below are under reports/turbmom_ops/push/v4-mean-and-swirls/. "Part" = change of ln stress / whole gap.

CHECKS THAT HELD
- No change after the start: programs/where and where_lines.md are identical at 30141b7f8 (23:38:34 UTC) and d11f716a1; the run directory and first locks date from 23:38:36-37. The edits to where_read.py and the lines after gate 2 are in 30141b7f8, before the start, and are printing and wording only.
- 206 of 206 series; committed .npz are byte-identical to the raw ones; the stress I rebuilt from the raw .out moments equals them exactly; where_read.py on logs/where_rows gives where_result.log.txt exactly; the launcher log equals runs.txt.
- Rerun: U_20_streak_1_1 and S_20_others_3_2 (whole runs) and batch 1 of U_40_hub_1_1 are byte-identical to the saved .out.
- Signs: all 200 .class files match classes recomputed from the flows' weights. From the rerun .in files: the streak arm flipped 52 streak trios and no other; "others" 326 non-streak and 0 streak; each trio has one sign on all its couplings.
- Own recomputation (ln of the 2-seed mean per draw minus ln of the flow mean; z = sum c_a part_a paired by draw; bar = hypot(t(n-1) sd(z)/sqrt n, t(15)*|sum c|*flow se)): every part, split, difference and bar agrees with the page to rounding. Batches are long enough: per-run se from batches (.0049 in ln) equals the two-seed difference/sqrt2 (.0051); no start drift that matters. A ratio bar that includes the whole gap's error is at most .01 wider, mostly narrower.
- Word 1: others - .8 all = .0115 +- .0058 (U), .0106 +- .0048 (S), so DOESN'T RESTORE and the step follow.

FINDINGS (most serious first; none overturns a word or the step)
1. [limits] where_result.md "which could bring the closest ones back" is false. I recounted the rows with the flow's energies and the sets actually run: streak .296, hub .254 (U) / .269 (S), random .458, far .713, near .144, size 40 streak .177, hub .164. No "outside" comparison comes back. One "within" goes out: U streak, off +.076 +- .075 (frozen row: +.072 +- .077). So 8 of 11 with the frozen rows, 9 of 11 with the recounted ones.
2. [limits] Two printed words are missing from the result page: "streak against random: LESS" (-.0165 +- .0055, i.e. -.22 +- .08 of the gap) and "far against random: LESS" (-.0081 +- .0063). The lines say the latter is reported. Without the first, claim 3 reads as if streak trios were unremarkable among trios of their strength, while random trios of that strength bring .60 against .37. (The hub sets are also below random, -.22 +- .08, my computation, not a line's word, so this does not single out streaks.)
3. [limits] page.md status line, "streak trios do no more than other trios as strong", is overstated and unbounded: the word is against the hub sets only, and against random trios as strong they do LESS. It also lacks "as far as the bars see".
4. [limits] where_result.md "than on one random set of other waves' trios" is wrong as to the data: each draw has its own hub set (8 distinct in U, 8 in S, 6 at 192 waves). "Other waves' trios" also needs its caveat: they include some streak trios, 5 to 14% of a hub set's strength. Strength is .87 to 1.08 of the streak class.
5. [limits] Time step and convergence are nowhere stated. All runs use h=.02; the committed step check (many-waves) is on flows at size 10 only. My check at h=.01, 94 waves U: flow (8 batches) ln ratio -.005 +- .005; all-signs draw 1 (16 batches) -.011 +- .006; that draw's gap .074 against .080. No step dependence is resolved, but it is excluded only to about a tenth of the gap. The two sizes are two different nets, not a convergence pair: the streak part goes .37 -> .26. Rule 7's two-resolution test was not done; screen-grade.
6. [minor] "That streak trios don't matter: ... bring .37 to .42" holds at 94 waves only; at 192 it is .26 +- .07.
7. [minor] "Eight of eleven" is a count of single 95% tests on looks that are not independent (U, S share a net), several marginal (p: U40 streak .035, U streak .063). Far and near fail by |t| 9 and 11; that the guess failed does not depend on the marginal ones.
8. [minor] The split's "no smallness is used" rests on one steady state per sign choice (stated in the lines, not on the result page), and on 8 sampled draws standing for the average over signs. "Carry nothing seen" is a net sum of terms of either sign, with bar .09.
9. [minor] "A difference inside those bars would be missed": one as large as the bar is seen only about half the time. By my noncentral-t figures a true tenth of the gap is seen with chance .71 (U), .98 (S), .91 (192).

WHAT THE RESULT MAY CLAIM (screen-grade; this free-slip, given-shear net, wave numbers 1 to 2)
1. "All 206 runs were run by the frozen lines; lines, thresholds and programs unchanged after the start; the reader's output follows from the saved series."
2. "At 94 waves, U and S: DOESN'T RESTORE. With random signs on all but the streak trios over four fifths of the flow-twin stress gap is there (.96 +- .09, .99 +- .11). Step: don't derive the form that keeps only the streak trios exact and is blind to the other signs."
3. "Random signs on the streak trios show no difference from random signs on randomly drawn sets of all trios of a few other waves, about as strong, one set per draw (U and S at 94 waves, U at 192): 0 +- .08, .02 +- .05, -.01 +- .06 of the gap. At 94 waves U they bring less than the same strength of trios drawn at random (.37 against .60)."
4. "At 94 waves, parts of the gap, U / S: rings of streak trios only .04 +- .09 / .01 +- .09; rings with no streak trio .63 +- .08 / .58 +- .05; rings holding both .33 +- .13 / .41 +- .12."
5. "The blind guess, every smallest ring alike, failed: 8 of 11 comparisons outside their 95% bar (9 with rows recounted at the flow's energies); worst far (.49 for .73) and near (.52 for .13)."
6. "What may be said" and "What it doesn't say" may be used with findings 1, 4, 6, 8 and 9 applied and the two LESS words shown.

WHAT IT MAY NOT CLAIM
That streak trios don't matter, or do no more than any other trios as strong; that counting could rescue the close comparisons; what a pair closure of the rest would give; anything about size ratio; word 1 or the split at 192 waves; convergence in time step beyond about a tenth of the gap, or in wave number range; walls, wall streaks, an answering mean; a cause; any number for a rule; U and S as two independent confirmations.

INGREDIENTS: no rule and no rule constant. Thresholds .5 and .8 and 95% bars, unchanged since the gate. Choices nothing forces are listed in the lines. Baselines (S-A, k-omega, SST) do not apply: no benchmark row, no model scored; no regressions to show.

NOT CHECKED: the other 204 runs by rerun; batches 2-3 of U_40_hub_1_1; step size at 192 waves, in S, or for partial arms; the ring enumeration against an independent one (I reused where_rings.py's; gate 1's judge and gate 2 did their own); where_cases.py and where_launch_test.py; the committed .0612 and its bar beyond reading many-waves' reader; tools/verify_logs.py (I ran the reader directly and diffed); branch history on the remote. No closed file opened, no benchmark row run. At most 3 processes at once, well under 1 core hour; all ended. Worktree unchanged; my scratch directory removed.
