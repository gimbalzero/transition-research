# Possible by construction (Thyra, rival 12, 29 December 2026)
**JUDGED: sound with limits** ([report](../../judge/push_rival_square_derivation.md)): F1 is out (it was already, 26 December). Not upheld: "no such rule ends a foursome's memory", "never finite, for every M", "a pure number comes with them".  
**HINT, one hand, unjudged.** Sections 1 to 6 were pushed before any program ran (289fcf20; [lines](lines.md)) and are unchanged since; what the programs changed is in section 7. Nothing fitted, no measured number, no flow.

**In six lines**
1. **No equation comes out of this route.** Two wishes come apart: energies that can't go negative, and an end for the foursome from inside.
2. *The square (F1) is out at check 3.* It keeps every energy positive by draining slaved swirls: .52 of the right energy at equal damping, none at all once the swirl is damped 2.35 times faster than its two pushers together.
3. *No small repair:* a rule built from the square and the gain that feeds a slaved swirl rightly is the plain set again, which goes negative.
4. *Possible averages can be had by proof, with shear and without a square:* take the fives from a real law that has the present averages. But nothing says which law, none is written down here, and the simplest rule for the fives fails.
5. *No smooth closed set of one-time averages, of any size, ends a foursome's memory near equal energies.* If the couplings are let in, a pure number comes with them.
6. My two tests of line 5 against draws missed their lines. It rests on its proof, not on a run.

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

## 7. Checks, in the brief's order
| Check | Result | Control |
|---|---|---|
| **1. Weak exchange,** F1 | **passes:** rest falls with power 4.98 to 5.00, zero-push trio included | F1 without its gain: 2.8 to 3.0 |
| **2. Strong exchange,** 100 nets of six, half with three swirls unstirred, c = 1, 3, 10 | **passes:** settled in all 300 cases, no negative energy, two tolerances agree. Marched, 20 nets to t = 12: none negative | plain set: negative in 4 nets at each c, no answer in 1, 2, 2 |
| beside it | of 150 unstirred swirls F1 leaves 47, 35, 35 under 1% of the largest energy; most of them are low in the plain set too. Where that has over 2%, F1 gives less than half of it for 18 of 147, 19 of 144, 19 of 144. No draws here | |
| Ride | by hand only: (sum of k).V = 0 in every foursome | |
| **3a. Slaved swirl,** one trio, z = .1, .5, 1, 2, 2.3 | **fails:** .961, .749, .523, .132, .020 of the exact energy (line: within 5%) | plain set .994 to 1.000 |
| 3a, z = 2.5 and 5 | no live answer: the energy only follows the trace of stirring (1e-9, 1e-14) to zero | |
| 3b. Nets of six, loss 5 and 25 | F1 over plain .0004 to .11 | plain within 6% of draws (rival 10) |
| 4. Draws for 3a's exact formula | missed its line at first (.975), .988, .995 at half and quarter step: a first-order step error of the reused stepper | |

**F1 stops here.** Program and (7) meet as the slaved swirl gets weaker (.019017 against .019017 at z = 2.3; at z = .1 they are .6% apart at the first strength, over my line of .1%, and .04% at a quarter of it).
*F4, run beside it without a line:* .985 to .916 on one trio, .87 to .99 on the nets. Its foursomes end, and it still underfeeds.

**The statements**
- **(8), check 5:** two-value swirls ask 10a = 4, 15b = -3 exactly, and so does the gamma law (control). A slaved trio asks a = 1/2, b = -1/2 exactly. *Stronger than I had by hand:* for three slaved nets (d = pq + 2rs; d = pq, e = pr, f = qr; d = pq, e = dr) **no a, b fit even the one net:** best misses 5.7 of 48, .67 of 6, 4.9 of 24. So the lowest-order rule isn't possible at slaved states, whatever its two numbers.
- **C, algebra:** real parts of the rates 1e-15 at M = 4, 5, 6. Exchange per push at held energies follows e with power +1.00 for M = 4 and 6, -1.00 for M = 5: zero, endless, zero.
- **C against draws, 6c: line missed.** Draws of the net of six level off at .41. It keeps two quantities; at least .11 of a departure is tied to those, the rest I can't explain.
- **C against draws, 6d (new line, committed first): missed too.** Seven swirls, seven trios, only the energy kept, two nets:

| ages | 25 to 50 | 50 to 100 | 1000 to 2000 |
|---|---|---|---|
| cut at 4 swirls | .75, .74 | .75, .75 | .75, .75 |
| cut at 5 | .18, .21 | .19, .16 | .20, .20 |
| draws | .17, .05 | .14, .03 | not run |

  The draws keep falling and the cuts don't, but by age 100 they aren't below .02, and at these ages the cut at 5 is no further off than net 0's draws. I stopped here instead of looking for a net that obliges. So tiny nets themselves forget slowly, and C says less about them than about many swirls.

## 8. What broke, and what is left
- **F1's assumption that broke:** "the gain from unequal energies acts once". Beside a slaved swirl loss and gain are the same size and must cancel to all orders.
- **Possible averages, shear and energy per trio go together** (statement B). That one rule also has weak exchange and independent groups right is not shown for many swirls: no such rule has been written down.
- **Demand that fails:** the foursome's own end without a number, inside one-time averages.
- **Gaps, named, not filled:** which law gives the fives; lam, how fast four swirls forget against the rate the couplings set.
- **Disagreement with the brief.** Negative energies and the missing end are two faults, not one. The first is about the fives at the edge of the possible, the second about their memory. A square aims at both and hits neither. The strong-exchange check should also ask whether unstirred swirls keep the right energy: F1 passes it, and fails for the slaved swirl one check later.
- **Doors not closed by this page:** averages at two times; memories read moving with the fluid; rules not smooth at equal energies; rules that steer by the antisymmetric part of (4).

## 9. Not checked
A second hand; statement B by program, and whether a rule mu(m) that is continuous, right for independent groups and right at weak exchange exists for many swirls; statement A where the antisymmetric part isn't zero; the slow ride by program; draws for check 2 (F1 is compared with the plain set there); the .3 left in 6c; walls, real waves; cost (F1's count is on its card, far over the line; nothing new to count). Junk's result is quoted from memory, no paper was opened, novelty not searched. B is known mathematics applied here. `verify_logs.py` can't take .txt. No kill test was run, since check 3 failed.
The first explicit march in check 2 differed between steps on nets 3 and 15 and is replaced by `s2m`. Nothing was refused; no closed file, no page of rival 11 and no exam page was opened.

**Programs reused, unchanged:** `rings/inventor/forms`, `forms2`; `rival-two-accounts/acc`, `exact`, `nets`, `c3b2`. **New:** `s1`, `s2`, `s2m`, `s3`, `s3c`, `s4b`, `s5`, `s6`, `s6d` with logs. Strip `.txt` and run beside the reused ones.

---
## Lab book entry
### Possible by construction (Thyra, 29 December 2026)
**Question.** Can what five swirls give back be written so that energies can't go negative, with shear allowed and the foursome's end coming from inside?
**Reasoning.** With loss Gam = N3 + square and gain G from unequal energies, the plain set is (Gam - G)^-1; F1 lets G act once and is positive. Beside a slaved swirl the square equals G exactly, so Gam - G = N3: only (Gam - G)^-1 feeds it rightly. Otherwise: take the fives from any real law with the present averages; each step is then the motion of real swirls, so averages stay possible (Nagumo). Near equal energies any smooth closed set of one-time averages moves by P D P, antisymmetric: nothing dies, and settled exchange is zero or endless as losses vanish. With couplings let in, the end is lam times a coupling over a root of couplings, lam free.
**Outcome.** No equation. F1 out: a slaved swirl gets .52 of its energy at equal damping and none beyond 2.35. Possible averages with shear: by proof, for any rule that takes the fives from a real law; no such rule is written down for many swirls. The foursome's end: not from one-time averages.
**Label.** HINT, one hand, unjudged. Two tests of the last point against draws missed their lines (tiny nets forget slowly); it rests on its proof.
**What broke.** "The gain acts once." Also my hope that a net of six would show equal energies returning.
**What it taught.** (1) No negative energies isn't the same as right energies: a form can stay possible by starving a swirl. (2) Possible averages ask something of the fives only at the edge, and slaved swirls live there. (3) Being possible and forgetting are two demands; solving one says nothing on the other. (4) Before using a tiny net to show forgetting, count what it keeps.
