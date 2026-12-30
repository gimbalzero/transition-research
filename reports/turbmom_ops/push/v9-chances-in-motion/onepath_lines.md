# One common path for all three legs of a trio: hand result and lines (Oddny, 30 December 2026)
Ada's question, 06:47 UTC: read the trio along *one* fluid path; exact = P + lines + D' + L' there; how large is L' beside L (fixed places) and L + Y (each leg on its own path)? Written before any number. Our record: [from-one-particle](../from-one-particle/page.md), judged: pairs written in that frame leave small swirls about 30% too little energy, because they count the particle's own speed as forgetting. This page works out the same thing at the first order beyond pairs.

## 1. By hand
Seen from one marked particle, w(x,t) = u(x + rho(t), t), rho its path since the start. So each wave only gets a factor:

    w_k(t) = u_k(t) e^{i k.rho(t)}                                                                    (1)

**At one time nothing changes:** in a trio k + p + q = 0 the factors multiply to 1. So exact is the same, P is the same, and only the split changes. *All three legs together feel no ride at all.*

**In one line alone the factor stays.** To second order in the swirls,

    < w_k(t) w_k(0)* > = < u_k(t) u_k(0)* >  -  1/2 < (k.rho)² > U_k e^{-n_k t}  +  single waves,       (2)

and the same factor on the answer. <(k.rho)²> = sum over *all* waves q of (k.R_q k) 2 [ t/n_q - (1 - e^{-n_q t})/n_q² ]. "Single waves": every other term (rho with a swirl of the line; mixed averages of two different waves w_k, w_k') needs one *given* partner, not a sum over partners. In an endless box each is 1/n³ of a sum and vanishes for a given trio.
**So in this frame the ride isn't taken out of a line; it is put in a second time.** The fixed-place line already forgets by being carried; here it also forgets by the marker's motion. Quadratic, so a marker moving backwards does the same (as the judge of from-one-particle found).

    lines(one path) = K + ride,     ride = the trio integral with - 1/2 <(k.rho)²> on each leg
    L' = L - ride                   (with each line's own average kept, D' included in the lines)

**What the marker does cure:** a uniform ride V0 given from outside drops out of the equation for w at once. And close to the marker the swirls and the marker move together. (2) is the average over all places; near the marker the mixed averages of w_k with w_k' add up, and there the ride does cancel. *That is the cost of a frame that isn't uniform:* the good property holds near one point, while a trio of given waves, or an energy per size, is an average over the box. Which place to read is a choice nothing forces.

## 2. What is computed
*ride* for the eight crowds (trios 1 to 4, U1, U2, loss k²), box average, endless-box form (2). L, K, K', D come from loss.log.txt. So **L' = L - ride**, to be set beside L and L + Y. Program and reader: [onepath.py.txt](onepath.py.txt).
**Not computed:** the reading near the marker (needs two-wave averages, sums over pairs of partners); the six-wave nets, where the dropped single-wave terms are as large as the rest, so (2) says nothing there.

## 3. Lines, per cell, vectors of three
*Settled:* ride moves by at most 2% of |L| from n = 8 to 12, radius 5 to 6, 480 to 960 steps.
| |L'|/|L| | word |
|---|---|
| under 1/3 | small |
| 1/3 to .9 | smaller |
| .9 to 1.1 | like L |
| over 1.1 | larger |

**All:** six or more "small": *small;* six or more "like L" or "larger": *not small;* more than two not settled: *not decided;* else *by the cell*.
**Seen before:** L, L + Y for all cells. ride for none.
**I expect** *not small*, mostly larger: the ride adds forgetting to lines that already forget too much where large swirls carry.
**Meaning.** *Small:* a pair equation on one path, box average, is worth growing. *Not small:* it isn't, at this order, in the box average; **nothing follows for the reading near the marker**, and not "no reading removes the loop". No number goes into a form.

## 4. Choices
Box average; marker labelled at the earlier time; the endless-box form; .02, 1/3, .9, 1.1, six of eight.
