# Which trios make the flow part from its sign-scrambled twin? Result (Solvor, 30 December 2026)
**Judged: upheld with limits** ([audit](../../judge/v4_where_runs_audit.md), 30 December); its corrections are in. Read by [where_lines.md](where_lines.md), cleared with limits by the second [gate](../../judge/v4_where_runs_gate_2.md). All 206 runs done, none failed, 6.42 core hours; every check holds. Screen-grade: waves between free-slip planes with the mean shear given, wave numbers 1 to 2, 94 or 192 waves. No wall flow, no benchmark row, no number for a rule.
[Reader's log](logs/where_result.log.txt), [launcher's log](logs/where_launcher.log.txt), measured series `logs/where_rows/` (`python programs/where/where_read.py logs/where_rows` prints the same log).

## The words
| | U, unstirred | S, stirred | U, 192 waves |
|---|---|---|---|
| 1. Keeping the streak trios exact, the rest with random signs | DOESN'T RESTORE | DOESN'T RESTORE | not run |
| 2. Streak trios against trios of other waves, about as strong | NO DIFFERENCE SEEN | NO DIFFERENCE SEEN | NO DIFFERENCE SEEN |
| 3. Far in size against near in size | NO DIFFERENCE SEEN | not run | not run |
| Streak trios against trios drawn at random, as strong | LESS (-.22 ± .08 of the gap) | not run | not run |
| Far against random | LESS (-.11 ± .09) | not run | not run |
| Near against random | NO DIFFERENCE SEEN | not run | not run |

The hub sets are below random by the same -.22 ± .08 (the judge's reckoning, no word of the lines), so LESS doesn't single out streaks.

**Step, fixed beforehand:** don't derive the form that keeps only the streak trios exact and is blind to the signs of the rest. Over four fifths of the gap stays.

## The numbers
Part of the whole gap (flow to twin, in ln of the stress) that appears when only this class gets random signs, with 95% bars (of the class's change, divided by the whole gap; the whole gap's own bar isn't in them); beside it the share of the smallest closed rings the class touches, which was my blind guess.

| Class | guess | U 94 | S 94 | guess | U 192 |
|---|---|---|---|---|---|
| every trio | 1 | 1.00 ± .10 | 1.00 ± .08 | | |
| all but streak trios | .98 | .96 ± .09 | .99 ± .11 | | |
| streak trios | .30 | .37 ± .09 | .42 ± .10 | .18 | .26 ± .07 |
| hub (other waves) | .26 | .37 ± .08 | .40 ± .10 | .16 | .27 ± .07 |
| random trios | .45 | .60 ± .11 | | | |
| far in size | .73 | .49 ± .08 | | | |
| near in size | .13 | .52 ± .09 | | | |

Whole gap: U .0737 ± .0071 (committed .0729), S .0556 ± .0046 (committed .0551). For 192 waves the committed .0612 is used.

**Exact split of the gap** (parts of the whole; no smallness used):

| | U | S |
|---|---|---|
| closed rings made of streak trios only | .04 ± .09 | .01 ± .09 |
| closed rings with no streak trio | .63 ± .08 | .58 ± .05 |
| closed rings holding both | .33 ± .13 | .41 ± .12 |

## My blind guess failed
Every ring weighing alike was the guess. Eight of the eleven comparisons fall outside their bar; within are streak trios in U (94 waves) and "all but streak" in both families. Several are marginal, and U and S share a net. Recounted with the flow's own energies (the judge) no comparison comes back and one more goes out, streak in U: nine of eleven. The failure doesn't rest on the marginal ones. The worst are far (.49 for .73) and near (.52 for .13). So counting the smallest rings, all alike, doesn't tell how much of the gap a class carries. What does isn't tested: the rings may weigh differently, longer rings may count, or both.

## What may be said
- On this net, with random signs on all but the streak trios, over four fifths of the gap is there, stirred or not.
- Random signs on the streak trios do no more, as far as these bars see, than on randomly drawn sets of all trios of a few other waves, about as strong (.87 to 1.08 of the streak class; a new set for each draw; 5 to 14% of a set's strength is itself streak trios). The difference is 0 ± .08 of the gap in U, .02 ± .05 in S, −.01 ± .06 at 192 waves. A difference as large as the bar is seen only about half the time.
- Against trios drawn at random, as strong, random signs on the streak trios do less (.37 against .60; U, 94 waves).
- At 94 waves, closed rings of streak trios only add up to nothing seen, within .09 (terms of either sign may cancel); a third to two fifths of the gap sits in rings that mix streak trios with others. This takes one steady state for each choice of signs, and eight draws for the average over signs.

## What it doesn't say
That streak trios don't matter: random signs on them alone bring .37 to .42 of the gap at 94 waves, .26 at 192. That the gap is spread evenly. That size ratio doesn't matter: far and near also differ in their rings. What a pair closure of the rest would give: here the rest was solved exactly. Anything on walls, wall streaks, an answering mean, or wide ranges of size. Word 1 or the split at 192 waves: not run. U and S share one net, so they are not two independent looks.

## Convergence
Screen-grade, not shown to be converged. All runs use one time step, .02; the record's step check is at a smaller net. The judge halved the step for the flow and one draw at 94 waves: no change seen, and one is excluded only to about a tenth of the gap. 94 and 192 waves are two nets, not two resolutions of one flow.
