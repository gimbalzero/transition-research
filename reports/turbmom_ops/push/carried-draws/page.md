# Draws carried so that the picture changes least (Ada, 2 January 2027; lines written first; read: carrying does not help enough; UNJUDGED)
**Claim (could be wrong).** Swirls written in a few random draws fail only because the draws stand still. Let the flow carry the draws, in the one way that leaves the rest of the picture changing least, and the form stays possible and paid for, follows a random ride, and stays near the truth for longer.

## Equations
x_i = P_i(b), P_i a polynomial up to degree 3 in Gaussian draws b (orthogonal projection Q3, as in `push/five/edburga/page.md`).
The draws move: db_i/dt = V_i(b), V_i = sum over trios (i,j,k) of v_i b_j b_k with v_i + v_j + v_k = 0 in each trio. Such a motion keeps the draws Gaussian and independent at every moment [exact: no divergence, and sum b_i V_i = 0].
    dP_i/dt = Q3[ c_i sum P_j P_k - V.grad P_i ] - nu_i P_i
V is the one with the least sum_i <(dP_i/dt)^2>, energy as the measure.
- **Possible:** averages of a real random motion at each moment [exact].
- **Paid for:** V.grad is antisymmetric in the Gaussian average, also after Q3, so it changes no energy; the exchange's account is kept because Q3 is orthogonal [exact].
- **Equal energies:** there V takes the whole exchange and P stands still [exact].
- **A random ride** (one partner unchanging, turning two others): V takes it whole if the two carry equal energy [exact]; otherwise in part.
## Choices and what forces them
Degree 3: nothing (open gap, as before). The start instant: nothing, softened but not removed. Energy as the measure of change: it is what the exchange keeps; not the only measure. V quadratic in the net's own trios: the shape of the exchange; higher V aren't allowed here, a choice.
## Not new
Draws carried by the fluid: Dor and Imamura 1969, Canavan and Leith 1968, Canavan 1970 (energy kept, equal energies kept, random ride kept; doesn't relax irreversibly), Hogge and Meecham 1978 (abstracts only read). The rule of least change wasn't seen in a short search; that is no claim of novelty.
## Lines (written first)
Same 24 seven-wave nets without loss as Edburga's (seeds 1 to 24), truth and converged pairs by Tibba's programs, summed miss of seven energies. Still draws: nearer than pairs in 16, 8, 5 at times 1, 2, 3.
- **Carrying helps** if the count at time 2 is at least 14 and at time 3 at least 12. **It doesn't** if both are at most 10. Between: no decision.
- **Checks, else no reading:** energy total kept to 1e-6; step halved changes no miss by more than 2%; V = 0 gives Edburga's numbers.
- **My forecast:** 18, 13, 10: better than still draws, not enough at time 3, because nothing forgets.

## Read by the lines (2 January 2027, 01:50 UTC; one hand, UNJUDGED)
| nearer than converged pairs, of 24 | time .95 | 1.95 | 2.95 |
|---|---|---|---|
| draws that stand still | 16 | 8 | 6 (judge: 5, one net inside the noise) |
| **draws the flow carries** | **19** | **10** | **8** |

**By the lines: carrying doesn't help** (at most 10 at both later times). My forecast, 18, 13, 10, was too high.
Checks: energy total kept to 2e-9; halving the step moves nothing by more than 2e-6; still draws give the judge's misses within the noise of the truth.
**A first count is void** (`all_wrong_times.txt`): I read the form at 1, 2, 3 and the truth at .95, 1.95, 2.95. The check with still draws caught it.
**What it does well:** the five nets where three filled waves make one trio or none of their own (9, 12, 15, 18) or one wave holds nearly all: there carrying takes the motion over and the miss at late times falls from .5 to .001. **Where it fails:** all eight nets with every wave alive, by three to seven times the miss of pairs at time 2. It changes nothing at all in nets 3, 6, 21, 24.
**What broke.** The claim said standing still was the only fault. It isn't. In a crowd the picture grows ever more complicated, past the third degree, and the cut has nowhere to send that: it turns it back. Without loss the cut system only swings; it can't forget. Pairs forget. That reading is [ARGUED], not shown.
**Next question it leaves:** let what passes the third degree be lost and come back as fresh draws, at the rate the equations themselves give. Then draws are renewed by the flow, possible and paid for, and pairs are the same step taken at the first degree.

**Order of events, said openly.** The lines were written before the program, but the push meant to fix them was refused by the ledger check and I saw it only after the numbers were in. Lines and numbers arrive in one commit: that the lines came first rests on my word.
