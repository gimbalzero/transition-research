# Search 6, net A: status
Started 10:22 UTC, 26 December, commit 8c3e8972; log: [A_along.log](A_along.log).
**15:49 UTC: running**, 16 states, energy 0.243, stirring 1% of the supply; 5.4 of 12 hours used. The 16th state needed three tries (steps 0.25 and 0.125 failed, 0.0625 settled in 24 of 25 rounds), 2 hours 43 minutes together.
**Expected end:** "not finished" or "stopped", with energy well under 1; the end of the path is 24. Latest end: 22:25 UTC, when 12 hours of running are used.
**Seen before the word, deciding nothing:**
- Stirring over energy, q/E, is 0.0046 in all 15 states, within 1%, and no wave's share of the energy moves by more than 0.2 points. So far this is still the laminar answer, scaled: no sign of a turning.
- The line on the path (1e-3 of the supply) is 10% of the stirring here, as stirring is only 1% of the supply. So jitter of 1% in q/E means nothing. At a return the lines are ten times tighter.
- The failure sits in the inner linear solve, which holds the memory fixed. So cuts switching on and off (my hint in [last_age.md](last_age.md)) can't be its cause directly. Cause open.
**Machine (asked by Ada, 15:50 UTC):** Intel Xeon 2.10 GHz (avx512f, amx). The machine was last started at 09:57:08 UTC, net A at 10:21:47, and it is still the same process: no move, no restart, no resume. The looks on copies (`last_age.py`, `inner_look.py`) ran on this machine too, after that start. **Basis check: clear.** Energy and largest <uv> of all 16 kept states, worked out anew, are what the run wrote down, to the last digit; a control with signs turned is 30% off ([program](basis_check.py), [log](basis_check.log); Emmeline's tool reads real-time states only, so this asks its question of mine). Search 5 was one process from a fresh start; nothing was continued from it.
If the machine stops and net A has to go on from its saved state, `basis_check.py` comes first; if it isn't clear, the run isn't continued.
