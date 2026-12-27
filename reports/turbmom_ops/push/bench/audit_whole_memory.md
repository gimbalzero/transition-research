# For the audit: RT6, every birth kept, to t = 10 (Emmeline, 27 December, 01:41 UTC)
**JUDGED: UPHELD WITH LIMITS** (Hartwig, `judge/push_bench_whole_memory_audit.md`, on d6f044e9; branch `claude/upbeat-ptolemy-prz23u`). The judge's wording and corrections are entered and marked. Read by the frozen lines of [real_time.md](real_time.md) sections 3 and 4a. **The reader wasn't blind:** I knew RT1, RT2, RT4, RT4x, RT5, RT5x and RT3's dropped numbers. `tools/v2_bench_whole_memory.py` was written after RT6 was read; it decides no word and no line.

## The answer
**Word: "ran to its end"**, which by itself says nothing. Row guard clear, WORD line there (89a563d1 on `claude/push-rt6`, program bde046e6; one restart of the machine at t = 4.60, basis the same at all births checked).
**By the frozen 5% line neither cut run agrees with it.** Largest <uv> is off by up to 8.9% with the memory cut at 1.5 units and by up to 7.2% with it cut at 3. **So the agreement of the two cut runs with each other, within 3%, didn't show that the cut does little: it changes the course of <uv>.** *(Judge: said of an effect only; the size of the dropped part is figure P, closed.)*

**What section 4a then allows:** RT1 and RT4x keep the subject "form 1c with its memory cut at 1.5 [3] units", now because this line was missed and no longer only because the memory figures are closed. The figures can't change that.

**The sentence, the judge's; it replaces mine:**
> "Screen-grade, one start, one box, one coarse net, with the bench's border and birth rule, past t = 8 at step 0.02 only: a run of the bench's program that keeps every birth stays within 5% of the runs with the memory cut at 1.5 and at 3 units until t = 7.2 and 7.5. After that, up to t = 10, its largest <uv> is lower by up to 8% and 7%, so by the frozen line neither cut run agrees with it (8.9% and 7.2%); at t = 10 the cut at 1.5 is back within 5%. Its dip is deeper than any of the cut runs after t = 5, which no shift in time makes. So the course of this one history between t = 5 and 10, above all of <uv>, depends on where the memory is cut; the size of that wasn't tested at another step or border. It ends in the middle of a rise, with energy 28 to 31% above the exact equations on the same waves (128 draws on average, one common mean flow, no plane-average swirl). Whether its swirls last from t = 10 to 20 was not tested; 'lives for 20 units' is said of the two cut runs only."

**The subject, ruled:** "a run of the bench's program that keeps every birth". The last paragraph of section 4a binds until the owner has answered and the coordinator has lifted it in writing. The page may say that the program steps form 1c's equations with the bench's border and birth rule, not "form 1c does ...". "Drops no memory" was wrong: motions under the border have none.
**May not be said:** "the dropped memory is large"; "the cut doesn't make the excess"; a trend with the window; anything past t = 10 with every birth kept; that memory fades or lasts.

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
| At t = 10 (added, the judge) | -4.4%; +4.7%: **back inside the line** | -2.1%; +5.6% |
| Mean, t = 5 to 10 (the judge) | +2.7%; +5.4% | +2.2%; +4.5% |

In energy RT4x never passes 5%, RT1 only from t = 7.64 to 8.46.

| At t = | 2 | 4 | 6 | 8 | 10 | Rise of ln(energy) in the last unit |
|---|---|---|---|---|---|---|
| Energy: RT6, every birth kept | 2.35 | 4.37 | 3.30 | 3.55 | **4.40** | **+0.127** |
| RT4x, 3 units | 2.35 | 4.37 | 3.37 | 3.67 | 4.31 | +0.081 |
| RT1, 1.5 units | 2.35 | 4.45 | 3.38 | 3.73 | 4.21 | +0.049 |
| Exact runs E1 to E3 | 2.82 | 3.68 to 3.83 | 3.34 to 3.41 | 3.37 to 3.41 | 3.36 to 3.44 | - |
| Largest <uv>: RT6 | 0.463 | 0.773 | 0.630 | 0.573 | 0.611 | - |
| RT4x; RT1 | 0.463; 0.464 | 0.775; 0.792 | 0.645; 0.646 | 0.606; 0.616 | 0.646; 0.640 | - |

*Largest <uv> can't be compared with the exact runs in size:* theirs is given over a number that they withhold on purpose.

## What it changes (points 1 to 4 as corrected by the judge)
1. **RT4x's page.** "3 units is enough" and "the memory hardly matters" are contradicted, for <uv> between t = 7.5 and 10. That doesn't say that memory lasts.
2. **The excess of energy. My sentence "the cut isn't what makes the excess" is withdrawn.** Over the exact runs, per cent:

   | t | 6 | 7.5 | 8 | 9 | 10 |
   |---|---|---|---|---|---|
   | RT6 | -3 to -1 | 2 to 3 | 4 to 5 | 14 to 15 | 28 to 31 |
   | RT4x, 3 units | -1 to +1 | 6 to 7 | 8 to 9 | 17 to 18 | 25 to 28 |
   | RT1, 1.5 units | -1 to +1 | 7 to 8 | 10 to 11 | 17 to 19 | 22 to 25 |

   Around t = 8 the cut runs' excess is about twice RT6's, so the cut makes part of it there. What may be said: "an excess of this size also appears at t = 10 with every birth kept, so it doesn't need the cut; whether it stays, and what makes the late one, isn't known."
3. **Swings.** The dip is deeper and the rise after it steeper with more memory kept (steepest unit 0.073, 0.088, 0.127). Three runs from one start: an observation. RT6's rise isn't over, and a slope in mid-swing is no evidence for any word.
4. **RT6x** ([rt6x_plan.md](rt6x_plan.md)): the launch condition is met, but its lines can't be used as they are. The coordinator decides after RT1w.

## What it can't show
- Which old motions make the difference, or whether memory fades or lasts. The figures P, Q and K are **not opened, waiting for the owner**; only the hash of RT6's is known.
- Anything after t = 10, a steady state, or that RT6 "lives" or "grows": those words need t = 20.
- That the difference isn't partly step, border or birth rule *with every birth kept*: these were tested with the short cut only (half step up to 1.7%, border 0.06%; *since RT2x, to t = 17: energy up to 2.6%, <uv> between t = 8 and 10 up to 1.2%*). The misses lie 3.9 and 2.2 points over the line, so RT4x's "over 5%" isn't safe against an untested step error (the judge).
- Another start: the first births RT4x drops are those of the made-up, violent one.

## Where I would attack this
1. **A shift in time?** The runs part during a swing, where a small delay makes a large difference. The dip in <uv> comes at 7.50, 8.02 and 8.40 with memory 1.5, 3 and whole. But its depth differs too (0.614, 0.606, 0.571), which no shift makes; the judge agrees, and says that for energy timing explains a good part. The frozen line takes none off.
2. **May the subject be "form 1c"?** Ruled: no, see above.
3. **One restart,** at t = 4.60, before the parting from RT4x passes 1% (4.88). The basis check found no difference, and the track has no jump there.
4. **The energy budget doesn't see the memory,** so its 0.03% doesn't vouch for how old births are treated.

## How to check it
`run_logs/RT6.log` and `.csv`; all numbers above but the exact runs': [RT6_compare.log](run_logs/RT6_compare.log). Exact runs: `push/exact-control/tracks/` on `claude/push-exact-control`.

**Not claimed:** friction, a profile, a real channel, any row, version 1; right or wrong.

**Added 27 December after the late checks (Leopoldina, `judge/push_bench_late_checks_audit.md`; the ruling above stays as it was written):** "past t = 8 at step 0.02 only" now reads "all at step 0.02; half a step was tried with the cut at 1.5 only". The step's effect with the cut at 1.5 is at most 1.7% to t = 8, 2.6% (energy) at t = 9.56, and at most 0.6% from t = 12 to 17: it swells in the rise and falls back.
