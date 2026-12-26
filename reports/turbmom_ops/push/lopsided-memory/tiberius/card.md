# How a swirl's memory answers lopsidedness: fixed at early ages, free afterwards (Tiberius, 2026-12-26; paper and small checks, unjudged, `HINT`)
**Answer in five lines**
1. **Outcome 2.** Pair averages don't fix it. I give exact, steady, forced flows with the same pair averages (round and lopsided), the same pair average of the stirring and the same round memory. Their directional memories differ by a quarter to more than their own size, and can have opposite sign.
2. **What is fixed:** the first step. At small age the loss goes as age², and its size is a pair average, exactly, in any flow, Gaussian or not. Round and lopsided parts follow one formula, (2). Form 1c has exactly this start; held, half strength and own-energy don't.
3. **That rules out nothing that matters.** For a bell-shaped memory, ages below the marks' window carry about 0.05% of the memory's part of the exchange. True, but idle. I choose no version.
4. **The missing average:** the lopsided part of the *one-time average of four swirls*. In words: does the lopsidedness sit in the strong moments or in the weak ones? It enters first at age⁴.
5. **The question is put a little wrong:** "the rate" isn't one number per direction but a tensor with two shapes, and pairs alone don't fix the round memory either.

## 1. What "forgets" means here (A1)
Kick the flow at t' with a small wave a exp(ik.x), a across k. Follow the fluid particle that was at x. dv(x|t) is the change of its velocity.

    (1) G_ij(k; tau) = < space mean of exp(-ik.x) P_k d[dv_i(x|t'+tau)]/da_j >,   P_k = 1 - kk^T/k²

One swirl; a response; along fluid paths; wave labelled at birth; held size. The shift of the path caused by the kick is included. This is the response Kaneda's theory uses (from our archive's reading).
No main flow (S = 0). The main gradient's direct action isn't treated (A6). It is *not* a statement about the trio time or about N, the marks' common currency.

## 2. Derivation
| Step | Statement | Status |
|---|---|---|
| 1 | Along a path dv/dt = -grad p + nu lap v + f. A kick changes f nowhere | exact |
| 2 | In dv the terms linear in u average to zero (<u> = 0), so do those with du/dt of the same moment, since they return to wave k only through wave 0. The mean of -grad dp in an unmoved frame lies along k and is cut by P_k. What is left is the flow carrying the kick's own pressure push: -(u.grad) grad dp | exact |
| 3 | Pressure of u_p on the kick, at K = k+p: -grad dp = 2iK (k.u_p)(p.a)/K². Carried back by u_-p, and P_k K = P_k p, this gives (2) | exact |

    (2) G = P_k (1 - nu k² tau + nu² k⁴ tau²/2) - (tau²/2) C_k[R] + O(tau³),   C_k[R] = 2 sum_p (k.R_p.k) (P_k p)(P_k p)^T / |k+p|²

- No Gaussian step: the space mean over *one* flow field already gives (2), with u_p u_p^H for R_p. **Check 1:** nets of 3 and 6 waves, amplitudes with a wide spread, 5 draws, 3 kicks: 6e-16. A formula of half the size misses by 0.50 (control). A uniform velocity of size 100 changes it by 2e-16.
- C is linear in R, so C[R0+R1] = C[R0] + C[R1]: **one formula, one factor, for round and lopsided** (C2 holds by construction; R1 = cR0 gives c times the round loss).
- Uniform carrying of lopsided variance gives zero (P_k p = 0 at p = 0). Fixed energy at swirls n times larger acts as 1/n².

**Its shape and size.** R0 = r P, r ~ k^(-11/3), R1 = r k^(-x)(2A PSP + B (n.S.n)P). Then C[R1]/C[R0] = U1 PSP + U2 (n.S.n)P (**check 2**, two grids equal to 4 digits):

| x | U1 | U2 |
|---|---|---|
| 0 and 2/3 (equal, by p -> k²/p) | 0.164 A + 0.418 B | 1.590 A - 0.045 B |
| 1/3 | 0.146 A + 0.365 B | 1.386 A - 0.037 B |

*Extra energy in a direction (B) hardly changes the mean loss there; it makes the two motions across k fade unequally.* A rate that follows its own energy gives U1 = 0, U2 = B - A: another shape, and for A another sign.

**Beyond age².** Age⁴ holds the average of four velocities at one time. For Gaussian motion it is a product of pairs. For real motion it isn't.

## 3. The proof that pairs don't fix it
**What counts as second-order reasoning (D1).** Allowed: one-time pair averages R0, R1 at all k; the pair average of the stirring; the round memory; the exact laws (no divergence, energy, carrying, axes, possible averages). In flows I also two-time pairs at fixed places. *Not covered:* two-time averages along paths, or an added assumption about four swirls.

**I. Exact flows (all steps exact; numbers from check 3).** Take u with curl u = q u, one size, waves along three perpendicular axes (the ABC flow). It is a steady solution of the full equations at the *given* viscosity, held by the force nu q² u. Turn it at random, use both hands. Two strengths, lam = 0.5 and 1, half the draws each; energy of a wave along n is lam² (1 + s_lam n.S.n).
- R ~ sum w lam² (1 + s_lam n.S.n). The force pair is nu² q⁴ R. The flow is steady, so two-time pairs at a fixed place equal R. **All of these see only M2 = sum w lam² s_lam.** The round memory sees no s.
- The directional memory is sum w s_lam g_lam(tau), and g_lam isn't lam² times one curve. Kick at |k| = 2q, nu = 0.1, time integral up to age 1.2 (round memory there 0.43):

| s (weak, strong) | pairs M2 | four swirls M4 = sum w lam⁴ s | integral of U1 | of U2 | distance to the first |
|---|---|---|---|---|---|
| 1, 1 | 0.625 | 0.53 | -0.026 | +0.004 | 0 |
| 5, 0 | 0.625 | 0.16 | -0.032 | +0.007 | 0.27 |
| -6, 2.75 | 0.625 | 1.19 | -0.016 | -0.003 | 0.47 |
| -25, 7.5 | 0.625 | 2.97 | **+0.013** | **-0.021** | 1.75 |

  Three grids: first three rows within 0.0005, last within 0.0007. (s multiplies an arbitrarily small number, so energies stay positive.) M2 and M4 together give back s, and so each answer exactly.
- Only the B shape occurs here (A = 0 in all cases), at one size.
- Weak point: these flows are smooth, not turbulent. Exchange X1 is zero in them; the strong one may be unstable. They show what pairs contain, not what turbulence does.

**II. Turbulence (follows from T1 to T3).** T1: for each stirring strength a steady state exists. T2: viscosity doesn't matter at the sizes in question, so u(t) -> lam u(lam t) maps one state on another. T3: the lopsided memory g(tau) can be summed over all ages.
Mix three strengths with lopsidedness s_m. Pairs ~ sum w s lam², stirring input ~ sum w s lam³, memory = sum w s_m g(lam_m tau). Change s_m so that both sums stay (one free direction: a = 1, -0.889, 0.25 for lam = 1, 1.5, 2).
Then the time integral changes by I x sum a lam^-1 = 0.532 I, I the integral of g. In general three terms a lam^z have at most two real zeros, here 2 and 3 (**check 6**), so some time moment changes unless g = 0; and g isn't zero, by (2). The size of the change is free, so the sign is too.
*A mixture is one flow too* if the stirring's strength changes slowly, or differs between far places, and its lopsidedness goes with the strength (T4: slow against the swirls).
**The exchange as well:** if only R0, R1 and the round stirring are held, X1 ~ sum w s lam³ differs. So no rule "R1 gives X1" holds for all steady turbulence. *If the lopsided stirring is held too, X1 is the same by the steady balance*; then only the memory, or the answer to another R1, can differ. Mark D5 (distance in N) can't be read for real flows.

**III. Pair laws (exact for the laws).** Let every trio have one positive number theta: T = theta sigma. Take theta = theta0 (1 + beta x lopsided part), beta anything. **Check 5** (26 waves): energy sum 1e-15; inflow into an empty direction positive (+0.70 to +0.92), so averages stay possible; turning 4e-16; round exchange identical; memory's part of X1 proportional to beta, for -1, 0.5, 1. Hence the laws leave strength and sign free. (S = 0; steady states not solved.)

**Controls.** *Round memory:* the same argument with other weights w and s = 0 shows pairs don't fix it either, as it must. *No exchange; second order in the coupling:* no difference arises, (2) sees pairs only. *Stirrers white in time:* strengths can't persist from moment to moment, so classes don't exist. *Random-coupling model:* its copies are independent by premise, which forbids a common strength. The step that fails there is the mixing.

## 4. What it says of the four versions
| Version, equation | Against (2), age -> 0 only | Beyond |
|---|---|---|
| Held: h from R0 only | breaks it by the whole lopsided term (1.0) | not decided |
| Half (Kaneda eq. 23 as printed with a round factor of 2; archive's reading) | breaks it by 0.5: two factors in one linear formula. Says "these factors together", not the theory | not decided |
| Full: 1c (4),(5) without cap, dG/dt = -P h P G, h'(0) = 2 sum (k.R_p.k) pp^T/\|k+p\|² | **meets it exactly**, factor included; choices 4, 7, 8 don't enter at this order | not decided |
| Own energy, rate = C k^(5/2) sqrt(F_aa(k)) | with a constant rate from age zero it breaks already in the round part; bell-shaped, it has the wrong shape (U1 = 0) and no answer to lopsidedness at other sizes | not decided |

No version is ruled out where it matters, and that full strength starts right doesn't make it right later. **Check 4** (one very long partner, frozen Gaussian gradient a): the lopsided loss differs from (2) by 0.9% at a.age = 0.1, 7 to 8% at 0.3, 25% at 0.6.
Read as a claim about C5, 0.3 is over its 5% line and under its 20% kill. I claim (2) as a limit.
**What would decide:** a statement about four swirls. "At every birth four swirls are products of pairs" (choice 1 of 1c) makes everything a function of R in principle; (2) is its first term. That is an assumption, and mixtures break it.

## 5. Completeness (section B)
| Item | Mark |
|---|---|
| B1 R1, two functions | given as input |
| B2 memory of one swirl, two shapes | exact to age² (C[R1]); later *not given* |
| B3 kernel, four functions of p/k | exact to age²: (2); later *not given* |
| B4 action of the main gradient; B5 trio time | *not given* |
| B6 the four numbers N(x) | *not given*; "one strength" is not claimed. At equal energy N = 0 whatever the memory (C8), not contradicted |
C5: above. C6: no answer, (2) needs stirrers with a finite life. C7: check 1 for the memory; T *not given*. C9: doesn't apply, no fluid paths.

## 6. What would kill it
- *(2):* one net where the space mean differs. *Proof I:* another pair average on the D1 list that sees s apart from M2. *Proof II:* T1 or T2 false, or a reason why strength and lopsidedness can't go together in a steady flow.
- *The core* ("pairs don't hold it"): an exact law that ties the lopsided four-swirl average to pairs.
- *Fair objection:* the proof uses flows whose strength varies. For one steady state with sharp averages it doesn't show that two answers occur, only that pair averages can't be the reason for one.

## 7. Tried and dropped; not checked
**Tried (5):** (a) exact scaling by c as a demand on the lopsided answer: fixes the round answer only; (b) nets stirred at random with matched pairs: needs an inverted response matrix, too noisy for a minute; (c) ABC flows: kept; (d) summing the answer as one power series in age: blew up, replaced by steps in age; (e) early-age demand as outcome 3: true but idle.
**Not checked:** size of the four-swirl part in real turbulence; X1 in any real flow; the table of d; T1 to T4; Kaneda's papers (archive only); stability of the strong flow; ages beyond 1.5 (grids part there); the sums over trios with 1c's own curve (0.05% uses a bell curve).
**Earlier work.** *Ours:* `first_principles/lineD_theory/LOOPD3_FREEZE.md` has the tensor of (2) for Gaussian motion; new is that Gaussian isn't needed, and the use. Mixtures: lab book, "identities don't choose", and `judge/round_4_proofs_derivation.md`, which warns that averages taken as sharp exclude mixtures. *Searched:* mixture, intermittency, patches, Landau, curvature.
*Published:* the mixing argument is Landau's objection to Kolmogorov, put in this form by Kraichnan 1974 ([summary](https://blogs.ed.ac.uk/physics-of-turbulence/?p=743), read as search summary only). Short-age series: Kaneda, Ishihara & Gotoh 1999 (doi 10.1063/1.870077, abstract only). So the tools are old; I make no novelty claim.

## Lab book entry
### 12-26, does a swirl's memory depend on its direction, and do the equations say how? (Tiberius)
**Question.** Can the first-order answer of the memory to lopsidedness be had from the equations with no number?
**Reasoning.** Follow fluid paths. The first loss is exact for any motion: G = 1 - (tau²/2) C[R], C[R] = 2 sum (k.R_p.k)(P p)(P p)^T/|k+p|². It is linear in R, so round and lopsided share one factor. The next even order needs <uuuu>.
Mix flows of strengths lam with lopsidedness s: pairs see sum w lam² s, stirring sum w lam³ s, memory sum w s g(lam tau). The first two can be held while the third moves. ABC flows make this explicit at given viscosity.
**Outcome.** `HINT`. Pair averages don't fix the directional memory; missing is the lopsided one-time average of four swirls. Full strength has the exact start, the other three don't, and that start is idle.
**Broke on.** The hope that an early-age law reaches the ages that carry the exchange.
**Taught.** Ask first whether a mixture of strengths passes the argument. In a steady state with given stirring the exchange is fixed by balance: two closures can only differ in how it *answers*. A directional rate is a tensor.
