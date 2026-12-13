# LOOPC1 freeze: replay of the LOOP12 pass and an independent implementation

Line C sandbox (blind battery), 2026-12-13. Screen-grade. NOT blind: the S-bend table, log and data were all read
before this file was written. This is a check of arithmetic, not of physics. Written and pushed before
`c1_particles.py` exists.

## Part A: clean-checkout replay (delegated)
A subagent with its own context clones the repository, reruns `fp16_sbend_predict.py` and `fp17_sbend_compare.py`
with the pinned interpreter and compares the regenerated `fp16_sbend_table.json` and both logs with the committed
ones. Its report is stored verbatim in `replay_report.md`.
Criterion A: the regenerated table equals the committed one to 1e-6 in every entry, and the `fp17` log reproduces
(verdict line and the four mean errors identical as printed).

## Part B: independent implementation by a different method
The committed solver (`fp15_curved_transient.Population`) is deterministic: a fixed grid of 17 x 34 directions, a
cohort of covariance matrices born every step, pruned by weight. The independent solver is a Monte Carlo particle
method written from the equations, sharing no code with `fp9`/`fp15`/`fp16`:

- A particle is one Fourier mode: wave vector `k` and velocity amplitude vector `u`, with `k.u = 0`.
- Between events it obeys the linearised inviscid equations in the frame rotating at `omega` (shear rate 1):
  `dk/dt = (0, -k_x, 0)`, `du/dt = -u_y e_x - 2 omega (z x u) + k [2 k_x u_y + 2 omega k.(z x u)]/k^2`
  (the last term is the pressure, fixed by `d(k.u)/dt = 0`). `k(t)` is advanced exactly, `u` by fourth-order
  Runge-Kutta.
- Events: each particle is replaced with probability `1 - exp(-h dt)`, `h = 3 s (n.R.n)/q^2`, `s = 0.45`,
  `n = k/|k|`, `R` the ensemble's own stress. A replaced particle keeps its energy `|u|^2`, takes a direction `k`
  uniform on the sphere and a velocity direction uniform on the circle normal to `k` (isotropic re-injection,
  energy conserved event by event). Events are applied as half step, motion, half step.
- Stresses are `sum u_i u_j` over the ensemble. Spin-up from an isotropic ensemble under straight shear for total
  shear 40, then the `HOM28A` curvature history exactly as in `LOOP12_FREEZE.md` (`G = 1.6`,
  `omega = -Sc/(1 - Sc)`, `d(beta) = G (1 - Sc) d(s/h)`, segments (0.85, 5.07, -0.05), (5.07, 9.30, +0.06),
  (9.30, 12.32, 0)).
- Numerics: 4 independent seeds of 400 000 particles each, step 0.025 in shear time; the reported value is the mean
  over seeds and its noise is the standard error over seeds. Convergence run: step 0.0125, same particle count.

Closure assumptions and constants are those of LOOP12 and are not re-derived here; none is added.

## Criterion B (all must hold)
1. Spin-up state within 2% of (0.511, 0.182, 0.306, 0.127) in each ratio.
2. At each of the 27 measured stations (`0.85 <= s/h <= 12.32`), the particle result and the committed `scored`
   table (interpolated in `s/h`) differ by at most 2% in `uu/q^2`, `vv/q^2`, `ww/q^2` and by at most 0.004 in
   `-uv/q^2` (3% of its straight-shear value), after allowing three standard errors of the Monte Carlo mean.
3. Halving the step changes the station values by less than 2% (same allowance).
4. Scored against `HOM28B.DAT` with the LOOP12 criterion, the particle table gives the same verdict as the committed
   one, with each of the four mean absolute errors within 1.5 points of the committed (3.0, 10.1, 3.0, 13.7)%.

Anything else is reported as a DISCREPANCY, with the stations at which it occurs. No committed file is changed.
