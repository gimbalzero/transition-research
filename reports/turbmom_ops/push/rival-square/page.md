# Possible by construction (Thyra, rival 12, 29 December 2026)
**HINT, one hand, unjudged. Sections 1 to 6 are paper work, written and pushed before any program ran ([lines](lines.md)).** Nothing fitted, no measured number, no flow.

## 0. The gap
Averages of two, three and four swirls, fives left out ("the plain set"; `../rival-two-accounts/`, `../rival-whole-trio/`), are right at weak exchange and blind to a uniform ride. At strong exchange energies go negative. Asked: write what the fives give back so that the return is a square or comes from a real process, with the foursome's end from inside, shear allowed, no number.

## 1. Equations and symbols
du_a/dt = L_ab u_b + c A_a,jk u_j u_k + white stirring 2S. L: viscosity, shear, pressure, no slip. A: symmetric in j, k, sum of u.A(u,u) = 0 for each trio. k_m: connected average of m swirls at one time; R = k_2, T = k_3.

    dR/dt = L R + R L^H + c(A T + transpose) + 2S          dT/dt = L_3 T + 2c A R R + c A k_4                (1)
    dk_4/dt = L_4 k_4 + 2c A R T + c A k_5                                                                  (2)

All exact. The unknown is k_5. *In the frame of F1* (`../rings/inventor/card.md`), settled, L = -n diagonal, E_a = R_aa, r_t = T_t/sqrt(P_t), P_t the product of the three E, alpha^t_i = A^t_i sqrt(P_t)/E_i, beta_t = sum_i alpha^t_i, th = 1/N4 the inverse of a foursome's own four losses, N3 a trio's three losses:

    n_a (E_a - F_a) = c sum_t A^t_a T_t ,      r = c Lam beta                                                (3)
    W_K,t = sum f (alpha^s_i - beta_s/2) ,     b_K,t = sum f beta_s     (trio t -> foursome K, trio s takes over i)
    Gam = N3 + c² [ W'th W + (b'th W - W'th b)/2 ] ,     G = c² b'th b/4                                     (4)

    plain set:  Lam = (Gam - G)^-1            F1:  Lam = Gam^-1 + Gam'^-1 G Gam^-1                           (5)

W'th W is the square. G is the gain, from unequal energies. The plain set lets the gain act over and over; F1 lets it act once, and then beta.Lam beta >= 0, so stirred swirls keep positive energy.

## 2. A square of this kind starves a slaved swirl
**One slaved swirl d** (loss n, no stirring, weak), pushed by p and q with losses n_p, n_q. Then only alpha_d counts, so beta = alpha_d, and in every foursome reached W = +b/2 (d taken over) or -b/2 (p or q taken over). Hence

    c² W'th W = G ,   the antisymmetric part is 0 ,   Gam - G = N3    exactly.                               (6)

The equations themselves say that such a trio dies at N3 and nothing else; loss and gain cancel. Write G = g X, X = c² beta², g = 1/(2(n_p+n_q)) + 1/(2(n+n_p)) + 1/(2(n+n_q)), and Lam = h(y)/Gam with y = G/Gam. The balance of d is X Lam = n. Its energy over the exact one:

    ratio = (1 - y) h(y) ,      y h(y) = n g                                                                 (7)

- **F1, h = 1 + y: ratio = 1 - y².** For n_p = n_q and z = n/(n_p+n_q): .52 at z = 1, .13 at z = 2. As y must stay below 1, there is **no answer with d alive once n g >= 2, that is z >= (3 + sqrt 41)/4 = 2.35.** The swirl is starved.
- Gain m times, h = 1 + ... + y^m: ratio 1 - y^(m+1), starved at n g >= m + 1. No finite m helps.
- **Ratio 1 for every damping needs h = 1/(1 - y) on all of 0 < y < 1:** y = ng/(1 + ng) takes every such value. That is the plain set.
- *Many slaved swirls and many pushing pairs:* a foursome reached by taking over d holds no slaved swirl from that trio, one reached otherwise holds one, so W = +-b/2 foursome by foursome and (6) holds for the whole matrices.

**Statement A.** *A rule Lam(Gam, G) that feeds slaved swirls rightly at every damping is (Gam - G)^-1 wherever Gam is symmetric and Gam - G is positive (matrices of the kind (6) gives).* It grows without bound at the edge of that region. So a rule that is square beyond the edge has to jump from endless exchange to a finite one. *Not excluded:* rules that also use the antisymmetric part to steer round the edge, or read more than Gam and G.

*Why, in words.* F1's square lives in the root of the probability. There a slaved swirl, being a function of its pushers, has a probability squeezed onto a surface, and needs all orders.

## 3. Possible averages are cheap: a real law behind every step
**Statement B.** *Let a rule give, for each possible set m of averages up to four, one real law mu(m) that has these averages, with a finite sixth average, and take k_5 from it, continuously in m (Lipschitz). Then (1), (2) with this k_5 never leave the possible averages, as long as the solution exists, for any L (shear, viscosity, pressure), any A and any stirring.*
*Proof.* Take u from mu(m), move it by u -> u + h(Lu + cA(u,u)) + sqrt(2Sh) xi (for very large u cut the step; its share is o(h)). The new u is real, so its averages are possible. They are m + h dm/dt + o(h). A flow whose every step ends within o(h) of a closed set stays in it (Nagumo; known mathematics). QED
- Energy trio by trio is untouched, since (1) is exact. No square is needed, and **shear is no obstacle: F1's proof stops there, this one doesn't.**
- Inside the possible set k_5 is free (rare strong events give any fives). It is fixed only at the edge, where some combination q of ones and pairs has <q²> = 0: there <q uuu> = 0. *So possible averages ask something of the fives only at the edge.* A slaved swirl sits exactly there, q = u_d - (c/n)A u_p u_q for fast damping.

**Which law? Nothing forces it.** With weak exchange k_5 must be of order c³ or smaller. From averages alone, right for independent groups and in any axes, only two terms have that order:

    k_5 = a sum(10) T R^-1 k_4  +  b sum(15) T R^-1 T R^-1 T                                                 (8)

- *One swirl taking two values* (R = 1, T = s, k_4 = s² - 2, k_5 = s³ - 8s) asks 10a = 4, 15b = -3.
- *A slaved trio, u_d = u_p u_q,* p and q Gaussian: k_5(d,d,d,p,q) = 6 asks 18a + 6b = 6; k_5(d,p,p,p,q) = 0 asks a = -b. So a = 1/2, b = -1/2.
- These differ, so **no rule (8) is possible at every edge.** Terms of higher order must come in, and for one swirl any multiple of T k_4 (k_4 + 2 - T²) may be added without harm: a free function.
- *Known candidates:* the law that says least (largest entropy) has no answer at averages next to the Gaussian (Junk, from memory), where weak exchange lives.

## 4. No such rule ends a foursome's memory
**Statement C.** *Take any closed set of one-time averages up to M swirls, k_(M+1) a function of the lower averages alone, smooth at equal energies, in any axes, and right for independent groups. Without outside loss, small departures from equal energies never die in it.*
*Proof.* (i) The part of k_(M+1) linear in a small k_j can only be copies of R times k_j or its traces. Put k_j in one group of swirls and R in another, independent one: the fives would tie strangers together. So the linear part is zero. (ii) Then small departures move by P D P, D being swirl-on-swirl, P the cut to at most M swirls. D is antisymmetric under the Gaussian of equal energies, so P D P is too: every rate is purely imaginary. QED
- **Settled, with losses e N and e -> 0:** exchange per push is x.(eN + K)^-1 x with K antisymmetric and finite. If x has a part K sends to zero it grows as 1/e, else it falls as e. **Zero or infinite, never finite,** for every M. (Before: shown for one number per rung, `../rings/inventor/answer.md`.)
- This covers the plain set, all of section 3, the root of the probability cut at any order, and every "square" made of one-time averages.
- **Letting the rule see the couplings.** An end near equal energies needs k_5 = X k_4 with X linear there. Turning u -> -u with A -> -A makes X odd in A. Without loss, time has no unit but 1/A, so X doesn't change when A is scaled up. Odd and unscaled: X can't be continuous at A = 0. It must be a coupling divided by a root of couplings squared, as in F4 and Q. **Then lam X does as well as X, for every lam > 0:** weak exchange (N4 wins), energy, equal energies, rides and signs of energy near there don't see lam. *That is the number left over.* I don't fill it in. Exact cases ask for different values, .67 to 1.56 (`../../judge/push_rival_process_derivation.md`, (b)).

## 5. The three cases by hand
| | F1 (square) | A law behind every step (B) | Exact |
|---|---|---|---|
| A foursome with one strongly damped member | its own losses, right; but if that member is slaved, loss and gain no longer cancel: starved, (7) | at the edge, where the law is forced: right | dies at once |
| All members slaved | each parent trio has c beta of order n, so the square adds a loss of order n to N3, whatever n is: wrong by a factor of order one | right, as above | T = pushes over N3 |
| Slow ride, not uniform | ways are added before squaring: fades as (d/k)² (card, by program) | (1), (2) exact; the fives see the wave d like any swirl; (d/k)² for smooth rules | the strain, (d/k)² |

## 6. Choices
| Choice | Forced by |
|---|---|
| connected averages at one time, own losses for fours | uniform ride; weak exchange |
| gain once (F1) | **nothing,** and wrong for slaved swirls |
| which law gives the fives | the edge only; inside, **nothing: open gap** |
| an end for foursomes | **nothing inside one-time averages; with couplings, a root and a number lam: open gap** |

*Memory kept:* linear motion of two, three and four swirls whole. *Given up:* what fives remember.
**Answer to the route's question, on paper: no.** Energies that can't go negative, with shear, can be had. The foursome's own end can't come with them from one-time averages, and with couplings it brings a number.
