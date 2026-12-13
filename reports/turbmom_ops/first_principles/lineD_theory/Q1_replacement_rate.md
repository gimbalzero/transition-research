# Question 1: where the replacement rate comes from (final)

Line D (theory), owner sandbox, 2026-12-13. Screen-grade. Units `S = 1`. Freezes: `LOOPD2_FREEZE.md`,
`LOOPD3_FREEZE.md` (c764efd). Logs: `fpD2_invasion.log`, `fpD3_factor.log`.
Labels: **[proved]** follows from the model's equations with the conditions stated; **[argued]** a reasoned step with
a gap named; **[numbers]** read from a committed log; **[counter-example]** a case where the naive statement fails.

The model (LOOP2, LOOP4): exact inviscid Kelvin modes in homogeneous shear; a mode of wave-vector direction `n` is
replaced, at hazard `h(n)`, by a mode with isotropic statistics and the same energy. Uniform form: `h = s`.
Coupling form: `h = 3 s n.Rhat.n`, `Rhat = R/q^2` of the population.

## (a) Why maximum growth, and when is it the long-time state?

**A1 [proved] Fixed hazard: the long-time state is a renewal eigenstate.** All births come from one isotropic
distribution, so the rebirth operator has rank one and the death flux `D` obeys
`D(t) = D0(t) + int_0^t K(b) D(t - b) db`, `K(b) = <h G surv>(b) >= 0` (hazard x rapid-distortion energy gain x
survival, averaged over births). Conditions: `K` integrable with a Laplace transform `K^(z)` that reaches 1 for a real
`z = lambda` inside its strip of convergence, and `K` not lattice (true here: `K` is continuous). Then (Feller's
renewal theorem, exponential form) `D ~ C e^(lambda t)` with `lambda` the unique real root of `K^(lambda) = 1`; every
other root has `Re z < lambda`, because `|K^(z)| < K^(Re z)` for non-lattice `K >= 0`. This is the state LOOP2 and
LOOP4 compute. For the coupling form the hazard depends on the state, so A1 applies only at a fixed point of
`Rhat`; existence and uniqueness of that fixed point are **[argued]** (found numerically, not proved).

**A2 [proved] Growth rate = twice the shear-stress fraction.** Inviscid, energy-conserving replacement:
`d q^2/dt = -2 uv`, so in any state that grows as `e^(lambda t)` with fixed anisotropy, `lambda = 2 (-uv/q^2)`.
[numbers] LOOPD3 reproduces it on every row (e.g. `s = 0.45`: `-uv/q^2 = 0.127`, `lambda = 0.255`). Consequence:
"choose `s` by maximum growth" is "choose `s` to maximise the shear-stress fraction". The ceilings seen across the
loops, `max -uv/q^2` = 0.114 (uniform), 0.127 (coupling), are this maximum; **no rule for choosing `s` within these
families can give a larger shear-stress fraction.** Near the maximum `-uv/q^2` is flat in `s` while the normal
stresses are not, which is why the rule looked robust in `-uv` and not in `vv`.

**A3 [proved for the uniform form] An interior maximum exists when the linear flow does not grow exponentially.**
Uniform form: `K(b) = s e^(-s b) G(b)` with `G` the RDT energy gain from isotropy, `G(b) = 1 + (2/15) b^2 + O(b^3)`,
`G >= 1` and `G <= C (1 + b)^m` (algebraic growth in plane shear). (i) `int K db = s int e^(-sb) G db > 1`, so
`lambda(s) > 0` for every `s > 0`. (ii) `s -> 0`: if `lambda >= lambda0 > 0` along a sequence, then
`K^(lambda) <= s C m!/(s + lambda0)^(m+1) -> 0`, contradiction; so `lambda -> 0`. (iii) `s -> infinity`: expanding
`K^(lambda) = 1` gives `lambda = (4/15)/s + O(s^-2)`. `lambda` is continuous in `s`, positive, and tends to 0 at both
ends, so it has an interior maximum. For the coupling form, (ii) and (iii) carry over (`0 <= h <= 3 s`) but (i)
needs `int K db > 1` with a direction-dependent hazard: **[argued]**, confirmed numerically (LOOP4, LOOPD3).
Uniqueness of the maximum is not proved (numerically unimodal on every grid used).
**[counter-example 1] Exponential linear growth.** If the linear operator itself grows at rate `sigma > 0`
(destabilising curvature or rotation), `lambda(0) = sigma` and the maximum can sit at `s -> 0`; in the extreme
`G = e^(sigma b)` the root is `lambda = sigma` for every `s` and maximum growth selects nothing. LOOP6's failure is
this case: generic, not an accident of that test.

**A4 [proved, conditional] Selection by competition needs conserved classes, and time.** If every lineage keeps its
own `s'` for ever and classes do not exchange energy (uniform form), the class distribution after time `t` is
`w0(s') e^(lambda(s') t)`, which concentrates on `argmax lambda` with standard deviation `(|lambda''| t)^(-1/2)`
(Laplace). [numbers] From the LOOP2 table (0.2277, 0.2279, 0.2263 at 0.30, 0.32, 0.40) `lambda'' = -0.60` and the
time to narrow to 0.1 in `s` is `100/|lambda''| = 167/S`;
classes at 0.2 and 0.5 lose a factor `e` against 0.32 after about 145/S.
**[counter-example 2] Time.** The data sets used have total shear 10 to 30 (Rogers-Moin `St <= 16`,
Tavoularis-Corrsin about 12, S-bend 1.6 per unit `s/h`), so competition changes the class mix by at most a few tens
of per cent. Maximum growth cannot be what sets `s` in any of them.
**[counter-example 3] Exchange.** In a size-carrying model the cascade moves energy one way between classes; the
operator is irreducible, its long-time state is one Perron state, and "the best class wins" says nothing about it.
**[counter-example 4] Coupling.** In the coupling form the hazard of every class depends on the stress of the
whole population, so the long-time state with inherited classes is the rate no rare class can invade,
`s_E = argmax_{s'} lambda(s'|s_E)`, which need not be the maximum of the diagonal `lambda(s|s)` that LOOP4 uses
(they coincide only if `d lambda(s'|s)/ds = 0` at the point). LOOPD2 tests this: see below.

**A5 [numbers] LOOP13's "0.45 emerged" is not support.** The rate at the energy peak of the size-carrying model
scales as `1/I`; the scored model there was the uniform form, whose maximum-growth value is 0.32, and the 0.32 match
appeared only with `I = 1.679`, the value Q2 shows to be wrong (`I = 1.187`). What survives: a rate of order 0.3-0.6
at the energy-containing scale by dimensional necessity.

**A6 [numbers] LOOPD2 outcome (invasion test, coupling form): FAIL as frozen, on self-check C1; the statement itself
lands on the edge of its tolerance.**
- C1 (`lambda(s|s) = 2(-uv/q^2)` within 1% at every converged `s`): **FAIL**, largest difference 21%, at `s = 4.0`.
  It holds to 0.25% or better for `s <= 1` and degrades steadily above (0.4% at 1.25, 1.7% at 2, 7% at 3). The exact
  identity A2 is violated by the computation at large `s`; the likely cause (not tested) is that 1500 steps
  under-resolve lifetimes of order `1/(3 s n.Rhat.n)`. C2 PASS (`s* = 0.45`, `lambda = 0.2531`), C3 PASS (0.4991 vs
  0.4986), `b(s)` crosses the diagonal exactly once.
- **`s_E = 0.499`**, against the diagonal maximum 0.45: `|s_E - 0.45| = 0.049`, inside the frozen 0.05 by 0.001.
  So the uninvadable rate and LOOP4's maximum-growth rate differ by 11%; whether that counts as "the same" was set by
  the frozen tolerance (one grid step), and it is met only marginally. Counter-example 4 is real but small here:
  `d lambda(s'|s)/ds` is not zero at the maximum, and the long-time state of the coupling form is not exactly
  LOOP4's rule.
- State at `s_E`: 0.497, 0.194, 0.309, 0.126; Rogers-Moin -10, +22, +10, -19% (pass, 25%); Tavoularis-Corrsin -6,
  +3, +8, -8% (pass, 15%). Nearly the LOOP4 state: the stresses cannot tell the two rules apart.
- Selection times to a spread of 0.1 in `s`: uniform 167/S, coupling diagonal 163/S, invader at `s_E` 340/S. All an
  order of magnitude beyond the 10-30 of the data (counter-example 2 stands, more strongly for the coupling form).


**Bottom line (a).** Maximum growth is a long-time state only for (i) conserved classes, (ii) a linear operator
without exponential growth, (iii) times of order `100/S` or more, and, in the coupling form, (iv) only if it is
uninvadable. Within the model it is exactly a maximum-shear-stress rule. It is not derived from the equations of
motion, and the experiments it is compared with are too short for it to operate.

## (b) Does the direction factor `3 n.R.n/q^2` follow from the nonlinear term?

**B1 [proved, at the stated order] The tensor.** The Gaussian short-time curvature of the Lagrangian correlation of
mode `k` (Q2 step 4, exact Gaussian fourth moment) and the LRA response equation share the decay tensor
`eta_il(k) = 2 int d^3q int ds' [k.Q(q).k] P_ib(k) p_b p_l/p^2`, `p = k - q`. So the other eddies enter through
`k.Q(q).k`, the spectrum of their velocity along `k`: this contraction is what the equations give. The weight of
each straining mode is `q^2 sin^2(k,q)/|k - q|^2` (zero for `q << k`: no sweeping in the Lagrangian frame; zero for
`q` parallel to `k`), and the rate is a tensor on the polarisation plane. Only with equal weights would one get
`k^2 n.R.n`, LOOP4's form. **[argued]** Eulerian DIA instead gives pure sweeping, a rate `k (n.R.n)^(1/2)` that
transfers no energy; EDQNM uses an isotropic damping. So `3 n.R.n/q^2` is the LRA contraction with its geometric
weight dropped, not the rate of any of these closures.

**B2 Turning B1 into a factor requires three closure assumptions** (LOOPD3: same radial spectrum and inertial-range
time for every straining direction; polarisation-averaged scalar rate; isotropic energy-conserving re-injection):
`f(n) = N^-1 int dOmega_m [n.Phi(m).n] w(n.m)`, `w(mu) = (pi/sqrt 3) sin(phi) cos((pi - 2 phi)/6)`, `mu = cos phi`.
The closed form of the size integral is checked to 5.5e-12 (K1).

**B3 [numbers] LOOPD3 outcome: FAIL as frozen; the derived factor and the guessed one are not separated.**
- Self-checks: K1 PASS, K2 PASS (4.3e-3), **K3 FAIL** (machinery with `w = const` reproduces LOOP4 to 2.3%,
  limit 2%), **K4 FAIL** (half step 0.8%, but 24 against 16 bins 2.4% and straight state 12 x 24 against 17 x 34
  2.7%). The FAIL is therefore a resolution failure of the binned machinery, not a physics failure.
- Straight shear: the derived factor selects `s_D = 0.45` (0.46 with the `1 - mu^2` variant), the same value as
  LOOP4; state 0.521, 0.178, 0.301, 0.127; within 25% of Rogers-Moin (-6, +11, +7, -19%) and 15% of
  Tavoularis-Corrsin (-1, -5, +5, -6%).
- S-bend (27 stations): mean absolute errors 5.5, 13.1, 2.5, 13.0% for `uu, vv, ww, -uv` (limit 15%: all pass);
  bend changes of `-uv/q^2` +0.035 (measured +0.043) and -0.073 (measured -0.074): pass. LOOP12's factor: 3.0, 10.1,
  3.0, 13.7%. The same machinery with `w = const`: 3.8, 11.2, 2.7, 14.0%. The derived weight is worse on `uu`, `vv`,
  better on `ww`, `-uv`, by amounts of the order of the discretisation error. Uniform rate: 4.8, 22.6, 7.7, 22.3%.
- What it says: the geometric weight the LRA puts on the straining modes changes nothing that these two flows can
  detect. Any form `int [n.Phi(m).n] w(n.m)` with a smooth positive `w` does about as well; the evidence is for the
  contraction `n.R.n`-like dependence (uniform rate is clearly worse in `vv` and `-uv`), not for the weight.

**Bottom line (b).** Partly supported: the contraction with the other eddies' velocity along `k` is in the
equations; the equal weighting, the scalar rate and isotropic re-injection are not; the constant `s` is not derived.
The derived weight does not do better than the guessed one on the S-bend.

## Assumptions that broke
- LOOP11 step 2 ("competition between sizes produces maximum growth"): fails on time scale (A4) and on class
  conservation (counter-example 3).
- LOOPD3 K3/K4: the binned direction grid (12 x 24; 16 bins) is not within 2% of the renewal solution; convergence
  of the binned hazard is about 2.5%, so differences between weights smaller than that cannot be resolved.
