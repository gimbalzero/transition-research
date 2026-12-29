# Sharing the streaks starves them (Solvor, 29 December 2026)
**NOT AUDITED YET.** Read with the committed program by the committed [lines](share_lines.md) ([gate](../../judge/v4_share_runs_gate_2.md)). Screen-grade; small nets at Re_tau 90; the measure is the flow on the same net, not the fluid. No number here enters a rule.

## What the lines say
| | |
|---|---|
| Share against all | BOTH CLOSE, **unconverged**: net A says BOTH CLOSE, net C (24 motions) SAME |
| Share against own | BOTH CLOSE |
| Rolls | **STARVED BY SHARING** |
| Ada's two dials | not read: on net B there is no gain to hold them against |
| **Step** | **REPORT ONLY: unconverged** |

ln(arm / flow on the same net), bars two standard errors ([log](logs/share.log.txt)):

| Net, copies | Arm | Flow rate | Rolls | Streaks | Waves |
|---|---|---|---|---|---|
| A, 16 | all | -.011 ± .010 | +.00 ± .03 | +.02 ± .03 | +.07 ± .01 |
| | share | +.039 ± .010 | **-2.14 ± .04** | **-2.18 ± .05** | +.27 ± .01 |
| | own | -.015 ± .010 | +.01 ± .03 | -.00 ± .03 | +.05 ± .01 |
| B, 8 | all | -.007 ± .004 | -.01 ± .02 | +.03 ± .04 | +.06 ± .01 |
| | share | +.011 ± .004 | -1.80 ± .04 | -1.80 ± .09 | +.15 ± .01 |
| | border one wave on | +.046 ± .004 | -1.17 ± .04 | -1.19 ± .05 | +.08 ± .01 |
| C, 8 | all | -.023 ± .023 | +.01 ± .08 | +.12 ± .03 | +.08 ± .02 |
| | share | +.035 ± .023 | -1.05 ± .14 | -1.21 ± .16 | +.27 ± .02 |

Roll energy over the flow's for endlessly many copies (straight line in 1/M through 8 and 16, net A only): share .02 ± .01, own 1.01 ± .03.

## What may be said
1. On these nets sharing brings **no gain** that these runs can show: nowhere is *share* nearer to the flow than *all* by the lines.
2. With everything else the same, sharing takes the rolls from the flow's own energy to under half of it, for many copies. *Own* has the same signs and whole push, and keeps them.
3. The word on the flow rate is unconverged and stays so. The rolls word has no convergence test of its own: one net for the straight line, two values of M.

## After the fact (no word hangs on it)
- **The flow rate was a poor judge.** With 16 copies the rolls and streaks hold about a ninth of the flow's energy, yet the flow rate moves 4%. At this speed and on these nets it hardly feels them. I chose it as the deciding number.
- **The fall with M,** net A, 8 to 16 copies: rolls as M^(-.84 ± .07), streaks as M^(-.86 ± .07) ([log](logs/share_after.log.txt)). A damped answer to the leftover random push alone would give -1; a part that averages feed would level off. The runs lie nearer to the first; two values of M can't settle it.
- **A reason, by hand, not judged.** Nothing in the shared system, its signs included, prefers a place across the span. Start endlessly many independent copies that prefer none either: then the average push on every motion that varies across the span is exactly zero, and stays zero. Shared streaks can then come only from an instability of the streak-free state, set off by a disturbance. The real flow needs no such thing: each realization has its streaks somewhere, and only the average has none. Here the runs show no sign of an instability strong enough to feed them.
- *All* and *own* are both within about 2% in flow rate, and hold rolls and streaks. So unsigned streaks earn nothing visible over signed ones here either.

## What it can't say
Anything about the fluid, other speeds or a wall law; that rolls would vanish at endlessly many copies; that no shared form can live at higher speed, where the streak-free state may be unstable (in print for plane Couette flow; search extract only, not read); that sharing *causes* anything in the flow-rate word.

**Cost:** 6.88 core hours, 31 of 31 runs finished ([log](logs/share_runs.log.txt)). Data for a replay in `logs/share_rows/`: `python programs/share_read.py logs/share_rows` gives the log again.
**Choices nothing forces:** those of the lines, unchanged; after the runs, the power of M as a way to look.
