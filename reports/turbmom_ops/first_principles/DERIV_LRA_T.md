# Derivation (paper only): the displaced-particle closure for the channel log layer (LRA-T)

Owner sandbox, first_principles. Screen-grade. Written 2026-12-14. No solve has been run on it. The owner's rule
(2026-12-13): no long simulation until the paper is complete end to end; only checks of seconds to minutes.
Each label is one of:
- **EXACT**: follows from Navier-Stokes;
- **ASSUMPTION**: a closure step, in the ledger at the end;
- **CHECKED**: a machine identity with its log.

It replaces the outside derivation (GEMINI_REVIEW_1-5). That derivation has two errors in Sigma^(L) (fp41) and one
in T (fp40), and it carries a history source H that the LRA does not have.

## 1. Exact starting point
- [EXACT] Channel equations, mean balance and the exact second-moment loop: `DERIV_CHANNEL_CLOSURE.md` section 1
  (E-a to E-e). The only unknown is the third cumulant S.
- [EXACT] Lagrangian labels: a(x, t|s) is the position at time t of the particle that was at x at time s, moved by
  the total velocity U + u. Write v(x, t|s) = u(a(x, t|s), t). Since u = 0 at a wall, particles never cross the
  walls. So a maps the channel onto itself, and the map is volume preserving.
- [EXACT] Displacement relative to the mean flow, to first order in the fluctuation (`GEMINI_REVIEW_4`, (130); the
  first-order form is standard):
  `X_a(t|s) = int_s^t dr [delta_ac + delta_a1 delta_c2 U'(y) (t - r)] v_c(r|s)`.
  The shear weight is part of X. The outside (108)-(109) dropped it (fp41 note).
- [EXACT] Representatives, as in the LRA (YoshidaIshiharaKaneda2003 eqs 9-10; Kaneda1981):
  - Q(t|s) = P_s <v(t|s) u(s)^T>;
  - G(t|s) = P_s <delta v(t|s)> for a solenoidal disturbance delta u(s) that is statistically independent of u.
  - P_s is the Leray projector of the channel (no-penetration Neumann problem, fp37), acting on the labels.

## 2. What a disturbance does, exactly
A disturbance delta u(s) rides on the particles. Three linear forces act on it, each evaluated in the actual
(displaced) configuration:
- (i) the local shear force -U'(y) delta u_2 e_1, at the particle's height y + X_2;
- (ii) the rapid pressure, nonlocal through the Neumann Green function, with source 2U' d_1 delta u_2;
- (iii) the pressure that keeps the disturbance solenoidal while the carrying particles move (the constraint part of
  the slow pressure).

[EXACT] With the displacement fixed at zero (X = 0), (i)-(iii) are the exact rapid-distortion operator L^Lag in
labels.
- CHECKED, fp38: it reduces exactly to inviscid Orr-Sommerfeld/Squire.
- CHECKED, fp39 B3: it holds in the velocity basis.

With X != 0, each force is the same operator seen through the map a. For an operator R:

    R_X[f] = (R[f o a^-1]) o a.

The exact relabelled operators were evaluated for random displacement fields. This was done in homogeneous shear,
which is exact for the log-layer pieces built from U' alone.
- CHECKED, fp41 (1): first order in X for the rapid pressure (ii). After the label projection it is
  `2i U' X_b beta_b beta_1 P(K) beta / beta^2` (2.5e-8).
- CHECKED, fp42 (1): first order in X for the constraint (iii). After the label projection it is zero (6e-11).
- CHECKED, fp41 (2): second order, averaged, for (ii). It is
  `-2U' sum_alpha D_ab(alpha) K_a K_b [K_i K_1/K^2 - Q_i Q_1/Q^2]`, with Q = K - alpha (1e-6).
- CHECKED, fp42 (2): second order, averaged, for (iii). It is
  `-sum_alpha D_ab(alpha) K_a K_b P(K) Q Q^T P(K)/Q^2` (3.5e-9).
- [EXACT, Taylor] For (i), the averaged correction is `-(1/2) U''' D_22 delta u_2 e_1`. At first order it is
  `-U'' X_2 delta u_2 e_1`. It is zero in homogeneous shear; in the log layer U'' = -u_tau/(kappa y^2).

## 3. The closure
- **A1 [ASSUMPTION]: second-order cumulant truncation in the displacement, renormalised.** The displacement is
  treated as Gaussian and independent of the disturbance, with covariance D_ab(t|s) = <X_a(t|s) X_b(t|s)> built from
  Q. The mean of the disturbance's linear dynamics is kept to second order in X (van Kampen's time-ordered cumulant
  expansion), and bare propagators are replaced by G. This is the LRA truncation:
  - its constraint part (iii) is the LRA response operator itself (fp42 with d/dt D = 2 int_s^t Q ds' gives the c = 2
    form of lineD Q2);
  - its isotropic limit gives K_o = 1.72 (fpD1; fp36 gives 1.730 by an independent route).
- **A2 [ASSUMPTION, a consequence of A1 as in the LRA]: Lagrangian FDT,** `Q(t|s) = G(t|s) R(s)`, with
  R(s) = <u(s) u(s)^T>. Under A1, Q and G obey the same equation (YoshidaIshiharaKaneda2003 eq. 25). Hence **there is
  no history source H.**
- **Response equation (from A1):**

      d/dt G(t|s) = L^Lag(t|s) G
                    - Gamma^P(t|s) G                     (iii) constraint, second order; Gamma^P = d/dt of the fp42 term
                    + Gamma^R(t|s) G                     (ii)+(i) rapid pressure and local shear, second order (fp41 (2), U''' term)
                    + int_s^t dr M(t, r|s) G(r|s)       memory: <L1(t) G(t|r) L1(r)>, L1 = first-order (ii)+(i) kernel (fp41 (1), U'' term)
      G(s|s) = P_s.

  - In Gamma^R, D is the covariance at time t.
  - In Gamma^P, the time derivative of D enters, because the constraint acts at every instant on the configuration
    the particles have reached.
  - The memory term needs the two-time displacement covariance <X(t|s) X(r|s)^T>, built from Q by the same
    quadrature.
  - In homogeneous shear the memory term is O(U'^2). In the log layer it also contains U'' X_2 pieces.
- **One-time equation:** `d/dt R = L R + R L^dagger + T + T^dagger = 0`, where:
  - L is the Eulerian Orr-Sommerfeld/Squire operator (`DERIV_CHANNEL_CLOSURE.md` E-b);
  - T is the LRA triad transfer (YoshidaIshiharaKaneda2003 eqs 18-19), with Q(t|s') = G(t|s') R(s') inside it;
  - CHECKED, fp40: T is energy conserving in the walled domain, to 1e-12 (standard form, noise and damping both
    O(Q^2 G)).
- **Mean flow [EXACT]:** E-a, `nu U' - <uv> = u_tau^2 (1 - y/h)`.

## 4. The log layer
Inviscid overlap. Take U' = u_tau/(kappa y) and y << h.
- [EXACT given A3] The closure is invariant under y -> c y, k -> k/c. Write the fluctuations in units of
  u_tau/kappa.
- The production scales as alpha, the damping as alpha^(1/2) and the transfer as alpha^(3/2) (GEMINI_REVIEW_2,
  checked). So the amplitude is isolated, and `-<uv> / (y U')^2 = I` is a pure number of the closure.
- E-a then gives **kappa = sqrt(I)**. No constant is calibrated.
- The uu and ww spectra carry a k_h^-1 range, u'^2 ~ ln(h/y) (fp32). The stress and the damping integrals converge
  (`GEMINI_REVIEW_2`).
- **A3 [ASSUMPTION]: inviscid overlap.** Viscosity is dropped in the log layer. This fixes kappa, but not B, which
  needs the buffer layer and the sublayer.

## 5. Ledger
- **Exact:**
  - E-a to E-e;
  - the Lagrangian labels and the wall conditions;
  - the displacement (first order);
  - the relabelled operators and their first and second-order kernels (fp41, fp42);
  - L^Lag (fp38);
  - the energy conservation of T (fp40);
  - the scale invariance.
- **Assumptions:**
  - A1, second-order renormalised cumulant truncation (the LRA truncation);
  - A2, Lagrangian FDT (follows from A1);
  - A3, inviscid overlap.
- **Calibrated constants:** none.
- **What the published LRA lacks, and why it is kept here.** YoshidaIshiharaKaneda2003 carries the mean shear only
  through -P(k) S G at fixed label. That form is exact only to first order in S tau (at t = s). In the log layer,
  S tau ~ 1 at the energy-containing scales. So the exact L^Lag and the terms Gamma^R and M are needed. They follow
  from the same rule as the LRA damping (sections 2-3), not from a new assumption.

## 6. Prediction to freeze (before any solve)
- kappa = sqrt(I) from the stationary log-layer fixed point of section 3.
- Pass band: 0.37 <= kappa <= 0.42. This covers the measured spread across flows and fits: channel DNS about 0.38,
  boundary layer about 0.38-0.39, Superpipe 0.40-0.42. These values are from memory, unverified. The band is frozen
  here and is checked against cited sources before any solve.
- Falsified if: kappa lies outside the band; there is no realizable fixed point (R not positive semi-definite); or
  the fixed point is not unique.
- Convergence: two resolutions in xi and tau agreeing within 2%.
- The solver, its grids and this band are committed before it runs.

## 7. What is still open on paper
- (a) **Not yet coded as an operator:**
  - the memory term M, in its full log-layer form;
  - Gamma^P, Gamma^R and M on the Chebyshev wall grid. The fp41/fp42 quadrature (exact relabelling, second
    derivative in the amplitude) gives them directly as operators, without closed forms.
- (b) **Realizability:** R >= 0 at the fixed point is not proven.
- (c) **The size of the error from A1** at S tau ~ 1 is unknown. The LRA's own justification is short-time (exact
  Gaussian curvature, lineD Q2).
- (d) Existence and uniqueness of the fixed point need the solve.
