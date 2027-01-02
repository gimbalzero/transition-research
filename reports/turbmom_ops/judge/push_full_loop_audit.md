JUDGE REPORT (Waldrada)  mode=AUDIT  item=push/full-loop (Ada-0101-24)  commit=f2010897

VERDICT: **UPHELD WITH LIMITS.**
One sentence: the loop is the complete next term with the right factor and sign, and the negative energies belong to the equations and not to the forward step; but the verdict holds for weak or no loss, the failure doesn't need empty waves, and a few sentences need narrowing.

Marks: [K] my own program, [R] replay of the committed program, [H] by hand. My solver has its own loop list and a second time rule. Lines were written before the runs (lines.txt). Programs and outputs: /tmp/claude-0/s/755704392552/scratchpad/judge_loop/.

FINDINGS

1. **[decides, holds] The form.** [K] I worked out the exact averages of the forward-step net as polynomials in the exchange strength g, without draws (5 moments, step .25). Coefficient of g^4, first three waves:

   | net | exact | pairs | pairs + loop |
   |---|---|---|---|
   | dense net 1, all filled | .133478, .016836, -.047082 | .084260, .011515, -.038757 | .133478, .016836, -.047082 |
   | one single trio | .065454, -.007695, -.025589 | .039502, -.003890, -.014165 | .065454, -.007695, -.025589 |

   All seven waves agree to the six decimals printed, also on net 21 with four empty. So 1/24, the sign and the loops inside one trio are right, and nothing is missing at g^4. This is for real waves, a Gaussian start and trios whose three corners sum to zero. The first miss is then at g^6 [H].
   My solver gives the committed -.00075 (net 21) and the committed end energies. [R] Brakes and shift checks pass as the page says.

2. **[decides, holds] The negative energy is real.** "Middle" is my second time rule, error of second order in the step. Its last moment is half a step before the end.

   | net, end time | forward step | middle rule |
   |---|---|---|
   | 21, 2 | -.00075 (.1), -.00135 (.05), -.00155 (.033) | -.00111 (.1), -.00148 (.05), -.00162 (.033) |
   | 21, 3 | -.0239 (.1), -.0249 (.067) | -.0204 (.1), -.0224 (.067) |
   | 24, 3 | none (.2), -.0060 (.1), -.0127 (.067) | -.0074 (.2), -.0172 (.1), -.0199 (.067), -.0212 (.05) |
   | 6, 2.5 | none (.1), -.082 (.05) | -.016 (.1), -.062 (.066), -.087 (.05) |
   | 6, 3 | -.435 (.1, committed) | -.33 (.1), -.45 (.067) |

   - Both rules give a negative energy in all three nets, and it grows as the step shrinks. The coarse forward step *hides* it. The narrow pass of net 21 at time 2 is firm, and at time 3 it isn't narrow.
   - Net 24 is settled too (.0212 against a change of .0040 on halving).
   - Net 6: the sign is settled, the size isn't.
   - In all three nets the wave that goes negative started empty.

3. **[limits] The truth and its scatter.** The drawn truth uses the same forward step [R, read]. The stated scatter (.006) is a fair median for filled and empty starts, but:
   - Every net uses the same draws (seed 5), so the errors are shared between nets, not independent.
   - It is the spread over four sets without the small-sample factor, so about 15% too low.
   - In the 20 "one wave" nets the miss at time 1 (.002) is no larger than the scatter (.0008 to .0038). None of those 20 tells anything apart there. By the committed numbers the two misses differ by more than the scatter in 33 of 60 nets, all 33 in the loop's favour.
   - With low-scatter draws [K] the loop is nearer in **60 of 60** at time 1 (48 by more than two scatters, none the other way). The 7 exceptions were scatter. The page understates its own result.

4. **[limits] Nearness depends on the start.** Time 2, low-scatter truth [K]: 17 of 24, as committed. Committed counts by start:

   | loop nearer than pairs | all alive | four empty | one wave |
   |---|---|---|---|
   | time 2 | 4 of 8 | 7 of 8 | 6 of 8 |
   | time 3 | **2 of 8** | 6 of 8 | 6 of 8 |

   With all waves alive, the start nearest to a flow, the loop is *farther* than pairs in 6 of 8 by time 3 (median miss .315 against .248). The page writes "see out" in that cell. That is the row a reader needs.

5. **[holds, with words] "At early times what pairs lack is mostly this loop".** Exact at first order beyond pairs (finding 1), and supported at time 1. "Paths to one swirl adding up" is too narrow: a single trio, where no second path exists, has the same kind of miss (.0395 against .0655).

6. **[limits] "Later the loop overshoots; nothing in it holds it back".**
   - Overshoot: earned. [K] The share of the loop's change that the truth needs (1 = right size), 16 nets, filled and empty starts: mostly .6 to 1.0 at time 1, .2 to 1.0 at time 2, .1 to 1.0 at time 3. Below 1 in every net from time 2 on; never the wrong way.
   - What goes wrong, as far as shown: the brakes' answers don't run away (largest 1.00 to 1.04). The **kicks** stop being a possible stirring. For a wave that starts empty, the true kicks kernel can't have a negative eigenvalue [H]. The loop's has one well before the energy turns: from time .95 in net 21 (energy from 1.7), 2.25 in net 24 (2.7), 2.0 in net 6 (2.4). The loop's part of the kicks is then as large as pairs' (1.0 to 1.4 times).
   - In the two all-alive nets I looked at, the kicks stay possible and the loop's part is .2 to .5.
   - "Nothing holds it back" isn't shown as a cause. Fair: F has no property that keeps the kicks possible.

7. **[limits] Loss, stirring, filled starts.** Nets 6, 21 and 24 to time 4, one middle step of .15 unless stated (net 6 with filled empties: forward step .1, to time 3.5). The meaning of each outcome was written before.

   | change | result |
   |---|---|
   | loss .1 | still negative in all three (net 6 also at step .1: -.33) |
   | loss .3 | 21 still just negative (-.0005, same at .1); 24 and 6 not |
   | loss 1 | none negative |
   | loss .3 or 1, the three filled waves stirred | none negative |
   | empties filled to .03 | 21 negative from time 3.3 (-.066, -.075 at a finer step); 6 negative (-1.5, one step); 24 not |
   | empties filled to .1 | 6 negative (-.97, -1.33 at a finer step); 21 and 24 not |
   | empties filled to .3 | none of the three negative |
   | random all-alive nets to time 5 | 9 solved nets: none negative |

   - **Empty waves aren't needed**; waves at a tenth are enough. "All three started with four empty waves" is true but invites the wrong reading.
   - Loss of the order of the exchange, or stirring with loss, removes the negative energy in these tries. So the verdict says nothing yet about a fed, lossy flow. Not negative doesn't mean right: I didn't compare those runs with a truth.

8. **[limits] Cost.** "About n^2 more loops than pairs have trios a wave" mixes two counts. In a full net each wave has about n trios and about n^2 loops [H], so n *times* more per wave. n^2 times is right only if all loops are set against one wave's trios. "Two more sums over age" is right (my solver: fourth power of the number of moments against second). "Not payable as it stands" is a judgement, not timed.

9. **[minor] Checks not in the outputs.** The lines ask for X = (-1.5, 1, 1) at small time near .0625. No committed output has that row, nor the brakes and shift checks. [R] I ran both: .0556 at time .1 with 17 moments (the forward step lowers it), and the checks pass.

10. **[minor] Lines kept?** Seeds, times, steps and the word for failure match the pushed lines. All 60 and 24 nets are reported. The last commit changed only the date in the lines' title. The second lines were pushed after the first outputs and say so. No number is fitted, and I found no choice made because of a result.
    Choices the page doesn't spell out: real waves, a Gaussian start, no empty wave in the all-alive starts below .1, a net size set by its largest corner.

11. **[minor] Baseline.** Pairs on the same rows are shown. This is a small-net test of an equation, not evidence for a law, and the page doesn't claim one.

MAY BE SAID
- "Pairs plus 1/24 of all labelled loops over four trios is exact through the fourth power of the exchange strength, on nets of real waves from a Gaussian start, loops inside one trio included."
- "It fails: without loss, possible starts give negative energies. Two hands and two time rules agree on three nets, and a finer step makes them more negative."
- "Nearer the truth than pairs at time 1 in all 60 nets with a low-scatter truth; by time 3 farther than pairs in 6 of 8 nets with all waves alive."
- "Later the loop's change is too large, and its kicks stop being a possible stirring."
- "With loss as strong as the exchange, or with stirring and loss, none of three nets went negative."

MAY NOT BE SAID
- That the negative energy is narrow, unsettled in sign, or the step's doing.
- That it needs empty waves.
- That it happens, or doesn't, in a fed flow with loss, in shear or at a wall; or that loss makes the form right.
- That what pairs lack is only different paths adding up.
- That every form holding this loop must fail; only this F was tested.
- "n^2 times more loops a wave".

NOT CHECKED: Navier-Stokes corners and complex waves; nets of more than seven waves; starts that aren't Gaussian; the loss and stirring runs against a truth; net 6's size in the limit; net 1 past time 4 by the middle rule (repetition found no solution at step .19; the forward rule solves it, not negative); all-alive nets beyond the first 9; prior art; the branch files behind T0948, T1008 and T1010 (ledger lines only); `tools/verify_logs.py` (the item has no registered script). Replayed: 7 committed net rows, 1 first-step row, the check run.
My own slips: the first run of my solver had an index error, caught by the single-trio test; its numbers are void. Three commands ran past the tool's limit and went to the background, so two of my one-thread jobs overlapped for a minute or so. I opened no task-output file. Nothing written outside my folder, nothing committed.

Ledger: change Ada-0101-24. outcome: failed. cause: this form only. judged: "with limits" (Waldrada). why: "shown, two hands and two time rules: nets 21, 24 and 6 go negative without loss, more so at finer steps; the loop's share of the kicks stops being a possible stirring before the energy turns." happened: "Exact through g^4 (1/24, sign and one-trio loops checked against exact polynomial averages). Nearer than pairs in 60 of 60 nets at time 1 with low-scatter draws (53 with the first draws), 17 of 24 at 2, 14 of 24 at 3, but only 2 of 8 at 3 with all waves alive. Empties filled to .1 still go negative in net 6; loss 1, or loss with stirring, none in three nets." taught: "The next term of a series can be exactly right and still give impossible energies later: its change grows too large and its kicks aren't those of any stirring." open: "A fed flow with loss against a truth; many waves; real corners; what bounds the loop in the fluid; a form that adds paths and stays a square; cost." proof: the stored judge report. reason_checked: in full. Related: T0948, T1008, T1010, Ada-0101-23.
