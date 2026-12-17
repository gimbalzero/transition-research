# Dedalus check of the 1-D wall-flow RANS solutions

`results.csv` holds independent spectral solutions of the fully developed channel, pipe, open-channel and Couette
equations solved by `src/turbmom/sa.py` (Spalart-Allmaras without ft2) and `src/turbmom/komega.py` (`model="2006"`,
Wilcox 2006 without the stress limiter). There is one row per benchmark row of `turbmom.data.load_all()` at its
Re_tau, plus the scorecard's `channel186` (Re_tau = 186.33725, `load_all(channel_re_from_grid=True)`): 24 rows,
each solved with both models. `validation/turbmom_dedalus_wall1d.py` compares our solvers with this file and writes
`validation/turbmom_dedalus_wall1d.log`.

## Software

- Dedalus 3.0.5 (conda-forge), Python 3.12. The environment is built by `tools/dedalus_env.sh`, which uses micromamba
  and `micromamba create -c conda-forge dedalus=3.0.5 python=3.12`. Dedalus is not in `requirements-turbmom.txt`; the
  project `.venv` never imports it.
- K. J. Burns, G. M. Vasil, J. S. Oishi, D. Lecoanet, B. P. Brown, "Dedalus: A flexible framework for numerical
  simulations with spectral methods", Phys. Rev. Research 2, 023068 (2020), doi:10.1103/PhysRevResearch.2.023068
  (open access).
- Generator: `tools/dedalus_wall1d.py`. Run it in the Dedalus environment on one thread:

      OMP_NUM_THREADS=1 taskset -c 0 <env>/bin/python tools/dedalus_wall1d.py     # about 2 h for all 48 solves

  The CSV is rewritten after every row; `--resume` keeps the rows already in it and seeds the continuation by re-solving
  the previous row of the same geometry. Rows of one geometry are solved in ascending Re_tau, each starting from the
  previous row's solution, rescaled. The converged answer does not depend on the start: a cold start and a continued
  start agree to 3e-12 (channel550, k-omega).

  The script imports nothing from `src/turbmom`. The equations and constants are written out again from the
  solvers' source, and the two environments communicate only through this CSV.

## Method

- **Equations.** The script solves the same continuous equations as the project solvers, in wall units on the half
  domain 0 <= y+ <= Re_tau with zero flux at y+ = Re_tau. That point is the channel symmetry plane, the free surface
  of the open channel, the pipe axis, or the Couette mid-plane.
  - Couette: on the half gap the velocity is antisymmetric, the turbulence fields are symmetric and the wall
    distance is d = y, so the half-gap problem is exactly the full-gap problem.
  - Open channel: identical to the channel, as in the project solvers.
  - Momentum: (1 + nu_t) dU/dy = tau(y), with tau = 1 - y/Re_tau (1 for Couette).
- **Discretisation.** Dedalus NLBVP: Newton-Kantorovich on the symbolic Frechet derivative, Chebyshev tau method with
  lifted tau terms.
  - Stacked Chebyshev elements [0, 1], [1, 4], [4, 16], ... are joined by continuity of value and first derivative.
  - Extra edges are placed at Re_tau (1 - 2^-k), and any element whose last three Chebyshev coefficients exceed 1e-11
    is bisected.
  - Each row is solved at N_lo = 32 and N_hi = 48 modes per element, on the same elements.
  - Newton uses pseudo-transient continuation and a line search; the pseudo-time term is set exactly to zero before
    convergence (full Newton step < 1e-11).
- **Wall singularities, treated analytically in the element [0, 1].**
  - S-A: nu~ = y m(y). The equation is regular-singular, and the bounded solution needs no wall condition.
  - k-omega: omega = (6/(beta y^2)) W(y) and k = y^n q(y), with n = (1 + sqrt(1 + 24 beta*/beta))/2 = 3.3066. The
    leading wall balance gives omega -> 6 nu/(beta y^2), Wilcox's wall value, which here is not imposed as a
    boundary value at a first grid point. The equations, written with E = y d/dy, are regular-singular with
    exponents (0, 7) for W and (0, 1 - 2n) for q. The polynomial solution has W(0) = 1, set by the equation, and k
    falls as y^n; no wall condition is imposed.
  - The project solvers instead impose omega = 6 nu/(beta y1^2) at the first grid point (Wilcox's standard
    practice). The difference from that is part of what is compared.
- **Pipe axis.** Every equation is multiplied by r = Re_tau - y (conservative form). At r = 0 it reduces to
  regularity, f' = 0, which is therefore natural: the last element carries no axis condition.
- **Switches.**
  - S-A, St = max(St, 0.3 S) and r = min(r, 10), solved exactly as in `sa.py`. The St clip acts only in a thin
    sliver at the centre where S -> 0 and fv2 < 0; column `sa_clip_from` gives where it starts.
  - k-omega cross diffusion max(k' omega', 0): its switch point (`y_switch`, where k' changes from + to -) is an
    element edge, found by a secant iteration. `none` means k' has no such change and the term is off everywhere
    (Couette).
  - The sign of k' omega' on each side is checked afterwards (`cd_sign_off` and `cd_sign_on`, both 0 when
    consistent).
- **Reading: Wilcox (2006) stress limiter.** nu_t = k/omega^ with omega^ = max(omega, C_lim S/sqrt(beta*)) and
  C_lim = 7/8. Column `limiter_ratio_max` is the maximum of C_lim S/(sqrt(beta*) omega) on the no-limiter solution.
  Where it is below 1, omega^ = omega everywhere, and the no-limiter solution also solves the limiter equations
  exactly (`lim_note = inactive`, with `Ub_lim` and `Uc_lim` equal to the no-limiter values).

## Outcome (this file)

- D1, Dedalus self-convergence: the largest |U(48)/U(32) - 1| is 2.7e-9 (S-A, channel186, where the St clip acts at
  the centre) and 1.6e-11 for k-omega.
- k-omega: the cross-diffusion switch lies at y+ = 29 (Re_tau 180) to 188 (pipe Re_tau 12055). It is off everywhere
  in all six Couette rows, where k rises to the mid-plane.
- Stress limiter: max C_lim S/(sqrt(beta*) omega) is 0.915 to 0.925 on every row. The limiter is therefore inactive,
  and C_f is unchanged on all 24 rows.
- Comparison with our solvers: `validation/turbmom_dedalus_wall1d.log`.

## Columns

| Column | Meaning |
|---|---|
| `row`, `geometry`, `Re_tau`, `model` | Benchmark row; `Re_tau` is the repr of the value used; model is `sa` or `komega2006` |
| `N_lo`, `N_hi`, `n_elements` | Modes per element at the two resolutions, and the number of elements |
| `Ub_lo`, `Ub_hi`, `Uc_lo`, `Uc_hi` | Bulk velocity (pipe: area average) and centre velocity, in wall units |
| `D1_rel` | \|U(N_hi)/U(N_lo) - 1\|, with U = U_b (U_c for Couette) |
| `tail_lo`, `tail_hi` | Largest last-3 Chebyshev coefficient tail over the elements |
| `y_switch`, `cd_sign_off`, `cd_sign_on` | k-omega cross-diffusion switch point and its sign checks |
| `sa_clip_from`, `sa_clip_margin` | S-A: start of the St clip (inf if none) and the minimum St/(0.3 S) below it |
| `limiter_ratio_max`, `Ub_lim`, `Uc_lim`, `lim_note` | Stress-limiter reading |
| `newton_iters`, `secs` | Newton iterations (all solves of the row) and the wall time in seconds |

Values are written with `repr`, so that no digits are lost.
