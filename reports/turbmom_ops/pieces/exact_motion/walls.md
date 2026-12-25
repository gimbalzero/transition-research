# The same equation between two plane walls: what changes, what it costs (Celeste, 2026-12-25)

**By hand, unjudged. Nothing is solved between walls here.** The equation: [equation.md](equation.md). Demands at the wall: Emeka's [first page](../wall/page.md) on `claude/piece-wall`, W1 to W6, as corrected after its ruling. Smooth, parallel walls, constant density.

## 1. What changes
| Without walls | Between walls |
|---|---|
| wave vector k, moving with the shear | k = (k_x, k_z), fixed; y stays. Shear sits in the operators |
| R_k, 3 x 3 | R_k(y, y'), 3 x 3, each leg without divergence and without slip |
| L_k, a matrix | exact linear operator in y: carrying and lifting by U(y), turning, viscosity with no slip, pressure with its wall condition |
| b_k(a, c) | -(1/2) P_k [(a.grad) c + (c.grad) a]: products at one height, then the projection P_k, non-local in y |
| G_k(t, t'), h_k(τ), m_k | operators in y |
| k.S k p p^T/q² | h_k = (1/2) sum over p of ∫dr <C[A_p(r) a_p]^H C[A_p(r) a_p]>, C[a] v = grad Q(2 d_i a_j d_j v_i), Q the inverse Laplacian with zero normal gradient |
| length² of a motion | energy ∫ u^H u dy. Every ^H, every 1 and every "least" below is meant in it |
| - | the mean flow: nu U' - <uv> = the total stress, exact, U unknown too |

T has three heights, T_kpq(y1, y2, y3). It never has to be stored: with C = G R(t') the exchange needs products C_p(y, y') C_q(y, y') at pairs of heights only (section 4).

## 2. The map for matrices in y
**The same problem, word for word:** M_k is the least of tr(S M) + tr(R M^-1) over 0 < M <= 1, S = G R(t') G^H, R = R(t), all kernels in y, tr with ∫ dy. It is convex and doesn't depend on the basis, as long as the basis keeps energy: with fields u = sum of c_n e_n(y), ∫ e_m^H e_n dy = 1 for m = n and else 0, each solenoidal and without slip,
S and R become N x N matrices and nothing else changes. Its value is finite (M = 1 gives the energy of S plus that of R).

**The solution, given the cut motions F** (from [page.md](page.md)): M = 1 - F (1 - T) F^H, T S_F T = R_F, T <= 1. Here T is a small matrix, one row per cut motion, not the triple correlation. The least-value conditions also give R F = S F T - F (1 - T) S_F T, that is
 **F = (S F T - R F) [(1 - T) S_F T]^-1.**
Checked on made-up matrices of size 3 to 8, 0 to 5 motions cut (a6 in `validation/turbmom_v2_exact_motion_joint.py`; added after the other marks, line 1e-4 written before the run).

*So every cut motion is a combination of motions that S and R already contain.* That decides the wall behaviour below. **Its limit:** for finitely many cuts with T away from 0 and 1. For endlessly many the inverse has no bound, and smoothness could be lost in the sum.

**The map is published mathematics, not ours.** Alfonsi & Jourdain 2025 ([arXiv 2506.23981](https://arxiv.org/abs/2506.23981), proposition 4.7; read in part) project one Gaussian onto those dominated by another, least mean square change: for covariances A and B the result is O D O* A O D O*, O orthogonal,
D = diag(min(1, sqrt((O*BO)_ii/(O*AO)_ii))), **if** that is <= B; the energy moved is the sum of (sqrt((O*AO)_ii) - sqrt((O*BO)_ii))² over the cut ones. That is the rule here with A = S, B = R. *That it is the same, and its use here, are ours; whether its use in a closure is new isn't settled* (`prior_art_reports/exact_motion_1c_before.md`, coordinator's branch).
- *The same map:* diagonalise T by turning F within the cut motions; with the uncut motions beside it that is O, and M = O D O*. T S_F T = R_F gives t_i² = (O*RO)_ii/(O*SO)_ii. For an uncut unit motion u, M u = u, so u.S u <= u.R u and the smaller number is 1.
- *Hermitian matrices, any size, proved here in two lines.* Write s_i, r_i for the diagonals of O*SO and O*RO, d_i = min(1, sqrt(r_i/s_i)), Λ = O (D^-1 - 1) O* >= 0. For any M' with M' S M'^H <= R the energy moved is at least its least over all M' of [energy moved + tr Λ (M' S M'^H - R)], which is reached at (1 + Λ)^-1 = O D O* and equals
 the sum of s_i (1 - d_i) - r_i (1/d_i - 1), that is of (sqrt(s_i) - sqrt(r_i))² over the cut ones. O D O* moves just that much, so if it is allowed, none moves less. Nothing in this needs real numbers. (For d_i > 0; r_i = 0 as a limit. That such an O exists is their result for real matrices, and for Hermitian ones follows by writing n complex
 numbers as 2n real ones, since the projected covariance is unique.)
- Checked: 16 Hermitian pairs of size 2 to 8, a7 in the same script (added now, line 1e-4).
- *What it brings between walls:* a **certificate**: any O can be tested by one matrix inequality, however it was found. Their section 4.4 gives a projected gradient program (raise R until S fits below it, at least cost, then turn back); its step has to be of the size of the smallest energy, so I expect it to crawl on nearly empty motions. *What it doesn't:* a closed form for O, or endlessly many motions; their results are for finite size.

**How to find F.** One motion: a root in t, as now. Several: no closed form known. A way, not tried: start with F = 0; add the motions where S - R is positive on what M leaves; solve the small problem; drop what isn't needed; repeat. Each round costs p N² for p cut motions, if S and R are applied and not factorised. Whether p stays small between walls
isn't known, and everything in section 4 hangs on it.

**Nearly empty motions: the real difficulty.** R(y, y') is smooth, so its energies fall off fast with n: most of the N motions are nearly empty, in R and in S, and S <= R is decided there by ratios of tiny numbers.
- The equation itself is meant with all of them. If S <= R holds there, M = 1 and nothing happens; if not, M falls to the root of the ratio.
- A program can't tell below about 1e-14 of the largest energy. It has to leave those motions out, from R, S and T alike (R f = 0 means M f = 0), and show that the answer doesn't move with that border. This is a border of the arithmetic, not a number of the equation, only if that is shown.
- The energy that touches zero (equation.md, section 6) will be common here, not rare.

## 3. The wall demands W1 to W6
| # | Demand | Does the equation meet it? |
|---|---|---|
| W1 | u, w ~ y, v ~ y², with the coefficients that pressure sets | **Leading powers yes:** every leg of R stays solenoidal without slip, as L and the exact b keep it. The next coefficients follow from the exact equation for R |
| W2 | Up to y³ a swirl obeys linear viscous motion | **In R yes:** the exchange enters through the exact force, which starts at y² along the wall. **In the memory G no:** the fading P h P u needn't vanish at the wall, so it changes the y² term of T's legs. The cap adds a sum of motions that vary as y (v: y²), the same kind of change |
| W3 | -<uv> = (1/2) <a c_z> y³ | yes, from W1 |
| W4 | nu d²R_uu/dy² = <p_x(wall) u(y')> at y = 0 | yes, given W2 for R: the exchange is of higher order there |
| W5 | Each leg of T goes as y for u, w and y² for v, each height by itself | **Yes, by hand:** G's viscous part holds no slip, L and P no divergence, σ is born with it. The cap: M u = u - F (...), and F is made of motions in S and R, which have these powers. *For finitely many cuts* |
| W6 | The source of wall-normal vorticity goes as y² | **Yes:** the force is the exact product of T's two other legs. Fading and cap act on the legs, none on the force. The seventh form breaks this, with its memory on the force |

- *Streaks and other motion that doesn't vary along the stream* get v and w only from other waves, exactly, as b is exact. But h mixes components, so up to 2% of a fading streak shows up as cross-flow motion in the *memory* (judge, seventh form, made-up states).
- *Energy bounds* (Emeka's G1 to G3): the exchange makes none across the layer, so they hold as long as R >= 0. That is what the cap is for; it isn't proven.
- *Weak swirls* (G4): the exchange vanishes faster than R where linear motion decays, as without walls.
- *Uniform motion along the wall:* a phase, drops out. *Turning, any axis:* in L, exact in T; absent from the stirrers in h (choice 8).
- **New choices between walls: none in the equation.** Choice 11 (energy) now also weighs heights: a motion near the wall and one in the middle count by their energy alone.

## 4. Cost of one solve, estimated by hand
Sizes assumed, not shown to be enough: 64 heights, so N = 128 unknowns per wave (v and wall-normal vorticity), 500 stored waves, 100 ages. A plain channel is even about its middle: N splits into 2 x 64. Speed assumed: 5e10 operations a second on our four cores.

**Memory**
| | Formula | Size |
|---|---|---|
| R | 500 N² complex numbers | 0.13 GB (0.07 with the middle's symmetry) |
| T, if stored | N³ per triad and age | thousands of TB: never |
| Marching in time: G and C for every age | 2 x 100 x R | **26 GB (13)**: over or at the edge of our machine |
| Steady state: the ages are gone through once, nothing kept but sums | about 10 R | **1.3 GB** |

**Work for one evaluation of the exchange**
| Step | Count | Operations | Time |
|---|---|---|---|
| Memory: G and S one age on | 5e4 wave-ages, a few products of N x N | 3e12 | 1 min |
| Exchange, products at pairs of heights, sum over triads by Fourier transform | 64² pairs, about 100 combinations of components and derivatives, 100 ages | 1e13 | 3 to 5 min |
| Fading, the same way | the same | 1e13 | 3 to 5 min |
| Test S <= R (one factorisation) | 5e4 | 2e11 | seconds |
| **The map, solved in full** | 5e4 convex problems, 20 to 100 rounds of 2e8 each | **2e14 to 1e15** | **1 to 6 h** (a quarter with the symmetry) |
| The map, if only p of about 5 motions are cut *(measured since, at the end of this page: much dearer than this line)* | 5e4 x 20 rounds x a few p N² | about 1e12 | under 1 min |

- **One steady solve** needs some 100 evaluations if it settles at all: **about half a day** with a cheap map, **4 to 25 days** with the full one (1 to 6 with the symmetry). A finer net in y by 2 costs 4 times the exchange and 8 times the full map.
- *So the map decides.* Everything else costs about what the fifth form's channel program was estimated at (half a day or more per start).
- **What these figures leave out:** whether 64 heights and 500 waves are enough (nobody has shown it), whether a steady state exists or can be reached by repeating, and higher Reynolds numbers, where both nets grow. They can be wrong by several times either way.

## 5. What I would want before a program is written
1. The ruling on form 1c, and the weak-shear number of equation.md, section 6: a miss there goes with the equation to every wall.
2. How many motions are cut, and whether the answer moves with the border of the arithmetic. Both can be seen in seconds on **one** wave with made-up smooth R(y, y') and exact L: no flow is solved.
3. Whether F stays without slip when many motions are cut, on the same made-up case.

---
# One wave with made-up averages: how many motions are cut? (setting, marks and predictions pushed before the numbers)
Points 2 and 3 of section 5. **No flow is solved:** one wave, exact L for a made-up mean profile, made-up smooth averages. Asked by Ada, because the count decides the cost.

**Setting.** Half gap 1, viscosity 1/230, mean profile U = 23 (1 - cosh(10 y)/cosh 10), a formula, not a solution; passed through the row guard as a plane channel with Re_tau 230, Re_b 4761: clear. Exact L and basis (solenoidal, no slip, orthonormal in energy) from `src/turbmom/v2_plane.py`, N = 98 and 130 unknowns.
Waves (k_x, k_z) = (2.4, 14.5) and (1, 4). No symmetry about the middle used.
- **State C, consistent:** the exchange gives a smooth source Q and takes at a rate d = 5: (L - d) R + R (L - d)^H + Q = 0. So R is steady and the exchange is X = Q - 2 d R. **State A, arbitrary:** R itself a smooth random matrix, and the exchange is whatever keeps it steady.
- Smooth: random matrices weighted by (1 + λ/λ0)^-p, λ the Stokes eigenvalues, λ0 their tenth, p = 2 and 4.
- Memory: L less a fading h = d² τ (a number, made up), from birth to age 1/d in 10 steps, the cap after each.
- **Border:** motions of R with less than ε of its largest energy are left out of R, S and the memory; ε = 1e-4, 1e-6, 1e-8.
- The map from the convex problem by Newton steps with a barrier; checked by the conditions of the least value.

**Marks**
- **E0.** Conditions met: S capped <= R and the price times the room, both within 1e-3 of ε times the largest energy. Else the numbers don't count.
- **E1. How many motions are cut in a step** (M below one by more than 1e-4). *Few:* at most 10 at every age after the first step, and no more at ε = 1e-8 than at 1e-6 by over 3. *Many:* otherwise. Reported beside it: how many motions lie above the border, n; the map costs n³, not N³.
- **E2. Border:** energy and uv of the capped survivors, and the energy of a smooth probe carried by the capped memory, at age 1/d: 1e-6 against 1e-8 within 2%.
- **E3. No slip:** that carried probe near the wall: u goes as y^(1 +- 0.1) and v as y^(2 +- 0.1) between y+ 0.3 and 1, and its wall slope of u changes by less than 5% from N = 98 to 130.
- State C counts for the decision, being the kind the equation makes; A is a warning.

**Predictions.** n between 15 and 50. C: few, 3 to 10, border and no slip hold. A: many, up to a third of n, and the border matters. If C is "many", a wall solve costs weeks as things stand, and I say so.

## Result of the one-wave check
Unjudged, screen-grade. Scripts and logs: `validation/turbmom_v2_exact_motion_one_wave.py` and `..._one_wave_slope.py`. "Cut" = number of motions cut in a step.

| State C (the kind the equation makes) | Motions above the border 1e-4; 1e-6 | Cut at the first age | At the tenth |
|---|---|---|---|
| p = 2, wave (2.4, 14.5) | 78; 90 | 10; 10 | 0 |
| p = 2, wave (1, 4) | 70; 87 | 8; 10 | 0 |
| p = 4, wave (2.4, 14.5) | 59; 80 | 10; 12 | 2 |
| p = 4, wave (1, 4) | 36; 63 | 10; 13 | 2 |

- **E1: few, in all four,** at borders 1e-4 and 1e-6; 130 unknowns instead of 98 change the count by 2 at most. State A, arbitrary averages: 10 to 21 at first, *many*, in three of the four; the fourth wasn't finished at 1e-6.
- **E0** holds for all these but one (p = 4, first wave, 130 unknowns: 7% of the border, not 0.1%; its count doesn't count).
- **E2 can't be read as I fixed it.** At the border 1e-8 no case had finished after 12 minutes, and I stopped them: my program isn't good enough there. *In its place, and weaker:* from 1e-4 to 1e-6 survivors' energy and the carried probe change by at most 0.15% in state C, uv by at most 1.3% (where it is nearly zero). What is known
 at 1e-8 is a lower bound for the first step: 9 to 12 with 98 unknowns.
- **E3 holds at the border 1e-6** where it was fixed: powers 1.00 to 1.02 and 1.95 to 2.02, wall slope within 3%. *After a repair of the test:* in the first run the random fields hung on the basis, so the two resolutions held different averages and their slopes couldn't be compared; the second script sets the phases by the fields themselves. At the coarser border 1e-4 it
 **fails** in one case (13%, power 2.55): too coarse a border does spoil the wall.
- **A cheap bound, found on the way:** at least as many motions are cut as there are directions in which S exceeds R (a count of signs, one factorisation, any border). Here it falls short of the true number by 3 at most in state C. It tells beforehand whether a map is needed and how large it will be.
- **My predictions:** few cuts and no slip in C, right. "15 to 50 motions above the border": wrong, 36 to 115. "The border matters in A": wrong as far as 1e-6 goes.

**What it says about cost.** The number of cuts is small, but the maps aren't cheap yet: **1.4 to 2 s each on one core** at the border 1e-6, averaged over the ten ages, up to 9 s at birth and nothing where no motion is cut. With 50 000 maps per evaluation and 100 evaluations on four cores:

| | Time for one steady solve |
|---|---|
| Every age as dear as these ten | about 25 days |
| Only the first fifth of the ages needs a map | about 5 days |
| Then also: the channel's symmetry about its middle (half the size and half the cuts, so each map 10 to 30 times cheaper), and a start from the last evaluation's cuts | **under a day; neither tried** |

So "half a day" isn't shown, "weeks" isn't needed either: it hangs on those two savings. *Everything here rests on made-up averages of one wave, a made-up fading and drain, ten steps up to one drain time.* Real averages near a wall may be emptier.
