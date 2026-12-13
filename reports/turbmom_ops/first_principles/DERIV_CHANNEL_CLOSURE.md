# Derivation (paper only): carrying the eddy-damped closure from uniform shear to the channel

Status: draft, part 1 of an end-to-end derivation. Owner rule (2026-12-13): no simulation runs until a pen-and-paper
derivation is complete end to end. This file is pen and paper only. Every step below is labelled **exact** (it follows
from the Navier-Stokes equations and the definitions) or **assumption** (it is a choice, and can be wrong). Details
marked "from memory, unverified" have not been checked against the source.

## 0. What would count as "end to end"

A chain from the incompressible Navier-Stokes equations and the no-slip walls to a number for the channel (for example
the log-law slope 1/kappa, or the friction factor at a given Reynolds number). Each link must be exact or a named
assumption with no constant fitted to the channel. One honest limit is stated now: a closure is an assumption by
definition. No derivation can prove on paper that a closure is right. It can only (a) show that every other step is
exact, (b) give a prediction before it is checked, and (c) show the closure is consistent with the exact limits that
are known.

## 1. Exact equations

Channel of half-height h. Mean flow U(y) in x; x and z are homogeneous; walls at y = 0 and y = 2h (y measured from the bottom wall; corrected 2026-12-13, outside review: with walls at y = +-h the right side would read -u_tau^2 y/h). Units are u_tau and h.

**E-a (mean balance, exact).** Averaging the x-momentum equation over x, z and t, then integrating once in y, gives

    nu U'(y) - <uv>(y) = u_tau^2 (1 - y/h).

**E-b (fluctuations without pressure, exact).** Fourier transform in x and z with wavenumber k = (kx, kz) and
|k|^2 = kx^2 + kz^2. Let Delta = D^2 - |k|^2, with D = d/dy. Write the wall-normal velocity as v and the wall-normal
vorticity as eta = i kz u - i kx w. Then

    d/dt (Delta v) = [ -i kx U Delta + i kx U'' + nu Delta^2 ] v + N_v,
    d/dt eta       = [ -i kx U + nu Delta ] eta - i kz U' v + N_eta,
    v = Dv = eta = 0 at y = 0, 2h.

Here N_v = -|k|^2 n_y - D(i kx n_x + i kz n_z) and N_eta = i kz n_x - i kx n_z. The forcing is
n_i = -d_j(u_i u_j - <u_i u_j>), the transform of the nonlinear term. The pressure has been removed exactly. Write the
state as psi_k(y) = (v, eta). The two lines then read d psi_k/dt = A_k psi_k + f_k. A_k is the Orr-Sommerfeld/Squire
operator, and it depends on U.

**E-c (structure of the forcing, exact).** f_k(y) = sum over p + q = k of B_kpq[psi_p(y), psi_q(y)]. B is bilinear and
contains derivatives in y up to second order. It is **local in y** in the (Delta v, eta) form: it couples the two modes at the same height. (Correction, outside review: written as d psi/dt = A psi + f, the v-part of f carries Delta^-1 and is therefore nonlocal in y through the Green function of Delta, i.e. the pressure.) The
velocities (u, w) are recovered from (v, eta) by an exact algebraic relation at each k.

**E-d (second moment, exact, unclosed).** Let C_k(y, y') = <psi_k(y) psi_k(y')^*>. Then

    dC_k/dt = A_k C_k + C_k A_k^dagger + T_k + T_k^dagger,
    T_k(y, y') = sum_{p+q=k} B_kpq acting on S_kpq(y, y; y'),
    S_kpq(y1, y2; y3) = <psi_p(y1) psi_q(y2) psi_k(y3)^*>    (the third cumulant).

The Reynolds shear stress <uv>(y) is an exact linear functional of the diagonal C_k(y, y). So E-a and E-d together form
one exact loop: U sets A_k, A_k evolves C_k, and C_k sets <uv> and hence U. The only unknown is S. In a statistically
steady channel, dC/dt = 0.

**E-e (third cumulant, exact, unclosed).** S obeys

    dS/dt = (A_p (x) 1 (x) 1 + 1 (x) A_q (x) 1 + 1 (x) 1 (x) A_k^*) S + Q[C, C] + K4.

Each A acts on its own height variable. Q[C, C] is a sum of products of two second moments (the quasi-normal part of
the fourth moment, after B is applied). K4 is the fourth cumulant.

**Exact limit.** Setting S = 0 except for its interactions with the mean flow gives the second-order cumulant
truncation, CE2. This is the statistical form of the restricted nonlinear (RNL) model. That model is on record at
kappa approx 0.77 against the measured 0.39-0.41 (RNL kappa from memory, unverified). Dropping S therefore fails, and
the triad transfer between eddy sizes is needed.

## 2. The closure (the assumptions)

- **C1, quasi-normality.** K4 = 0 in E-e. This is known to fail on its own: it gives negative energy spectra (Ogura
  1963, from memory, unverified). C2 is what repairs it.
- **C2, eddy damping.** K4 is replaced by -mu S. In homogeneous isotropic turbulence, mu is the sum of three rates
  eta(k) + eta(p) + eta(q), with eta(k) = nu k^2 + lambda (int_0^k p^2 E dp)^(1/2). lambda = 0.4918 is fixed by the
  Kolmogorov constant (fp28, PASS). **In the channel, C2 has no derivation.**
  - mu would have to be an operator in three height variables.
  - The spectrum E(k) is not defined at one height: it needs a choice of local wavenumber, and k_y does not exist near
    a wall.
  - The choice of mu's form is freedom that the data could tune, even if lambda stays fixed.
- **C3, Markovianisation.** S is replaced by its steady value under the current C. This means solving
  (A_p (+) A_q (+) A_k^* - mu) S = -Q[C, C] for each triad, a Sylvester-type equation in three height variables.

## 3. What the paper already shows (before any run)

1. **The exact part is complete and closed except for S** (E-a to E-e). This is solid and standard.
2. **The only defensible closure step that carries over is C1 + C3. C2 has to be invented for walls.** In uniform shear
   there is no height, so C2 is the homogeneous form and the constant comes from the Kolmogorov constant. That is the
   only reason the uniform-shear run had no free choice. In the channel there is a free choice: the form of mu(y1, y2,
   y3; k, p, q). That violates "no adjusting per case" unless the form follows from something exact. The candidate is
   the Lagrangian renormalised approximation (Kaneda 1981/1986; Ariki 2019 two-scale LRA, from memory, unverified). It
   derives the damping as a response function rather than choosing it. **The next paper step is whether the LRA
   response equation can be written in a channel without new choices.**
3. **Size.** Each triad needs S on three height variables: N_y^3 unknowns. With N_y = 64 and 32 x 32 wall-parallel
   modes there are about 10^6 triads x 2.6 x 10^5, about 3 x 10^11 unknowns. That is not computable as written. A
   reduction is needed, for example keeping only the r leading eigenmodes of each C_k, which gives r^3 per triad. That
   is a numerical approximation, and it is testable by convergence in r.
4. **The uniform-shear result does not transfer directly.** Uniform shear grows without end: P/eps is about 1.5-1.7,
   and the eddy size grows in time. The log layer is in balance (P/eps = 1, constant stress), with eddy size limited by
   the distance y to the wall. The wall-limited size enters only through the boundary conditions in E-b. kappa is
   therefore not a number the homogeneous calculation can give. It has to come from the inhomogeneous problem.
5. **A possible pen-and-paper route to kappa, not yet derived.** In the log layer, take nu -> 0 and constant stress
   u_tau^2. Then E-a to E-e under C1-C3 may be invariant under the scaling y -> c y, k -> k / c, U' -> U' / c. If so,
   U' = u_tau / (kappa y) follows exactly. kappa becomes the eigenvalue of a self-similar problem in one variable, a
   much smaller problem than the full channel. Whether the scaling holds depends on the form of C2 (section 2). This
   has to be shown, not assumed. A similar eigenvalue route for a different model (LOOP14) found no root, and that
   failure is on record.

## 4. Verdict so far, and the next paper steps

Not solved. The chain is exact up to the third cumulant. The step that carries the physics, C2 (how the triple
correlations lose memory next to a wall), has no derivation yet. Next, all on paper, in order:

- (i) LRA response function in a channel: can mu be derived with no new choice?
- (ii) If yes: check the log-layer scaling invariance of the closed system and write down the eigenvalue problem for
  kappa.
- (iii) Check the exact limits:
  - laminar (S = 0, A only);
  - CE2/RNL (mu -> infinity);
  - homogeneous shear far from walls (it must reduce to the fp29 equations);
  - the realizability of C (C must stay positive).
- (iv) Prior-art check of the inhomogeneous spectral closures (Bertoglio & Jeandel 1986 boundary layer; Laporta &
  Bertoglio 1995; Besnard, Harlow, Rauenzahn & Zemach 1996; the eddy-damped CE3 work of Marston and coworkers; all from
  memory, unverified).
- (v) Only then a frozen prediction, and a judge in DERIVATION mode.

If (i) fails, the route needs a new assumption at the wall, and it stops being a no-adjustment rule.

## 5. Can the damping be derived next to a wall rather than chosen? (part 2, pen and paper)

Owner rule refined (2026-12-13): algebra only. Machine checks of seconds to minutes are allowed.

**5.1 The choice-free option: Kraichnan's DIA.**
- The direct interaction approximation is defined for any system of the form d psi/dt = A psi + B[psi, psi] (E-b,
  E-c). It is the exact statistics of a "random coupling" version of that system. That makes it realizable (C stays
  positive), and it has no constant and no form to choose.
- It applies to the channel as written, with two-time C_k(y, y'; t, s) and a response function G_k(y, y'; t, s).
- So DIA is the one closure whose damping is derived next to a wall rather than chosen.

**5.2 DIA cannot give an exact log law (derived here; check fp32).**

- **The defect.** The DIA damping of an eddy of size 1/k is set by the velocity of all larger eddies that carry it
  along ("sweeping"): the rate is ~ k V, where V^2 is the variance of those larger eddies (Kraichnan 1964, from memory,
  unverified). The real distortion of the eddy is set by the strain of larger eddies, not by their velocity: a uniform
  translation does not distort an eddy.
- **The log layer.** Use attached eddies, E(k) = A u_tau^2 / k for 1/h < k < 1/y (Townsend; Perry & Chong), at height
  y. fp32 (exact, symbolic) gives:
  - V^2 = A u_tau^2 ln(h/y), which depends on the outer size h;
  - the strain of larger eddies, S^2 = A u_tau^2 (1/y^2 - 1/h^2) / 2, which tends to A u_tau^2 / (2 y^2) and is
    independent of h;
  - the ratio (DIA rate)/(strain rate) = sqrt(2) R sqrt(ln R) / sqrt(R^2 - 1), with R = h/y. This tends to
    sqrt(2 ln R).
- **The consequence.**
  - The overlap argument (assumption O: in the overlap layer, U' depends on u_tau and y only, Millikan 1938) gives
    U' = u_tau / (kappa y).
  - DIA's triad memory times at height y are shortened by sqrt(2 ln(h/y)). Its eddy transport, and so its "kappa",
    therefore drifts with ln(h/y), i.e. with Reynolds number.
  - Physically: DIA makes Townsend's inactive motions, the large wall-parallel eddies that sweep but do not strain,
    active.
  - **DIA therefore violates the log law in exactly the layer we need.** This follows from the scalings above; the size
    of the drift needs the full DIA.

**5.3 What removes the defect, and at what price.**
- **Strain-based damping.** A damping built on the strain of larger eddies, eta = lambda (int_0^k p^2 E dp)^(1/2)
  (EDQNM), is independent of h by fp32, so it is consistent with the log law. But it is a choice (section 2, C2).
  Near a wall it also needs a definition of E at one height (wall-parallel wavenumbers only). The isotropic value
  lambda = 0.4918 carries over only if that definition reduces exactly to the 3D one in the isotropic limit.
- **LRA.** Kaneda's Lagrangian renormalised approximation derives the damping in the frame moving with the fluid, so
  sweeping drops out by construction, with no constant (it gives K_o approx 1.72 itself). Whether it can be written
  for a bounded domain without new choices is the open step. The fluid-following description has to respect
  no-penetration at the wall, and Ariki's two-scale version assumes eddies much smaller than the distance over which
  the flow changes, which fails for attached eddies of size ~ y.

**5.4 Status.** The closure route reduces to one question: can the Lagrangian (sweeping-free) form of DIA be written
for a channel without a scale-separation assumption? If yes, the chain from Navier-Stokes to kappa has exactly one
closure step (the renormalised perturbation truncation), with no free constant or form. If no, the route needs a
chosen damping near the wall. A prior-art check is under way.

**5.5 The strain-based damping cannot be defined at one height without a new choice (check fp33, exact).**
- **The isotropic EDQNM damping** counts the strain of eddies larger than 1/k in 3D shells |p| < k. Next to a wall,
  only wall-parallel wavenumbers are defined at one height.
- **The natural local substitute** is the velocity-gradient variance of the field cut at k_h < K. It includes the
  wall-normal derivatives exactly, but keeps every wall-normal wavenumber.
- **In the isotropic k^(-5/3) range (fp33)**, the ratio of this substitute to the 3D-shell strain is
  sqrt(pi) Gamma(1/3) / Gamma(5/6) = 4.207 (exact). 76% of what it counts comes from eddies smaller than 1/K: thin in
  y, wide in x and z.
- **So the substitute is not scale-local.** It keeps the right power law, so in the inertial range lambda would need a
  fixed exact factor (4.207^(-1/2)). Outside a pure power law, and in the buffer layer, the error is a different
  function, not a constant.
- **Making it scale-local** needs a filter in y as well. Its shape, and how it is truncated at the wall, is a choice.
- This closes the EDQNM option: next to a wall the damping is a choice, and the only escape left is a damping derived
  in the fluid-following frame (LRA, 5.3).

## 6. After the prior-art check (PRIORART_channel_closure.md)

- **LRA for walls:** none exists. Ariki's version follows the mean flow only, and its channel use falls back on the
  modelled K and eps equations. The fluid-following route (5.3) would be new work. On paper it is a large step: the
  Lagrangian position function next to a no-slip wall, plus the renormalised expansion without homogeneity in y.
- **The new candidate is Kraichnan's test-field model (1972, JFM 56, 287), "inhomogeneous sheared turbulence with
  walls of arbitrary shape".**
  - Its damping is not chosen. It comes from the dynamics of an auxiliary "test field", and it is built to be free of
    the sweeping defect.
  - In isotropic turbulence its one constant is fixed in the way our lambda is fixed (by the Kolmogorov constant; from
    memory, unverified).
  - If its wall form needs no further choice, it answers 5.4 without an LRA derivation.
  - Only the abstract was read, and the paper is paywalled. Next: get it lawfully (it is on the Wanted list), and
    otherwise re-derive the test-field construction for the v-eta system of E-b on paper.
- **Nobody has solved a closed third cumulant in a channel for kappa.** The nearest is CE2/RNL at kappa 0.77, with the
  third cumulant set to zero. The ln(h/y) sweeping drift (5.2) was not found in print. Both are rated N2, from a
  shallow search.

## 7. What the open sources say about the test-field model (TFM)

The Kraichnan 1971 and 1972 papers are paywalled. These open sources describe them: Herring 1973 (NASA NTRS report,
pp. 52-53); Bowman's Princeton thesis (sections II-III and p. 123); Bowman & Krommes 1997 and Bowman, Krommes &
Ottaviani 1993 (author's site); Frederiksen & O'Kane 2018 (arXiv:1804.08894). Paraphrased; the downloads were kept
apart and only their text was read.

- **T1, the construction.** The test field is advected by the real velocity and split into a solenoidal and a
  compressive part. "In the nonlinearity, the cross terms coupling the compressive and solenoidal parts of the test
  field are then neglected" (Bowman). Then the result is matched to a Markovianised DIA. The modified couplings make
  "the small wavenumber contribution [to the damping] proportional to the mean-square shear, rather than the kinetic
  energy". This is the same physics found in 5.2 (fp32): strain, not sweeping. It is a construction, not a derivation:
  Bowman calls it "heuristic".
- **T2, one constant fixed in isotropic turbulence.** Herring: "a single adjustable parameter", the strength of the
  coupling between the test field and the real velocity. Fitted to the measured skewness at low Reynolds number, it
  gives a Kolmogorov constant of 1.8 at high Reynolds number. Frederiksen & O'Kane call the TFM "another one parameter
  Markovian closure". **Its status is therefore exactly that of our lambda.** (Bowman's realizable form writes a
  factor g = 2 as a component count. How that relates to Herring's parameter is not settled without the original.)
- **T3, the wall form.** Herring: "capable of treating nonisotropic and nonhomogeneous flows". Bowman:
  - Kraichnan 1972 extends the TFM to many fields "by transforming away from a diagonal representation". It
    "conserves multiple invariants only if the invariants commute".
  - The TFM is "not realizable in the presence of waves" (a non-Hermitian linear part). The channel's
    Orr-Sommerfeld/Squire operator A_k is non-normal, so the original TFM can produce negative energies there.
  - Bowman & Krommes give a realizable form (RTFM).
- **T4, consequence for 5.4.** A test-field closure of the channel is constructible, sweeping-free, and has one constant
  fixed in isotropic turbulence. It is not choice-free. On top of C1-C3, three things are chosen:
  - the test-field split (T1);
  - the boundary conditions of the compressive part at the wall: a Helmholtz split in a bounded domain is not unique
    without them, and whether Kraichnan 1972 fixes them is unknown without the paper;
  - the realizability repair (T3).

  These are three design choices, not fitted numbers. Next (algebra only): write the test-field split for the v-eta
  system of E-b and check whether the wall conditions on the compressive part are forced by no-penetration of the
  test field (no choice) or left free.
