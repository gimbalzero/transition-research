# Search 6, net A: status
Started 10:22 UTC, 26 December, commit 8c3e8972; log: [A_along.log](A_along.log).
**11:59 UTC: running**, 15 states, energy 0.229, stirring 1% of the supply. The 15th solve took 64 minutes and settled. The 16th failed after 14 minutes: its linear solve left 0.23 after 30 inner steps (line 0.1). The step is halved, the first of at most five in a row.
**Expected end:** at this pace "stopped" or "not finished", not energy 24 (about 20 states away). Latest end: 07:30 UTC on 27 December.
**Seen before the word, deciding nothing:**
- Stirring over energy, q/E, is 0.0046 in all 15 states, within 1%, and no wave's share of the energy moves by more than 0.2 points. So far this is still the laminar answer, scaled: no sign of a turning.
- The line on the path (1e-3 of the supply) is 10% of the stirring here, as stirring is only 1% of the supply. So jitter of 1% in q/E means nothing. At a return the lines are ten times tighter.
- The failure sits in the inner linear solve, which holds the memory fixed. So cuts switching on and off (my hint in [last_age.md](last_age.md)) can't be its cause directly. Cause open.
