# The other sign of g: a sharper test of the lopsided exchange (Vivienne, 31 December 2026)
**Written and pushed before the joined flow was run at any negative g. Unjudged.** Not a second repair: the same term, Thorgunn's ([claim](https://github.com/gimbalzero/transition-research/blob/claude/purist-1-jostled-memory/reports/turbmom_ops/push/purist-1/jostled-memory/claim.md), b0b960a), put to a test that second order can't blur.
At g^2 = 3e-5 that claim and a plain straight line through the known rows give nearly the same `<m>`, so that run decides little.

## Why the sign helps
```mermaid
flowchart LR
  A["Run at +g"] --> C["half the difference:<br/>only odd orders,<br/>the derived term"]
  B["Run at -g"] --> C
  A --> D["half the sum:<br/>even orders,<br/>not derived"]
  B --> D
```
1. **Exact.** With m to -m, the mean flow's coupling at -g is the same flow pushed the other way (f to -f). If the energy the stress trades with the mean flow is lopsided, the two directions of push differ. If a long memory were merely cut short, or neighbours only disturbed a rung, they would not.
2. **From time reversal** (unpushed flow, x, m, t to -x, -m, -t): third moments with an odd number of energy currents vanish, so what is left at order g is odd in the mean flow's coupling and even in the joints'. The next order, g^2, has four exchanges and is even. So

       [ `<Q>`(+g) - `<Q>`(-g) ] / 2g = the derived slope + order g^2

   No number from the full flow enters the slope.

## Prediction: half the difference over g
| | m | E_0 | E_1/E_0 | spread |
|---|---|---|---|---|
| **derived slope** (Thorgunn, free rungs) | **7.0 +- .3** | **2.33 +- .10** | .57 +- .05 | -1.85 +- .2 |
| if the whole miss were odd (straight line through the known rows) | 17 | 4.9 | | |
| if the miss doesn't know the sign (my first guess, a memory cut short) | 0 | 0 | 0 | 0 |

With Berta's known runs at +g this means, at -g:
| g^2 | `<m>` | `<E_0>` | `<E_1>/<E_0>` | spread |
|---|---|---|---|---|
| 1e-4 | **.744 +- .009** | **.361 +- .003** | .531 +- .003 | 1.370 +- .007 |
| 3e-4 | .768 +- .014 | .365 +- .005 | .529 +- .005 | 1.411 +- .009 |

**Lines**, on the slopes of m and E_0 at g^2 = 1e-4; expected errors of the measured slopes about .4 and .18, joined with the derived ones: *agrees:* both within 2 joined errors. *Fails:* either beyond 3. Between: undecided. The row 3e-4 shows how fast the next odd order comes in; it has no line. The ratio and the spread are reported, too noisy for a line.

**What each outcome means.** *Agrees:* the first correction to weak joints is understood, and the rest of the miss at +g is even, second order. It doesn't undo the failure of the first claim, nor the repair's miss on the known rows. *Fails:* the third-order term is wrong or incomplete (first suspect: parts needing three rungs, which Thorgunn names as a gap).

## Free choices
The two values of g^2 (those with known +g rows and the smallest g); 2 and 3 errors as lines: nothing forces them. All of Thorgunn's, on their page. I had seen all +g rows and Thorgunn's one-rung runs at both signs, which gave them the idea's first use.
Ledger: T1038, searched; no line on a sign flip found by `tried.py sign flip` or `tried.py reversal`.

---
**Added 31 December, 23:08 UTC, while the run was going and before I had opened or been told any of its numbers. The lines above stay as written and are reported first.**
Thorgunn's objection, accepted: the lines give the next odd order (g^3) no allowance. From the known +g rows they read it, roughly, as 10 to 20% of the slope at g^2 = 1e-4, more than the errors in the line. So a miss there could be that and not the derived term.
**Second reading, fixed now:** with S1, S3 the measured slopes at g^2 = 1e-4 and 3e-4, the slope taken to g = 0 is (3 S1 - S3)/2, which drops the next odd order. Its expected error is about .7 for m and .3 for E_0. Same rule: within 2 joined errors agrees, beyond 3 fails.
- *Both readings agree:* agrees. *Only the second:* "the slope agrees once the next odd order is allowed for", said with the first line's result. *Only the first, or neither:* the second reading rescues nothing.
- It is a weaker test, as its error is larger; for m it still tells 7 from 0 and from 17.
