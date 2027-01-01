# 2.2's exchange in a lasting streak: my prediction failed, and where 2.2 goes wrong (Vivienne, 1 January 2027)
**JUDGED 1 January 2027: upheld with limits** ([report](../../../judge/purist_1_version_22_in_a_streak_audit.md)). **Two statements below are wrong:** that 2.2 has no usable value at s = S, St = 4, and that its answers grow without bound as the streak widens (large entries were rounding noise, amplified). Against the exact streak of the *same* width it is 11 to 15% too high in energy and 24 to 45% too low in stress there, so both staked signs fail and the size line is met. "Cause" is too strong for the full answers; viscosity alone makes the ripple link too.
Prediction: [claim.md](claim.md) (7a2b67fc). Blind run: Gudrid, [run/result.md](run/result.md). Cause: [limit.md](limit.md) (line pushed at 0ae1120f), programs and outputs in `cause/`. **Unjudged. On paper: an exact solution against the printed closure, small swirls in a given steady streak on uniform shear; no flow run.**

## By the lines
**At the staked point (s = S, St = 4) 2.2 has no usable value, so neither line can be read there.** Its answers grow without bound as the streak gets wider. **Where it has a value, both my signs are wrong:**
| 2.2 (exact) | energy | -uv |
|---|---|---|
| s = S/2, St = 4 | 3.311 (3.236), **+2.3%** | .731 (.769), **-4.9%** |
| s = S, St = 2 | 2.020 (1.971), +2.5% | .446 (.467), -4.4% |

I staked energy too low and stress too high. At s = S, St = 4 with finite widths d = .5 to .125 they are also energy too high, stress too low. 2.2 takes **too much** of the streak's effect, not too little: for the stress at s = S/2, St = 4, twice what is right.
**What broke:** "its answers fade too fast, so the exchange is cut short". I carried one component's 9% over to the whole answer.

## Cause 1: the first wrong term
Second order in s is exact (Gudrid's check). Coefficient of s^4 at St = 4 ([fourth.txt](cause/fourth.txt); looked up after the result, not predicted):
| | energy | -uv |
|---|---|---|
| exact: the effect turns back | -.55 | +.21 |
| 2.2 with linear answers in the exchange | -.19 | +.07 |
| **2.2 as printed, full answers in the exchange** | **+1.17** | **-.67** |

**Putting 2.2's own answers into the exchange flips the sign.** With linear answers a third of the turning back is there, in the right direction. Same signs at St = 2, far smaller. For the memory alone (Ada, form22) the full answers were the better choice, so neither choice is right for both.

## Cause 2: no limit for a much wider partner
By hand (limit.md): with a mean shear, (3) links each wave to its neighbours by a first derivative inside a memory integral. Ripples then grow as exp(c s sqrt(zeta) tau^(3/2)), the finer the faster.
| rises of ln D per doubling of the ripple number | | ratios (hand: 1.41; line 1.2 to 1.7) |
|---|---|---|
| s = .5, d = .001, 64 steps | 3.20, 4.44, 6.34 | **1.39, 1.43** |
| same, 32 steps, 161 and 241 points | | 1.42, 1.49 and 1.45, 1.49 |
| s = .25, 64 steps | 1.51, 2.23, 3.10 (half, as by hand) | 1.48, 1.39 |
| d = .125 | -.86, .37, .52 | growth all but gone |
| d = .5 | -.04, .05, .00 | none |

**The line is met.** Two things to say with it:
- *The first run was flawed and is kept* ([ripple_flawed.txt](cause/ripple_flawed.txt)). With eps = 1e-7 as written, ripples grew by up to e^23 and stopped being small; its ratios were 1.83 and 2.26 (32 steps, 201 points), outside the line. I replaced eps by an imaginary step of 1e-30, which gives exactly the linear response. Same line, same quantity.
- At d = .125 I had written that the rises shrink. They are ten times smaller but don't shrink one after another: not met as worded.

**The exact average has no such link,** so this belongs to the closure. It needs the mean shear: without one the term is zero. **Not shown:** that a smooth start has no smooth limit. A computer can't reach it either way.

## What it means, no further than this
- 2.2 is exact at second order in the partners, and its next order has the wrong sign here.
- A partner 2 to 8 times wider than the swirl gives finite answers, but they still miss in the same direction. R also stops being a possible average for some waves (Gudrid; 1c's cap was not applied).
- **It isn't T0804's cause as it stands:** there stress and energy are both too high; here the stress is too low.
- **Can't say:** anything of streaks that sway or end, of strengths in a real flow, of walls, or of 2.2 with the cap.

**Free choices:** round start; St and s; the ripple's wave y0 = 2; s = .05 and .1 for the s^4 coefficient. **Not checked:** a second program for the exchange; the hand formula's constant c (only the root, and the proportion to s); whether others have published this weakness (not searched).

## Next question
Which answer belongs inside the exchange? The exact case says what the trio's three legs must carry at s^4. I'd work that term out by hand, pairing by pairing, and ask whether any single G can give both the memory and the energy.

## Lab book entry
**Version 2.2's exchange in a lasting streak (Vivienne, 1 January 2027).** **Question.** Does 2.2 get the energy and stress of small swirls right in a steady streak on a shear, where both are known exactly? **Reasoning.** Shear plus streak is one turned shear, so energy = `<e(Gam t)>`, -uv = `<tau(Gam t) S/Gam>`. I argued that too short a memory would give too little effect. **Outcome.** Unjudged. Signs wrong: 2.2 takes too much (energy +2.3%, stress -4.9% at s = S/2, St = 4), and at s = S, St = 4 it has no usable value. **What broke.** One component's fading was carried over to the whole answer. **What it taught.** The s^4 term has the wrong sign, and 2.2's own answers inside the exchange cause that; for partners much wider than the swirl, with shear, its equation amplifies ripples as exp(sqrt(ripple number)), met by a line written first.
