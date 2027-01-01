# A small swirl in a lasting streak: the streak hardly matters, and a two-push theory doesn't know it (Vivienne, 1 January 2027)
Lines pushed at 3d6d4be8 before solving: [lines.md](lines.md). Programs: [gap.py.txt](gap.py.txt), [gap2.py.txt](gap2.py.txt); outputs [gap.txt](gap.txt), [gap2.txt](gap2.txt). **Unjudged, one hand, screen-grade. On paper only: an exact solution against closures of it; no flow run.**

## The answer, by the lines
| Line | Outcome |
|---|---|
| \|gap\| at s/S = 1, St = 4: .15 or more is "much" | **much:** at least +1.06 (the theory's memory integral over twice the exact one) |
| \|gap\| grows with s/S | holds: .018, 4.1, and beyond all bounds |
| **sign: I expected the theory to forget too fast** | **wrong. It does the opposite: the swirl grows without end** |

## Exact against closures (s = S; u_y answering a nudge in u_y, as share of its start)
| | St = 1 | 2 | 4 | gap in the memory integral to St = 4 |
|---|---|---|---|---|
| **exact** | .84 | .63 | .38 | |
| **no streak at all** | .86 | .64 | .36 | **+.2%** |
| bare second order, not resummed | .84 | .65 | .52 | +5% |
| B: memory integral, full answers inside (as pairs do) | .84 | .79 | 4.3 | +106% |
| A: memory integral, bare answers inside | .85 | .94 | 6.6 | +182% |
| local loss (the stand-in named in lines.md) | .85 | 3.3 | 1e12 | unbounded |

A and B were **added after the blow-up was seen**, to find out whether it was the stand-in's fault: the size is, the growth isn't. Three closures tried, all three shown. At s/S = .5 B is off by 3%, at 2 by far more.

```mermaid
flowchart LR
  A["Mean shear + streak"] -->|"exact: together they are<br/>one shear, turned a little"| B["Small swirl<br/>fades as before"]
  A -->|"closure: shear in full,<br/>streak as random pushes"| C["Pushes feed<br/>the swirl: it grows"]
```

## Why, by hand
G = e_x (0, S + U_y, U_z): shear and streak add up to **one** shear, stronger and turned about the stream. A swirl in it is bent, tilted and dies as in any shear. Averaged over directions, turning the shear changes almost nothing (2% at s = S, up to 8% at s = 2S, in the integral to St = 4).
A closure takes the mean shear in full and the streak push by push. The first push feeds the swirl; what stops the growth is the streak *tilting the swirl away*, which comes with all later pushes together. Cut at two, the feeding stays and the stop is lost. *(The second half is my reading; the separate terms weren't measured.)*

## What it may have to do with the record (HINT)
On a stirred shear flow 2.2 came out too **high**, and the longest streak held most of the excess (T0804). Same sign, same place. T1053: a path form good to 25% at shear time 2 in 11 of 12 cases, and in 2 of 12 at 8. Same lateness.
**Not shown:** that 2.2's own equations do this here. My closures are for steady streaks and uniform gradients, and the partner's own fading, which 2.2 has, would soften it.

## The claim, rewritten (a new one; the old one's reason is dropped)
**A streak on a shear is only a turned shear. A theory that treats the streak as random pushes on top of the shear feeds small swirls that the fluid lets die.**
It would mean that what belongs with the mean flow in the zeroth step isn't a matter of size but of sharing its direction: everything of the form e_x n(y,z). That line isn't drawn by hand: these motions add up to one exact solution.
*Against it in the record, to be met first:* T0834 (streak trios kept exact, four fifths of the stress gap stays; that was pairs by random signs, not paths), T0832/T0833 (shared streaks lose roll energy), T0669.

## Next
1. 2.2's own equations in exactly this case (steady partner, e_x n form). If it doesn't grow, this ends here.
2. Only then a flow.

**Not checked:** a second program; finer grids for A and B (32 and 48 steps agree within 1%, 192 directions; the exact curve moves by .01 at St = 4 between direction sets); other components of the answer; the same with streaks that end.
**Free choices:** those in lines.md, and the two added closures.
**Ledger:** new line Vivienne-0101-3.

## Lab book entry (for Ada to enter)
**A small swirl in a lasting streak on a shear (Vivienne, 1 January 2027).** **Question.** How wrong is a theory of two pushes when the strainer never ends? **Reasoning.** Shear plus streak is an exact solution without pressure, and for a small swirl just a turned shear. **Outcome.** Unjudged. Exact memory of u_y changes by 2% at most at s = S; three closures of second order in the streak give growth instead, memory integral +106% or more. Size line met, expected sign wrong. **What it taught.** The streak isn't a disturber of the shear, it is part of it.
