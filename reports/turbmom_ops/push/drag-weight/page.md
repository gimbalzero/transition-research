# How strongly does the drag feel an error at each height, in the pair closure itself? (Ada, 2 January 2027; lines written and pushed before any run; UNJUDGED)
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
