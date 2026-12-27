# Can the closure be solved once, far from the wall? (Theobald, 26 December)
On paper, unjudged. No closure was solved and no kappa was printed. Labels: EXACT (follows from E1 to E3 and what is named), ASSUMPTION, ESTIMATE (power counting).

**Corrected after the check** ([check.md](check.md), Philippine; its lists "may be used" and "may not be used" bind). (1) The operator of 3.1 and 3.2 is int S dtau on one leg, not int S G. The pair 1, ln y holds to first order in b, after the integral over ages. (2) b = 0 is what convergence of all partner sums demands, not a proof that no other state exists. (3) kappa *may* approach its limit as 1/ln; C1 and C2 could be zero. (4) c'(0) > 0 isn't a property of 1c: positive made-up states break it, so it is computed on each solution. (5) Whether the integral over ages converges is open. (6) "No steady state with a bare cut" means none with stress, on a table finite in y.

**Answer in five lines**
1. Yes on paper for form 1c: the scale-free problem is closed, every sum over partners converges, and kappa² = I, a pure number. Existence, uniqueness and stability are **not** shown.
2. One thing is left open by scale-freeness alone: how hard the wall holds swirls much larger than their height (a number b per direction). Convergence forces b = 0: a wall that stops v and has no drag.
3. No second number is left in the limit, but the limit is slow. In a flow with constant viscosity b dies only as 1/ln(y+). So this kappa is not the slope of a channel at a given speed; the gap goes as 1/ln, with a factor nobody knows yet.
4. The flow with viscosity in proportion to height is a clean regulator: its books close, b = 0 comes by itself, and kappa(A) goes to its limit by powers of A (-0.91 and -1), not by logs.
5. It holds for every pair closure that uses one memory for averages and answers, feels slow swirls only through their gradients, and holds no size. It fails for closures that feel slow carrying: there no scale-free solution exists.

## 0. Units and what I used
y > 0, wall at y = 0, u_tau = 1, V = 1/kappa. Velocities in V: U = ln y + const. p = |p| for a wave along the wall, eta = k y, theta the angle of k from the stream.
R_k(y,y') is per d²k. E1 to E3, G and h as in `bench.md` (branch `claude/push-bench`). It points to `equation.md` and `walls.md`, which I found on no branch I may read; so I rely on `bench.md` and `v2_bench.py`.
"d" = 0.118 is the exponent of 1c **without cap**, from `judge/memory_under_shear_derivation.md`.

## 1. The scale-free problem
**1.1 Equations (EXACT).** Put R_k = k^-2 r_theta(eta, eta'), G_k(tau; y,y') = k G_theta(k tau; eta, eta') as a kernel in y'. With U = ln y:

    0 = L R + R L^H + Y + Y^H,    Y = int dtau [F + S R] G^H,     F, S as in E1, integrals over all p in the plane
    L u = P[ -i k_x (ln y) u - (v/y) e_x ]                         P: solenoidal, v(0) = 0; no viscosity
    dG/dtau = (L - h) G, capped by G R G^H <= R;    dA/dr = -h A/2;    h_k[tau] = 2 int d²p D D* g_{k-p} int_0^tau dr A_p R_p A_p^H
    -<uv> = I = -oint dtheta int_0^inf (d eta/eta) Re r_uv(eta,eta),       mean equation:  I V² = 1,  so  kappa² = I

| Term | Counting | Result |
|---|---|---|
| L R | k · k^-2 | k^-1 |
| Y | d²p · tau · (products: k²) · R R | k² k^-1 k² k^-4 = k^-1 |
| h (kernel) | d²p · 4 derivatives of g · tau · R | time^-1 length^-1, as L |
| cap | one wave, one age; R on both sides | no size enters |

All terms scale alike, so y -> cy, k -> k/c, t -> ct is an exact symmetry. <uv> is then the same at all heights, so the mean equation is one number, not a function.
**1.2 Size of R (EXACT).** L R is linear in R, Y isn't. R -> cR is no symmetry, so R has no free size. In units V no kappa is left in the swirl equation. kappa² = I is the *definition of V*, used after the solve.
**1.3 U's constant (EXACT).** A uniform speed gives G a phase exp(-i k_x U0 tau). It cancels in L R + R L^H, in GRG^H, and in each trio, since k = p + q. A and h never see it.
**1.4 Other solutions (EXACT that they are there).** R = 0 solves E1. Swirls on k_z = 0 alone with w = 0 stay among themselves, and so do swirls on k_x = 0 alone: these are closed families, and states in them would be extra fixed points. A solve has to say which one it found.
**1.5 Power-law additions.** Disturb the solution by a factor 1 + e y^s. s < 0 is memory of the wall layers, s > 0 of the outer flow. The scale-free form sets all of them to zero. They decide whether a real flow comes near this solution, not what kappa is. One such direction is marginal (section 3.5). The others are not computed: ASSUMPTION that none has s = 0.
**1.6 Unknowns against conditions (ESTIMATE).** Unknown: r_theta and G_theta. Conditions: E1 to E3; v = 0 and no flux at eta -> 0 (section 3); at eta -> inf no part that grows against the Kolmogorov form (left out: the equal-energy state, which carries nothing). Small-end parts that fall faster have sizes set by what happens at eta ~ 1. The count is even. That is no proof of a solution.

**1.7 The cap when a wave's energy is infinite.** At eta >> 1 the energy of wave k up to height Y grows as (kY)^(1/3) (from 2.1). So tr S and tr R are infinite and "least of tr(SM) + tr(RM^-1)" means nothing as written. It can be repaired:
- R_k is a bounded operator: large heights and large vertical wave numbers both have weight going to zero. So G R G^H <= R makes sense. (ESTIMATE from 2.1)
- Shear raises survivors at first order, the fading lowers them at second order in age: (survivors - R)/R ~ s tau - (w tau)², with s = 1/y, w = local eddy rate, s/w ~ eta^(-2/3). So the cap acts only for tau < s/w² and takes a share (s/w)² ~ eta^(-4/3). (ESTIMATE)
- Square of the change W' - W, W = G R^(1/2): int d eta eta^(-2/3) eta^(-8/3), finite. Energy removed: int d eta eta^(-2/3) eta^(-4/3), finite.
- So state the cap as: **the W' nearest to W, among all W' with W' - W of finite square and W'W'^H <= R.** The set is convex and closed, so the nearest is unique if the set isn't empty; the estimate says it isn't. This is the old rule wherever energy is finite. It is a rewording, not a new choice. In the flow of section 5 the energy is finite anyway.
- Not settled here either: the limit "cap applied at every moment" for the coupled equations (open in `exact_motion_form_1c_derivation.md`).

## 2. Large ky
**2.1 Strength (ESTIMATE).** Local eddy rate y^(-1/3) k^(2/3), shear 1/y, ratio e = eta^(-2/3). So the state is round to first order, with loss eps(y) = I/y:
R ~ I^(2/3) k^-2 eta^(-2/3) times a function of (y - y')k. `start.md` 3 is right.
**2.2 Lopsided part (ESTIMATE).** Relative size e^1 (made by shear) and eta^(-2/3+d) (handed down). The size of the second is set at eta ~ 1 by the solution itself: height plays the part of the distance from the stirring, so nothing is free. The cap acts at e², below both; so d without cap may be used.
**2.3 Stress left out beyond ky = K (ESTIMATE):** int_K d eta/eta · eta^(-2/3) eta^(-2/3+d) ~ K^(-4/3+d) = K^(-1.215).
**2.4 Energy, height by height.** The flux through heights has the dimension V³ and no size to depend on, so J = const and dJ/dy = 0. Then loss = production = I V³/y at each height. EXACT **if J is finite.** The doubtful part is swirls with py << 1, whose energy sum is infinite: they enter J as slip times flux ~ py ln(py), and int dp/p · py ln(py) converges (needs b = 0). So it is finite. J itself needn't be zero.
Per wave the flux does go to zero at the wall; J is the sum over waves of size ~ y at each height. It is an output.
**2.5 The effect of a cut.** The exchange sums to zero over waves (E1). A bare cut at ky = K lets no energy out, so with production going on **no steady state exists**. A drain is needed. If the hand-down is local, any drain moves kappa by the order of K^(-4/3+d), whatever its form.
**2.6 Total uu (EXACT given 3).** d<uu>/d ln y = -V² oint r_uu(0,0) dtheta. <uu> itself is infinite, its slope is a second pure number and an output. <vv> and <uv> are finite.

## 3. Small ky: a wave p seen at heights y << 1/p
**3.1 The operator there.** Eddies of size y work on the wave at the rate 1/y; the wave's own terms (carrying, pressure, trios with waves of its own size) are of order p. So to leading order the loss term rules: M u = 0, M = int dtau S_p(tau) G_p(tau) at p -> 0.
**3.2 Double root at power 0.** STATEMENT: M y^s = s c(s) y^(s-1) with c(0) = 0; so 1 and ln y are both solutions, for u and for w.
- *Scale:* M has degree -1, so M y^s = m(s) y^(s-1).
- *Momentum:* a force on a wave with p -> 0 is d/dy of a stress (EXACT for the products b), so m(s) = s c(s).
- *Slow carrying:* a uniform slip a makes force -i(q.a) u_q on one leg and its conjugate on the other. Both legs hold the same G_q R_q G_q^H, so their stresses cancel: c(0) = 0.
- *Memory:* h acts on gradients of the wave only, and so G_p(tau) leaves a uniform slip alone. h is symmetric, so its own power function is even in s with a zero at 0: double root again.
EXACT for 1c and for the class of section 7, given that the stress integral converges for powers near 0. It does by counting: eddies q >> 1/y give q^(-4/3), eddies q << 1/y give (qy)^1. So 0 lies inside the strip, not at its edge.
ASSUMPTION: c'(0) > 0 for u and for w (the eddies resist a slow shear). If c'(0) were 0 the root would be triple; if negative, no steady state.
**3.3 Which solution? Scale-freeness doesn't choose.** u = a + b ln(eta) is a function of eta only, so b(theta) is allowed by scaling. This is the hole in `start.md` 5. What closes it: d u/dy = b/y, and int d²p p^-2 b²/y² diverges as a log at small p. Every term of h is >= 0, so h is infinite for each wave, the memory goes to zero, and no finite state is left. **So b = 0 for almost all directions** (argument; EXACT given 3.2). In words: no momentum flows into the wall at the wave's own size.
`d1_carry.log`, "drag": with b not 0 the exchange per ln p goes to a constant (24.26 at p = 0.001 and 0.0003), so its sum over ln p diverges too.
**3.4 Behaviour (ESTIMATE; the model in `d1_wall_layer.log` agrees).**

| | k_x = 0 | k_x not 0 |
|---|---|---|
| u, w | a [1 + O(eta)], from lift-up, pressure, own trios | a [1 + i cos(theta) const · eta ln(eta) + O(eta)] |
| their d/dy | p · const | p ln(eta) |
| v | -i eta (a along k) | the same |
| uv per wave (real part) | O(eta), from the imaginary part of <a_x a_z*> (rolls tied to streaks) | O(eta), the same; else eta² ln |

- ln y -> -inf is harmless. Only ln(y/y') enters, at rate p against mixing at rate 1/y: hence eta ln(eta).
- The mixing term beats the carrying only if the partners of size y are there. A table cut at a largest wave loses them near y -> 0. By my reading that is the failure in `DERIV_LRA_T.md` 8.10, whose growth sat on the first height only (also ESTIMATE).
- If M has another root s* with 0 < s* < 1, eta^s* replaces eta. All sums still converge, since int dp/p (py)^(2s*) does.
- Noise from eddies of size y gives eta², below these.
**3.5 No slip.** With a real viscous layer at y_v: a + b ln(p y_v) = 0, so **b = -a/ln(p y_v)**, positive relative to a, and with l = ln(y/y_v), L = ln(h/y_v):
- drag on waves p ~ 1/y: relative size 1/l;
- straining by all larger swirls: sum of b² over ln p = a² (1/l - 1/L).
Both are of first order in 1/l. b' = -b² along ln(1/p): the wall's hold dies, but only as a log (a "marginal" direction).
So in a flow with constant viscosity, kappa(y) = kappa [1 + C1/l + C2 (1/l - 1/L) + ...]. **Then U isn't ln y + const: it has a term ln ln y+.** C1 and C2 are outputs, signs unknown. At y+ of a thousand 1/l is above a tenth, so nobody may compare the two kappas before C1 and C2 are known.
In the model with a hand-made eddy viscosity, energy at y ~ 1/p moves by -0.12/l (k_x = 0) and +0.01/l (k_x = k), while the slip energy itself moves by -4/l and about -1/l. So a small factor is possible. It isn't shown for a closure.
**3.6 Second number?** None in the limit. y_v only sits inside the log.

## 4. Partners, wave by wave and height by height
Fixed k, y, y'. Entries: the integrand per dp/p, gain and loss together.

| Partner p | Exchange | h | Sum |
|---|---|---|---|
| p << k and p << 1/y, 1/y' | carrying cancels; left (py)² ln²(py) | gradients only: (py)² ln² | converges at p -> 0 |
| 1/y << p << k (needs ky >> 1) | strain p² E tau: p^(4/3) or steeper | p^(4/3) | converges, local |
| k << p << 1/y (needs ky << 1) | slip mixes slip along the wall: k² a²/p | the same | converges, at p ~ k; order k, small against 1/y |
| p >> k and p ~ 1/y | the operator M of section 3, rate 1/y | the same | finite; zero on a uniform slip |
| p >> k and p >> 1/y | eddy viscosity: p^(-4/3) times two derivatives of R_k; push p^(-2) | k² p^(-4/3) | converges at p -> inf |
| q = k - p -> 0 | the first row with p and q exchanged | pressure of a very long wave: its kernel has a finite limit | converges |

- **At y = y'** R_k has a cusp |y - y'|^(8/3), so the two derivatives in row 5 exist. (ESTIMATE)
- **Heights far apart.** A slip reaches all heights below 1/p undamped, so C_p(y,y') doesn't fall with y - y'. In each trio the other two legs are of size k and fall with k|y - y'|, so nothing is left over.
- **The way back through p itself** carries G_p but no R_p ~ p^-2, so it goes as d²p.

**4.1 Slow carrying cancels in 1c for y not equal y' (EXACT at p -> 0).** For a partner with uniform slip a and memory g(tau), F G^H = (k.a)² g G_k R_k G_k^H and S R G^H = -(k.a)² g G_k R_k G_k^H, both as operators in (y,y'). They cancel because C = G R uses the *same* G, cap included. The cap spoils nothing, as M sits in both.
**4.2 Swirls that vary with height.** Let u_p = a + (gradient part D). The cross terms a·D cancel too, but only in Y + Y^H, not in Y. That leaves D², that is (py)² ln²(py).
**4.3 Check on exact products** with made-up smooth R and G, slip a[1 + i py ln(py)], v from continuity, p and -p together (`d1_carry.log`): gain alone stays at 1.15e2; gain + loss falls 1.2e-2 -> 1.7e-3 from p = 0.001 to 0.0003, local power 1.64 and rising (p² ln² gives 1.7 there). It falls at y = y' and at y not equal y' alike. The way back through p is left out there. With Y alone the fall is only about p^0.84 when rolls and streaks are tied.
**4.4 Assumed:** the integrals over age converge. L alone has no growing wave (U'' = -1/y² has no zero: Rayleigh's criterion), only growth in proportion to tau at k_x = 0, and the cap bounds G R G^H by R. That (L - h) with the cap decays fast enough is not proven. An earlier closure did fail here (`DERIV_LRA_T.md` 8.10).

## 5. The regulated flow: viscosity nu = y/A
**5.1 Equations (EXACT; `d1_regulated.log`).** Viscous force d_j(2 nu S_ij) = nu lap u_i + nu' (d_y u_i + d_i v), nu' = 1/A. Its divergence is 2 nu' lap v, which the pressure takes up.
- *Energy:* u·force = div(2 nu S·u) - 2 nu S:S. Only loss, no source. Without the nu' term the book doesn't close.
- *Momentum:* stress 2 nu S_12 on the mean flow is nu U' = V/A, the same at every height.
- *Scaling:* nu lap ~ 1/y. It scales as L, so the symmetry of 1.1 is exact at each A.
**5.2 In the closure.** L gets -N_k, where <f, N_k g> = int 2 nu S(f)*:S(g) dy over solenoidal f, g with v(0) = 0; projection does the pressure. In E3 "Stokes" becomes N_k: dA/dr = -(h + N_k) A/2. Products, F, S, g_q and the cap don't change.
**5.3 Mean flow (EXACT).** I V² + V/A = 1. With B = A/kappa, the local Reynolds number V y/nu, the swirl equation holds B only: **kappa² = I(B) + 1/B.** So `kappa = sqrt(I)` is wrong at finite A. Solve at given B, then read kappa and A. Laminar: I = 0, kappa = 1/A.
**5.4 The wall (EXACT for the viscous form).** No slip **can't be imposed** here: int y |u'|² dy between u = 0 at y_v and u = 1 at y = 1 costs 1/ln(1/y_v) -> 0. The log solution costs int dy/y, infinite. So finite dissipation gives b = 0 by itself. The regulated problem has the same wall as the wanted one at each A. A channel hasn't.
**5.5 Small end.** Loss is viscous at k y ~ (I B³)^(1/4). There wave energy is finite, so the cap needs no repair.
**5.6 Approach (ESTIMATE).** Stress missing beyond the viscous end: (B^(3/4))^(-4/3+d) = B^(-1+3d/4) = B^(-0.911). Direct viscous terms: B^-1. So kappa(B) = kappa + c1 B^(-0.911) + c2 B^(-1) + ... The two powers are nearly equal: a fit can't part them, so take either as leading and quote the spread.
**5.7 Is the limit the wanted one?** Yes, if (i) the hand-down is local, so that the kind of loss doesn't matter (ESTIMATE, 2.5), and (ii) the turbulent branch goes on to B -> inf without a jump (ASSUMPTION, to be seen in the runs).
A isn't Re_tau. This is a different fluid at finite A, and only the limit is meant.

## 6. No proof of "no solution"
I found none for 1c. Two sharp negatives came out:
- **N1.** No scale-free solution of 1c has drag on slow swirls (b not 0). (3.3)
- **N2.** A closure whose memory loss feels slow *velocity* (rate squared ~ k² <uu>, as Eulerian direct interaction) has **no** scale-free solution with r(0,0) not 0: int d²p p^-2 r diverges as a log. Its slope would depend on y/h at every speed.

What could still stop 1c: c'(0) <= 0; memory that doesn't decay (4.4); the coupled limit of the cap; a power s = 0 beside the marginal one. None can be settled by counting.

## 7. For which closures
The argument needs, and uses, only this:
1. Structure E1 with one G for averages and answers (gives 4.1 and c(0) = 0) and exact products (momentum, energy).
2. The memory rule is unchanged by uniform slow carrying and feels a swirl with p -> 0 only through its gradients.
3. No size or time put in; every number in it dimensionless.
4. Local hand-down with a Kolmogorov end; the small end's d may differ, and must stay below 4/3 for I to converge.

The cap isn't needed. Conditions 1 and 2 give the double root, so **every closure in the class has the same 1/ln approach in real channels**.

## 8. Where `start.md` is wrong or thin
| Point | Finding |
|---|---|
| 1 | right without viscosity; with it kappa² = I + 1/B. R = 0 and two flat families are fixed points too |
| 2 | right, but only because J is finite, which needs b = 0; J needn't be zero |
| 3 | right; the cap is a smaller effect, eta^(-4/3) |
| 4 | (py)² should be (py)² ln². Cross terms cancel only in Y + Y^H |
| 5 | the double root is right. "So no second number" doesn't follow: ln(eta) is itself scale-free. Convergence removes it. The layer isn't "a log layer with another u_tau": the closure's loss on a wave uses undisturbed eddies, so the drag factor is c'(0), not 2 I. "Small factor" has no support for a closure. ln ln y+ in U was missed |
| 6 | no slip can't be imposed there, so that flow never shows the 1/ln; good for the limit, no help for channels |
| 7 | counting right; the table needs its end eta -> 0 built in as a constant plus eta, eta ln(eta), with zero flux |

## 9. For the plan
Bottom of the table: v = 0 and zero flux, never u = 0. Partner table: scaled copies, so that partners of size y are there at every height. Gain and loss under the same partner weights. Report: which fixed point; positivity of R; c'(0) for u and w; J; loss against production; residual at two small ends.

## 10. Not checked
Existence, uniqueness, stability; c'(0); that ages converge; d with the cap; powers s of 1.5; C1, C2; prior work on the ln ln term. The two numerical checks are models with made-up numbers.
