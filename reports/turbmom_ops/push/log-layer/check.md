*Stored word for word. Pages as at 693fe36. Its corrections are entered at the top of derivation.md.*

EXAMINER REPORT  mode=LINE+EXAMINE  commit=693fe36 (pages; unchanged at 4ce9da7), form 1c from origin/claude/push-bench b1ea60d   (Philippine)

**Order of work.** I read both pages before I derived anything, so this is not a blind derivation. Refutation lines were written to a scratch file before any computation of mine. No line was changed afterwards.
**Solves.** Mean-flow or closure solves: 0. No kappa was computed. All states and memories below are made up. Scripts are deleted; the essential lines are at the end.

| # | Would refute it | Verdict | Reason |
|---|---|---|---|
| 1 | a term of another degree; books that leave a source | **HOLDS** | Dilation by 1.7: L (after the phase i k_x ln c), N for nu = y, and the trio (c^1.5) agree to 1e-13. h without the lag integral goes as c^3.00005, which gives degree 1 in the equation. The cap moves with dilation because its cost and its bound scale alike. Mean flow: I/kappa² + 1/(kappa A) = 1, so kappa² = I + 1/B. Force nu lap u_i + nu'(d_y u_i + d_i v), divergence 2 nu' lap v, only loss in the book: right by hand. *Limit:* it presumes that the step-to-zero limit of the cap exists. |
| 2 | gain + loss not zero at p = 0, or no fall with p | **HOLDS** | One age, random unrelated G_k and G_q, positive R, complex slip memory. At p = 0: gain 3.6e3, sum 5e-13. Pair +p and -p: sum 24.2e-3 at p = 3e-4 and 3.5e-3 at 1e-4, local power 1.75 (p² ln² gives about 1.78). One p alone falls only as about p ln p, which would still converge. Stress made by a uniform slip: one leg 38, both legs 1e-14, for any G. Total force of a trio on uniform e_x falls as p (2.3e-2, then 2.3e-3). |
| 3 | a term at p -> 0 not removed by 1 or by ln y | **HOLDS WITH LIMITS** (first order in b only) | See A. |
| 4 | a term of opposite sign, or a state that nulls the divergence | **HOLDS WITH LIMITS**: an argument, not a proof | See B. |
| 5 | an ingredient only closures have; a non-zero C shown nowhere | **HOLDS WITH LIMITS** | See C. |
| 6 | J not constant; a steady state with a bare cut | **HOLDS WITH LIMITS** | See D. |
| 7 | a region that diverges by size, or an "exact" step that a made-up state violates | Table **HOLDS** as power counting; ages **OPEN**; one "EXACT" in nogo.md section 6 **FAILS** | See E. |
| 8 | a positive made-up state with negative c'(0) | c'(0) > 0 as a general property **FAILS**; for an actual solution **OPEN** | See F. |
| 9 | a closure known to work that must fail it | Exact equations: **HOLDS WITH LIMITS**. Closure: a diagnostic, not a demand | See G. |
| 10 | another minimiser at finite energy | **HOLDS WITH LIMITS** | See H. |

**A. The neutral pair.**
- *The operator in derivation.md 3.1 is wrong.* M = int S_p G_p is not what E1 says. E1 has S(tau) R G(tau)^H: S acts on one leg, G on the other. The one-leg operator that has the pair is M1 = int dtau S(tau), without G_p.
- *What is exact at p -> 0:* S(tau) 1 = 0 at every age, for every G (item 2). G(tau) 1 = 1 without the cap. int dtau S(tau) ln y = 0, but only after the integral over ages.
- *At one age S(tau) ln y is not zero.* With a made-up memory, y² times the force at tau/y = 0.1, 0.5, 1, 2, 5 is 0.42, 0.079, 0.007, -0.015, -0.010. The integral over ages is 0.003 (grid error) against a stress of 0.68.
- *So R = 1x1 + b(ln x 1 + 1 x ln) solves the leading order. The b² part ln x ln does not.* It leaves int S(tau) ln y · [(G(tau) - 1) ln](y') + h.c., because h does change ln y at finite age. In my toy this is 0.026, 0.002, -0.026 at y'/y = 0.1, 1, 10.
- *This is where the missing eddy mixing in G_p shows:* at order b², not in the pair itself. The leftover is a divergence in both heights, so it looks like a harmless source for a function of y/y'. I did not prove that it can be solved.
- *Cap.* If b is not 0 the cap must act on the slip, since G 1 = 1 leaves no room for a changed cross term. Two-motion toy, b = 0.03, 0.1, 0.3: the capped G takes the slip to 0.9994, 0.994, 0.954 of itself. The change is of order b², so the first order survives.
- *Strip of the stress integral:* I count about -1 < s < 1 (small eddies near the wall below, large swirls above). 0 is inside. ESTIMATE.
- *Consequence:* enough for b ~ 1/ln. For b of order one, "u = a + b ln" is not shown to be a solution of 1c.

**B. The step "b = 0".**
- Within h nothing can cancel: every term is 2<s, g s> >= 0. Made-up wave, <f, h f> per d ln p at ln p = -1 to -8: with b = 0 it falls to 1.7e-7; with b = 0.3 it stays at 2.07e-2. So h is infinite unless b = 0 for almost all directions. That much is proven, given the ln profile and a finite memory of it.
- "No finite state is left" does not follow from this. With a cut at p_min the memory shrinks and the exchange by random shear grows (I count both as a root of the logarithm). A state that this straining leaves unchanged would make gain and loss cancel in Y + Y^H. Neither page excludes it.
- A second argument, independent of h: the waves hand c'(0) b²/y per d ln p to the eddies, so the power given at each height diverges too. This needs c'(0) > 0.
- It becomes a proof if "solution" is *defined* as: h and every partner sum converge.

**C. The 1/ln.**
- For the slip b of one wave it uses only uniform shift, momentum in divergence form, a linear response that settles in a time ~ y, and a converging stress integral. The exact equations have the first two exactly; the others are assumptions there as well. So it is not a closure artefact, but it is conditional in both cases.
- b = 1/ln(1/(p y_v)) and sum b² = a²(1/l - 1/L) are right by hand.
- For *kappa* only the possible order 1/l is shown. C1 and C2 are not computed, and nobody has shown that they are not zero. "The gap goes as 1/ln" (derivation.md, answer 3) and "its 1/ln term is needed too" (nogo.md, answer 5) say more than is shown. The ln ln y+ term exists only if C1 + C2 (Theobald) or C (Auberon) is not 0.

**D. Energy.**
- J has degree 0 in y, so dJ/dy = 0 and loss = production at each height, if the triple-correlation integrals converge. For slips they do: int dp/p · py ln(py).
- "A bare cut has no steady state" needs two repairs. (i) It must read "no steady state *that carries stress*": R = 0 is one, and others with I = 0 are not excluded. (ii) The cut is in the wave number *along the wall*. With endless resolution in y, energy may still leave through ever thinner layers. The statement holds for a table that is finite in y as well.

**E. Partner table and ages.**
- I agree with every row. q -> 0 in h is harmless: g_q ~ 1/q - max(y,y'), and the source is a divergence.
- Missing rows: (i) ages; (ii) k_x -> 0; (iii) heights y >> 1/k, where the fading rate y^(-1/3) k^(2/3) goes to zero. So a wave has no smallest decay rate, and decay at fixed y, y' must be argued through the locality of h.
- *k_x = 0:* h is positive definite for k not 0, so a factor tau from lift-up is harmless if (L - h) decays.
- **But nogo.md section 6, "cross-flow parts can't grow: d|f|²/dtau = -2<f,hf> (EXACT)", is wrong.** h joins the streak u to (v,w) at k_x = 0. Homogeneous form: h_xy ~ sum p_x p_y (k.R_p.k)/|k-p|², not zero in sheared turbulence. Two programs: my half-space h has a joining block of 1.2e3 beside 4.2e4 and 3.2e4 (hermitian error 1e-11); the bench's own `fade` has 0.47 beside 31 and 8.3.
- With lift-up this closes a loop u -> v -> u. In a two-component sketch the loop feeds itself if h_xy (U' + h_xy) > h_xx h_yy. The tilt that shear makes gives the damping sign, but nothing guarantees it.
- With the cap G R G^H <= R bounds growth. Decay is not shown. Convergence over ages: **OPEN** for all angles, k_x = 0 included.

**F. Sign of c'(0).** Two counterexamples, both positive states.
1. *Wall, scale-free, one scalar memory.* c = tr(Q r). Q has negative directions for k along the stream: lowest and highest value -0.67/1.14, -0.77/1.34, -0.84/1.49 with 3, 4, 5 functions per family. The same holds for w with k along the span. A full-rank state over all angles gives c_u = -0.0878 (24 angles) and -0.0877 (48). At theta = 0 the trace gives -0.38026 and marching over ages gives -0.38027.
2. *1c's own h.* Locally homogeneous swirls, strong against the mean shear, k in the (x,y) plane; there the cap never acts. Spectrum gathered around k_x with angular width 0.3: c = -3.046, -3.046 (two polar nets), -3.052 (square net). Width 0.6: -0.684 on all three nets. Same in all directions: +0.1425.
- So neither positivity, nor exact products, nor 1c's memory gives the sign. It is a property of the state. Neither state solves E1, and the second is a flat family (a neighbouring three-dimensional state should keep the sign by continuity; not computed). For a solution: compute it, for u and for w.

**G. Auberon's test (9).**
- c = 2 kappa (stream) and kappa (span) are right: a shift of ln y type is again a log layer, with another u_tau or turned about the vertical.
- On the exact equations it is right for p -> 0 at fixed y, if the statistics are unique, settle in a time ~ y, and respond linearly.
- On a closure: E1's friction is the first-order answer int G (B R) G^H with the partners' R, G and h held. The derivative of the full solution also contains the changes of F, S, h and R. Nothing in E1 makes them equal.
- As a kill line it would be aimed at the whole family of pair closures that hold the partners fixed, published ones included. That is reasoned, not run on one. Use it to report the size of the mismatch. Do not use it as pass or fail.

**H. Cap for infinite energy.**
- At finite energy and full rank it is the same rule: my own nearest-W' search against the program's M, 12 random complex cases, largest difference 1.4e-9.
- At infinite energy it is an *extension*, because the old wording has no value there. It is the natural one (same measure, unique if the set is not empty). Not shown: that the set is not empty, that capping up to height Y and then Y -> infinity gives the same map, and the limit of vanishing steps. It fixes G only on the range of R.
- The older choices stay choices: energy as the measure, each wave and age alone.

**MAY BE USED**
- "The scale-free form is an exact symmetry of E1 to E3; kappa² = I, or I + 1/B with nu = y/A. Existence isn't shown."
- "Uniform slow carrying cancels exactly in 1c, for any G; the rest is (py)² ln²(py) for +p and -p together."
- "To first order in b, slow waves near the wall have the two neutral solutions 1 and ln y."
- "If all partner sums are to converge, b = 0 for almost all directions."
- "A larger wave's slip forgets a no-slip wall only as 1/ln, in closures and, under the same assumptions, in the exact equations. kappa may therefore approach its limit as 1/ln; the factors are unknown and could be zero."
- "Loss = production at each height if the flux J is finite."
- "c'(0) > 0 is a condition to be checked on each solution."

**MAY NOT BE USED**
- "M = int S_p G_p has a double root"; "1 and ln y are exact solutions of 1c" without "first order in b".
- "It is proven that b = 0"; "no finite state is left".
- "kappa's gap goes as 1/ln" or "U has a ln ln term" as results.
- "A bare cut has no steady state" without "with stress" and "table finite in y".
- "Cross-flow parts can't grow (EXACT)"; "every sum converges" if ages are meant (derivation.md, answer 1, says partners: keep that word).
- "The eddies resist a slow shear" as a property of 1c; "(9) is an exact demand on 1c"; "the cap is unchanged" without "wherever energy is finite".

**Essential lines and numbers**
- `gain = g B Gq Rq B^H Gk^H; loss = g B Gq Bb Rk Gk^H; X = gain + loss + h.c., p and -p`
- `h_ab += 2 <s_a, g_|k+p| s_b>, s = (d_i V_j)(d_j f_i), g = (exp(-q|y-y'|) + exp(-q(y+y')))/2q`
- `Q = -(T L + L^H T), T = herm int dy/y F_u F_v^*;  c = tr(Q r)/(2w)`
- `K = (k x p)^4/(k² p² |k-p|²); h = K @ J, J = int A², A' = -hA/2, G' = -hG;  c = int dtau sum G² k1² k2/k⁴ d(k² Phi)/dk2`. Early-time check: -0.785 on all three nets at width 0.3.
- cap: `min |R^.5 K - W|, |K| <= 1`, accelerated projected gradient with clipped singular values.

**Not checked:** existence, uniqueness, stability; whether the b² leftover can be solved; c'(0) with 1c's memory in a three-dimensional wall state; decay of (L - h); d = 0.118 and the powers built on it (taken from the judged page); all estimates at large ky, beyond recounting -1.215 and -0.911; C1, C2; finiteness of J beyond the slip part; the page's wall-layer and log-mode scripts (read, not replayed); prior_art.md; plan.md and made_up.md, which appeared while I worked; sources, novelty and measured data. The files equation.md and walls.md, which bench.md points to, were not looked for beyond a file listing of this branch, where they are absent.
**Housekeeping:** I changed no repository file and removed only my own scratch directory. `second_hand/` in the log-layer folder is untracked and not mine.
