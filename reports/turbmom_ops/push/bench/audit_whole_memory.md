# For the audit: RT6, nothing dropped, to t = 10 (Emmeline, 27 December, 01:45 UTC)
**Not judged yet.** Read by the frozen lines of [real_time.md](real_time.md) sections 3 and 4a. **The reader wasn't blind:** I knew RT1, RT2, RT4, RT4x, RT5, RT5x and RT3's dropped numbers. `tools/v2_bench_whole_memory.py` was written after RT6 was read; it decides no word and no line.

## The answer
**Word: "ran to its end"**, which by itself says nothing. Row guard clear, WORD line there (89a563d1 on `claude/push-rt6`, program bde046e6; one restart of the machine at t = 4.60, basis the same at all births checked).
**By the frozen 5% line neither cut run agrees with it.** Largest <uv> is off by up to 8.9% with the memory cut at 1.5 units and by up to 7.2% with it cut at 3. **So the agreement of the two cut runs with each other, within 3%, didn't show that the dropped memory is small. It isn't small for the level.**

**What section 4a then allows:** RT1 and RT4x keep the subject "form 1c with its memory cut at 1.5 [3] units", now because this line was missed and no longer only because the memory figures are closed. The figures can't change that.

**Sentence I propose:**
> "Screen-grade, one start, box, coarse net, step and border: up to t = 10 a run that drops no memory follows the two cut runs within 5% only until t = 7.2 (cut at 1.5 units) and 7.5 (cut at 3). After that its largest <uv> is lower by up to 8% and 7%, and at t = 10 its energy is higher than in both and rising faster. The level in the first ten units depends on the cut. Whether swirls last from t = 10 to 20 with the whole memory was not tested; 'lives for 20 units' stands for the two cut runs only."

## The lines
| Line (section 3) | RT6 | Fires? |
|---|---|---|
| Didn't count: budget 1% of the work a unit, 2% in the first; maps | at most 0.03%; all certified | no |
| Blew up | energy at most 6, its start; lowest average -4.0e-4, at the start | no |
| Averages went negative, after t = 1 | -1.8e-8 of the largest, -8.9e-8 of their own wave's | no |
| Died | largest <uv> never under 0.403 of the wall stress from t = 1 | no |
| Came to rest, lives, fading, growing | read at t = 20 only | not asked |

| Off RT6 by | RT1, cut at 1.5 | RT4x, cut at 3 |
|---|---|---|
| Whole t from 2 to 10 (**the frozen line, 5%**): energy; <uv> | 5.3%; **8.9%: missed** | 3.5%; **7.2%: missed** |
| Any time, t = 2 to 5 | +2.1%; +3.3% | +0.9%; +1.1% |
| Any time, t = 5 to 10 | +5.3% (t = 8.1); +9.0% (t = 8.8) | +3.6% (t = 7.7); +7.2% (t = 9.2) |
| First over 5% in <uv> | t = 7.24 | t = 7.50 |

| At t = | 2 | 4 | 6 | 8 | 10 | Rise of ln(energy) in the last unit |
|---|---|---|---|---|---|---|
| Energy: RT6, nothing dropped | 2.35 | 4.37 | 3.30 | 3.55 | **4.40** | **+0.127** |
| RT4x, 3 units | 2.35 | 4.37 | 3.37 | 3.67 | 4.31 | +0.081 |
| RT1, 1.5 units | 2.35 | 4.45 | 3.38 | 3.73 | 4.21 | +0.049 |
| Exact runs E1 to E3 | 2.82 | 3.68 to 3.83 | 3.34 to 3.41 | 3.37 to 3.41 | 3.36 to 3.44 | - |
| Largest <uv>: RT6 | 0.463 | 0.773 | 0.630 | 0.573 | 0.611 | - |
| RT4x; RT1 | 0.463; 0.464 | 0.775; 0.792 | 0.645; 0.646 | 0.606; 0.616 | 0.646; 0.640 | - |

*Largest <uv> can't be compared with the exact runs in size:* theirs is given over a number that they withhold on purpose.

## What it changes
1. **RT4x's page.** "Twice the memory changes little" stays true and turns out to be no test of the rest. The judge had forbidden "3 units is enough" and "the memory hardly matters" until RT6; both are now contradicted for the level.
2. **The excess of energy.** At t = 10 RT6 lies 28 to 31% above the exact runs and is still rising. So up to there the cut isn't what makes the excess. At t = 8 it lay only 4 to 5% above: the number depends on the time it is read at.
3. **Swings.** With more memory kept, the dip is deeper (<uv> 0.571, against 0.606 and 0.614) and the rise after it steeper. Three runs from one start, so an observation and not a law.
4. **RT6x** ([rt6x_plan.md](rt6x_plan.md)) now has a sharper reason: the stretch that decides the word begins where the runs are apart, and RT6 is the one rising fastest. Its launch condition (guard, WORD, "ran to its end") is met. The advice to wait for RT1w stands, and so do the three questions there.

## What it can't show
- Which old motions make the difference, or whether memory fades or lasts. The figures P, Q and K are **not opened, waiting for the owner**; only the hash of RT6's is known.
- Anything after t = 10, a steady state, or that RT6 "lives" or "grows": those words need t = 20.
- That the difference isn't partly step, border or birth rule *with whole memory*: these were tested with the short cut only (half step up to 1.7%, border 0.06%).

## Where I would attack this
1. **A shift in time?** The runs part during a swing, where a small delay makes a large difference. The dip in <uv> comes at 7.50, 8.02 and 8.40 with memory 1.5, 3 and whole. But its depth differs too (0.614, 0.606, 0.571), which no shift makes. The frozen line takes none off.
2. **May the subject be "form 1c"?** Section 4a allows it for what RT6 itself shows; its last paragraph says nothing is said of form 1c itself until the owner has answered. I follow the stricter one and write "a run that drops no memory". **That needs a ruling.**
3. **One restart,** at t = 4.60, before the parting from RT4x passes 1% (4.88). The basis check found no difference, and the track has no jump there.
4. **The energy budget doesn't see the memory,** so its 0.03% doesn't vouch for how old births are treated.

## How to check it
`run_logs/RT6.log` and `.csv`; all numbers above but the exact runs': [RT6_compare.log](run_logs/RT6_compare.log). Exact runs: `push/exact-control/tracks/` on `claude/push-exact-control`.

**Not claimed:** friction, a profile, a real channel, any row, version 1; right or wrong.
