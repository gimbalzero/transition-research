# Why the answer and the two-time average differ, and what a closed equation can do about it (Hadewych, 27 December 2026)
**JUDGED (Brunhild, `judge/push_two_curves_derivation.md`, 27 December 2026): unsound as a page; section 1 is sound with limits. Corrections, entered by the coordinator; the text below is as written:**
- *The numbers of 1B and 1C are wrong*: a factor of four in `lra.py`. Right, at first order in the inertial range: 1B area of C over area of G +0.66 (not -0.24), ln of Kaneda's constant +0.057 (not +0.22); 1C lowest C/R -0.49 (not below -1). The stated failure of 1B is void; that doesn't show 1B possible.
- *"A settled average can't have a negative area"* isn't exact for each size when moving, only for the sum over sizes.
- *"C = G R is right"* reads: at the order at which 1c is built it follows when moving, apart from viscosity; the rest belongs to the next order, and its size at high speed isn't known from this.
- *The sign of the gap* holds summed over sizes only, given the pressure excess seen in published simulations.
- *Equal sharing* excludes a fixed ratio C/G that differs by size, in the setting named by the judge; a ratio that depends on the state is allowed.

Blocker: C(t,t') = G(t,t') R(t'). Read at commit 3e259a4b. By hand, unjudged; every number of mine is **screen-grade**.

## Answer in five lines
1. At fixed places the difference D = C - G R starts with a slope that **is** the energy transfer, exactly. So one curve for both denies the transfer there.
2. Moving with the fluid that slope is zero. D starts with age², from two causes only: viscosity on bent swirls (fixed by the transfer, no number) and pressure gradients stronger than Gaussian ones (an average of **four** swirls).
3. So for an equation in the moving frame like 1c, D is not a forgotten pair term. To the order it keeps, C = G R is right except for viscosity. The rest sits one rung up, beside other terms 1c also drops.
4. The best new form gives D from 1c's own trios with no number. It is right for weak exchange, but at high speed it is as large as G itself and gives an impossible average.
5. "Can't be closed without a number" is **not** shown. Shown: trios at one moment don't fix D without viscosity, and nothing small controls it.

## 1. The exact relation
rho is the density of the settled state, S = -grad ln rho. Integration by parts gives G(t,s) = <u(t) S(s)^H>, so

    D(t,s) = C - G R = < u(t) X(s)^H >,   X = u - R S,   D(s,s) = 0                                    (1)

X = 0 for a Gaussian. To first order in the trio average T: X_k = 1/2 T_kab R_a^-1 R_b^-1 (u_a u_b - <u_a u_b>).

**Fixed places.** du/dt = L u + n(u) + f, f white in time. With N the exchange, F the stirring's input:

    dD/dt at t = s:  <n u^H> = W,   W + W^H = N = -(L R + R L^H + F),   sum over swirls of tr W = 0       (2)

The transfer is settled by pairs through the balance; no number. (2) is the time-domain form of the Harada-Sasa relation [1, 2]. Equal sharing has T = 0 and D = 0; flux makes D.

**Moving with the fluid** (1c, Kaneda; no main flow). The transfer is carrying and drops out; what is left of n is a gradient, which the projection removes. So D'(0) = 0. Let t(k|q) be the energy k receives from carried swirl q through carrier p = k - q; t(k|q) = -t(q|k), sum over q = T_k = nu k² r_k - F_k/2, r = tr R. Then, stirring terms aside,

    tr D_k''(0) = nu sum_q (q² - k²) t(k|q)  -  [ <(P u.grad grad p)_k . u_k*> - its Gaussian value ]       (3)
    sum over k  = -2 nu <w.S.w>  -  [ <|grad p|²> - Gaussian value for the same R ]                       (4)

w is vorticity and S the strain. <w.S.w> = sum k² T_k, so steady pairs fix it. It is positive if stirring feeds only large swirls. The second bracket is positive in published simulations and grows with speed [3]. **So C must fall below G R at first.**
- *Four swirls.* Add a small pure fourth-order part to a Gaussian density: R and T stay, the bracket moves. So pairs and trios of one moment don't fix D''. I didn't impose a settled state in this example.
- *Order.* Weak exchange, coupling lambda: D is lambda² at fixed places. When moving it is lambda² only through viscosity, otherwise lambda⁴, the order of the vertex terms 1c drops too.

**Checked** (`checks/`): (3)-(4) summed over swirls, one made-up 3-D field without stirring: -1074.19 against -1074.21 (the viscous part, 1.58, is met to 1.4%). Gaussian pressure value against 1c's pair formula: 47.45 +- 0.41 against 47.60. (2) and form 3A on a stirred trio: agreement within the scatter (up to 3%) at coupling 0.05; up to 84% off at 0.2.

## 2. What published two-function theories do
| Theory | Two-time average | Answer | State |
|---|---|---|---|
| Kraichnan's direct interaction | own equation, with a term for history before s | own | meets (2); carrying counted as forgetting, wrong inertial slope; set aside for that. Solved in full in 2026: C and G differ, mostly through large carriers [4] |
| Herring's self-consistent field | G R | as direct interaction | same one-time equation [5]; denies (2) |
| McComb's local energy transfer | as direct interaction | **defined** as C/R | same one-time equation; reported consistent with the 5/3 law [5]; its G isn't the answer to a nudge |
| Kraichnan's Lagrangian history | own | own | follows the label time; its gap is much smaller than the simulated one [1] |
| Kaneda; Kida and Goto | G R, a **result** of the approximation | from pressure along paths | 1c without shear. Its order gives no gap beyond viscosity |

[1] finds G above C at R_lambda 210 (label-time order), unexplained. (3)-(4) offer a reason for 1c's order of times.

## 3. Candidates
### 1. A swirl bent out of a larger one keeps fading like the larger one
**Mechanism.** Carrier p bends swirl q into size k. The energy arrives as t(k|q), but that piece goes on fading at q's rate. A nudge has no such pieces.
**Assumption:** the only thing the start field knows beyond its pairs is which swirl each piece came from.

    1A  D_k' = -l_k D_k + sum_q nu (q² - k²) Th_p G_q t(k|q)       l = -d ln G/dtau, Th_p = int_0^tau G_p
    1B  D_k' = -l_k D_k + sum_q (l_q - l_k) Th_p G_q t(k|q)        all fading, not only the viscous part
    1C  D_k' = sum_q (G_k - G_q) t(k|q)                            from the label time: a settled C depends on age only

- **1A is derived**, not assumed, at second order: D_k = sum t(k|q) int_0^tau G_p(r) [G_k(tau-r) G_q(r) - G_q(tau)] dr, that is, *fixed-place leftover minus the carried part*. Checked on a made-up field at every age tried: miss below 1e-4. 1B extends it from viscosity to eddy fading (a guess). 1C drops the pairs made after the start.
- **1B and 1C fail at high speed as written.** Inertial range, first order, two nets: the area under C is -0.24 of that under G. A negative area is impossible for a settled average. 1C goes below -1. 1A gives D = 0 there.
- **Sign rule (1B, 1C):** summed over sizes, D < 0 while energy passes from longer- to shorter-lasting swirls, > 0 the other way, 0 at equal sharing.
- **PARKED for 1B:** a version where D acts back on t(k|q) and all ages stay possible.

### 2. Strong patches carry more energy and forget faster
**Mechanism.** A nudge samples patches by volume, the two-time average by energy; energy sits where swirls are strong and quick. This is the bracket in (3).
**Assumption:** four swirls forget as the product of four single memories (2A); a patch differs from the mean only by one strength A (2B).

    2A  K4(s) = int G G G G [ b T + ... all pairs of trios sharing a swirl ],   contracted as in (3) -> D''(0)
    2B  C = <A² g(A tau)> R,  G = <g(A tau)>,  <A²> = 1   ->   D = 2 s² tau G'(tau) R,   s² = var ln A = D''(0) / (4 G''(0) R)

- s² comes from 2A, so no number. The bracket grows with speed, so s² does too and "small s²" fails. Ring work (lab book, 26 December) found that everything hangs on four-swirl lifetimes. **PARKED:** that lifetime.
- **What it teaches:** if three partners have independent strengths, 1c's transfer *falls* (box constant +0.73 s²). If they share one strength, it *rises* as <A³> (constant -1.0 s²). The two curves alone don't give even the sign of the repair.

### 3. The transfer under way at the start is finished later (reference, published)
**Assumption:** beyond pairs the start field holds only its trio averages.

    3A  D(t,s) = int_s^t G_k(t,r) b_k G_p(r,s) G_q(r,s) T(s) dr          only trios at time s
    3B  density of largest entropy with given R and T, put into (1)      same at first order; not normalisable beyond it

3A is direct interaction's history term if G(t,r) G(r,s) = G(t,s). It counts carrying as forgetting; subtracting the carried part gives candidate 1. Not a new road.

### 4. The two-time average is what is left of all births
**Assumption:** births are random pushes independent of what is there; then all ages are possible together and no cap is needed.

    4A  C(t,s) = int^s G(t,r) B(r) G(s,r)^H dr      births white in time
    4B  C(t,s) = int int G(t,r) B(r,r') G(s,r')^H   births that last as long as their partners

G(t,r) isn't G(t,s) G(s,r), so C differs from G R. 4A misses D'(0) = 0 at once (slope -B/2). 4B can mend that, but trio-by-trio exchange no longer sums to zero with 1c's memory: our own earlier finding (`first_principles/DERIV_LRA_T.md` 9.21, "trilemma"). **PARKED:** a loss that pairs with 4B.

## 4. Demands, cost, first-order change
Two curves enter 1c as T = int [G_k C_p C_q-source + C_k G_p C_q-source + C_k C_p G_q-source], one tensor per trio. Exchange then sums to zero for **any** D (checked to 1e-8). But equal sharing stays steady only if D vanishes with T, or is one common factor: **a fixed ratio C/G differing by size is excluded.**

| | Exchange zero | Averages possible | Carried along | Exact linear motion | Cost beside 1c | Change of Kaneda's constant (inertial, first order) |
|---|---|---|---|---|---|---|
| 1A | yes | not shown | yes | viscosity right, as 1c isn't; shear and walls not written | same trio sum, one more per age | 0 |
| 1B | yes | **no**, inertial range | yes: the bracket vanishes as p -> 0 | as 1A | same | +0.22 in ln |
| 2B | yes | two-time yes; T not shown | yes | not written with shear | 2A: pairs of trios, far dearer, not counted | +0.73 s² or -1.0 s² |
| 3A | yes | direct interaction: yes | **no** | yes | as 1A | not computed |
| 4B | **no** | yes, all ages | with 1c's G, yes | yes | integrals over two births | not computed |

- 1c's constant is 1.72; my program gives 1.76 to 1.77 on coarse nets. A shorter C in strangers' trios **raises** it: a change at the order 1c drops, not a repair.
- Weak-shear momentum, where 1c misses, wasn't computed for any candidate.
- *Constants:* none fitted, measured or chosen. *Field form:* R, G and T per wave and height, as in 1c, no flow label. Between walls k² - q² becomes the commutator of the viscous operator with the displacement, and viscous wall pressure enters: **not derived**. The same holds for 2-D and 3-D.

## 5. What could kill each, not seen yet
**Seen, no evidence:** in our box C is shorter than G R at every size, more so at small ones, and goes negative; C outlasts G at fixed places; [1] finds the same signs. I read the audit and `singles.md`, not the curve files.

| Claim | Cheapest test | Dies if |
|---|---|---|
| (3)-(4) | early-age curvature of D against same-moment averages of the same box, stirring terms included | they disagree beyond scatter: then my algebra or the reading is wrong |
| 1A as the whole cause | the two parts of (4), one moment, no two-time run | the pressure part is the larger |
| Core 1 | stir small sizes so that energy passes to longer-lasting swirls (2-D or a few modes) | summed D stays negative |
| 2B | D / (tau G') against age, one size | varies by more than 2 while G falls from 0.9 to 0.3 |
| Core 2 | C and G from starts sorted by local strength | the gap inside a class is as large as over all |
| 2A | its pressure excess against the box's | wrong sign, or off by more than 2 |

The limits here are test lines for the examiner to fix, not parts of a form.
**First step I'd take:** the two parts of (4) from saved single moments. It says whether trios are enough at our speeds or four swirls are needed.

## 6. Not checked
Stirring terms in (3); shear, walls, rotation; whether 1B or 2B gives possible trios; stationarity in the four-swirl example; whether (3)-(4) are published (Taylor coefficients of C are [6], abstract only; [1] cites it for a viscous effect at small sizes). Papers [3, 6] by abstract or search summary, [1, 2, 4, 5] in part; Kraichnan, Herring, McComb, Kaneda through [1, 5].
**Our archive:** searched fluctuation-dissipation, non-Gaussian, log density, Kraichnan, Herring, McComb, two memories, enstrophy production, pressure-gradient variance. Hits: two scalar memories (DERIV_LRA_T 9.19, rated already published, Hammett & Bowman 2002), the trilemma (9.21), `exact_motion_1c_before.md`. None derives D from the transfer.

## Sources
[1] Matsumoto, Otsuki, Ooshida, Goto, [arXiv 2204.13435](https://arxiv.org/abs/2204.13435). [2] the same with Nakahara, [arXiv 1406.1585](https://arxiv.org/abs/1406.1585). [3] Gotoh & Rogallo 1999, [JFM](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/intermittency-and-scaling-of-pressure-at-small-scales-in-forced-isotropic-turbulence/A2D936CD067601166758E1DE4BBFDFCE); open: Nelkin & Chen, [chao-dyn/9905006](https://arxiv.org/abs/chao-dyn/9905006). [4] Kohler & Fuchs 2026, [arXiv 2609.15641](https://arxiv.org/abs/2609.15641). [5] Frederiksen, Kitsios, O'Kane 2024, [arXiv 2407.10085](https://arxiv.org/abs/2407.10085). [6] Kaneda, Ishihara, Gotoh 1999, Phys. Fluids 11, 2154, [doi](https://doi.org/10.1063/1.870077). Hammett & Bowman 2002, [physics/0203031](https://arxiv.org/abs/physics/0203031) (through our own report).

**Status (coordinator, 27 December 2026):** a hint, stored word for word; checks are kept as .txt. Judge Brunhild rules on it.
