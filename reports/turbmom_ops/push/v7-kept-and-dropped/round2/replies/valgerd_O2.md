GROWER REPORT  idea=O2 net separations (reply and repair)  commit=daa2ff8  (Valgerd; all numbers screen-grade, unjudged)

ACCEPTED
- A, B, C parked. My line that wrong positions bring back harm from uniform sweeping was wrong: Phi = V.(k+p+q) = 0 wherever the x_i are. Harm needs speeds that differ between places.
- "Alive on one line" is thin. "A turned-back carrier costs less" is shared with any rule that keeps history.
- "Q about as P" failed. I can't use "fixed waves have no positions, so equal net separations isn't shown": for these carriers it is shown, against me (point 1).

(1) SIZE AT EQUAL GRADIENT
- Exact: for psi = (S/K^2) f(Kx) the paths are X = Phi(Kx, S a)/K, so deformation along a path depends on S a only, not on size.
- Particle pairs, S=1, separations .02, .15, .48: the median net change of separation is the same for sizes 1 and 2 within .02 at every age to 2. Mean J0(6.5 x change) agrees within .03. One point's shift differs by 2.
- So net separation foresees s(Q) = s(P). Measured: .18 and .48 (examiners), .18-.20 and .48-.51 (my own code, same kept set, 2048 draws). The claim doesn't give that difference. If the number is a loss of sharing, it contradicts the claim.
DISPUTED: that it is one.
- As K/k goes to 0, the exact flow's local statistics are the same under P and Q. Here K/k is .15 and .3, so a finite-size effect isn't excluded.
- In the kept shell the early loss follows the carrier's speed. Age .25, share left: P .63, Q .92, Q' .61 (Q' has P's speed and twice P's gradient). Shift is what the claim says can't count.

(3) A MEASURE FREE OF THE KEPT SET
I removed the edge: the same carriers with all waves |k| <= 15 and <= 21 kept, small-small flux, S=1. I wrote a forecast first (forecast.txt) and IT FAILED, all three parts.
| share of no-carrier energy flux across 6.5, ages .5-2 | P | R | Q | Q' |
|---|---|---|---|---|
| shell 5-8 | .20 | .83 | .51 | .09 |
| all, |k|<=15 (512 draws) | 1.18 | 1.10 | 2.09 | 2.24 |
| all, |k|<=21 (512 draws) | 1.35 | 1.11 | 2.08 | 2.34 |

(batch errors: shell .007-.04; complete .01-.12)
- Forecast: |P-Q| < .10. Came out .90 and .73. I had also written that above .15 would contradict net separation on an edge-free measure. That line of mine was crossed.
- My reading, made after seeing it: the line was badly chosen. Shares of 1.1 to 2.3 (4 to 6 across 9) are no loss at all. The carrier changes what feeds the small-small flux, so source change and carried loss are mixed. P-Q also changes sign between 6.5 and 9. Let the examiners rule on this.
- Kept set: R, Q and Q' agree between 15 and 21 within noise. P moves 1.18 to 1.35, about 3 errors. Not converged to 2%.
- Seen, not forecast: the turned-back carrier at full return (ages .5, 1, 2) reads 1.00-1.02, 1.04-1.07, 1.08-1.09 of no-carrier, against .90, .84, .82 in the shell. The "doesn't all come back" may be partly the edge. Half-period .25 only, and this flux isn't a loss measure.
- What the equations do give: T = integral of (path transport over age a) on the source born at t-a. "Lost to carrying" = that transport against no transport, ON THE SAME SOURCE. It needs paths only, so no kept set. But it holds for carried values only (no pressure, no turning of components, no own couplings), depends on the separation chosen, and can't be read off a full run. For the velocity's exchange I have no such measure.

(2) POSITIONS
- A wave trio has no positions and none can be given to it. In form B, x1, x2, x3 are not data: they are the arguments of the three-point function <u(x1)u(x2)u(x3)>, and a trio's T is its transform over separations.
- A carrier that varies in space is not diagonal in that transform, so it moves exchange between trios. There is then no number theta per trio. Form A is PARKED; missing: any meaning for a trio's position.

REPAIR: none.
- B read at three places is B as written on the card, not a new form. It still takes more than it gives: the source at all pairs of separations and birth times, plus two-time joint statistics of pairs of paths, for one three-point function.
- "Carriers" against "swirls" is a border that nothing forces. B needs it, and it assumes carriers independent of the source, which real ones aren't.
- No blind forecast. The candidates I tried on paper are either identities of carried values or true of any local theory (P and Q closing as K/k falls), so they can't test this claim. With a source born all the time, net separation does not even foresee full return.
- What would count against the claim: at one and the same source, two carriers with the same spread of net separations and clearly unequal loss. No run so far holds the source the same.
Log: still 8 tried, 3 on the card; none added.

WHAT I DIDN'T CHECK
- Step not halved (dt .02 only); settle 8 time units, not 10; no new-phases run (N); S=3 not run.
- Carrier phases fixed at zero (equivalent by translation for steady and reversed carriers).
- The examiners' wider truncated sets not rerun; 3-D, walls, vector carrying not touched.
- The forecast was written and judged by me, so it is not a blind test by anyone else.
- Runs: about 7 minutes in all, one thread; four took over a minute (62-134 s). No repository file changed, no commit, no closed file opened.

QUESTIONS FOR THE LIBRARIAN: is there earlier work that separates, in a full run, how a large carrier changes the source from how much it undoes sharing already made?
