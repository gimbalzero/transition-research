# Our own simulation of homogeneous shear turbulence: code and validation

Code `src/turbmom/hst_dns.py`; tests `tests/test_turbmom_hst_dns.py`. No production run, no rotating statistics beyond
check 1, and no comparison with any model before the run plan is judged. Data from this code are named as ours.

## Method and why

Rogallo's sheared coordinates with remeshing, not Sekimoto et al.'s shear-periodic finite differences in y:
- every operator is diagonal in Fourier space, so the incompressibility projection and the **separate slow and rapid
  pressure solves are exact algebra**, and the rapid-distortion solution is reproduced mode by mode (check 1);
- it needs only `scipy.fft` (threaded); no y solver and no new package;
- its price: at each remeshing (every S t = Lx/Ly) the modes leaving the kept band are dropped. The solver books that
  loss per stress component, so the budgets still close and its size is a printed number.

Equations, frame and sign rules: the module's header. Pseudo-spectral u x omega, 2/3 rule, third-order Runge-Kutta, the
viscous term integrated exactly.

## Limits, written before any solver run

| check | quantity | limit |
|---|---|---|
| 1a rapid distortion, the solver against the independent theory on the same wavevectors (S t 0.5, 1, 2; Omega/S 0, 0.25, 0.5, -0.25) | every component of b and of rapid pressure-strain / k | 1e-6 |
| 1b the same against the continuum theory | b; rapid pressure-strain / k | 1e-3; 5e-3 (the lattice alone: up to 3.3e-4 and 2.2e-3, measured without the solver by `turbmom_hst_dns_rdt_theory.py`) |
| 1c nothing dropped at remeshing in these runs | dropped / k0 | 1e-12 |
| 2a the nonlinear term does no work (inviscid, no shear) | abs(sum N.u) / sum abs(N.u) | 1e-12 |
| 2b order in time of the field / of the energy error | three time steps | 3.0 +- 0.2 / at least 2.8 |
| 3 decaying isotropic turbulence, k_max eta >= 1.5 | energy balance k(0) - k(T) - int eps dt, over k(0) - k(T); largest abs(b) | 1e-3; 0.02 |
| 4a every stress budget at every sample (shear, with and without rotation, remeshing included) | residual over the largest of production and dissipation | 1e-10 |
| 4b every stress budget integrated in time | change of R_ij - int(terms) + dropped, over int abs(P_11) | 1e-3 |
| 5 one published stationary run (box A_xz 3, A_yz 2, Re_z 2000; database run 98), k_max eta >= 1.5, S t < 40 discarded, at least 400 shear times averaged | b11, b22, b33, b12, S k/eps, P/eps against the database record | within 2 sqrt(s_ours^2 + s_theirs^2); s_ours from blocks of 25 shear times; s_theirs = s_ours sqrt(T_ours / 450), 450 being that record's averaging time (the source gives no error) |

A missed limit is reported as missed; a limit is not changed after its run.
