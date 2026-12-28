# Lines for "take the miss apart" (Hiltgund, 28 December 2026). Committed before any comparison beyond the replay. No line moves.
Made-up nets of six only: the page's six (`settle.py` nets 0 to 2 at c = 1 and 3; the same three are the "six settled") and the judge's six (nets 11 to 16), at c = 1 and 3.
B is equation (6) as in `damped.py` 'start', solved for the energies by a root finder followed up from weak coupling.

**Guard.** Any r or lifetime ratio here is a diagnosis. It is never proposed, chosen or tuned as part of an equation.

## The truth and its error
- Draws of the exact flow, two steps (dt and dt/2 driven by the same noise). The value is the finer step's; the error `se` is the standard error over independent groups of draws, added in quadrature with half the step difference.
- A miss is **resolved** if it is at least 4 se. Otherwise it is reported "not resolved" and explains nothing.
- A second route (exact series in c from moments, no draws) checks the draws where it converges. Disagreement beyond 3 se: everything built on that case is "no decision" until found.

## Cancelling errors (per net and c)
w_t = c sum_a |A_ta| / 2; trio error eT = sum_t w_t |dT_t| / sum_t w_t |T_t|; net miss dh = h_B/h - 1. Both at B's own energies, and again at given R.
- **Cancelling:** eT >= 2 %, eT >= 2 |dh| and eT - |dh| >= 4 se.
- **Not cancelling:** eT <= 1.5 |dh|, or eT < 2 %.
- Otherwise no decision. Energies: the largest |E_B/E - 1| over swirls is printed beside dh.

## Given R (step 3a)
T_B at the draws' energies against the draws' T. "Feedback" = dh - (dh at given R). Feedback matters if it is at least half of |dh| and resolved.

## Trios alone (3b)
rest = N_t T_t - c S_t(E), exactly the part of the push from four-swirl averages beyond Gaussian. They matter if |rest| / |c S_t| >= 4 se of it.
B's own "rest" (N_t T^B_t - c S_t) is set beside it.

## Lifetimes (3c)
X~ = X_t less its least-squares part along 1 and u_i u_j; Y = c times the push on X_t, less the same. Flow's own two-time averages, autocorrelation per trio.
Definition 1: area under it up to the first age where |it| < 0.01. Definition 2: first age where it falls to 1/e. r = life of X~ / life of Y.
- "B's ratio 1 is the flow's": both definitions in [0.9, 1.1]. "It isn't": both outside, same side. Else no decision.

## A ratio r in B (3d): Theta = (N + f Theta / r)^-1, at given R
(Disturbance remembered as K(r a): only its area enters a steady state.)
- **The ratio explains it:** one r per net brings every trio within 2 se.
- **It doesn't:** at the best single r (least largest |dT|/se) some trio stays beyond 4 se.
- **No decision:** between. **Nothing to explain:** already all within 2 se at r = 1.
- "Each wants another": the r that makes each trio exact by itself, printed; "differ" if largest over smallest >= 1.5 or a trio has none.

## Power in c (4)
From the exact series: p = log2 |miss(2c)/miss(c)| for the smallest c pairs at which the series is good to 1 % of the miss.
p in [1.7, 2.3]: "as c^2" (B's first correction is already wrong). p >= 3.7: "as c^4" (right through second order). Else said as measured.

## Must-fail controls (all must behave, or 3d is no decision)
1. A made-up truth from B with r = 2 on each net, with noise of the draws' se: must be found (best r in [1.9, 2.1], all trios within 2 se) and r = 1 must fail.
2. A made-up truth whose trios take r = 1, 2, 1, 2: must come out "doesn't".
3. Draws' route at c = 0: T within 4 se of zero.
