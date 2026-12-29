# Four waves at a time on the hard cases (Oddny, 29 December 2026)
**SCREEN, one hand, unjudged. Only case *both* is read so far;** the other three wait for 12 truths that are being redone. Lines: [hard_lines.md](hard_lines.md), pushed at 92b13fd, Ada's case and the yardsticks added at 543bbe4, before their runs. `hard.py.txt`, `pairs.py.txt`, logs `hard*`, `pairs*`.

## Case *both*: losses 5, 1, 1, ... and two unstirred waves (Ada's; read first)
Worst energy miss in %, ten waves, s = 4. **1 F counts.** Pairs: the pair closure with whole memory, on the same truth.

| net, R | draw | 1 F, M = 11 / 12 | .6 F, M = 11 / 12 | pairs | "all equal" |
|---|---|---|---|---|---|
| all, 8 | 1 | 1.4 / 5.2 | 1.4 / 1.5 | 10.9 | 71 |
| | 2 | 1.5 / 4.4 | .7 / 1.3 | 8.6 | 70 |
| | 3 | 1.7 / 5.1 | .9 / 1.7 | 8.2 | 69 |
| ring, 8 | 1 (truth being redone) | 10.5 / 13.0 | 3.6 / 3.4 | 9.3 | 157 |
| | 2 | 18.4 / 7.7 | 5.3 / 3.0 | 19.5 | 595 |
| | 3 | 3.6 / 4.0 | .9 / .9 | 16.9 | 136 |
| all, 32 | 1 | 3.9 / 7.7 | 2.1 / 3.0 | 5.7 | 41 |
| | 2 | 5.0 / 7.4 | 2.2 / 2.5 | 5.9 | 42 |
| | 3 | 3.9 / 7.7 | .9 / 2.9 | 5.5 | 42 |
| ring, 32 | 1 | 14.2 / 19.6 | 6.9 / 7.6 | 9.3 | 125 |
| | 2 | 26.8 / 13.0 | 11.2 / 6.7 | 16.2 | 444 |
| | 3 | 5.1 / 6.3 | 2.2 / 1.8 | 22.0 | 123 |

**Every row of the lines that applies**
- **Ring at R = 32: fails** by rung 12 (over 10% in two draws).
- All at R = 8: **can't tell,** 5.2 and 5.1% where the line is 5. All at R = 32: **can't tell.** Ring at R = 8: **can't tell** (one draw over 10%, and its truth is being redone).
- "Near the truth": **nowhere.** "Impossible answer": **nowhere,** the least energy is .28.
- **Against pairs** (smaller worst miss in all three draws, counting ruler, rung 12): nearer only for *all* at R = 8. **On *all* at R = 32 the pair closure is nearer in all three draws; on the ring at both R it is nearer in one draw.** By the lines the cut has bought nothing there.
- *On .6 F the cut is nearer than pairs in all twelve nets, by 1.2 to 19 times.* That ruler doesn't count, and the gap between the two rulers is the ruler trouble itself.
- **What is to blame:** at n = 8 and rungs 6 and 7 four waves differ from the whole ladder by under 5% in 38 of 48 readings, and by up to 9.3%, mostly at rung 6 on the ring. *So mainly the rungs,* and on the ring at rung 6 the four waves as well.
- On 1 F the answer still moves by 5 to 30% from rung 11 to 12: nothing has settled there.

**In words:** on the case that broke the project's other forms, four at a time gives no impossible energies, but on the setting that counts it isn't near the truth by rung 12, and it is nearer than pairs with their memory in 7 of 12 nets, reliably (all three draws) only where every wave meets every other at R = 8.
