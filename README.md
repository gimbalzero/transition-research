# hyptran

[![tests](https://github.com/gimbalzero/transition-research/actions/workflows/tests.yml/badge.svg)](https://github.com/gimbalzero/transition-research/actions/workflows/tests.yml)

Research code for predicting second-mode transition on hypersonic cones from a specified
freestream disturbance environment, without fitting an onset threshold to the case being
predicted. See `reports/Oblique noise receptivity plan.md` for the plan and evidence.

## Status (step 1: solver verification)

| Component | Check | Result |
|---|---|---|
| Gas model (N2, Keyes, Pr 0.71) | Unit Re of Schuabb et al. 2025 Table 1 (12.2e6/m) | within 1% |
| Taylor-Maccoll cone | Shock angle 10.27 deg and post-shock state (Table 1) | within 0.5% |
| Similarity boundary layer | eta_max convergence; adiabatic recovery factor ~ sqrt(Pr) | pass |
| Compressible LST (pressure formulation, symbolic operator) | NASA TP-2858 Table I (M = 1e-5) | matches to ~1e-9 |
| | NASA TP-2858 Table II (M = 4.5 oblique first mode) | omega_r to 7e-7, omega_i to 0.05% |
| Cone N-factors (parallel LST) | Schuabb Fig. 4, peak N at 300-500 kHz | 0.36-0.56 below DNS/PSE (Rn = 0.05 mm); see validation/ |
| Nonparallel cone mean flow (V from Mangler continuity, analytic x-derivatives) | FD derivatives; continuity residual; V -> -y/x outside the layer | pass |
| Linear PSE (symbolic operator, axisymmetric curvature, implicit Euler) | Metric terms vs Cartesian Navier-Stokes; parallel limit vs lst.py | exact to round-off; alpha within 1e-13 |
| | Step / grid / domain / start convergence of peak N (400 kHz) | grid, domain, V taper < 0.015; start converged to 0.005; dx first order, extrapolated (+-0.05) |
| Cone N-factors (linear PSE) | Schuabb Fig. 4, peak N within +-0.3 at 300-500 kHz | **fail, narrowly**: +0.25 to +0.37 (3 of 5 pass); peak x within 0.03 m |

Validation data (experiment and DNS values, each with its source, provenance label and units)
live in `data/`; see `data/README.md` and `hyptran.data`.

Run the tests with `.venv/bin/python -m pytest -q`, and the cone check with
`.venv/bin/python -u validation/schuabb_nfactor.py` (about 11 minutes; uses single-threaded BLAS).
The PSE comparison is `validation/schuabb_pse_nfactor.py` (about 13 minutes on 5 processes) and its
convergence study is `validation/schuabb_pse_convergence.py` (about 7 minutes).
