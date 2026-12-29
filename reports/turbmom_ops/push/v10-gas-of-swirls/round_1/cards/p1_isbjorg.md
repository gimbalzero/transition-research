# Card P1, Turnabouts (grower: Isbjorg). Screen-grade. commit 2cd8e233
Marks: [D] derived, [P] checked by program (turns.py, turns.log, clicks.py, clicks.log), [G] guessed or claimed.

## Core, everyday picture, what is carried
At a point, u = (ball average at the largest ball) minus the sum of the changes w ds as the ball shrinks; s = ln r, w = du_r/ds.
In nature the changes at well separated sizes would have to be independent, their headings would turn at a rate fixed by what the point sees,
and that turning (with push size) would have to say how much momentum is carried. Picture: zooming out on a coastline and counting swings of
"where it is heading". Carried: w at every size at each point. Given up: direction in space (the ball is round) and every motion linear across the ball.

## Exact facts found (no claim needed)
1. [D,P] w = (r^2/5) x (Laplacian of u averaged with weight 1-|y|^2/r^2) = -(r^2/5) curl(vorticity so averaged). A ball holding no vorticity has w=0.
2. [D,P] Size equation: dw/ds + 3w = r^2 lap(u_r). The 3 is the dimension of space.
3. So, at any instant: dtheta/ds = r^2 |lap(u_r), part across w| / |w|. **This is the exact answer to the first question, and it holds neither push
   size, stretch nor spin.** The equations of motion give lap(u_r) = (Du/Dt + grad p - f)_r / nu: the same equation averaged, nothing new. Stretch and spin
   turn w in TIME at fixed r, not along r. A linear mean flow (all of plain shear) has w=0.
4. [D] As r -> 0: rate = (r^2/7) |lap^2 u across lap u| / |lap u| -> 0. The viscous end switches off with no cutoff.
5. [D] The stack does not hold the velocity. In a ball of radius y touching a wall, the top average holds all the linear part; w sees curvature only.
   For U = ln(y)/kappa the summed biases from 0 to y equal (ln2 - 5/6)/kappa = -0.140/kappa at every y. So the seed's "mean speed is the running total of
   biased steps" does not give the log; the log sits in the top ball.
6. [D] Unnormalised handedness H = <w_x dw_y/ds - w_y dw_x/ds> = 0 in ANY statistically homogeneous field, sheared, rotating or helical
   (round ball, so only Im Phi_xy, odd in k, could contribute). Turn handedness can carry a spin effect only through inhomogeneity or third and higher moments.

## What a plain random field gives (the count with no dynamics)
7. [D] For any zero-mean Gaussian stack (also times any random amplitude common to all sizes): dT/ds = average over directions n of lambda_n(s), where
   lambda_n^2 = d^2 corr[n.w(s), n.w(s')]/ds ds' at s'=s. (Crofton: arc on a sphere = pi x mean number of great-circle crossings; Rice: crossing rate lambda/pi.)
8. [D] If all components decorrelate across size alike, dT/ds = lambda exactly, **whatever the push size, anisotropy or uv correlation.** With E(k) ~ k^-n,
   1<n<3, ball filter: lambda^2 = (25-n^2)/(4(n-1)); n=5/3: lambda = 5/sqrt3 = 2.887 rad per e-fold (2.00 rad per doubling).
9. [P] Synthetic fields, rate: isotropic 2.87+-0.09; one component 10x 2.77+-0.14; uv coefficient 0.45: 2.80+-0.14; 0.95: 2.64+-0.19 (16 draws each;
   an exact-covariance sampling gives 2.82; sampled rates converge to 2.887 slowly from below, as ds^(2/3)).
10. [P] Reversals of one component: 0.90 per e-fold (Rice 0.92). Count variance/mean = 1.31 to 1.54 (independent clicks: 1). rho(D) = 0.64, 0.31, 0.06, 0.012
    at D = 0.5, 1, 2, 3 e-folds. Clustered, not clicks; independence holds only as separation grows.
11. [D,P] The reading depends on the filter. Gaussian filter: lambda^2 = (5-n)/2, 1.29 at 5/3 (ball 2.89). Sharp spherical shell: infinite.
    Ball at r beyond the outer scale (von Karman spectrum, k0=1): 3.4, 6.0, 20 at r = 1, 3, 10 (the sharp edge meets new fluid, rate ~ r).

## Forms
**Form 1, local law in size (fact 3).** Inputs: the field. Constants: none. Nothing claimed; also not closed: it needs the neighbours through lap.
Plain shear: all mean terms vanish. Kill: only an algebra error.
**Form 2, the random stack (integral over directions; fact 7).** Claim [G]: turning in turbulence is that of a random-phase field with the same spectrum.
Equation: dT/ds = <lambda_n>_n; in the inertial range 5/sqrt3. Constants: none fitted. One input is assumed, n=5/3 (dimensional argument, not exact).
Choices not forced: ball (not Gaussian or other filter); top size = distance to wall.
Weak: a random-phase field passes no energy across size (no 4/5 law), so this cannot be the whole state; and it says T tells nothing about momentum.
Kill: a measured ball-filter turn rate in inertial sizes of isotropic turbulence differing from 2.89 beyond sampling.
**Form 3, carried momentum read by a count.** S_ij(x,s,s') = <w_i(s) w_j(s')>, the true stack covariance; stress = its double sum over s plus top-ball terms.
A count along size that does see momentum: f = share of ln r where w_x and w_y disagree in sign; for Gaussian w, correlation c = cos(pi f) exactly
(Sheppard) [D,P: 0.67 against 0.65, 0.93 against 0.90]. So -uv per size = -cos(pi f) x sizes of the two pushes. Not a law: nothing yet predicts f.
Its time equation is the averaged momentum equation differenced in s: production -S_ik dU_j/dx_k - S_jk dU_i/dx_k, plus pressure, hand-down across size,
spatial carriage, viscosity [D]. Pressure needs the direction of k, which the round ball removed; hand-down needs third moments. The claim "a push loses
its heading after turning once" [G] gives a time ~ r/|w| with a factor (radian? half turn?) nothing forces: open, not chosen.
Kill: f measured far from arccos(c)/pi would break the Gaussian reading of f (not the identity of S).

## Limits
Wall: ball in fluid, so r <= y; uv from the exact field obeys y^3 by continuity, no closed form here yields it. Zero stress: T is not zero (fact 8).
No shear: rate unchanged. Parallel laminar flow: w keeps one direction, T=0. No viscosity: no lower end, T grows without bound like ln(1/nu). Frame:
w is unchanged by any translation or time-dependent rotation and turns with the axes [D].

## One prediction that would surprise
(Under Form 2.) In the inertial sizes of any turbulent flow whose components share their cross-size correlation, the headings turn 2.00 radians per
doubling of ball size: the same for weak and strong turbulence, isotropic or sheared, at any -uv. A user of the usual models would expect shear and spin to
show in it. A second, exact: in homogeneous rotating shear the mean signed turn about the spin axis (fact 6) is zero at every rotation rate.

## Reach, 2-D and 3-D
No mean flow is predicted for any family yet (wall flows, jets, wakes, mixing layers: T can be evaluated, stress cannot be closed). w is already a
3-D vector; 2-D is the same with disks (a different filter, so a different lambda: one more unforced reading, since a 1-D mean flow is 3-D motion).

## What would kill the core
The core's second half needs turn statistics that move with momentum flux. In Gaussian stacks T and uv are independent (facts 7-9). So the core now
rests on the non-Gaussian, cross-size phase structure of T. It fails if, in real turbulence, turn statistics of ball-filtered velocity stay at the
random-field values while the flux changes. **PARKED** for a rate law with push size, stretch and spin. Missing: a derivation from the equations of the
third-order cross-size statistics of w (equivalently the departure of dT/ds from fact 7), and a filter or a reason that forces the filter.

## Forms tried and dropped: 7 tried
A. Seed's law: independent clicks, rate = F(push, stretch, spin). Dimensions allow F(S r/|w|, Omega r/|w|, |w| r/nu), nothing fixes F; clicks cluster (10); mean stretch absent from w.
B. Form 1 (kept, not closed). C. Form 2 (kept as the null). D. Form 3 (kept, open).
E. "What the ball's edge newly meets is independent" -> du_r = -3u_r ds + noise. True for an uncorrelated field; then w is white and T is infinite. Dropped:
   assumed shells of a continuous velocity independent. Repair (independent Fourier sizes, ball only reads) is C.
F. "Separate places hold independent vorticity" (integral over a neighbourhood) -> E(k) constant; Var(dw/ds) diverges, T infinite. Finite blobs would put in a size. Dropped.
G. Count signed turns as the momentum carrier. Zero mean in homogeneous flow (6). Dropped.

## Questions for the archive reader
Has any earlier work here counted along size at a point (wavelet or filter increments, Markov-in-scale)? Is there a stored DNS field or result giving
cross-size statistics of a filtered velocity that may be opened? Has the Gaussian-field null been run on any other count?

## Sources
Friedrich and Peinke, Markov process of velocity increments in scale (drift and diffusion estimated from data): abstract/search summary only; the closest
prior art I know of for the seed. Crofton formula, Rice formula, Sheppard orthant probability, Weber-Schafheitlin integral, Darboux equation for
spherical means: from memory, the results used were checked numerically where marked [P]. Johnson 2020 (stress as an integral over filter sizes):
from memory, not used. No measured or simulated flow data compared. No wall flow solved. No closed file opened.
