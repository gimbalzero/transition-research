# Does the memory of form 1c fade? (Theobald, 26 December)
On paper, unjudged. Units of `derivation.md`: velocities in V, U = ln y. Regulated flow: nu = y/B, B = A/kappa. Nothing was solved for a mean flow, no kappa printed. Labels: EXACT, ASSUMPTION, ESTIMATE.

**Judged and corrected:** `judge/memory_under_the_cap_derivation.md` (Severine, SOUND WITH LIMITS; its wordings bind). (1) (T) is exact for ONE motion, finite size, R > 0 and fixed h. Several motions with different phases can last though (T) says no (a 3 x 3 counterexample). So top(mu) < 0 doesn't mean fading. (2) "Lasting directions mean no steady solution" (answer 4, 2.5) isn't shown: phases can differ, gain and loss can cancel, R can shrink with the last age. (3) uv < 0 doesn't fix the tilt's sign (1.5); a' + 3b' < 0 is an extra assumption. (4) Whether a motion lasts also depends on the start, unless top(0) > 0. (5) "Drained faster than it forgets" is needed, not enough.

**Answer in five lines**
1. **Not guaranteed, and the cap can make it worse.** h > 0 doesn't rule out a motion that never fades. The cap can keep one alive that would fade without it. That is shown on small made-up systems; for 1c itself it is open.
2. There is a sharp test on R and h alone (section 2): does L - h - mu R^-1 reach growth zero for some mu >= 0? If yes, a motion that lasts for ever exists. If no, none made of a single motion does.
3. The danger sits only at heights y ~ 1/k. Far above, and in the layer ky -> 0, h beats the shear by counting. Phase mixing and long partners do no harm.
4. If waves in an open range of directions last, the sum over ages grows in proportion to the last age, unless gain and loss happen to cancel. Then there is no steady solution. So a solve must print the test and the dependence on the last age.
5. Two proofs of fading: where h + viscosity beats the shear's feeding in energy (so for k_x = 0 always when B < 1); and, without cap, at k_x = 0 in uniform weak shear, if the tilt has the sign that shear makes.

I agree with all six corrections at the top of `derivation.md`. S acts on one leg and G on the other; my M = int S G was wrong.

## 1. The loop u -> v -> u at k_x = 0
f = (u, phi), phi = the part (v,w). With h = [[a, c], [c^H, b]] >= 0 and E phi = v/y:

    u' = -a u - (c + E) phi,      phi' = -c^H u - b phi

**1.1 One number each (EXACT).** The loop feeds itself if and only if c (c + E) > ab. This is Philippine's condition. The best weighting of u against phi gives the same line, so nothing sharper exists. Since h >= 0 gives c² <= ab, growth needs c and E of the **same** sign.
**1.2 Operators (EXACT, sufficient).** Put g = |b^-1/2 c^H a^-1/2| <= 1 and e = |a^-1/2 E b^-1/2|. No growth **without cap** if g (g + e) < 1. An exponential rate also needs a, b >= const > 0.
**1.3 Energy form (EXACT).** With h + N >= (L + L^H)/2 + delta, |G f| falls at least as exp(-delta tau), **with or without cap** (M shortens every vector: 0 < M <= 1). This is the only condition here that survives the cap without knowing R.
**1.4 How much shear can feed (EXACT).** v(0) = 0 and v' = -i k.u give |v/y| <= 2k |k-part of u|. So (L + L^H)/2 <= k for k_x = 0 and <= 2k for all k. With 48 functions the largest value is 0.76 k at k_x = 0 and less at other angles; it still rises slowly (`d2_tilt_and_bounds.log`).
**1.5 The tilt (uniform weak shear S; straining by larger swirls only).** With J = J0 P + 2a' P(strain)P + b' (n.strain.n) P, a' and b' the lopsided parts, and gamma the angle of k from the vertical:

    h_u,phi = (2/105) S (a' + 3b') sin(gamma),      lift-up = S sin(gamma)

Shear makes uv < 0, that is a', b' < 0. Then c and E have opposite signs, c (c + E) <= c² <= ab, and **the loop damps at every strength** (EXACT given the sign). Partners of like size weigh the angles differently: not computed. At y ~ 1/k the wall enters, and the sign isn't given: ASSUMPTION if used.

## 2. What the cap guarantees
**2.1 Bounded, yes.** G R G^H <= R at every age, so C = G R is bounded. G itself is bounded only as measured with R.
**2.2 The cap in small steps (EXACT, finite size).** Nearest W' means: G' = (A - Lam) G, A = L - h, with Lam >= 0 and Lam (R - G R G^H) = 0. It pulls only where survivors have reached R.
**2.3 A motion that lasts (EXACT, finite size, h at its late value).** Look for steady survivors g g^H, up to a turning phase. Let n be the direction where the cap pulls. Then g g^H n = R n, so g goes as R n, and (A - lam n n^H) R n = i s R n. With mu = lam n^H R n:

    (A - mu R^-1) g = i s g,   mu >= 0,       g = R n                                                          (T)

- *Backwards:* each solution of (T) gives such a state. It obeys the cap, since R - R n n^H R/(n^H R n) >= 0.
- *When:* let top(mu) be the largest real part of the eigenvalues of L - h - mu R^-1. top -> -inf for large mu. **So a lasting motion exists if and only if top(mu) >= 0 for some mu >= 0.**
- If A grows by itself, top(0) > 0: always. The cap then holds the growth at R for ever, instead of ending it.
- If A decays by itself it can still happen. The cap cuts along n and turns what is left: it can put back v, as the judge of 1c saw (vv raised while uu is cut).
- *Never* if A + A^H < 0 (1.3), nor if A R + R A^H < 0: then G R G^H falls, and in the end the cap sleeps.
- *In words:* along g the shear must feed faster than h forgets. For one u and one v, production of the wave must exceed its forgetting: -E R_uv > tr(hR). In a steady state production is what the exchange takes away. **So the question is whether some wave is drained by the exchange faster than it forgets.** E1 doesn't forbid that.

**2.4 Test on made-up systems** (`d2_cap_memory.log`; h(tau) growing to h; start at G = 1; to age 60):

| | top(mu) < 0 for all mu, or a proof of fading: last / all | A decays, top(mu) > 0 somewhere: last / all | A grows: last / all |
|---|---|---|---|
| one u, one v | 0 / 119 | 8 / 9 | 72 / 72 |
| two u, two v | 0 / 91 | 11 / 11 | 98 / 98 |
| with phase mixing | 1 / 136 | 2 / 2 | 62 / 62 |

The two misses have |top| < 0.03, too slow to tell at age 60. By hand: E = 4, h = [[1, .1], [.1, 1]], R = [[2, -1.3], [-1.3, 1]]. Without cap 2e-9 is left at age 60; with cap 0.95 of the start, the same at three steps.
So, from this start, the lasting state isn't only possible but reached. For lasting states of several motions (T) is not shown to be necessary; the table shows no clear case of one.
**2.5 The sum over ages.** Each term of Y has three legs, and one fading leg is enough. In the scale-free problem G depends on k tau, so whether a wave lasts depends on its **direction** only.
- *An open range of directions lasts:* trios with three lasting legs have positive measure (p, q, k in one wedge). Then the integrand goes to a constant and Y grows as the last age, unless F G^H + S R G^H + h.c. sums to zero there. Nothing makes it. So no steady solution, except by accident. (Argument)
- *Only k_x = 0 lasts:* if the rate goes to zero as |angle|^m, the share of trios alive falls as tau^(-1/m) at k_x = 0, and as tau^(-2/m) after the sum over k. ESTIMATE: harmless for the sum over k if m < 2.
- *Hence:* in a solution whose sums all converge, nearly every direction fades. This doesn't say that a solution exists.

## 3. k_x not 0, and heights y >> 1/k
- **Phase mixing** turns a motion at height y to vertical wave number k_x tau/y. There h goes as (wave number)^(2/3), so the local loss is exp(-const tau^(5/3)): faster than at k_x = 0. Lift-up gives powers of tau at most. ESTIMATE. At y ~ 1/k test (T) stays, now with a turning phase s; mixing alone does not exclude it (2 cases in 2.4).
- **Great heights.** The rate y^(-1/3) k^(2/3) beats the shear 1/(2y), so 1.3 holds above some height. But the rate goes to zero: G has **no exponential rate** in the scale-free problem.
- At fixed y, y' a motion must climb to Y and come back, at a price exp(-2kY). Best Y ~ (k tau)^(3/4)/k, so what is left is exp(-const (k tau)^(3/4)). If the price were only a power Y^(-2j), it would be tau^(-6j); that converges for j > 1/6, and the couplings I counted have j >= 2. **Finite at fixed y, y'** (ESTIMATE, if y ~ 1/k is safe).
- **Sum over partners:** large p fades at rate y^(-1/3) p^(2/3), so the sum converges evenly in age.
- **Regulated flow (EXACT):** int 2 nu S(f)*:S(f) = int nu |grad f|² for solenoidal f with v(0) = 0, and this is >= (k/B) |f|², the least being reached (1.0000 in the log). Great heights then fade fastest, and the slow tail is gone. By 1.3 and 1.4 the memory fades for sure if B < 1 (k_x = 0) or B < 1/2 (all k). At large B viscosity decides nothing at y ~ 1/k.

## 4. Long partners p -> 0
- **In a trio** with k ~ 1/y their memory 1/p is cut by the other two legs, if those fade. A slip a drops out at each age, so only (py)² ln² is left.
- **Their own memory A_p always falls:** d|Af|²/dr = -<Af, h Af> <= 0 (EXACT). No lift-up and no cap enter A. So h stays finite even if G lasts.
- **In h_k** they add int dp/p · (py)² ln²(py) · min(tau, 1/p): finite. The rest h(inf) - h(tau) falls only as y² ln²(tau)/tau, whose integral grows as ln³ tau. That changes exp(-delta tau) by a factor exp(const ln³ tau), and both forms of section 3 beat it. h grows with age (each term is >= 0), so G fades *faster* later. ESTIMATE.

## 5. The layer ky -> 0 at fixed age
- A motion that isn't uniform across heights ~ y fades at rate ~ 1/y (ESTIMATE; needs h's own coefficient there to be positive), while shear feeds it at no more than 2k (EXACT, 1.4). So 1.3 holds for all of it: only the uniform slip is left after an age ~ y.
- The slip feels lift-up at the finite rate v/y = -i k.a. It is tied to the motion at y ~ 1/k and shares its fate. The layer brings no danger of its own. For trios of eddies ~ y the age integral is ~ y.

## 6. What a solve must print, for each direction, k_x = 0 first
1. **top(mu)** of L - h(last age) - N - mu R^-1, its largest value over mu >= 0, on the motions the cap keeps. Negative by a margin: no single motion lasts. Also top(0): if that is >= 0, 1c has no fading memory there, with or without cap.
2. **The largest eigenvalue of R^-1/2 G R G^H R^-1/2 against age.** It must fall. A plateau is the lasting state.
3. **I and the residual with the last age doubled.** Growth in proportion to it means no solution.
4. The sign of c E at y ~ 1/k, and g (g + e).
Use the regulated flow: without viscosity top(0) creeps to 0 from great heights, and the test loses its margin.

**Not checked:** (T) with h still changing or in infinite size; whether an R that solves E1 can meet (T); like-sized partners in 1.5; the power m; every ESTIMATE above. The systems of 2.4 are made up and say nothing about how likely this is in 1c.
