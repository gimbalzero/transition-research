# Sharing the streaks starves the rolls on a small net (Solvor, 29 December 2026)
**JUDGED: upheld with limits ([audit](../../judge/v4_share_runs_audit.md)); four sentences of the first version were wrong or too strong and are corrected below.** Read with the committed program by the committed [lines](share_lines.md) ([gate](../../judge/v4_share_runs_gate_2.md)). Screen-grade; small nets at Re_tau 90; the measure is the flow on the same net, not the fluid. No number here enters a rule.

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
1. On nets A, B and C sharing shows **no gain**. On net A *share* is even farther from the flow in flow rate than *all* and than *own*, by .029 and .024 with a bar of .020; the line "both misses under .05" comes first and hides it. On B (.004 ± .008) and C (.012 ± .045) this doesn't show.
2. **On net A,** with everything else the same, sharing takes the rolls from the flow's own energy to under half of it, for many copies; *own*, with the same signs and the whole push, keeps them. *Own* wasn't run on B and C.
3. The fall isn't a start-up effect: both starts agree, and the ratio is the same from 150 to 250 and from 250 to 400 (.202 and .217 at M = 8, .116 and .119 at M = 16). Halving the step changes it by .4%.
4. The word on the flow rate is unconverged. The word on rolls has no convergence test: one net, two values of M, two spanwise waves in the shared part. At M = 8 the share of the flow's roll energy left is .21 (A), .17 (B), .35 (C), so it does move with the net.

## After the fact (no word hangs on it)
- **The flow rate was a poor deciding number here.** With 16 copies, rolls and streaks keep about a ninth of the energy *rolls and streaks* have in the flow (they fall from about 24% to 3% of all energy), and the flow rate moves 4%. Why it moves so little isn't isolated: the waves grow at the same time.
- **The fall with M,** net A, 8 to 16 copies: M^(-.84 ± .07) for rolls ([log](logs/share_after.log.txt)). A fixed level plus 1/M (.024 + 1.50/M) goes through the same two points. Two points can't tell these apart.
- **By hand, sound with these conditions:** nothing in the shared system prefers a place across the span, its signs included. If the *shared field* starts uniform across the span, the copies' starts prefer no place, and M goes to infinity at fixed time, then the average push on every motion that varies across the span is zero. Streaks must then come from a disturbance: by an instability of the streak-free state, or by one large enough to reach another lasting state. **No run tests this:** the shared part starts from copy 0, which has streaks. Large M and long time needn't be exchangeable.
  Our own record had half of it already: averages along an endless line hold no streaks at all (`../../ideas/round_4/rosalind/card.md`, weak point 3).
- *All* and *own* are within about 2.3% in flow rate and keep rolls and streaks. *Own* is a little nearer the flow in wave energy, by .02 to .03. They differ in two things, signed streaks and the rule for the waves' signs, so this can't be put down to either.

## Withdrawn
"Shared streaks can come only from an instability"; "the runs show no sign of an instability"; "nearer to a leftover random push alone"; "unsigned streaks earn nothing visible over signed ones".

## What it can't say
Anything about the fluid, other speeds or a wall law; that rolls would vanish at endlessly many copies; that no shared form can live at higher speed; that arms living to 400 live for ever; which of several living states a start finds; that sharing causes anything in the flow-rate word. And the combination misses an exact demand anyway ([shared_streaks.md](shared_streaks.md), 5).

**Cost:** 6.88 core hours, 31 of 31 runs finished ([log](logs/share_runs.log.txt)). Data for a replay in `logs/share_rows/`, single precision, made by `programs/share_rows.py`: `python programs/share_read.py logs/share_rows` gives the log again.
**Choices nothing forces:** those of the lines; also, missing there, the start (the shared part is copy 0: random, energy 10, a made-up mean); after the runs, the power of M as a way to look.
