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
| Shock transmission (2-D and 3-D linear Rankine-Hugoniot) | O(eps^2) exact-jump residuals; weak-shock limit; Table 1 post-shock state | pass (`tests/test_shock_transmission.py`) |
| HLNS receptivity solver | Unforced growth vs PSE, 300 kHz | N within 0.01 (`tests/test_hlns.py`, `validation/hwt8_hlns_receptivity.py`) |
| Blunt-nose mean flow (NS, `nose_flow.py`) | Standoff (Billig), stagnation heat flux (Fay-Riddell), downstream similarity BL and Taylor-Maccoll p_w | Rn = 0.5 mm: all within targets; Rn = 0.05 mm: standoff 1.45x Billig, q 1.16x F-R (Re_Rn = 608, viscous shock layer); BL within 1%, p_w +2% |
| Curvilinear shock-fitted HLNS from the stagnation point (`hlns_curv.py`) | Quasi-steady limits: stagnation point 45.4, cone 1.954 (30 kHz) | 43.4 at s = 0.1 mm; cone 1.83-1.98 (`tests/test_hlns_curv.py`) |
| HLNS, planar slow wave | Schuabb Sec. 2.3 DNS wall amplitude, 300 kHz, Rn = 0.5 mm computed from the nose (`validation/nose_hlns.py dns`) | 0.38-0.59 of DNS with the Fourier amplitude convention, 0.76-1.18 with the peak convention (0.76-0.96 over 40-240 mm); independent of N and forcing cut (the sharp-tip model was 3.6-3.9x high) |
| HLNS, oblique waves (azimuthal modes, psi = 70 deg) | DNS-inferred tunnel-noise coefficient 0.32 (0.28-0.37) | converged from the nose, mode sums to 2e-4: C70 = 0.18 at the experimental Rn = 0.05 mm (RMS 0.07 of planar), 0.21 at Rn = 0.5 mm (0.29 of planar); about 0.55-0.65 of the DNS-inferred value, nothing fitted |
| Held-out HWT-8 onset (6 points) | Measured onset, Schuabb Fig. 15 | 0.30 stations RMS, bias +0.02, with receptivity computed from the experimental nose (Rn = 0.05 mm), nothing fitted to HWT-8 (0.50 with Rn = 0.5 mm); e^N at the DNS N 0.68, Pate correlation 0.53, planar receptivity 4.55 (`validation/hwt8_onset_prediction.py`) |

Validation data (experiment and DNS values, each with its source, provenance label and units)
live in `data/`; see `data/README.md` and `hyptran.data`.

Run the tests with `.venv/bin/python -m pytest -q`, and the cone check with
`.venv/bin/python -u validation/schuabb_nfactor.py` (about 11 minutes; uses single-threaded BLAS).

## Research agent setup

Claude Code and Codex can run the turbulent momentum workflow in the same repository.
Start with [AGENTS.md](AGENTS.md) and the [orchestration runbook](reports/turbmom_ops/orchestration.md).
Both runtimes share the research skills; each has its own parent orchestration skill.

To try it from a fresh checkout with subagents available:

> Load `turbmom-parent-orchestrate`. Delegate a read-only screen of a proposed rule to one agent,
> then have a second agent check the decisive test and data sources. Use the current restart notes.
> Return the recommendation and handoff fields. Leave the working tree unchanged.
