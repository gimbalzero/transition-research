# Does sharing the streaks repair the pair closure between walls? Lines (Solvor, 29 December 2026, asked by Ada)
**Written before the runs. All numbers will be screen-grade; none enters a rule.** Question: on one and the same small net, is the pair closure's process nearer to the flow when mean, streaks and rolls are shared and unsigned? And do rolls live without the random push? What is known by hand: [shared_streaks.md](shared_streaks.md).

**Flow.** No-slip walls, push 1, Re_tau 90, waves 2 pi / k_x by k_z = 2, 4; the smallest nets on which flow and copies lived before (`../walls-by-copies/page.md`). No benchmark row; the row guard runs on every solve. The nets are far from converged: **the measure is the flow on the same net, not the fluid.**

| Arm (`programs/share.py`, solver unchanged) | Streaks and rolls | Waves on waves | Push on streaks and rolls |
|---|---|---|---|
| true | the flow, one copy | true | whole |
| all | each copy its own, signed | signed | signed, as in `walls-by-copies` |
| **share** | one for all copies, unsigned | signs from (k_x, copy) | average only |
| own (control) | each copy its own, unsigned | the same signs | whole |

*own* and *share* differ in sharing alone: the random push, and the common ride across copies. *all* and *share* differ in the signs as well, so a gain says "share is nearer", not which change did it.

| Net | k_x | Motions a wave | Arms, copies |
|---|---|---|---|
| A | 1, 2 | 16 | true; all, share, own at M = 8 and 16 |
| B, box twice as long | .5, 1, 1.5, 2 | 16 | true; all, share at 8; **border:** share with k_x = .5 shared too, at 8 |
| C | 1, 2 | 24 | true; all, share at 8 |

Two starts each, with their own sign draws. To t = 600 (h/u_tau), read from 150.

**Measured,** as ln(arm / flow): *flow rate* (the push is fixed, so this is how well momentum is carried), energy of rolls, of streaks, of waves. Only the first two decide.

## Words (`programs/share_read.py`)
**1. Gain,** at M = 16 on net A; d = |miss of all| - 2 |miss of share| in the flow rate, bars two standard errors.

| If | Word | What we do |
|---|---|---|
| miss of all plus its bar under .05 | NOTHING TO GAIN | this flow can't tell; no second flow without a new reason |
| d above its bar | GAIN: sharing at least halves the miss | the combination goes on, with 2 and 3 below |
| d under minus its bar | NO GAIN | the combination stops here; the assumption that broke: the pairs' miss sits in how streaks are treated |
| else; or an arm dies (energy under .1 while read) | NO DECISION; DIES | reported; no more runs on this net |

**2. Rolls,** energy over the flow's for endlessly many copies (straight line in 1/M through 8 and 16): HOLD if above .5 less its bar, STARVED if below .5 with it, else no decision. STARVED is laid to sharing only if *own* HOLDs. HOLD doesn't say the lost push is small, only that rolls live without it here.

**3. Ada's two dials,** at M = 8. The border one wave further along the stream (net B); the box twice as long (A against B, border at 0). Each moves the flow rate by |ln|; against the gain |miss of all| - |miss of share| on net B: MOVES if larger by more than the bar, STANDS if smaller by more than the bar. **One MOVES: it stops, whatever 1 says.** The border and the box are then a hidden dial.
In net A the partners k_x = .5, 1.5 are missing, so the box dial also carries the change of net.

**UNCONVERGED** if word 1 differs between M = 8 and 16, between nets A and C at M = 8, or with blocks of 25 or 100 units or reading from 250. A flow that dies on its net: NOT RUN.
**Bars:** blocks of 50 units, one left out at a time; not less than the spread of the two starts gives. With two starts that spread is itself rough.

**Checks** ([log](logs/share_checks.log.txt)): the exchange pays nothing in total (1e-17 of its size), the shared part stays the same in all copies, and with all copies alike streaks and rolls feel exactly the flow's push, in every arm and net. Ten made-up sets of runs give the expected words ([log](logs/share_cases.log.txt)).
**Pilot** (net A, seed 11, M = 4, to 300, not used in the verdict; it printed bars only, [log](logs/share_pilot.log.txt)): about .005 on the flow rate, .03 on rolls. So the words will turn on the marks, not on noise.
**Cost:** about 8.3 core hours by a timing; stopped at 10. The runs save every 10 units and go on when called again.

## Choices nothing forces
.5, .05, 150, 600, the blocks; the flow rate as the deciding number; Re_tau 90; signs from (k_x, copy), one drawing rule; k_x = .5 as "next wave"; M. None enters an equation.
## What it can't say
Anything about the fluid (nets not converged), other speeds, a wall law, which of the two changes makes a gain, a cause for starved rolls beyond "sharing, on this net". A GAIN is no evidence that the combination is the equation: it misses an exact demand (shared_streaks.md, 5).
