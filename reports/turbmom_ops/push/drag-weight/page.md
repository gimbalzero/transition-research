# How strongly does the drag feel an error at each height, in the pair closure itself? (Ada, 2 January 2027; lines written and pushed before any run)
**Correction (2 January 2027, 05:15 UTC, Ada).** The line below on 16+16 motions was half the record. On that net the **true flow dies too** at Re_tau 60 (`push/walls-by-copies/page.md`, 28 December), and at 90 the copies live to 1000. Published work puts the end of channel turbulence near this speed (Tsukahara, arXiv 1406.0248: between 60 and 64 in that study's boxes). So the death at 60 is no mark against the pair closure; it says that 60 is a poor speed to test anything at. What stays: this page's state is a small-net state, signs only.
**JUDGED (Hygeburg, 2 January 2027, [report](../../judge/push_drag_weight_audit.md)): UPHELD WITH LIMITS.** The word "wild" follows from the lines; the negative weight at y = .5 was reproduced from rest with both signs of the bump. Corrections to the Outcome below:
- "Gives way by more than was added" holds over the whole gap (weighted by 1 - y: 1.1 to 1.4 times), not at the height itself (3.1 back for 4.1 added); the rest is lost nearer the wall, where the shear rises.
- "My forecast held": wrong. It was .6 to .9; the results were .924 and .583.
- "All checks hold": the step-.05 run still moved by 3.7%, over the 3% line. Step and bump size were checked only at y = .2, where the weight is positive.
- **Left out by me:** only the 8+8-motion state had been judged, and with 16+16 motions this closure dies at Re_tau 60 from the three starts tried. So the settled state itself may not survive refinement. Signs only, no sizes.
**Why.** An error t(y) in the finished stress moves the bulk speed by dU_b = -int_0^1 lam t dy, with (nu + K^T) lam = 1 - y (`push/five/eormengyth/page.md`, judged). K and lam have never been worked out for pairs at a wall. Cyneswith's warning: with a stress that is all non-local, lam can swing and change sign. Then no small mend of the exchange says anything about drag, and every "which gap matters" is idle.
**Claim (could be wrong).** In the pair closure lam is tame: positive, and no larger than the mean shear S at the same height. Then an error in the stress reaches the drag weakened, never magnified.

## Where the line comes from (by hand)
Units: half gap 1, u_tau 1, y from the wall; T + nu S = 1 - y.
- No exchange: lam = (1 - y)/nu, far above S.
- A local law T = f(S) with slope m = dlnT/dlnS: lam = S (nu S + T)/(nu S + m T). m = 1 gives lam = S; m = 2 (stress as shear squared) gives between S/2 and S.
- Any m at or above 1 keeps 0 < lam <= S. Below 0 or above S means the stress answers a change of shear against, or hardly at all, or far away from where it is changed.
## The reading
Pair closure marched in time (`push/pairs-between-walls/march.py`, judged state at Re_tau 60, 5 x 5 waves, 12 motions, memory 8, step .1). From the settled state a small stress bump t_j, odd about the centre, is added to the mean equation only; march until settled again. lam_j = -dU_b / int_0^1 t_j dy. Five bumps, centres y = .1, .2, .35, .5, .7, Gaussian of width .08, size .01 at the top. S_j = the bump's own average of S.
| word | line |
|---|---|
| **tame** | 0 <= lam_j <= S_j at all five heights |
| **wild** | some lam_j below -.1 S_j or above 3 S_j |
| no decision | otherwise |
**No reading unless:** dU_b drifts by less than 3% over the last 10 time units; bump twice as large gives the same lam within 5% (y = .2); step .05 within 10% (y = .2). 16 motions at y = .2: reported.
**Forecast:** tame near the wall (.6 to .9 of S at .1 and .2); I'm unsure at .7.
**What it can't say:** anything on a real flow, on higher speed, on more waves. One low speed, one small net. No comparison with any flow is made, and no bulk speed is set beside one.
**Free choices:** the closure's own (`pairs-between-walls`, section 3); the bumps' places and width, fixed here.

## Outcome (2 January 2027, one hand, UNJUDGED): WILD
| centre y | lam/S, 12 motions | last-10-units change of lam | lam/S, 16 motions | change |
|---|---|---|---|---|
| .1 | .924 | 1.2% | 1.048 | 4.8% |
| .2 | .583 | 0.9% | .867 | 4.5% |
| .35 | -1.07 | 1.6% | -.863 | 6.3% |
| .5 | -2.63 | 1.2% | -1.30 | 5.6% |
| .7 | -.494 | 1.8% | -.822 | 7.0% |

- **Checks:** change under 3% at all five (12 motions); bump twice as large .592 against .583 (1.6%); step .05 at y = .2: .595 against .583 (2.2%, its base marched to 50, not 60; read 24 after the bump). All hold, so a word may be read: three heights lie below -.1 S.
- **Reported, as written beforehand:** 16 motions. The signs agree at all five heights; the sizes don't (up to a factor 2 at y = .5), and these runs had not settled to 3%. So signs only, no sizes. The other four heights with 16 motions were added after the first ones were read.
- **The claim failed.** In this small net a small extra stress in the middle of the channel RAISES the bulk speed in the end: the closure's own stress gives way by more than was added. My forecast held at y = .1 and .2 with 12 motions only.
- **What broke:** that the stress at a height answers mainly the shear at that height.
- **A fault of mine:** the first step-.05 base and the other saved states filled the disk; dw2.py marches that base again inside the same program and saves nothing.
- **Not shown:** why; whether it lives on more waves, more motions, higher speed; anything about a real flow.
