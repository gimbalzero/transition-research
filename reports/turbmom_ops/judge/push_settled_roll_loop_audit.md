JUDGE REPORT  mode=AUDIT  item=ada-day/page.md section 9  commit=966f914d64ad3b411c15a425b68f4c148d93fd4a   (Leofrun)

| Item | Verdict |
|---|---|
| 1. Paper argument on the twin | UPHELD for (0,0,1) at first order beyond pairs; "scrambles loops elsewhere" NOT UPHELD |
| 2. Run 1: "kept", numbers | UPHELD |
| 3. Run 2: .740 +- .021, pooling, word | UPHELD WITH LIMITS (number and line stand; "the loop is whole" holds only at first order from a random start) |
| 4. "Route ends here"; "comes in through the other waves" | NOT UPHELD as told |
| 5. Hint about a closure following the waves (0,0,n) | NOT UPHELD as to size ("about as much"); a reason to doubt at most |
Overall: UPHELD WITH LIMITS. The run is sound. The step from "kept in the first term" to "whole in the settled flow" fails, and a run of mine shows it failing by t = 2.

WHAT I RAN
- wick8.cpp: the earlier judge's sum without draws, with this twin's signs and any wave as target (net 40, step .1; 7 s at most).
- ts.cpp: the judge's settled program, writing (0,0,1) once a unit time. True, all signs scrambled, and this twin; the same 1024 starts each, start .1, step .025, to t = 10, one seed. Table by ts.py in ts.log.

FINDINGS
1. (item 1, in favour) Every loop with (0,0,1) as an edge is kept, exactly. Its two other trios have the same wave numbers but for the span, so one sign, squared. By the sum, the part lost is zero to all digits for up-and-down, along and product, at t = 1 and 2: share 1, no error. Run 1's 1.07 +- .13 and .88 to .96 agree with it. The program does what the text says: its sign rule doesn't change when a wave is turned round.
2. (item 1, decides that half) "Scrambles loops elsewhere" is wrong. Two kinds survive in other waves' budgets:
   - any loop with a wave (0,0,n) anywhere among its six waves, whoever's budget it is in (same argument). So (0,0,2) keeps all of its loops too;
   - loops whose trios fall into like pairs once the span number is ignored. There are many, because the start holds few different wave numbers along x and y.

   Signed loop term, kept of total (parts of both signs, so a share can be small by cancelling):
   | | t = 1 | t = 2 |
   |---|---|---|
   | energy, all waves | -.0047 of +.0126 | -.726 of -.847 |
   | product 12, all waves | -.021 of -.093 | -.025 of -.797 |
   | energy of (0,1,0) | .011 of .031 | .088 of .218 |
   | energy of (1,0,1) | .008 of .047 | .54 of 1.22 |
   | energy of (1,1,1) | .010 of .016 | .38 of .49 |

   The page names none of this. So "their own loops" can mean only loops without any (0,0,n).
3. (item 4, decides) A loop kept at first order from a random start isn't thereby kept in the settled flow.
   - On paper: at the next order the ring of six trios with no shorter ring than four keeps (0,0,1) on two trios only; take that wave out and the other four trios form a loop with four unlike signs. It is lost. So is the loop with one of its scrambled trios corrected by three others. The twin keeps the bare loop, not the corrected one.
   - Also, the loop is fed by the levels and memories of the other waves, and these differ in the twin. A whole drawing with wrong inputs isn't a whole loop.
   - By run, at the strength used, up-and-down energy of (0,0,1):
   | t | 1 | 2 | 3 | 5 | 8 | 10 |
   |---|---|---|---|---|---|---|
   | all scrambled / true | .888 +- .027 | .824 +- .031 | .794 +- .034 | .815 +- .039 | .797 +- .037 | .718 +- .033 |
   | this twin / true | .994 +- .011 | .914 +- .023 | .878 +- .028 | .807 +- .034 | .702 +- .033 | .671 +- .031 |
   | part of the loss brought back | .95 +- .10 | .51 +- .14 | .41 +- .13 | -.04 +- .20 | -.47 +- .22 | -.16 +- .12 |

   At t = 2 the first term is kept whole and half of the loss is there already. The run doesn't separate broken corrections of the loop from weakened inputs. Neither does the page.
4. (item 4, decides) What follows and what doesn't.
   - Follows, by construction: the twin differs from the true flow only in trios without a (0,0,n), so the loss starts there.
   - Doesn't follow: that it reaches the roll by another way than its loop. It may come through that very loop, with corrected trios or weaker inputs. The page's list (own loops, longer rings, carrying) leaves this out.
   - "What feeds the roll early isn't what keeps it up later" is not shown.
   - "The route ends here": no closure holding this loop was run on this flow. What has failed is the guess that keeping the bare loop's signs is enough. Stopping work on it is a choice of work, not a result.
5. (item 3, in favour) From the logged numbers I get .739 +- .021 (up-and-down), .763 +- .022, .747 +- .021; 5.3 errors below .85. The shared error of the true flow is counted once. The new draws alone pass (3.7 errors). Pooling and weights were fixed in lines pushed at 09:17:50, result 10:14:25; the seen 192 draws are declared. Halves of energy and stress agree within .6 errors.
6. (item 3, limits) A row that speaks against the page is left out. It gives the all-scrambled value for the roll only (.713). From its own section 6 the others are .871 +- .020 along the stream and .774 +- .018 for the product. So this twin's streak, .763 +- .022, is 3.6 errors LOWER than with all signs scrambled. It isn't "brings back next to nothing" but, for the streak, takes more away. For the roll it brings back .09 +- .09 of the loss.
7. (item 3, limits) One net and one step for the settled twin: rule 7's two resolutions aren't met and the page doesn't say so. Energy ratios on net 60 are known for the all-scrambled twin only.
8. (item 5, decides) The kept (0,0,1) loops are the same at first order, true. The size isn't supported: on this same flow the all-scrambled twin reads .713 but the pair closure .53 to .55 (section 6, judged). Twin and pairs differ there by more than half of the twin's loss. Section 9 doesn't mention it. Nor do the two keep the same loops elsewhere: the twin's like pairs (finding 2) are absent from such a closure. The closure could miss by more or by less; nobody has worked it out.
9. (limits, rule 6) The maker of the loop idea declares its route ended. Rule 6 leaves that to another hand, and lets a failed test kill the equation tested, not the claim behind it. This audit doesn't supply that verdict either.
10. (minor) The lines said "early and at first order"; the page's word and "also its loops" drop it. The lines themselves overreach with "early or late".
11. (minor) "Roll" for (0,0,1) is a name; it is one wave, up-and-down motion in strips. The raw output of both runs isn't committed, so the numbers can't be recomputed from the repository.
12. (free choices not listed) The signs' rule isn't forced: any rule that ignores the span number would do, for instance one on the wave number along the stream alone; each leaves other loops alive. All (0,0,n) exact, not (0,0,1) alone. One set of signs per eight draws. The net and step; comparing at given shear; up-and-down energy as the measure; the start (its few wave numbers decide what survives elsewhere); t = 1 and 2; pooling true runs of two steps.
13. (rules) Nothing fitted, no number or form chosen by result, lines before runs. Points: rule 6 (finding 9), rule 7 (finding 7), rule 11's list of choices (finding 12). Baseline: the pair closure on this flow exists and should have been shown beside the twin.

MAY BE TOLD
- "In one small periodic box on shear alone (S = 1, viscosity .02, net cut at k^2 = 40), a twin was run in which every trio holding a wave (0,0,n) is exact and all others have random signs that ignore the wave number across the span. From a random start it keeps the whole of the first term pairs lack in the budget of the wave (0,0,1): exact on paper, 1.07 +- .13 by draws."
- "Once settled, that wave's up-and-down energy is .740 +- .021 of the true flow's (448 draws, 192 of them seen before; one net, one step), hardly above the .713 +- .017 with all signs scrambled. Its streak is .763 +- .022, below the .871 +- .020 with all scrambled."
- "So keeping that first term's signs isn't enough to hold up the settled wave. The loss starts in trios that hold no (0,0,n)."
- "By a judge's run the twin keeps nearly all of the difference at t = 1, about half at t = 2 and nothing after t = 5" (one seed, 1024 draws, step .025).

MAY NOT BE TOLD
- that the loop through the roll is whole in the settled flow, or that the roll doesn't need it there.
- that the route by this loop is ended or dead, or that a closure with it fails.
- that the twin scrambles the loops of the other waves.
- that what feeds the roll early isn't what keeps it up later.
- that the loss comes by another way than this loop, or which way.
- that a closure following the waves (0,0,n) would miss by about as much; anything on pairs, walls, other boxes, nets or viscosities.

NOT CHECKED: the author's runs themselves (not repeated; raw output not at hand); the settled value on a second net or step; higher orders one by one (paper argument and full-strength run only); my time table by a second hand or seed; tools/verify_logs.py (these logs have no runner).
CONDUCT: worked only in my folder; two processes, four threads. One of my waits was moved to the background by the tool; I did not open its output file. Nothing outside was touched, no call was refused. Left there: report.md, wick8.cpp, ts.cpp, ts.py, ts.log and the small run logs.
