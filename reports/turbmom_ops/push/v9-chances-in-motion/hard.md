# Four waves at a time on the hard cases (Oddny, 29 December 2026)
**JUDGED: UPHELD WITH LIMITS (Ragnfrid, [report](../../judge/v9_hard_cases_audit.md), whose wordings bind; programs `judge_programs/ragnfrid_*`).**
- **May be said.** "By its frozen lines, at rungs 11-12 and on the worse of two rulers: near with unequal losses at R = 8 on both families (also the base on ring 8 and all 8, 32); fails on unstirred/ring/32, uneven/ring/32, uneven/all/32, both/ring/32; no negative energy; the rest can't tell." "At rung 12 the cut is nearer than pairs in all three draws in 8 of 16 hard cells, and on all at R = 32 pairs are nearer in 11 of 12 hard draws; **at rungs 11 and 13 the cut is nearer in all 12.**" "The pair closure with whole memory used here is correct on these nets" (the judge's own solver, 60 nets, .7%; other starts give the same answer).
- **Struck: "mostly the rungs are to blame, not the four waves", "the hard cases slow the rungs, not the waves".** At rungs 6 and 7 of eight waves the cut leaves out only 12 to 21% of the functions; at rung 12 of ten waves it leaves out 79%. At higher rungs four waves are up to 11% from the whole ladder. *Which limit is to blame isn't known.*
- **Struck: "has bought nothing"** without "at rung 12". Who is nearer flips from rung to rung.
- **Limits.** No miss here is converged; at rung 11 the two uneven fails wouldn't be fails, and uneven on *all* at R = 32 doesn't persist at rungs 13 and 14 (the three on the ring do). The ruler against theta* moved with the case (1.6 to 2.0), so "unstirred" and "uneven" aren't apart from it.
- *Not checkable:* that nothing was read before the redo was written down.

**SCREEN.** Lines: [hard_lines.md](hard_lines.md), pushed at 92b13fd; Ada's case and the yardsticks added at 543bbe4; the redo of noisy truths at the commit after, all before their runs or before anything was read. `hard.py.txt`, `pairs.py.txt`, read by `hard_read.py.txt` into `hard_read.log.txt`. Case *both* was read first, as the lines ask, with one truth still being redone; that net now reads 12.9% where it read 13.0. *13 truths were redone with 100000 paths, the first set is kept; none is over the .5% gate now.*

**In three lines.** (1) Near the truth holds in 5 of 20 cells of case, family and exchange: three on the easy nets, two with unequal losses alone. It fails in 4: uneven stirring and Ada's case and unstirred waves on the ring at R = 32, uneven stirring on *all* at R = 32. (2) No energy is ever negative. (3) Where every wave meets every other at R = 32, the pair closure is nearer in 11 of the 12 hard draws.

Worst energy miss in % at rung 12 (three draws), ten waves, s = 4, **the worse of two rulers, which counts;** pairs: the pair closure with whole memory.

| case | net, R | four at a time | .6 F alone | pairs | by the lines | nearer than pairs |
|---|---|---|---|---|---|---|
| base | ring 8 | 2.0, 4.1, 2.9 | .7, .5, .4 | 7.1, 18.9, 15.0 | **near** | 3 of 3 |
| | ring 32 | 6.3, 7.8, 5.7 | 1.1, 2.0, 1.4 | 6.7, 22.9, 19.6 | can't tell | 3 |
| | all 8 | 2.0, 2.2, 2.1 | .7, 1.0, 1.0 | 5.5, 6.4, 5.9 | **near** | 3 |
| | all 32 | 3.8, 3.8, 4.2 | 1.3, 1.2, 1.6 | 4.5, 4.9, 5.1 | **near** | 3 |
| loss: two waves at 5 | ring 8 | 3.4, 4.1, 3.3 | .5, .4, .4 | 8.2, 18.2, 14.3 | **near** | 3 |
| | ring 32 | 6.5, 7.0, 6.7 | 1.9, 2.0, 2.1 | 7.6, 18.7, 17.2 | can't tell | 3 |
| | all 8 | 2.5, 2.5, 2.6 | 1.2, 1.1, 1.0 | 5.1, 6.2, 5.5 | **near** | 3 |
| | all 32 | 5.1, 4.0, 5.0 | 1.6, 1.2, 1.7 | 4.4, 4.5, 4.9 | can't tell | **1** |
| unstirred: two waves at F = 0 | ring 8 | 10.4, 8.4, 4.9 | 1.7, 2.7, 1.4 | 20.8, 18.1, 18.1 | can't tell | 3 |
| | ring 32 | 17.9, 15.3, 8.9 | 5.8, 6.7, 2.7 | 16.5, 15.7, 20.7 | **fails** | 2 |
| | all 8 | 5.6, 5.1, 5.8 | 2.2, 2.5, 1.7 | 12.7, 9.6, 8.4 | can't tell | 3 |
| | all 32 | 9.1, 9.1, 9.3 | 3.6, 3.1, 2.6 | 9.1, 6.2, 6.4 | can't tell | **0** |
| uneven: 16 to 1 | ring 8 | 6.7, 13.1, 9.3 | 1.4, 2.7, 1.5 | 20.8, 38.1, 27.8 | can't tell | 3 |
| | ring 32 | 17.1, 21.5, 15.2 | 3.8, 7.5, 4.8 | 16.5, 41.8, 34.2 | **fails** | 2 |
| | all 8 | 7.3, 5.9, 6.2 | 1.8, 2.5, 2.0 | 10.4, 12.9, 11.1 | can't tell | 3 |
| | all 32 | 10.6, 10.2, 9.9 | 3.2, 3.3, 3.4 | 7.5, 8.4, 7.8 | **fails** | **0** |
| both: 5, 1, 1 and two unstirred | ring 8 | 12.9, 7.7, 4.0 | 3.3, 3.0, .9 | 9.3, 19.5, 16.9 | can't tell | 2 |
| | ring 32 | 19.6, 13.0, 6.3 | 7.6, 6.7, 1.8 | 9.3, 16.2, 22.0 | **fails** | 2 |
| | all 8 | 5.2, 4.4, 5.1 | 1.5, 1.2, 1.7 | 10.9, 8.6, 8.2 | can't tell | 3 |
| | all 32 | 7.7, 7.3, 7.7 | 3.0, 2.5, 2.9 | 5.7, 5.9, 5.5 | can't tell | **0** |

Rung 11 stands in `hard_read.log.txt`; "near" needs both rungs. "All energies equal" is off by 23 to 884%.

**Every row of the lines that applies**
- *Near:* loss at R = 8, both families. *Fails:* unstirred ring 32, uneven ring 32, uneven all 32, both ring 32. *Impossible answer:* nowhere (least energy .12). The rest: can't tell.
- *Against pairs, by the lines* (all three draws): nearer in 8 of the 16 hard cells of case, family and R, all at R = 8 but one (loss, ring, 32). **On *all* at R = 32 the cut has bought nothing in any hard case.**
- *Fails on unstirred:* Ada was told of case *both* at once; the pure unstirred case fails on the ring at R = 32 too.
- **Which limit is to blame** (n = 8, rungs 6 and 7): four waves are within 5% of the whole ladder in 165 of 192 readings, at worst 11.0%. So mostly the rungs. Exceptions gather on *unstirred, all, R = 8* (5 of 12 over 5%) and *uneven* and *both* on the ring at R = 32 (4 of 12 each).
- *What it decides, from the lines:* "near in all three cases on all at R = 32" isn't met, so no feeding mean flow. "Fails on uneven with the ladder to blame: the rungs, tied to the ruler, are the wall": met.
- My guess (loss near or can't tell; unstirred can't tell; uneven fails, the ladder to blame) was right but for unstirred on the ring at R = 32, which fails.

**What must be read with it**
- *The ruler again.* On .6 F alone the cut is within 5% at rung 12 in 17 of 20 cells and nearer than pairs in all 60 nets. It doesn't count, and nothing forces it.
- *Case uneven is milder than its name:* half the waves are stirred at 16, so theta* is 8.5, not far below the largest F. Nets B and C of [pace.md](pace.md), one wave at 16, were harder.
- *The pair closure* solves here without stirred waves being a trouble I saw: one start only, energy balance 5e-4 at worst. Our record warns of other solutions with unstirred waves ([memory_record.md](memory_record.md)); **not looked for here.**
- Pairs do best where partners are many, as Eydis's judged limit says they should.
- Ten waves, made-up couplings, energies only, no shear, no real waves.

## Lab book entry: four waves at a time on hard cases (Oddny, version 9, 29 December 2026)
**Question.** Does the ladder cut to four waves at a time survive unequal losses, unstirred waves and uneven stirring, and does it beat pairs with their memory?
**Reasoning.** Same cut, ruler and rungs as on the easy nets; one thing changed at a time, then Ada's case with two together; the worse of two rulers counts.
**Outcome.** Survives unequal losses at R = 8. Elsewhere can't tell or fails by rung 12; no impossible energies. No gain over pairs where every wave meets every other at strong exchange.
**Label.** SCREEN; with a judge.
**What broke.** "Four at a time works" as more than a statement about easy nets.
**What it taught.** The hard cases slow the rungs, not the waves. A ruler nothing forces decides whether the same method looks good or bad. Put the pair closure on the same truth from the start.
