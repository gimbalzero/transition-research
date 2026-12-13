# Question 1: where the replacement rate comes from (INTERIM: LOOPD2 and LOOPD3 had not finished when this was written)

Line D (theory), owner sandbox, 2026-12-13. Screen-grade. Units `S = 1`. Freezes: `LOOPD2_FREEZE.md`,
`LOOPD3_FREEZE.md`. Statements marked [derived] follow from the model's equations; [numbers] come from committed logs.

## (a) When is the long-time state the maximum-growth one?
1. [derived] **Fixed rate: a dominant-eigenvalue statement holds.** With the hazard fixed, births all come from one
   isotropic distribution, so the death flux obeys a scalar renewal equation with a non-negative kernel
   `K(b) = <hazard x rapid-distortion energy x survival>`. Its long-time solution grows as `e^(lambda t)` with `lambda`
   the unique real root of `int K e^(-lambda b) db = 1`; every complex root has a smaller real part because `K >= 0`.
   The limiting state is the renewal formula of LOOP2/LOOP4. Condition: the root exists, i.e. the transform of `K`
   reaches 1 above its abscissa of convergence. Straight shear: always (rapid-distortion growth is algebraic).
2. [derived] **`lambda = 2 (-uv/q^2)`** in every growing state of the inviscid lumped model (energy equation; the
   replacement conserves energy). So "maximum growth" is "maximum shear-stress fraction". Consequences:
   the ceiling `-uv/q^2 <= 0.114` (uniform) and `0.127` (coupling) seen across LOOP2, 4, 5, 8 is this maximum, and no
   rule for choosing `s` can lift it; near the maximum the stress is insensitive to `s` while the normal stresses are not.
3. [derived] **An interior maximum exists whenever the linear flow has no exponential growth**: `lambda -> 0` as
   `s -> 0` (algebraic growth only) and as `s -> infinity` (`lambda ~ (4/15)/s`, from `G = 1 + (2/15) b^2`), and
   `lambda > 0` between. **Counter-example 1:** if the linear operator itself grows exponentially (destabilising
   curvature or rotation), `lambda(0) > 0` and the maximum can sit at `s -> 0`: the rule switches the nonlinear term
   off. That is LOOP6's failure, and it is generic, not an accident of that test.
4. [derived] **Selection needs three things that are not all true.** If each eddy lineage keeps its own `s` for ever
   and classes do not exchange energy, the class distribution after time `t` is `w0(s) e^(lambda(s) t)`, which
   narrows onto the maximum with standard deviation `(|lambda''| t)^(-1/2)`. [numbers] From the LOOP2 table
   (`lambda` = 0.2210, 0.2279, 0.2210 at `s` = 0.2, 0.32, 0.5) the bands at 0.2 and 0.5 lose a factor `e` only
   after `St` of about 145; the data have total shear 10 to 30. **Counter-example 2 (time):** in every data set used
   so far, competition has had time to change the mix by at most 20%. Maximum growth cannot be what sets `s` there.
   **Counter-example 3 (exchange):** in a size-carrying model the cascade moves energy from one class to the next
   (one way), so classes are not conserved; the state is the single Perron state of an irreducible operator and
   "the best band wins" is not a statement about it. **Counter-example 4 (coupling form):** the hazard depends on the
   stress of the whole population, so the long-time state is the rate no other class can invade,
   `s_E = argmax_s' lambda(s'|s_E)`, which need not equal LOOP4's maximum of `lambda(s|s)`. LOOPD2 computes `s_E`
   (not finished).
5. [numbers] **LOOP13's "0.45 emerged" is not support.** The rate at the energy peak scales as `1/I`; the scored
   model was the uniform form, whose maximum-growth value is 0.32, not 0.45; the 0.32 appeared only with `I = 1.679`,
   which Q2 shows is wrong. What survives: the rate at the peak is of order 0.3 to 0.6 by dimensional necessity.

**Bottom line for (a):** maximum growth is the long-time state only for conserved classes, no exponential linear
growth, and times of order 100/S or more. As used, it is a maximum-shear-stress rule that happens to sit in a flat
region; it is not derived.

## (b) Does `3 (n.R.n)/q^2` follow from the Navier-Stokes nonlinear term?
[derived] The Gaussian short-time curvature of the Lagrangian correlation of mode `k` (exact fourth-moment step, Q2)
and the LRA response equation share the decay tensor
`eta_il(k) = 2 int d^3q int ds' [k.Q(q).k] P_ib(k) p_b p_l/p^2`, `p = k - q`. So:
- the contraction `k.Q(q).k` (velocity of the other eddies along `k`) **is** what the equations give;
- but each straining mode `q` carries the weight `q^2 sin^2(k,q)/|k-q|^2`: zero for uniform sweeping (`q << k`) and
  for `q` parallel to `k`; with equal weights one would get `k^2 n.R.n`, which is LOOP4's guess;
- the rate is a tensor on the polarisation plane, and the equations say nothing about re-injection being isotropic;
- Eulerian DIA gives pure sweeping, a rate `k (n.R.n)^(1/2)` that transfers no energy; EDQNM damping is isotropic.
**Verdict: partly supported, not derived.** The factor that follows (with closure assumptions B1-B3 of the freeze) is
`f(n) = N^-1 int dOmega_m [n.Phi(m).n] w(n.m)`, `w = (pi/sqrt 3) sin(phi) cos((pi - 2 phi)/6)`.
[numbers, partial log of LOOPD3] In straight shear it selects `s = 0.45` and gives `-uv/q^2 = 0.127` at `s` = 0.4 and
0.5, indistinguishable from LOOP4 (0.127). A self-check of LOOPD3 failed (2.3% against 2%), so its frozen verdict is
FAIL; the S-bend comparison had not finished. The honest reading so far: the derived weight does not change the
straight-shear answer, so that flow cannot tell the guess from the derived factor.
