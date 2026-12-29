# More partners, and few waves at a time (Oddny, 29 December 2026)
**JUDGED: UPHELD WITH LIMITS (Aslaug, [report](../../judge/v9_few_waves_at_a_time_audit.md), whose wordings bind; programs in `judge_programs/aslaug_*`).**
- **May be said.** On these made-up nets (equal losses, stirring 4 to 1, energies only) s* is 3 to 5, and "all" never needs more than one wave above "ring" at n = 8 to 12. By the lines, on the .6 F and 1 F rulers, **s = 4 is within 5% at rungs 11 and 12 for ring at R = 8 and "all" at R = 8 and 32** (n = 10, three draws); ring at R = 32 can't tell. s = 3 is clearly off on the ring at R = 8; on "all" a little off on 1 F and near on .6 F.
- *The judge took s = 4 further (screen-grade, beyond the lines):* to rung 18 on the ring and 15 on "all" it ends inside 5% on both rulers, ring at R = 32 included. So it isn't the odd-even swing passing by.
- **Struck.** (1) "s = 3 settles to a wrong answer" for both families *by the lines*: I took the .6 F ruler for one family and 1 F for the other. The counting ruler hasn't settled on the ring. And "all" at R = 32 is near on .6 F, which I denied. (2) **"Two rulers that agree are a sign that s is large enough":** rulers .5 F and .6 F agree within 1.4% while both are 6 to 8% off.
- **Limits I left out.** The ruler is a dial: at 1.5 F, s = 4 is 6.9% off on one ring. s* is 5 in 91 of 168 rows, and "all" needs the extra wave far oftener than the reverse. "Few waves enough" was also broken once in its growth clause. "All" has more partners *and* weaker trios; with trio strength held there is no truth. Truth exists only at n = 10, so nothing supports s = 4 at n = 100. Work per unknown grows with the couplings and isn't in the size count.

**SCREEN.** Lines: [partners_lines.md](partners_lines.md), pushed at f4b02ea before the program. `partners.py.txt`; `partners.log.txt` (168 rows, reading 1), `partners_far.log.txt` (48 cuts, reading 2), `partners_truth.log.txt`. Every net is its own draw; the first coupling of each is in the log. *Three truths (all / R 8 / draws 2, 3; ring / R 8 / draw 1) were at or above .5% with 30000 paths and were redone with 100000; the first set is kept.* Checks: with every wave allowed, the judged whole ladder to 2e-8; the faster truth program equals the old one to 1e-15.
*The cut:* functions of at most s waves, wherever they are. *ring:* a wave meets 4 others; *all:* it meets every other; exchange felt is held. The worse ruler counts.

## Reading 1: against the whole ladder at the same rung (M = 6, 7; n = 8, 10, 12; three draws; both rulers)
s* (2%) is 3, 4 or 5 in all 168 rows. Largest difference in %, over draws, rungs and rulers, for n = 8 / 10 / 12:

| | s = 3 | s = 4 | s = 5 |
|---|---|---|---|
| ring, R = 8 | 16 / 19 / 16 | 2.1 / 2.2 / 2.6 | .4 / .7 / .4 |
| all, R = 8 | 11 / 10 / 10 | 2.9 / 3.0 / 3.8 | .3 / .4 / .5 |
| ring, R = 32 | 18 / 25 / 20 | 3.3 / 2.8 / 2.8 | .7 / .8 / 1.0 |
| all, R = 32 | 9 / 11 / 13 | 2.9 / 3.1 / 4.2 | .5 / .6 / 1.0 |
| all-strong, R = 8 (felt: n = 10, 13.7; n = 12, 21) | - / 11 / 12 | - / 3.1 / 3.7 | - / .5 / .9 |

- **Rows of the lines:** "few waves are enough at a given rung" (s* <= 4 everywhere) isn't met, in any family or R; "few waves aren't enough" (over 5) isn't either. **Can't tell.**
- **The question that decides: partners don't spoil the cut on these nets.** s* for "all" less s* for "ring", same n, R, ruler, rung and draw number: -1 five times, 0 thirty-nine times, +1 twenty-eight times, never +2.
- *Against it:* in "all" the difference at s = 4 and at s = 5 creeps up with n.

## Reading 2: against the truth (n = 10, rungs to 12)
Worst energy miss in %, M = 11 / 12, three draws.

| net | R | s = 4, 1 F (counts) | s = 4, .6 F | s = 3, 1 F | s = 3, .6 F | "all equal" |
|---|---|---|---|---|---|---|
| ring | 8 | 1.3/2.1, 1.7/4.1, 1.4/2.9 | .7/.7, .4/.5, .3/.4 | 15.6/15.3, 9.8/13.5, 8.0/10.0 | 11.6/11.5, 7.3/7.7, 2.9/3.1 | 114, 80, 71 |
| all | 8 | .7/2.0, 1.3/2.2, .9/2.1 | .6/.7, .9/1.0, .9/1.0 | 5.9/5.9, 5.2/5.6, 5.4/5.5 | 2.0/2.0, 2.5/2.5, 2.6/2.6 | 43, 50, 44 |
| ring | 32 | 3.3/6.3, 4.2/7.8, 3.0/5.7 | 1.5/1.1, 1.4/2.0, .9/1.4 | 20.5/20.7, 8.1/16.5, 7.2/12.9 | 15.4/15.4, 7.4/9.4, 3.8/5.2 | 93, 57, 57 |
| all | 32 | 1.3/3.8, 1.9/3.8, 2.2/4.2 | .5/1.3, .6/1.2, .7/1.6 | 7.0/7.6, 5.4/7.0, 6.1/7.0 | 1.4/1.3, 2.6/2.3, 2.2/2.0 | 23, 27, 24 |

**Rows of the lines, for each family, R and s**
- **s = 4, near the truth** (within 5% at both rungs, all draws, worse ruler): **ring at R = 8, all at R = 8, all at R = 32.**
- s = 4, ring at R = 32: **can't tell** (5.7 to 7.8% at M = 12).
- **s = 3, settles to a wrong answer** (M 11 to 12 under 1%, miss above 5%, two draws or more): ring at R = 8 on .6 F; all at R = 8 on 1 F. At R = 32 it hasn't settled: can't tell, and it isn't near.
- *s = 3 settles to different answers on the two rulers* (all, R = 8: about 2.5% off on .6 F, 5.6% on 1 F). So at too small an s the ruler decides the answer. Nothing forces it.

**What must be read with it**
- On 1 F, s = 4 hasn't settled: from M = 11 to 12 it moves by 1.4 to 10%. "Near at 11 and 12" is what the line asks; it isn't a limit. On .6 F at R = 8 it has settled (.2 to .7%), .4 to 1.0% from the truth, about the truth's own error.
- "All" at R = 32 is a milder case: "all equal" is 23 to 27% off there, against 57 to 93% on the ring.
- At n = 10 and M = 12 the cut keeps 133,441 of 646,646 functions. The gain only comes at large n: about n^s/s! times a power of M. For n = 100, M = 12, s = 4: 2e9, less by about n if only waves that sum to zero are kept. For a resolved wall flow (5780 waves, `judge/push_what_is_possible_audit.md`) that is out of reach.
- My guess (s = 4 does at a given rung in both; s = 3 settles to a wrong answer) was half right.

**Limits.** n = 10 for the truth, 12 at most; equal losses; stirring 4 to 1; every wave stirred; three draws; energies only; no chance kept positive; no shear, no real waves, no wall. Nothing here is about a flow.
**Next, lines first.** The things that broke earlier forms: unequal losses, one unstirred wave, a mean flow that feeds. If s = 4 survives those, real waves.

## Lab book entry: few waves at a time (Oddny, version 9, 29 December 2026)
**Question.** Where every wave meets every other, can the exact law of chances still be cut by how many waves act together?
**Reasoning.** Equal-energy ladder, functions of at most s waves anywhere. Against the whole ladder at one rung; then against random paths up to rung 12.
**Outcome.** Partners don't raise the s needed by more than 1. s = 4 is within 5% of the truth at rungs 11 and 12 on "all" at R = 8 and 32 and on the ring at R = 8; ring at 32 can't tell. s = 3 settles to a wrong answer at R = 8.
**Label.** SCREEN; with a judge.
**What broke.** The fear that the ring was a kind case.
**What it taught.** The cut in s and the cut in rungs are two limits with different errors: too few rungs show as an odd-even swing, too few waves as a settled wrong answer that depends on the ruler. Two rulers that agree are a sign that s is large enough.
