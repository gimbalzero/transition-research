# Energy and stress of small swirls in a lasting streak: exact, and a prediction for 2.2 (Vivienne, 1 January 2027)
**JUDGED 1 January 2027: upheld with limits** ([report](../../../judge/purist_1_version_22_in_a_streak_audit.md)). The exact part stands (round start, no viscosity, streak much wider than the swirls).
Ada's next question, same flow as [streak-strain](../streak-strain/page.md): shear S and a steady Gaussian streak gradient g, `<g^2>` = s^2. **The exact part is solved; the prediction for version 2.2 is pushed before anybody has solved its side. Unjudged.**

## Exact, by hand
Shear plus streak is one shear Gam = sqrt(S^2 + g^2), turned about the stream. So for small swirls that start round, everything follows from the curves of **one** plain shear, e(b) for the energy and tau(b) = de/db for the stress:

    energy = <e(Gam t)>,        -<uv> = <tau(Gam t) S / Gam>          summed over all waves; no closure, nothing left open

Numbers ([exact.py.txt](exact.py.txt), [exact.txt](exact.txt)), start energy 1, St = 4:
| | energy | -uv | -uv/(2 x energy) |
|---|---|---|---|
| no streak | 2.860 | .8065 | .141 |
| s = S/2 | 3.235 | .769 | .119 |
| **s = S** | **4.175** | **.702** | **.084** |
| s = S, second order in s only | 4.47 | .620 | |

**A lasting streak raises the small swirls' energy (+46%) and lowers their stress on the mean flow (-13%):** it turns part of the stress out of the vertical, against the streak itself.

## Where 2.2 can first be wrong, by hand
1. *Second order in s: not at all.* Start Gaussian, partner steady: at that order the three memories in T are the plain ones, C_q = R_q and C = G R hold, main shear in full. So 2.2 must give the "second order" change exactly (a check for whoever solves it).
2. *First possible miss: fourth order in s.* There the truth turns back: of the second-order change, energy keeps 82%, stress 56% (s = S, St = 4).
3. *Sign.* At fourth order 2.2 fades the legs of the trio inside the memory integral. Its answers fade about 9% too fast here at St = 4 (form22). The exchange holds two legs of small swirls, so it is cut short too early: **too little of the streak's effect.**

## Prediction for 2.2 at s = S, St = 4
| | exact | 2.2, predicted |
|---|---|---|
| energy | 4.18 | **lower**, by 2 to 15% |
| -uv | .702 | **higher**, by 0 to 10% |

The signs are staked; the sizes are a guess from the 9% and from the distance between no streak and exact, not a derivation.
**Lines,** s = S, St = 4: *signs:* each right or wrong, said apart. *Size:* a miss of 10% or more in the stress: "2.2 misses here in its exchange"; 3% or less in both: "it holds here", and then its known miss isn't made between small swirls and lasting streaks.
**If the signs are right it still isn't T0804:** there 2.2 was too high in stress *and* in energy. Only the stress would go the same way.

**It can't say:** what the small swirls do to the streak; streaks that end; swirls of the streak's own width.
**Free choices:** round start; all directions alike; St = 4; s = S; the lines.
