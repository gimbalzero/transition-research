# Lines for form B, equation (6), on real waves (Gundrada, examiner). Written before B or the pairs were run on any cell below.

Seen before writing: exact draws of most cells (to find where steady states exist: scan*.log); the controls "no forgetting" and "4f" on two PILOT nets
that aren't cells (pilot.log); B, pairs and controls on the page's six swirls (sixcheck.log). Not seen: B, pairs or controls on any cell.

## Set-up
Waves between two free-slip planes, y in 0..pi, horizontally periodic (box 2 pi / 1, 2 pi / 1), three dimensions. Fixed gradient U = S(y-pi/2), S=1, both effects kept
(carrying and v dU/dy), taken exactly on the waves. Swirls: per horizontal wave the flat ones cos(ny), n=0..nmax, and the lifting ones n=1..nmax. Viscosity nu(k2+n2).
White stirring q per swirl. Couplings exact by quadrature. R is a full block per horizontal wave. Trios: ALL products of three swirls whose waves add to zero, coupled or not.
Left out: the horizontal mean waves (so no change of U, no W-streak mean), no-slip, every wave not listed. The mean gradient is given, so energy isn't bounded by it.

| cell | waves (a,g), nmax | swirls | nu | q |
|---|---|---|---|---|
| S1 | A4 = 10 01 11 1-1, 1 | 12 | .1 | .02 |
| S2 | A4 | 12 | .03 | .02 |
| S3 | A6 = A4 + 20 02, 1 | 18 | .03 | .02 |
| S4 | A8 = A6 + 12 1-2, 1 | 24 | .03 | .02 |
| S5 | A4, nmax 2 | 20 | .03 | .02 |
| S6 | A6 | 18 | .03 | .002 |
| U1 | A6 | 18 | .015 | 0 |
| U2 | A8 | 24 | .015 | 0 |
| U3 | A4, nmax 2 | 20 | .015 | 0 |
Ride cells (2-D plane, no walls, no gradient; long wave (0,1) of energy V2 beside three families about 8 times shorter, 5+5+9 waves; `ridenet`):
R1 V2=0 qs=.002; R2 V2=.1 qs=.002; R3 V2=1 qs=.002; R4 V2=1 qs=.02.

## Solving
B is solved STEADY: 0 = LR+RL^+ + W + W^+ + Q, W from T = Theta S, R by Newton. No march in time. Which solution: the one followed from coupling 0 to 1 (stirred cells). My addition, a choice:
in U cells there's no uncoupled steady state, so follow the coupling at q=.02, then lower q: .02 .01 .005 .002 .001 .0005 0. Same path for controls.
Theta: averaged iteration, else the half of the pencil's roots with largest real part (ordered Schur). Exact draws of the same truncated equations: RK4 + half steps of noise, 16 lanes.
Pairs (rival 1): own two-time average and own answer, both solved, C = G R not used. Rival 2: no forgetting, Theta = (-L3)^-1. Must-fail control: B with 4f (misses stress by 53 and 104% on the pilots, seen).

## Quantities
e_E = sum_k|E_k - exact|/sum E_k over horizontal waves; e_t = |<uv>/exact - 1|; e_W = sum_k|Tr W_k - exact|/sum_k|exact|. Lines use e_E and e_t; e_W is reported.
Also reported without a line: B's exchange at the draws' own R.

## Numbers accepted
Draws: 16 batches, s = spread/4; two time steps must agree within 3 joint s, or the cell doesn't count. 2s of the stress must be at most 5%.
B: path with first step 1/8 and 1/20 must agree within .5%. Theta by iteration, by Schur and by the age integral within 2%. Pairs: two age steps within 1%.

## Words for one solution
- **R impossible:** smallest eigenvalue of R reaches zero on the path, and the path can't go on with steps down to .004.
- **No answer:** the path stops (step below .004), and Newton at full coupling from the draws' R and from the pairs' R gives none either.
- **Growing memory (refused, counts as no answer):** dG/da = L3 G - f int G G from G(0)=1 marched in age; accepted only if |G| at the last age is below 5% of the start and int G equals Theta within 2%.
- **Several solutions:** Newton also from the draws' R and the pairs' R. The followed one counts. If only an unfollowed one exists with an accepted memory, the cell is "off the path": it can be neither alive nor dead by accuracy.

## Words for a cell
Counts only if the draws are accepted AND "no forgetting" misses the stress by 15% or has no answer (otherwise the cell doesn't see memory) AND 4f isn't alive there.
- **alive:** e_t <= 10% and e_E <= 10% (each may use 2s more), answer accepted, and e_t not above the pairs' by more than 2s.
- **dead:** (a) R impossible, no answer or refused, while the draws are steady and the pairs have an answer; or (b) e_t or e_E above 25% and e_t not below the pairs'; or (c) e_t above 50%.
- otherwise no decision.

## Words for the form (nine cells S, U)
- **FORM DEAD:** at least 3 dead cells on at least 2 wave sets; or e_t not below the pairs' (by more than 2s) in at least two thirds of the counting cells (the page's own kill line).
- **ALIVE:** at least two thirds of the counting cells alive, none dead, at least 2 of 3 U cells alive, at least 6 cells counting.
- otherwise **NO DECISION**.
A failure hits the form (6) and its gap "the disturbers stay as long as the trio"; the core (exact law with the memory of whole trios) isn't touched by any outcome here.

## Ride cells: their own word, no part in the verdict
P = energy per time reaching families q and r beyond their own stirring. "Rides well": B's P within 25% of the draws in R3 and R4 and nearer than the pairs in both. "Rides badly": off by more than 2x in either
while within 25% in R1. Otherwise no decision. What it can say: ladders of 5 to 9 steps have ends, and one long wave only. A bad word shows a fault in these ladders; a good word doesn't show that the ride cancels in a full flow.

## Would this kill a model known to work?
Pairs with own memory work within some 10 to 20% on such nets without a ride (page's six: 6 to 13%). A first draft had 20% in (b); that could kill them by a small margin, so it is 25%. Line (c) isn't used on ride cells, where pairs are known to fail.
