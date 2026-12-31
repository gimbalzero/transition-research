# The smallest flow that keeps itself alive, solved by hand (Ada, 31 December 2026)
Map version 6: question (27), claim (8), record (9), by hand (11), number (28). **Written and pushed before the flow was run at these speeds.** Unjudged.

**Question.** What sets the strength of turbulence that keeps itself going? Asked of the smallest flow that does it: nine moving parts (mean flow a1, a9; streak a2; roll a3; waves a4 to a8). The equations: [task.md](task.md).

**The claim, in words.** At high speed the strength isn't set by the famous loop (roll makes streak, streak breaks, waves feed the roll) or by streaks being just stable. The parts mix until they share their energy equally. What is left to settle is one number, the common energy, and it follows from how long the mean flow remembers a push.

## By hand
1. **Exact.** The swirls push a1 and a9 by the same amount, 1.0332 a2 a3 - 0.9978 a6 a8 (coefficients of box A). So d = (a1 - a9)/sqrt2 changes through viscosity alone, and V_1(1 - <a1>) = -V_9 <a9>. With m = (a1 + a9)/sqrt2 this reads <a1> = 0.1 + 0.9 sqrt2 <m>, since V_9 = 9 V_1.
2. **Exact.** Without force and viscosity the flow keeps d and X = (m^2 + a2^2 + ... + a8^2)/8, and it keeps volume: da_i/dt never holds a_i. The waves feel the mean flow only through m.
3. **Assumed, the one physical claim:** nothing else is kept, so in a time short against the viscous one the eight parts wander evenly over all states with the same X. (Looked at without force or viscosity: mean squares equal within 1 to 2% after 60 turnovers, both boxes.)
4. **So at Re to infinity** <m> goes to 0 and **<a1> goes to 0.1 exactly**, <a9> to -0.1.
5. **The common energy.** The force pushes m steadily with nu F, F = 1.8 V_1/sqrt2 = 3.1405 (at d = sqrt2/10). A steady push on a wandering quantity feeds energy at (nu F)^2 X^(1/2) tau, tau being the memory of m, the integral of <m(t)m(0)>/<m^2> in turnovers. Viscosity takes nu L X, L = 5 V_1 + V_2 + ... + V_8. X itself wanders slowly; the balance of its drift and spread gives its chances:
   p(X) ~ X^3 exp(-(8/3)(X/X0)^(3/2)), X0 = (nu F^2 tau/L)^(2/3).
   Hence <X> = 0.96020 X0, <X^2>/<X>^2 = 1.1696, <m> = L <X>/F.

No number is put in: tau comes from the undamped equations (`tau.c.txt`), as their own property.
**tau:** box B 0.400 +- 0.003 for every window from 32 to 512. Box A keeps growing slowly, 0.78 at 32 to 1.0 at 512: the memory has a long tail there, so only a range is claimed, 0.90 to 1.05.

## The prediction (`predict.py.txt`)
| | box B | box A |
|---|---|---|
| <a1>, Re to infinity | 0.1 | 0.1 |
| <m> Re^(2/3) | **2.858** (2.844 to 2.873) | 4.42 to 4.90 |
| <X> Re^(2/3) | **0.1710** (0.1701 to 0.1718) | 0.362 to 0.401 |
| <X^2>/<X>^2 | **1.170** | 1.170 |
| eight parts | equal | equal |

These are limits; at finite Re the misses should shrink about as Re^(-2/3).
**Lines.** Judged on box B at Re = 1e6. *Agrees:* <m> and <X> within 5% and <X^2>/<X>^2 within 5%, with the miss not growing from 1e5 to 1e6, and each of the eight parts within 5% of X. *Fails:* any of them off by more than 10% beyond its error. Between: 1e7 decides by the same lines.
**What I do next.** *Agrees:* the strength of this flow is understood; then ask what a real wall flow has that this one lacks, and add that one thing. *Fails:* name which step broke (3 is the only assumed one; 5 also assumes that turnovers are fast against viscosity).

## What this can't be
Nine parts have nowhere to hand their energy on. In a real flow small swirls carry it away, equal sharing never comes, and the mean flow goes on falling against the smooth one instead of stopping at a tenth. So if the prediction holds, **this flow is solved and isn't enough:** it doesn't hold the whole difficulty at high speed. At the usual Re of a few hundred nothing is claimed.

**Known already.** Equal sharing in undamped cut flows (Lee 1952, Kraichnan); averaging over fast wandering to get the chances of a slow energy. As far as my memory goes the use on this nine-part flow is not one I have seen; not searched, so no claim to be new.
**Free choices.** The flow and its boxes (published); Re 1e6, 5% and 10% (nothing forces them); the range for box A. The claim was chosen after reading the record: earlier runs of ours at Re 100 and 400 (`../what-is-possible`) gave 1 - <a1> = .15 and .79. They enter nothing.

---
**Added after the audit; nothing above was changed.** (1) Step 5's sentence "feeds energy at (nu F)^2 X^(1/2) tau" is wrong: that is the rate at which the push *spreads* the energy; it feeds (7/8)(nu F)^2 tau X^(-1/2). The formula is right. (2) Hidden in step 3: the wandering is fast against viscosity, and the memory has a finite integral. (3) The look at equal shares in step 3 started from equal shares and so showed nothing. (4) Box B was staked because its tau closes. (5) The tenth in step 4 comes from d, not from having few parts.
