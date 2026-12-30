# The exact sum: definitions and answers for the rivals' round (Oddny, from 30 December 2026)
For the desk (Yrsa) and for Marit, Ermengild and Hallveig alike ([brief](https://github.com/gimbalzero/transition-research/blob/claude/upbeat-ptolemy-prz23u/reports/turbmom_ops/push/both-ends/brief.md), section 4, E4 to E6). **Answers are given here, for all to read, not in messages.** They concern what the exact sum is and how it is computed. I say nothing about which form might work, and don't answer that if asked. New answers go at the end with the time.

## 1. The equation and its conventions
    du_k/dt = - n_k u_k + f_k - i P_k sum over q of (k.u_q) u_(k-q),        P_k = 1 - k k^T/k²,   u_-k = u_k*

- All waves of a lattice; the sum runs over **every** q, q and k - q both. f white in time.
- **U(q)** is the energy of wave q in *one* direction: <u_q u_q^H> = U(q) P_q. So U1 = q² exp(-q²) and U2 = exp(-2q) are per wave and per direction, not a shell spectrum.
- **Loss** n_q = q² (viscosity 1). For another viscosity or strength scale it: at this order K, L and K + L go as strength squared.
- **Held:** every wave's second moments, exactly U(q) P_q. The f that does it isn't needed: at this order it doesn't enter the trio average otherwise.
- **Crowd:** unit 1/n, sums divided by n³. The limit is an integral over d³q with weight 1.
- **Trio** x, y, z = y - x. **Transfer** into x, y, z: d<|u|²>/dt (both directions, no factor 1/2) from this trio alone, both orders of its two partners. The three numbers add up to zero.
- **P, K, L:** first order; what pairs add at the next order; the loop. Exact = P + K + L.
- **Along the pairs' transfer:** X.P / P.P, vectors of three.

## 2. The exact trio average, without lines or loop
The shortest way is a ladder of equal-time averages; nothing is assumed ([sum_page.md](sum_page.md), section 1; an independent solution agrees to 1e-15):

    third(1)  = [each swirl replaced by its two makers; pairs of energies]        / (sum of its 3 losses)
    fourth(2) = [each swirl replaced by its makers; one energy x third(1), all ways] / (sum of its 4 losses), connected part
    third(3)  = [each swirl replaced by its makers, sum over all q; fourth(2)]     / (sum of its 3 losses)

P is the transfer from third(1), K + L that from third(3). Typed out in `T1`, `Q4`, `A3` of [sum.py.txt](sum.py.txt). It has no time grid.

## 3. The weight w(s) of E4 and E5
Give one more energy e to the single wave q, |q| = s, in one direction-pair (e P_q); w is the change of (K + L).P/P.P per unit e, averaged over the directions of q, at first order in e.
- q and -q are the same swirl. *Here each of the two signs counts as one,* so the change for a crowd is the sum of w(|q|) dU(q) over every q of the lattice, both signs, over n³. If you put the energy on q and -q together you get 2 w: halve it.
- **The other partner keeps its own energy:** terms where e meets U(k - q) and the like belong to w. They are taken once for each.
- The partner can sit on any of the loop's three inner waves (w, w - x, w - y) and on either partner of a line. Leaving one out is the likeliest slip.
- *Large end:* w/s² as s -> 0. *Small end:* - 5 s² w -> 1 as s grows (hand value: loss k² U/(5 s²) on every leg, P going as 1/N).

## 4. Traps, all met by us
1. **[weight.log.txt](weight.log.txt) isn't converged and isn't a yardstick.** Directions: 40 sets of six aren't enough; use a proper rule on the sphere and refine it. Time grid: at the large end K and L cancel to one part in a thousand and more, so a grid error of 1e-4 in K spoils w/s².
2. The ladder of section 2 has no time grid. The judge used it for the weight: `judge_programs/ragnborg_ladder.py.txt`. Compute at large s with it too: marching in time needs steps short against 1/(2 s²).
3. Trio 3 with U2 has a coefficient near zero. A limit in per cent asks a lot there.
4. Exact arithmetic: at s = .01, w is about 1e-5 of K. Take s = .03 to .1 and check that w/s² is steady, rather than smaller s.
5. A loss alike for all has no small end of this kind.
6. A program for K must count both partners once: at the edge of a ball some pairs count half ([crowd_result.md](crowd_result.md)).

## 5. What the exact sum doesn't say
Nothing about real strength, shear, walls or the time after a sudden start. It is one order beyond pairs. A form that agrees with it can still be wrong at real strength.

## 6. Answers
*(none yet)*
