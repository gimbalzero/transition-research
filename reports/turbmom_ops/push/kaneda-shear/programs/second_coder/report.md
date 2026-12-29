# Second code: LRA, round decaying turbulence (Birger)

## Say first: the factor c
By my own linearisation of the momentum equation, c = 2, not the printed c = 1. Both are given below.
Small-scale limit (q << k), uniform gradient A, perturbation in particle labels: only the displaced pressure gradient survives the
projection, and dp contains 2 A u' (either velocity of the quadratic source). This gives eta = (4/15)<w.w> tau; the page's (23)
gives c (2/15)<w.w> tau. Kept at finite q, the same steps give (23) with prefactor 2.
Assumptions: G_ij is the label-space solenoidal projection of the Lagrangian velocity response (the page does not define it), with
leading-order statistical independence. check_c.py checks only the isotropic average, not those assumptions.

The energy equation (14), (18), (19) agrees with my derivation from the momentum equation (signs, 1 and 1/2).
(25) and (23)'s tensor structure I used as given, apart from the check above.

## Reduction (b = (p/k)(xy+z^3); x,y,z = cosines opposite k,p,q)
dQ(k)/dt + 2 nu k^2 Q = 2k^2 SUM b int_0^t ds g(k)g(p)g(q)[t,s] Q(q,s) [Q(p,s)-Q(k,s)]
dg/dt = -(nu k^2 + eta) g,  eta = c pi k^2 int dq q^4 I(k,q) int_s^t g(q,t,s')Q(q,s') ds',  I = int_-1^1 (1-mu^2)^2/(k^2+q^2-2kq mu) dmu
E = 8 pi k^2 Q;  <v(t).u(0)> = int E(k,0) g(k,t,0) dk.   Details in reduction.md.
Against full tensors: the two contractions agree to 1e-15; full 3-D integrals of H_ii and eta agree at 3 wave numbers to about 1e-5.

## Method
k: nodal elements (Gauss nodes, degree 4 or 6). The transfer is a weak form antisymmetrised in k<->p, integrated exactly on cut
element triples into a node tensor, then L2-projected with weight k^2. Conservation and equipartition hold by construction.
Time: Chebyshev-Lobatto collocation on time elements (degree 6 or 8), Picard iteration on the whole two-time field, exponential
weights for viscosity. No time stepping scheme, log grid or trapezoid memory sum, which I take to be the likely first choices.

## Results (reference: 224 nodes, kmax 90, h = .025, degree 6)
| c | t | <u.u> | <w.w> | <v(t).u(0)> |
|---|---|---|---|---|
| 1 | 0 | 3.000000 | 84.6094 | 3.000000 |
| 1 | .2 | 2.57973 | 100.503 | 2.53726 |
| 1 | .4 | 2.02682 | 128.706 | 1.85521 |
| 1 | .6 | 1.42731 | 115.988 | 1.29168 |
| 1 | .86 | 0.86427 | 66.773 | 0.83797 |
| 2 | .2 | 2.58171 | 98.683 | 2.30379 |
| 2 | .4 | 2.05839 | 117.210 | 1.38051 |
| 2 | .6 | 1.52841 | 100.712 | 0.79905 |
| 2 | .86 | 1.03047 | 61.721 | 0.43675 |

## Resolution: largest relative change against the reference, over the three quantities and four times
| change | c=1 | c=2 |
|---|---|---|
| k: 70 nodes, kmax 60 (h .05) | 3e-7 | 2e-7 |
| k: 140 nodes, degree 4, kmax 60 | 3e-7 | 7e-7 |
| h = .1 | 1.2e-6 | 1.0e-6 |
| h = .05 | 3e-7 | 1e-7 |
| time degree 8 | 3e-7 | 7e-7 |
| triad quadrature points 7 -> 10 | 3e-7 | 1e-7 |
| kmax 60 (vs 90); kmax 120 | 3e-7; <1e-6 | 7e-7; <1e-6 |
These are at the level of the printed digits. The 1% line is met.

Solve state: all 28 runs converged (the code stops otherwise). Picard last change at all nodes <= 1.9e-9 at the output times of all runs
(acceptance limit 2e-9; this is the iteration change, not a separately evaluated residual). Q >= 0 at every node at the output times;
g > 0 by construction. Laminar/turbulent and the wall-flow row guard do not apply.

## Known answers
- Conservation: sum/sum-of-magnitudes about 1e-15. ("int k^2 D_ii dk" read as the radial measure, i.e. int d3k D_ii. Read as
  int d3k k^2 D_ii it would be enstrophy conservation, which is false.)
- Equipartition, nu = 0, sharp cut: max |T| = 0 exactly.
- No D: viscous decay matches the exact Gaussians to all printed digits.
- Manufactured two-time case (dt g = -a g int_s^t g, g = sech^2(sqrt(a/2)(t-s))): error <= 8e-10 at a = 5 (h .05, degree 6);
  stiff a = 200: 3e-8 at h .025.
- Initial enstrophy production from the triad operator = 2386 = Z0^2/3 (quasi-normal exact result).
- Energy balance E(t) = E0 - 2 nu int Z dt: closes to about 1e-6.
- Short time (t = .01, .02): differences from the series/independent quadrature scale as t^3, the first omitted order.
- A different Picard start gives the same printed values.
- Transfer operator against scipy quadrature for a narrow test field: worst error/max 1.7% (70 nodes, degree 4), 0.7%, 0.09% (degree 8).

## Choices I had to make
- Truncation: transfer has k,p,q <= kmax; in eta only q <= kmax (p = k-q there is not a field). No visible effect (kmax 60/90/120).
- (23)'s missing explicit p,q sum variables read as SUM delta(k-p-q), as written for H.
- Viscosity applied at the nodes, transfer projected.

## One change during the work
Before any run of the flow: a lumped mass gave wrong values at the nodes next to k = 0 (test field worst error 82% of max).
Replaced by the consistent k^2 mass (1.7% on the same coarse grid). No change after seeing flow numbers.

## Not checked / unsure
- Which c Kaneda intends; the source paper was not read. No published values or data looked at; formula x condition comparisons: 0.
- Response function definition and (25): taken as given.
- No separate end-to-end solver with a different discretisation; the assembled march is tested by short time, energy balance and
  the parts by the tests above.
- Spectra and skewness not reported.

## Files (this directory)
lra.cpp (solver; `./lra run c set p kmax h m [tmax ngx]`, `manu a h m`, `visc`), runs.sh, out/*.log, reduction.md,
check_tensor.py, check_rate.py, check_rate2.py, check_march.py (uses lra_test.cpp, a sed copy of lra.cpp), check_c.py.
