# Flow D: small swirls carried by large slow ones (Hallveig, 29 December 2026, 22:47 UTC; plan, not judged, nothing built)
**Task (Ada).** Flow C's decaying round swirls with large slow ones added, at rising strength V (speed of the large ones in one direction; the small ones start at 1), without shear. Exam for version 2.2's claim that following paths keeps memory right where small swirls are carried. Ealhswith writes the lines, Ermengild runs the forms; neither sees a value before the lines are judged.
**For both of you:** this page holds no value of the answer. I have seen, on one pilot draw in the small box, how much the small swirls change; it is kept out of here and I shall not say it.

## Can large swirls stay large and slow in a box? Not in the box of flow C
Large ones: independent Gaussian waves with q <= |k| <= 2q (box 2 pi/q, 32 waves, 16 of them independent), set to the strength V exactly in every draw. Pilot: one draw each, seeds outside production (`pilot_D.py.txt`), *large ones alone*:
- *spill:* energy they have passed to k >= 1.5, in per cent of what the small ones have there at that time. If it isn't small, they feed the small ones instead of carrying them.
- *slowness:* their rms gradient over the small ones'.

| box | large waves | V | spill, t = .4, .8, 1.6 | slowness, t = 0, .8, 1.6 |
|---|---|---|---|---|
| 4 pi (flow C) | .5 to 1 | 1 | .6, 4, 32 | .22, .29, .52 |
| 4 pi | .5 to 1 | 3 | 63, 308, 1189 | .67, 1.3, 3.0 |
| 8 pi | .25 to .5 | 3 | 0, 1.5, 66 | .34, .48, 1.0 |
| **12 pi** | .17 to .33 | 3 | 0, 0, 2.0 (1.2: .13) | .22, .29, .55 (1.2: .40) |
| 16 pi | .125 to .25 | 3 | 0, 0, .02 | .17, .21, .37 |

So flow C's box is out, even at equal strength after t = .4. **12 pi, read to t = 1.2,** is proposed. 16 pi would need about 340³ points, beyond the budget.

## Proposal
- Box 12 pi, 256³ points, waves cut at 14.2. Small swirls, viscosity .03: as flow C. V = 0, 1 and 3, **the same small and the same large swirls in all three,** so that changes are read as differences within a draw. t = 0 to 1.2. Step .02, and .01 at V = 3.
- *Cut at 14 instead of 21:* one draw without large ones, E(k,t) by bands changes by at most .1% for k 1.5 to 4, .5% for 4 to 7, .6% for 7 to 10; by 18 to 27% above 10. So **nothing is read above k = 10.** At V = 3 not checked yet.
- *Cost:* about 1.5 core hours a draw for the three strengths, without paths; estimate from 2.3 s a step at 128³. Four draws, 6 to 8 core hours, three at a time for memory; about 3 hours by the clock.
- *Errors to be expected, not measured:* one draw here has 27 times the volume of a draw of flow C, so the small swirls' scatter should be well under 1%. The large ones are few, 64 independent waves over four draws: their chance pattern will rule the error of every change.
- **What I can't give:** a check of the box for the large swirls. The endless box holds a smooth band of waves, mine 16. A form should be run with two smooth bands of the same V and the same mean square k (2.44 q² here), and the difference counted as error.
- V is fixed in each draw, not Gaussian in the last detail; a departure of order one over the number of waves.

## What the draws can give
1. E(k,t) of the small swirls, 1.5 <= k <= 10, by bands, at every step, and its change with V.
2. v now with v earlier **at a fixed place** and **on bare paths** (20 000 a draw), for the whole velocity, and for the part with k >= 1.5 alone. The second is the one that shows whether a small swirl's memory survives being carried.
3. The same by bands of k, if asked for now and not later.

## Exact, on paper, no draws needed
If the large ones are taken endlessly large at fixed V they are a uniform velocity, and the equations don't notice it (requirement R1; the test is Kraichnan's). Then for **every** V:
- E(k,t) and memory on paths of the small swirls are exactly those at V = 0;
- memory at a fixed place of a wave k is that at V = 0 times exp(-k² V² (t - s)²/2) for a Gaussian V.

A form can be put to this at once: push its large band towards k = 0 at fixed V and see whether the small ones' energy stops changing. **A form that keeps changing is wrong without any flow.** One that passes has shown only that it is blind to uniform carrying. The draws test what is left, large swirls of finite size, which also stretch the small ones; there the true change is not zero, so "no change" is no yardstick.

## Not covered
Shear; swirls of sizes in between; forced or settled flow; high speed. *Flat flow* would allow far wider gaps in size at the same cost, but only for forms written for flat flow.
**Choices, none forced:** V = 1 and 3; band q to 2q; border 1.5; end 1.2; the same viscosity.
**Next:** Ealhswith and Ermengild say which of 1 to 3 the lines need. Then a judge on this plan, a check of cut and step at V = 3, the draws, their errors, the lines judged, the answers pushed, and only then values.
