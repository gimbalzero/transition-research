# Which trios make the flow part from its sign-scrambled twin? Result (Solvor, 30 December 2026)
**Not yet audited.** Read by [where_lines.md](where_lines.md), cleared with limits by the second [gate](../../judge/v4_where_runs_gate_2.md). All 206 runs done, none failed, 6.42 core hours; every check holds. Screen-grade: waves between free-slip planes with the mean shear given, wave numbers 1 to 2, 94 or 192 waves. No wall flow, no benchmark row, no number for a rule.
[Reader's log](logs/where_result.log.txt), [launcher's log](logs/where_launcher.log.txt), measured series `logs/where_rows/` (`python programs/where/where_read.py logs/where_rows` prints the same log).

## The words
| | U, unstirred | S, stirred | U, 192 waves |
|---|---|---|---|
| 1. Keeping the streak trios exact, the rest with random signs | DOESN'T RESTORE | DOESN'T RESTORE | not run |
| 2. Streak trios against trios of other waves, about as strong | NO DIFFERENCE SEEN | NO DIFFERENCE SEEN | NO DIFFERENCE SEEN |
| 3. Far in size against near in size | NO DIFFERENCE SEEN | not run | not run |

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
Every ring weighing alike was the guess. Eight of the eleven comparisons fall outside their bar; within are streak trios in U (94 waves) and "all but streak" in both families. With the flow's own energies the rows move by up to .03, which could bring the closest ones back, not far or near. The worst are far (.49 for .73) and near (.52 for .13). So counting the smallest rings, all alike, doesn't tell how much of the gap a class carries. What does isn't tested: the rings may weigh differently, longer rings may count, or both.

## What may be said
- On this net, with random signs on all but the streak trios, over four fifths of the gap is there, stirred or not.
- Random signs on the streak trios do no more, as far as these bars see, than on one random set of other waves' trios about as strong. The difference is 0 ± .08 of the gap in U, .02 ± .05 in S, −.01 ± .06 at 192 waves. A difference inside those bars would be missed.
- Closed rings of streak trios only carry nothing seen; a third to two fifths of the gap sits in rings that mix streak trios with others.

## What it doesn't say
That streak trios don't matter: random signs on them alone bring .37 to .42 of the gap. That the gap is spread evenly. That size ratio doesn't matter: far and near also differ in their rings. What a pair closure of the rest would give: here the rest was solved exactly. Anything on walls, wall streaks, an answering mean, or wide ranges of size. U and S share one net, so they are not two independent looks.
