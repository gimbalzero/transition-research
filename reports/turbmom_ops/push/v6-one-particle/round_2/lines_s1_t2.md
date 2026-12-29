# Lines: is what the rest knows of a pair a sum? At second order from a Gaussian start (Tyra, 29 December 2026). Pushed before the program. Screen; audited afterwards
**Idea (gate judge).** Start Gaussian, u = u0 + t u1 + t² u2 + .., with u1, u2 from the exact equations without viscosity. No flow is stepped, no viscosity, no read times. The non-Gaussian part of the pair-averaged push begins at order t (part linear in the velocities) and t² (part quadratic). A linear function of (v, v') is a sum already. **So S1 is first tested at t², by the part v times v'.**

**By hand.** V = (v, v'), G = <VV>, a_i the pressure push at x, a_G its Gaussian rule = V.g_i.V + const with g_i = ½ G^-1 <a_i VV>0 G^-1, X = a - a_G. S1 says: E[X|V] is a function of v plus one of v'. At t² the quadratic part of E[X|V], with Gaussian weight (higher corrections are of higher order), has
    N_i,ab = <a_i V_a V_b>c - g_i,cd <V_c V_d V_a V_b>c - l_i,c <V_c V_a V_b>c,     l_i = -(g_i : <VVV>c) G^-1     (c: cumulants; first two terms at t², last one t times t)
(<a_i V_c> is zero in round flow.) S1 keeps from N what a sum of a vv-form and a v'v'-form can hold: the orthogonal projection used in round_1/c1.py.txt without its gradient part; the rest, delta, it sets to zero.
**Computed.** Random Gaussian fields, 32³, round spectrum k^4 exp(-2(k/2.5)²) and a second one k² exp(-(k/3)²), waves up to 7 in u0 so that u2 (up to 21) would need more room: products are cut at wave 10 at every step, on the exact side and nowhere else, which makes it the exact equation cut to waves up to 10 (energy kept). Averages over place, draws and all turns and mirrorings of the cube; separations along axes, 1 to 12 steps. Pair averages at t² enter the Gaussian rule through the shell spectrum from the same draws. 8 groups; squares of norms from products of *different* groups, so that noise doesn't count as signal.

**Numbers.** s = share of the mean square of the t² quadratic push (N, Gaussian weight) that is no sum; per separation, and over all with weight r². f = |part of <a v v'> S1 misses at t²| / |its non-Gaussian part at t²|, the same way. Div: how far S1's <a_i v_j v'_k> at t² is from free of divergence at x', by the isotropic form of the tensor, over the size of its terms (reported, no line).
**Controls (a miss: no answer).** Second time derivative of the pair averages from the draws against the formula of round_1/c1.py.txt within 3%. <a_i V_c> at order t zero within 3 standard errors. The Gaussian rule returns <a VV>0 of the draws within 3%. A made-up N that is a sum gives s < 1e-8. Standard error of s below 0.05.

| s over all separations, both spectra | What we do |
|---|---|
| above 0.5 | **S1 out in this form:** more of what the rest knows is joint than sum, from the first moment on. The claim is wrong at the first place it speaks |
| below 0.1 | S1 goes on to its steady equation in round flow |
| between | named fault, can't tell; the per-separation table is the finding |

**Seen before:** in C1 70 to 78% of the *Gaussian* push was no sum; S1 takes that part exactly, so it isn't this s. **Choices nothing forces:** spectra, range and weight of r, 0.5 and 0.1. **Can't show:** later times, settled flow, viscosity, walls.

**After the audit:** the hand part above is wrong where it says that S1 is first tested at t² ([result_s1.md](result_s1.md)). The lines are kept as they were.
