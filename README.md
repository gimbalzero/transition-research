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
| Linear PSE (nonparallel + curvature) | Parallel limit = LST; x-independent flow = LST | 1e-10 / 1e-8 |
| Cone N-factors (PSE) | Schuabb Fig. 4(b), growth between two points per curve (convention-free) | within 0.17 (mean +0.5%); peaks within ~0.01-0.03 m (`validation/schuabb_growth_compare.py`) |

Validation data (experiment and DNS values, each with its source, provenance label and units)
live in `data/`; see `data/README.md` and `hyptran.data`.

Run the tests with `.venv/bin/python -m pytest -q`, and the cone check with
`.venv/bin/python -u validation/schuabb_nfactor.py` (about 11 minutes; uses single-threaded BLAS).
