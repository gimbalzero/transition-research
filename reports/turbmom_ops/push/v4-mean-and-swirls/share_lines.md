# Does sharing the streaks bring the pair closure nearer to the flow between walls? Lines (Solvor, 29 December 2026, asked by Ada)
**Second version, cleared with limits at the second [gate](../../judge/v4_share_runs_gate_2.md) on two small changes, both made; the first [gate](../../judge/v4_share_runs_gate.md) found NOT TESTABLE (a launcher that started nothing, words that misread five outcomes). Written before the runs; no value of the pilot was looked at. All numbers screen-grade; none enters a rule.**
Known by hand: [shared_streaks.md](shared_streaks.md).

**Flow.** No-slip walls, push 1, Re_tau 90, k_z = 0, 2, 4; the smallest nets on which flow and copies lived before (`../walls-by-copies/page.md`). No benchmark row; the row guard runs on every run. The nets are far from converged: **the measure is the flow on the same net, not the fluid.**

| Arm (`programs/share.py`, solver unchanged) | Streaks and rolls | Waves on waves | Push on streaks and rolls |
|---|---|---|---|
| true | the flow, one copy | true | whole |
| all | each copy its own, signed | signs per (k_x, k_z, copy) | signed, as in `walls-by-copies` |
| **share** | one for all copies, unsigned | signs per (k_x, copy) | average only |
| own | each copy its own, unsigned | the same signs as share | whole |

*share* against *all* changes three things together: streaks unsigned, streaks shared, another rule for signs. *share* against *own* changes sharing alone. So only the second comparison may speak of sharing.

| Net | k_x | Motions a wave | Arms, copies |
|---|---|---|---|
| A | 1, 2 | 16 | true; all, share, own at M = 8 and 16; half step for true, all, share at 8 (one start) |
| B, box twice as long | .5, 1, 1.5, 2 | 16 | true; all, share at 8; **border:** share with k_x = .5 shared too, the same signs |
| C | 1, 2 | 24 | true; all, share at 8 |

Two starts each, with their own sign draws; to t = 400 (h/u_tau), read from 150. 31 runs.
**Measured,** as ln(arm / flow): *flow rate* (the push is fixed, so this is how well momentum is carried), energy of rolls, streaks, waves. The flow rate decides 1 and 3, the rolls 2; the rest is printed.

## Words (`programs/share_read.py`)
**1. Share against all,** M = 16, net A; misses |ln| in the flow rate, bars two standard errors, the flow's own scatter counted once. First that fits:

| If | Word |
|---|---|
| a run isn't finished; energy under .1 after t = 150 | NOT RUN; DIES (in one start), said of the flow or of the arm |
| both misses plus bars under .05 | BOTH CLOSE |
| miss of all - 2 miss of share above its bar | NEARER BY HALF |
| miss of all - miss of share above its bar; under minus its bar; neither | NEARER; FARTHER; SAME |

**Share against own:** the same words, reported beside it.

**2. Rolls,** energy over the flow's for endlessly many copies (straight line in 1/M through 8 and 16), v with bar e: HOLD if v - e > .5; below if v + e < .5; else NO DECISION. Below, with *own* at HOLD: STARVED BY SHARING; otherwise LOST, NOT SHOWN TO BE BY SHARING. HOLD says rolls live without the random push here, not that its loss is small.

**3. Ada's two dials,** M = 8, read only if *share* is nearer than *all* on net B. How far the flow rate moves, in |ln|, with the border one wave further along the stream, and with the box twice as long, against the gain on net B: MOVES if more by its bar, STANDS if less by its bar, else NO DECISION. The box dial also carries the change of net (k_x = .5, 1.5 are missing in A).

**UNCONVERGED** if word 1 differs between M = 8 and 16, or nets A and C at M = 8, or with blocks of 25 units, or read from 250; or if halving the step moves a flow rate by more than .01 and its bar, or decides whether an arm lives. An arm dead at both steps isn't unconverged. *Share against own*, the rolls and the dials have no such test.

## What we do, first that fits
| Outcome | Step |
|---|---|
| NOT RUN, or a check (net C, half step) not run; the flow dies; UNCONVERGED | report only, by that name |
| STARVED BY SHARING | stop: for many copies, the only case that is an equation, rolls hold less than half the flow's energy, and sharing does it |
| an arm dies; SAME; FARTHER | stop on these nets. No assumption is named as broken: three things changed |
| BOTH CLOSE | report: this flow can't tell |
| a dial MOVES | stop: border or box matters as much as the gain |
| NEARER BY HALF, both dials STAND, rolls HOLD | go on to a new plan, on a net that is refined; *share against own* then says whether sharing or the unsigned streaks earned it |
| anything else | report to Ada; no run without a new plan |

**Bars:** blocks of 50 units, one left out at a time; never less than the spread of the two starts gives, which is itself rough.
**Checks:** the exchange pays nothing in total (1e-17 of its size) in share and own, the shared part stays the same in all copies, and with all copies alike streaks and rolls feel exactly the flow's push in share and own ([log](logs/share_checks.log.txt)). 23 made-up outcomes, both gates' among them, give the expected word and step ([log](logs/share_cases.log.txt)). The launcher's dry run lists 31 runs whose names are those the reader wants ([log](logs/share_dry.log.txt)). A run stopped and called again is bit-identical ([log](logs/share_resume.log.txt)).
**Pilot** (net A, seed 11, M = 4, one start, to 300; bars only, [log](logs/share_pilot.log.txt)): about .005 on the flow rate, .03 on rolls, without the spread between starts.
**Cost:** about 7.7 core hours at the pilot's speed; `programs/share_launch.py` stops at 10 by itself. Two hours by the clock.

## Choices nothing forces
.5, .05, .1, 150, 250, 400, the blocks; the flow rate as deciding number (errors in streaks and waves may cancel in it); Re_tau 90; the two sign rules; k_x = .5 as "next wave"; M; waves across the span, never refined. None enters an equation.
## What it can't say
Anything about the fluid, other speeds or a wall law; that arms which live to 400 live for ever; which of several living states a start finds; that the combination is the equation (it misses an exact demand, shared_streaks.md, 5).
