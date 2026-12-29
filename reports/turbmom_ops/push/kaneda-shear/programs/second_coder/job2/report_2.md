# Second job: the form (A) and pairs (B), round decay (Birger)
Written 2026-12-29 23:36 UTC, before any comparison with the first code. I have been given no number of yours and looked for none.

## Errors on the page
None found. Before coding, (3) with (4) to (8) and B's Sigma were compared with an exact second-order perturbation of
Navier-Stokes (one background Fourier mode, finite q and nu, followed in particle labels): agreement to 9 digits at 5 points
(check_page2.py). This covers signs, argument order in c_q, and the B_w terms. It is a lowest-order test (bare g and C).
My first version of the test had two slips of its own (each pair counted twice; a forced, frozen background), fixed before the
agreement; neither was on the page. D_k was checked against the tensors and my own derivation, not by perturbation.

## Reduction
U(k) and g(k,t,s) scalar, phi = C's scalar; mu = cos(k,q), m = |k+q|, sum over q = int 2 pi q m/k dq dm.
c_q = P_q k times the time integral of phi_q. Each tensor is half its trace after P_k on both sides.
- h = sum k^2 q^2 (1-mu^2)^2/m^2 * int_s^t phi_q(t,r')
- S: s_A = (1-mu^2)/2 [2k^2 - k q mu - 2 k^2 q^2 (1-mu^2)/m^2], times int_s^t dr g_m(t,r) g_k(r,s) int_s^t phi_q(r,.)
- Z: z_A = k q mu (1-mu^2)/2, times int_s^t dr g_k(r,s) [int_s^r phi_q(t,.) - (q^2-k^2)/m^2 phi_q(t,r) int_r^t g_m(r1,r) dr1]
- dg/dt = -(nu k^2 + h) g + sum (B_m S + B_q Z)
- A exchange: dU/dt = -2 nu k^2 U + 2k^2 sum_(p+q=k) b int_0^t phi_q (phi_p g_k - g_p phi_k)[t,s],  b = (p/k)(xy+z^3), phi = gU
- B: same exchange with B's own phi = C. Sigma = sum sigma g_m phi_q, sigma = s_A + z_A (k^2-q^2)/m^2;
  D = sum_(p+q=k) d phi_p phi_q, d = k^2 (1-mu^2)(2k^2 - 5kq mu + q^2 + 2q^2 mu^2)/(2 p^2)
The scalar forms equal the full tensor contractions to 1e-14 at random vectors.

## Method (program two.cpp)
- k: nodal elements (Gauss nodes). Exchange: weak form antisymmetrised in k and p, L2-projected with weight k^2, so energy is
  conserved by construction. Response and C equations: collocation at the nodes, (q,m) integrals split at element edges.
- Time: two-time fields on spectral elements of the (t,s) triangle (Chebyshev-Lobatto), collapsed-square map on the diagonal
  blocks so that no interpolation crosses the kink at t = s. Picard iteration element by element, exponential weights for viscosity.
- All wave numbers of a triad are cut at kmax (also m in the response equation and h).
- Nodes k = 0..40 (base): elements [0,.75,1.5,2.25,3,4,5,6.5,8,10,12.5,15.5,19,23,28,34,40]; kmax 60 adds [50,60]; 90 adds [75,90].

## Finest and next coarser
- Finest: set 0, degree 6, kmax 60 (126 nodes), time element 0.1, time degree 6  (out/*_0_6_60_0.1_6_3.log)
- Next coarser (coarser in all three at once): degree 4, kmax 40 (80 nodes), time element 0.2, degree 6  (out/*_0_4_40_0.2_6_3.log)

## Numbers (finest run; change = relative change from the next coarser run)
u'^2 = <u_i u_i>/3; band = same quantity from 1.5 <= k <= 10; share = band/u'^2; two-time on the same one-component normalisation.
t = 0: u'^2 = 1.000000, band 0.962566, two-time 1.000000, <w.w> = 33.75.

### A, the form (viscous scattered part)
| t | <u'^2> | change | band 1.5-10 | change | share | <v'(t)u'(0)> | change | enstrophy <w.w> |
|---|---|---|---|---|---|---|---|---|
| 0.4 | 0.737133 | 0.0000% | 0.696841 | 0.0000% | 0.94534 | 0.643799 | 0.0000% | 33.4975 |
| 0.8 | 0.491925 | 0.0000% | 0.449778 | 0.0000% | 0.91432 | 0.305156 | 0.0000% | 25.9656 |
| 1.2 | 0.328253 | 0.0000% | 0.291144 | 0.0000% | 0.88695 | 0.152986 | 0.0000% | 15.5156 |
| 1.6 | 0.232001 | 0.0000% | 0.199159 | 0.0000% | 0.85844 | 0.088646 | 0.0000% | 9.1954 |

### Kaneda's step alone (B_w = 0)
| t | <u'^2> | change | band 1.5-10 | change | share | <v'(t)u'(0)> | change | enstrophy <w.w> |
|---|---|---|---|---|---|---|---|---|
| 0.4 | 0.736794 | 0.0000% | 0.696407 | 0.0000% | 0.94519 | 0.661333 | 0.0000% | 33.6823 |
| 0.8 | 0.488152 | 0.0000% | 0.445417 | 0.0000% | 0.91246 | 0.344399 | 0.0000% | 26.5272 |
| 1.2 | 0.320994 | 0.0000% | 0.283482 | 0.0000% | 0.88314 | 0.190153 | 0.0000% | 15.7744 |
| 1.6 | 0.223897 | 0.0000% | 0.190963 | 0.0000% | 0.85291 | 0.117590 | 0.0000% | 9.1836 |

### B, pairs
| t | <u'^2> | change | band 1.5-10 | change | share | <v'(t)u'(0)> | change | enstrophy <w.w> |
|---|---|---|---|---|---|---|---|---|
| 0.4 | 0.741386 | 0.0000% | 0.701920 | 0.0000% | 0.94677 | 0.603827 | 0.0000% | 31.7142 |
| 0.8 | 0.515974 | 0.0000% | 0.477014 | 0.0000% | 0.92449 | 0.297612 | 0.0000% | 23.7403 |
| 1.2 | 0.361608 | 0.0000% | 0.326303 | 0.0000% | 0.90237 | 0.164263 | 0.0000% | 15.3052 |
| 1.6 | 0.262985 | 0.0000% | 0.230942 | 0.0000% | 0.87816 | 0.103222 | 0.0000% | 9.8062 |

The wanted .05% is met everywhere, by orders of magnitude (the page's .02% too).

## All resolution changes (largest relative change over u'^2, band, two-time, enstrophy and four times)
| change from the base run | A | Kaneda alone | B |
|---|---|---|---|
| degree 6, kmax 40 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| 160 nodes (halved elements), degree 4 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| kmax 60 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| kmax 90 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| degree 6, kmax 60 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| time element 0.1 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| time element 0.4 | 5.0e-07 | 0.0e+00 | 8.4e-07 |
| time degree 8 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| more triad quadrature points | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| finest | 0.0e+00 | 0.0e+00 | 0.0e+00 |
0.0e+00 means identical in the 7 printed digits, i.e. below about 1e-6.

## Checks
- Energy sums: exchange sum / sum of magnitudes <= 6e-15; energy balance E(t) = E0 - 2 nu int <w.w> closes to 2e-08 (relative).
- All 33 runs converged (Picard change <= 1e-9, at most 34 iterations per element; this is the iteration change, not a separately
  evaluated residual). the smallest min U / max U is -3e-19, i.e. rounding in the far tail; no other negative U at the printed times.
- Kaneda's step alone agrees with my job-1 program (different time scheme and response treatment) on this start to all printed digits.
- brute.py: a literal transcription of the page on a uniform time grid (trapezoid, Richardson over 3 steps), its own k quadrature
  (kmax 22) and a pointwise, non-conservative exchange. It gives u'^2 A: .737133 .491925 .328252 .232001; B: .741386 .515974
  .361609 .262988; two-time A: .643799 .305157 .152987 .088647; B: .603827 .297611 .164260 .103220. Largest difference from
  the finest run is about 3e-5. It shares my scalar reduction, so it tests the program, not the algebra.
  (A first attempt with coarser steps failed: it diverged for B and mis-extrapolated A at t = 1.6; step 0.1 is too long for it.)

## Doubts and limits
- The perturbation test fixes (3) and Sigma only at lowest order; which quantities are dressed (g_m, C_q in (6), (7)) is as the page says.
- B's response is Eulerian and oscillates at high k (sweeping); resolution changes show no effect on these quantities.
- For A the two-time value is int g U(k,0) as the page says; it is not a C(t,0) computed by an equation of its own.
- Only the quantities asked for; no spectra. No data compared, no web search.
