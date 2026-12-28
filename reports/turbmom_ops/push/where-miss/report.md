# Where form B's miss comes from (Hiltgund, 28 December 2026)
**JUDGED (Hadeline, [audit](../../judge/push_where_miss_audit.md), whose wordings bind): upheld with limits. The weak-exchange result is exact. Not upheld as worded: that cancelling errors cause the small miss (the pair balance damps any error in the exchange), and that the flow's lifetime ratio isn't what is missing.**
Made-up nets of six only; one hand, unjudged, screen-grade. Lines: [lines.md](lines.md), pushed before any comparison. Logs in `logs/`.

## Result first
**B's near agreement is partly cancelling errors, and B is not right at second order in the exchange.**
- At weak exchange the relative miss at given R goes as c² (powers 1.93 to 1.99, all nine nets, exact series). A closure right through second order would give c⁴.
- The reason: the four swirls that disturb a trio die at the sum of *their* losses; B gives them the trio's. On the nets with equal losses, r = **4/3** makes each of the 12 trios exact (1.317 to 1.334 at c = .025). With unequal losses each trio wants its own (.58 to 3.15).
- At c = 3, with the draws' R put in, T is off by 5 to 22% (trio sum, weighted). At B's own R the energy handed over is off by .15 to 5.6%. The energies shift and take back most of it.
- The miss changes sign between weak exchange (all nine under) and c = 3 (six of nine over). A small miss in between is a crossing, not accuracy.

## 1. Replay
Draws' se .08 to .31%, two steps driven by the same noise. B's miss in energy handed over, %:

| nets | c = 1 | published | c = 3 | published |
|---|---|---|---|---|
| page 0, 1, 2 | -3.5, +1.6, +1.8 | -2, +2, +3 | -1.2, +5.6, +4.6 | 0, +7, +6 |
| judge 11 to 13 | -.2 (not resolved), -2.5, -4.1 | 0, +2, -3 | +1.6, +2.8, +1.7 | +1, +2, +1 |
| judge 14 to 16 | -3.3, -3.3, -4.5 | -3, -3, -4 | -2.2, -.15 (not resolved), +1.1 | -2 (net 14) |

**Net 12's published truth is low.** The judge's own call replays h = .0942; six other seeds give .093 to .099 (the quoted ±.7% was chance agreement of three runs). Ours: .0981 and .0983; a draw-free moment solution .0986. So B there is -2.5%, not +1.5%.

Moments also agree with the draws at c = 1 on nets 0, 11 and 13 to 16 within 1.2%; on nets 1 and 2 they don't converge, nor at c = 3.

## 2. Trio by trio (18 cases, c = 1 and 3)
- By the line at B's own R: cancelling 8, not cancelling 7, no decision 3. At given R: 5, 11, 2.
- The largest single-trio errors sit on trios with little of the exchange (to 96% at B's own R). Trios with at least a tenth of it err by up to 21%.
- Energies: worst swirl .6 to 4%.

## 3. The split
**(a)** Feedback through R matters by the line in 4 of 9 cases at c = 1 and 8 of 9 at c = 3, mostly opposite in sign to the closure's own error.
**(b)** Trios alone do not give T. N T = cS(R) + rest, the rest being four-swirl averages beyond Gaussian, exactly. On trios with at least a tenth of the exchange the rest is 16 to 60% of the pairs part at c = 1, 62 to 88% at c = 3, opposing it. B's own rest follows it closely; the miss is the difference.
**(c)** The flow's own two-time averages, *not* the projected memory of the exact law. r = life of X / life of Y:
- At c = .1: 1.30 to 1.37 on the equal-loss nets (4/3, as it must).
- At c = 1 and 3, age to 1/e: above 1.1 on all 72 trio cases (1.27 to 1.87).
- By the line (both definitions): "ratio 1 isn't the flow's" 31 and no decision 5 at c = 1; 12 and 24 at c = 3; "is", none.

**(d)** Θ = (N + fΘ/r)⁻¹ at given R: **no single r explains any of the 18 cases** by the line. 16 "doesn't", 2 no decision (net 12 at c = 1, net 14 at c = 3). Best r .76 to 1.36. Trios want different r in 15 of 18; some have none.
Diagnosis only: putting the *measured* 1/e ratio into B makes T worse in 13 of 18 cases (8 of 9 at c = 3). So the flow's lifetime ratio is not the missing number at finite exchange.

Controls at c = 1 and 3 all behave: r = 2 found at 1.99 to 2.04 with r = 1 rejected; mixed r rejected. Zero exchange gives T = 0 within 4 se. In the extra c = .5 runs one r = 2 control came out 2.10, outside the line's 2.1.

## 4. Power
Relative miss in handed-over energy and in trio error: c². Energies: c⁴. Draws at c = .5, 1, 2, 3 are not a power law (sign changes).

## What it means for the page and the ruling
"Second order" there is in *time* after a start. In a steady state with weak exchange B's first correction is already wrong, by the number the ruling named (four swirls over three). No r here may set anything.

## What it can't say
- Nothing on flows, waves, a slow ride, many trios or stress.
- Not why the wanted r drifts below 4/3 as exchange grows, nor what memory shape would do: the lifetimes compare flow averages, not the projected kernel.
- No second route at c = 3. F and pairs not redone.

## Slips and choices
- My second lifetime definition (area up to the first |ρ| < .01) is poor when correlations swing negative (to -.33): it then measures the first lobe. The line stays; it causes the "no decision" count at c = 3.
- Lifetime Y is Y as defined, without X(b.X).
- The first draw run used too coarse a step; it was stopped and redone before any closure was compared.
- Programs are `.py.txt`.
