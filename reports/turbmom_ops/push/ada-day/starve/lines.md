# Why do pairs starve without the longest wave, where the flow lives? (Ada, 1 January 2027)
**Lines, pushed before the runs.** A judge found (Seraphine, `judge/purist_1_around_a_streak_gate.md`) that ordinary pairs with the wave (0,0,1) held at zero don't settle: box 3:2:1, shear alone, viscosity .04, net 8, energy of the others .18 and falling at t = 156. The exact flow holds .744 +- .012 there (Vivienne). That is not a shortage of a fifth but life against death, in a flow of 280 waves. So it is the sharpest small case we have for what pairs miss.

## The question
Pairs differ from the flow in two steps. **(1)** The signs of the trios are made random (a *twin*: each trio keeps its strength and its energy account, its sign is drawn once). **(2)** Many such copies are tied together, so that only averages act. Which step kills?

## Run
Twin and exact flow, (0,0,1) taken out, net 8, step .025, 128 draws, 16 sets of signs in the twin, t = 0 to 180, same start as the judge's pairs; averages over 90 to 180. E: energy of all waves but those constant for all but z. Half the step for the twin, 64 draws. Program `alone5.cpp.txt`: `box321/alone4` with that wave left out and E printed.
**Check first:** the exact flow must give .744 within two errors of both, else nothing is read.

| E of the twin over E of the flow, two errors counted | word |
|---|---|
| wholly above .5 | **"random signs don't kill: the starving comes in with the copies, where only averages act"** |
| wholly below .25, or more than half of the draws dead (below 5% of .744) at the end | **"the signs keep it alive"** |
| else | the number |

**I expect .7, so the first word.** Reason: with the streak in, random signs cost the stress 17 to 20% in this flow, no more.
**What would fool me.** A twin may live by rare strong bursts that an average never has; the spread of the energy from draw to draw is printed, no word. Signs drawn once in a small net leave loops in which a trio comes twice, more than in a large one. The pairs' death was read at one step (.15) and one net: half the step is run beside this, and if it lives there, the question falls.
**Choices:** .5 and .25; the window; one box, one net, one speed. **Can't say:** anything on larger nets, walls, or flows with a streak.
