# A big wave answered by the crowd's whole change, with every kick paid (Ada, 1 January 2027; paper, one hand, UNJUDGED)
**JUDGED (Plectrud): unsound as written, core right; THIS FORM FAILS** ([report](../../judge/push_whole_answer_derivation.md); its wordings bind).
- **Negative energy.** Three filled waves, one empty wave m reached by three paths with strengths X1, X2, X3. Energy of m at first: truth (X1+X2+X3)^2; pairs X1^2+X2^2+X3^2; this F with path 1 kept: truth less 2 X2 X3, **no square**. Solved in full at t = .5: truth +.002, pairs +.045, this F -.013. Also in 16 of 1400 random Navier-Stokes cases at leading order. Kill line 2 is met. Seen from starts with nearly empty waves; with all waves alive none of 14 nets went negative.
- **Stands:** one scalar makes the *sum* of energies exact at every moment, to rounding in a program. It needs a third line B = <b b>, set to zero afterwards: kicks are dF/dB, **not** 2 dF/dC.
- **Falls:** "add waves one by one" as a test of the border (with all kept this F is pairs again on that net); "can't come together" in section 3 (shown only: this road doesn't end); T0720 as evidence (another form); "hours" (that is per round; in all days to weeks); nearer than pairs (7 of 14 nets).
**Question.** Pairs answer their own wave with the crowd's kicks and brakes frozen ([judged](../../judge/push_turned_kicks_derivation.md)). What is the smallest equation that doesn't, still makes no energy, and what does it cost? Nothing computed here. Earlier nearest: T0948, T1010 (first order beyond pairs), T0720 (its negative energies), `what-is-kept-real/stock.md` (demands K, P, R).

## 1. One quantity that makes the equations
Write each swirl a with its answering partner b (b marks where a nudge enters). The flow's only coupling is the sum over trios b A a a. Put C = <a a>, G = <a b>. All brakes and kicks come from one scalar F[C, G]: Sigma = dF/dG, D = 2 dF/dC (factors by convention). Pairs: F2 = the one picture with two trio-corners and three lines.
**Exact, for any F made of closed pictures with whole trio-corners:** a linear change of (a, b) that leaves b A a a alone leaves every picture alone. Three such changes:
| change | what it gives |
|---|---|
| b -> b + e(t) a  (the corner changes by e a A a a = 0) | swirls on swirls make no energy, at every moment, in every such F |
| a_k -> e^(ik.X(t)) a_k, b likewise | a common ride |
| turning all axes | turning |
So energy is safe as long as brakes, kicks **and the payers' share** all come from the same F. Ride and turning hold for the crowd's answer to a *laid-on* motion, not by themselves for its own waves.

## 2. The smallest F with a whole answer
Choose waves K to be "kept". Let P_K[C, G] be the crowd's first-order answer to a wave K laid on it, with the stress's own scatter as its noise part, **solved with kicks and brakes changing too**: L = (bare corner) + (pairs' exchange changed by the change of the crowd); P = bare corner x two lines x L. Take

    F = F2[crowd trios only] + (1/2) sum over kept K of  W_K . P_K[C, G] ,      W_K = the kept wave's own C and G .

- dF/dW gives the kept wave its brake and its kicks: both are the crowd's whole answer.
- dF/d(crowd line) gives what the crowd pays and what the wave does to its memory. This is new beside way two and `own_answer`: the payment isn't put back by hand, it is the other derivative.
- First term of P alone = ordinary pairs. First correction = the loop over four trios of T0948. The rest of the sum is what makes the answer whole.

| Demand | This F |
|---|---|
| K, kicks of full size | yes, on average (no copies are drawn) |
| P, payment | yes, exactly, by section 1 (trios with two kept waves need their own pictures, or they are missing) |
| R, turning, sliding | **to first order in the kept wave's energy only.** P's answer is whole for a crowd that obeys F2. Here the crowd obeys F, so the answer lacks the change of the new terms |
| energies never negative | **not known.** No model of real swirls is behind it; the first correction alone is known to fail (T0720) |
| no number, no cut in age | yes |
| no free choice | **no: which waves are kept is a border that nothing forces** |

## 3. Can the border go away?
Keeping every wave would need an F whose own second change is its own brake, for all waves at once. Adding the missing change makes a new F, whose change is missing again. So by this road: **whole answers for all waves, no energy made, and a closed finite set don't come together.** That is an argument about this construction, no proof for every closure. (Said before us for quantum fields, with a like conflict for electrons: [prior art](prior_art.md). An analogy, no proof for a fluid.)
**What could still save it:** the demand is sharp only for waves much wider than their swirls. If the correction dies out fast enough as the kept wave shrinks, the border is a numerical limit, not a choice. That can be tested: add waves one by one, largest first, and the answer must stop moving.

## 4. Cost, counted and not timed
For each kept wave and each pace w: one linear problem for the change of the crowd, unknowns (crowd waves) x (ages), solved by repeated use of the pairs' sum; each use costs about a few sweeps of pairs. The payers' share needs the same solutions, once more. So about (kept waves) x (paces) x (tens) sweeps for each round, against one sweep for pairs. In a small box with a handful of kept waves that is work for hours, if a pairs sweep takes seconds. Between walls each sweep is far dearer, and it isn't shown to be payable.

## 5. What would kill it, before any flow
1. A picture of P's derivative that leaves section 1's rule (energy made).
2. A tiny net where this F gives a negative energy, or is further from the exact answer than pairs, with one wave kept.
3. Two kept waves giving an answer clearly different from one, on a net where the truth is known.
**Forced?** F2: pairs, an assumption. P with pairs' own exchange: forced by "whole" for a pairs crowd. One kept line in each picture: **not forced.** Which waves: **not forced.**
