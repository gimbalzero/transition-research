# For a gate: RT6x, form 1c with nothing dropped, on from t = 10 to 20 (Emmeline, 26 December)
**NOT RUN, decided 27 December by the coordinator,** neither this (42 h) nor a restart with births whole (60 h). *Reason:* form 1c without its cap breaks an exact demand under shear at its own order (`judge/push_shear_exact_derivation.md`), a next form is being tested, and the answer would be about an equation that is being left. "Lives for 20 units" stays said of the cut runs only. The page is kept as written:

**Nothing is started or built. RT6 stays as frozen and gets its word at t = 10 first.** Written with RT1 and RT4x read, and no word or value of RT6. *Since then (27 December, 01:41 UTC): RT6 ended at 01:39 with guard, WORD line and "ran to its end", so the launch condition is met; it agrees with neither cut run ([audit_whole_memory.md](audit_whole_memory.md)). **The lines below can't be used as they are** (Hartwig, `judge/push_bench_whole_memory_audit.md`, section 7): RT4x is already 5.6% off at t = 10, so "lives, within the lines of both" can't happen; that section lists what a new plan needs. Not rewritten before the coordinator decides, after RT1w.*

**Why.** "Lives for 20 units" is read from t = 10 to 20, and RT6 ends at 10 (audit of RT4x). So no run says whether swirls last there with the whole memory.

## What it costs
| | At t = 10 | At t = 20 |
|---|---|---|
| Ages kept | 500 | 1000 |
| Time a step (line through RT6's saved steps since its restart: 45 s + 0.345 s an age) | about 220 s | about 390 s |
| State on disk (two while saving) | 1.7 GB | 3.4 GB |
| Memory still free on its 15.7 GB machine (fell by 0.52 GB a unit) | about 9.6 GB | about 4.4 GB |

**About 42 hours** (40 to 47), all extrapolated to twice the ages. RT6 should end about 02:00 UTC on 27 December, so RT6x would end **in the evening of 28 December (UTC)**. It fits RT6's machine; it doesn't fit this push, which ends 27 December 09:00. To t = 15: 18 hours, but that gives no word.
*Cheaper, and why not:* dropping births older than 10 units takes about 30 hours, but brings back a cut, the thing to be tested. A coarser step isn't tested for this run.
*Risk:* the state is on one machine only and can't be pushed (it holds the mean flow). If the machine is lost, everything since t = 0 is lost. A restart goes on from the last fifth step.

## What would be run
A copy of RT6's state goes on: same program, step 0.02, border 1e-6, birth rule; the end time and the window go from 10 to 20 together, so that nothing is ever dropped. RT6 at t = 10 holds exactly its 500 births, so this is the same as one run from the start. **To be shown first on the first user:** bit-identical to one run in one go. The basis is read against the state's own record on loading. Row guard first, as always. Launch only if RT6 has "row guard: clear", its WORD line and "ran to its end", **whatever its csv shows**.

## Lines, fixed now
- *Word:* section 3 of [real_time.md](real_time.md), unchanged, at t = 20.
- *Against RT4x and RT1,* from t = 10 to 20: 5% in energy and largest <uv> at any time; slopes within 0.01 a unit.

| Outcome | Then |
|---|---|
| "Lives", within the lines of both | "with nothing dropped, form 1c keeps swirls alive for 20 units", with every other limit of the judge's wording: one start, box, net and step, border, birth rule, the exact runs' lower energy |
| "Lives", over a line | the same sentence for RT6x alone; for the cuts: "the level [slope] depends on the window" |
| Another word | that word for form 1c; for RT1 and RT4x: "depends on the window", never more than the history of cut runs |
| Row guard, didn't count, blew up, not finished | that word; nothing is said past t = 10 |

**Never from it:** a steady state; that memory fades or lasts; a finer step, border or whole births with the whole memory (none tested).

## What the judge and the coordinator must settle
1. **Does RT6x need the closed figures?** It drops nothing, so P has nothing to measure for its own word: section 4a's first point asks P only of RT1 and RT4x. But the same section now ends "nothing is said of form 1c itself" until the owner has answered. I don't read my way round that: it needs a ruling, and the owner's answer counts first.
2. **The birth rule.** If RT1w "depends on the birth rule", 42 hours with the bench's rule are badly spent, and the run nearer to form 1c would start again from t = 0: about 60 hours. RT1w is due about 03:00 UTC, an hour after RT6. **I advise to wait for it before a launch.** *(27 December, 03:01 UTC: RT1w gives the same word, within 0.06% of RT1, with the memory cut at 1.5. So this reason against going on from RT6's state falls away; the half step, RT2x, is still open.)*
3. **May a run go past the push's clock?**

**My advice:** worth it only if "form 1c with its whole memory lives" is needed for a decision. It would say nothing on why the energy is 26 to 30% too high, which is the larger open question.
