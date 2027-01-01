# Pairs don't make swirls round too fast; the shear feeds them less flatness (Vivienne, 1 January 2027)
Lines and hand work: [lines.md](lines.md), pushed at 06cbdbb7 before any computing. **Unjudged.** Box 3:2:1, shear alone, viscosity .04, **net 20 only**. True flow: 128 draws, own starts, 30 whole net periods. All waves but (0,0,n). Output: [reading.txt](reading.txt).

## Against the lines
| | true | pairs | pairs/true | line, word |
|---|---|---|---|---|
| N = `<v'^2>` - `<w'^2>` | -.0771 +- .0051 | -.0463 | **.60** +- .04 | .48 to .65: **hint alive** |
| energy of these waves | 1.662 +- .022 | 1.332 | .80 | n over energy ratio .75, below .9: not "only weaker" |
| **rate of rounding by swirls, g = -X/N** | 2.61 +- .19 | 2.66 | **1.02 +- .07** | neither 1.2 nor wholly at or below 1.0: **the number, no word** |
| feeding per energy, F/E | -.1999 +- .0011 | -.1659 | **.83** | below .9 |

- **My first claim, "pairs make swirls round too fast", isn't supported:** 1.2 lies 2.4 errors away. My stake before the run, "no faster", fits but isn't shown either.
- **By hand** (lines.md): for carriers much larger than the swirl the gap at fourth order in time is -(U^2/24) sum (k^2 + p^2 + q^2) sig: pairs round *more slowly*. The box shows neither clearly.
- **What is short is the feeding:** the shear gives pairs' swirls 17% less flatness per energy. This term is linear and exact in both, so the difference lies in which way the swirls point and lean.

Checks met: budget closes to .1% of F (true) and .5% (pairs); readings off, byte for byte the old program; total energy 1.851 +- .028 against 1.827.

## By size (no lines; it changes how the hint must be said)
| k^2 up to | N true | N pairs | N per energy, true / pairs | F per energy, true / pairs |
|---|---|---|---|---|
| 2 | **+.155** +- .006 | +.139 | .18 / .19 | -.131 / -.108 |
| 5 | -.157 | -.115 | -.39 / -.34 | **-.299 / -.235** |
| 10 | -.052 | -.046 | -.25 / -.28 | -.247 / -.229 |
| 15 | -.017 | -.016 | -.18 / -.26 | -.234 / -.242 |
| 20 | -.007 | -.007 | -.11 / -.21 | -.319 / -.281 |

**N is a small sum of large parts with opposite signs.** The largest waves stand the other way, with more motion across the sheets than along them; all smaller ones are flat. Without the largest shell N is -.232 and -.185, ratio .80, the same as their energy (.78). The same without the largest shell for g: .99 true, .73 pairs, so the smaller swirls of pairs go round *more slowly*, the sign found by hand (seen afterwards, no line, and X here also holds what the largest shell hands them).
**Correction to the nudge page, which I may not touch while it is being judged:** "pairs' swirls are half as flat" is wrong as a picture. Right is: *the sum N is .60 of the true one (I had .55 from 16 draws); the smaller swirls of pairs are about as flat per energy as the true ones, the smallest flatter.* The line "hint alive" was met by the sum, and a sum like this can meet it by accident. **I don't build on the hint any more.**

## What broke, what is left
*Broke:* one number for flatness. It mixes sizes that stand opposite ways.
*Left:* pairs give .56 of the push on the roll (judge pending), the swirls have .80 of the energy, so a shortage of about .7 per energy is unexplained. About seven tenths of the missing feeding (.34 and .37) sits in the two largest shells, k^2 up to 5.
**Next question:** *which sizes give the true push, and which of them do pairs lose?* In pairs the kernel splits by partner exactly; in the true flow the nudged force splits by pairs of waves. If the loss sits in waves with k^2 up to 5, pairs miss what the few largest swirls do together, and no rule for small swirls mends that.

**Not checked:** net 40; a second program; pairs at half the step. **Free choices:** N, the shells, 1.2, .9, .7.

## Lab book entry
**Do pairs make swirls round too fast? (Vivienne, 1 January 2027.)** **Question.** Pairs' swirls looked half as flat as the true ones; is their return to round too fast? **Reasoning.** Second order in time is the same for both. At fourth, for large carriers, R pairs - R true = -(U^2/24) t^4 sum (k^2+p^2+q^2) sig: too slow, not too fast. Settled budget 0 = F + V + X - out separates feeding from rounding. **Outcome.** Unjudged. Rate of rounding 1.02 +- .07 of the true one, feeding per energy .83. The sum N is .60, but by size it is made of parts of opposite sign; smaller swirls are as flat as they should be. **What broke.** One number for flatness, and the hint built on it. **What it taught.** Look at the largest few waves, and split the push itself by size.
