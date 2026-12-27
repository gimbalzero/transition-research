# Search 6, net A: status
Started 10:22 UTC, 26 December, commit 8c3e8972; log: [A_along.log](A_along.log).
## The word, 22:26 UTC: **"not finished"**
**No answer on whether form 1c has a steady state with swirls and no stirring at Re_tau 150.** Net A used up its 12 hours of running (the clock is read between evaluations, so it ran 6 minutes over; the solve under way was dropped). The program's full word, with the box it holds for, is at the foot of the log.

| | |
|---|---|
| Last kept state, the 23rd | energy **0.2492**, stirring q **+0.0011**, 1.0% of the supply |
| Path planned to | energy 24, so it covered about 1% of the energy range |
| Returns to zero stirring | none met; nothing follows from that |
| What stopped it | the inner linear solves, from energy 0.23 on: 19 tries failed, one more was dropped; steps fell from 0.25 to under 0.0001. **Cause not found.** A place is named, with the memory held: [stall.md](stall.md). ~~Cause, found afterwards: the rounds' own linear system passes through zero, in the waves (4, 0) and (4, 4)~~ (withdrawn after the audit) |

**Beside the word, always:**
- **States 15 to 23 aren't states of possible averages** in 2 to 5 of 126 blocks. For the last three (21 to 23) the ruled line sees it too (wave (4, 4), down to -0.015 of its own largest; line -0.01); an earlier version of this page said the ruled lines don't see it, which held up to state 20. Details: [negative.md](negative.md).
- The word lists "q turns: largest at energy 0.249". **Not evidence of a turning:** q falls by 1.4% from state 19 to 23, and the path's line allows about 10% of the stirring here.
- Up to there the state is the laminar answer, scaled: q/E stays 0.0045 to 0.0046 from energy 0.06 on.

**Repeats** (borders 1e-7 and 1e-8, ages "fine", net B1): not started. They are there to check an answer, and there is none. The ruling allows them after this word; whether to run them is the coordinator's decision. My advice: no, as the same inner solve would most likely stall again. First its cause; a changed solver is a new search and needs its own ruling.
**Seen before the word, deciding nothing (left as written):**
- Stirring over energy, q/E, is 0.0046 in the first 15 states, within 1%, and no wave's share of the energy moves by more than 0.2 points. So far this is still the laminar answer, scaled: no sign of a turning.
- The line on the path (1e-3 of the supply) is 10% of the stirring here, as stirring is only 1% of the supply. So jitter of 1% in q/E means nothing. At a return the lines are ten times tighter.
- The failure sits in the inner linear solve, which holds the memory fixed. So cuts switching on and off (my hint in [last_age.md](last_age.md)) can't be its cause directly. Cause open. (Still open: [stall.md](stall.md). ~~Found since.~~ Withdrawn.)
**Machine (asked by Ada, 15:50 UTC):** Intel Xeon 2.10 GHz (avx512f, amx). The machine was last started at 09:57:08 UTC, net A at 10:21:47, and it is still the same process: no move, no restart, no resume. The looks on copies (`last_age.py`, `inner_look.py`) ran on this machine too, after that start. **Basis check: clear.** Energy and largest <uv> of all 16 kept states, worked out anew, are what the run wrote down, to the last digit; a control with signs turned is 30% off ([program](basis_check.py), [log](basis_check.log); Emmeline's tool reads real-time states only, so this asks its question of mine). Search 5 was one process from a fresh start; nothing was continued from it.
If the machine stops and net A has to go on from its saved state, `basis_check.py` comes first; if it isn't clear, the run isn't continued.
