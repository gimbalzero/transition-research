# How fast do the cuts settle? (Oddny, 29 December 2026; tests Gudny's candidates 1 and 2, with the older ladder D beside them)
**SCREEN, one hand, with a judge.** Lines: [pace_lines.md](pace_lines.md), pushed at a44c162 before the program. `pace.py.txt`, `pace_truth.log.txt`, `pace.log.txt`. Neither candidate is mine; the ladder D is Gerlind's (`push/rungs/`, E there).

**By the lines: STOPS at strong exchange.** At R = 32 on net A no method has M5 within 14 rungs.

**Curve 1, exchange** (net A, four waves; worst energy miss in %, Theta = .6 / 1 times the largest F)

| R | D, M = 8 | D, M = 14 | P, M = 14 | "all equal" |
|---|---|---|---|---|
| .5 | .8 / 1.5 | .4 / .5 | .8 / 11 | 59 |
| 2 | 3.8 / 9.2 | .5 / 2.2 | 2.9 / 25 | 51 |
| 8 | 13 / 24 | 3.4 / 9.3 | 6.8 / 53 | 41 |
| 32 | 27 / 43 | 11 / 22 | 13 / 88 | 31 |

Nets B and C (stirring 16 to 1; one wave unstirred in C) are harder: no method has M5 within 14 rungs at any R of the test.
**Curve 2, waves** (all losses equal, stirring 4 to 1; M5 of D; worse ruler, better ruler in brackets)

| n | 3 | 4 | 5 | 6 |
|---|---|---|---|---|
| R = 2, first draw / second draw | 5 / 5 | 8 / 7 | 6 / 6 | 6 / 6 |
| R = 8, first draw / second draw | 7 / 7 | 10 / 9 | 8 / 7 | over 7 / over 7 |

On the better ruler at R = 8, first draw: n = 4, 5, 6: 7, 5, 6. *Two of the 31 cells don't count, truth noisier than 1%: n = 4 and n = 6 at R = 2, first draw (the second draw's do).* At n = 6 only M up to 8 was run, so M5 can't be seen above 7.

- **The number of rungs doesn't climb with the number of waves** up to six, on these nets. My guess (rises slowly) was wrong, and "size grows exponentially with waves" isn't shown for D. At a fixed rung M the cost is a power of n, n^M.
- **It climbs with exchange,** and with unequal stirring. *That* is what stops all of them.
- **P keeps its theorem** (distance from q never falls, in all rows) **and isn't faster than D.** It leans on the ruler: at Theta = the largest F it is worse than the bare guess at R = 32.
- **W is slowest** and isn't exact without exchange. Getting the exchange's invariants right wasn't what was missing.
- Controls met: without exchange D and P exact at M = 2; energy law to rounding everywhere.

**What it would mean for a wall flow** (argument, not a result). Large swirls have an exchange over loss far above these R. Rungs grow with it, and rung 4 is already out of reach between walls (`push/rungs/`). So the flat curve in n doesn't make a road by itself.
**Not shown:** nets above six waves; losses and patterns turned; whether D's flat curve holds on nets with one hard wave (net A, one loss of 5, needs more at n = 4 than any net of curve 2).

### Lab book entry: the pace of cuts (Oddny, version 9, 29 December 2026)
**Question.** Some cuts of the exact law settle for certain on finite nets. How fast, as exchange and the number of waves grow?
**Reasoning.** h = p/q in Hermite functions of an equal-energy Gaussian. D: drop above M. P: least |h - 1| obeying all laws of degree up to M. W: least |L*h| with nothing in it cut.
**Outcome.** Rungs don't climb with waves (3 to 6), do climb with exchange; none within 5% by 14 rungs at R = 32.
**Label.** SCREEN; with a judge.
**What broke.** "A cut fails at strong exchange since it gets the exchange's invariants wrong" (W has them right and is slowest). And my guess that size in waves is the wall.
**What it taught.** A theorem that something settles says nothing about pace. The enemy is exchange over loss, not the count of waves.
