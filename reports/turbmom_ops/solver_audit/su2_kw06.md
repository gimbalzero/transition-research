# Wilcox (2006) k-ω in SU2 8.5.0 (patch 0002, `KIND_TURB_MODEL= KW2006`)

Helper session, branch `claude/su2-komega2006`, 2026-12-19. Owner-approved goal (2026-12-19): SU2 is the solver of
record but has no Wilcox k-ω 2006 (only Menter SST). The k-ω reference column needs it to be scored in SU2.

**Verdict: K1-K4 all PASS.**
- **Defaults unchanged.** S-A and SST are byte-identical to the 0001-only build: restart, history and surface files
  on the 137x97 plate after 1000 iterations, serial.
- **TMR agreement.** On the TMR 2-D ZPG plate, KW2006 (klim, m form) agrees with TMR's Wilcox2006-klim-m results on
  the two finest grids:
  - C_f(0.97): +0.07 % against CFL3D and -0.03 % against FUN3D on 545x385; +0.15 % and +0.03 % on 273x193.
  - C_D: -0.45 % and -0.20 % on 545x385; -0.59 % and -0.05 % on 273x193.
  - The two grids differ by 0.20 % (C_f) and 0.38 % (C_D).
- **In-house agreement.** Against our in-house k-ω 2006 march, C_f(Re_θ) agrees within 0.13-0.72 % on 545x385 over
  Re_θ 3969-14000, and within 0.33-1.00 % on 273x193.

Reproduce: `validation/turbmom_su2_kw06_tmr.py` (log `validation/turbmom_su2_kw06_tmr.log`). It reads only committed
files (`su2_kw06/`, `su2_tmr_runs/kw06_*`, `data/tmr_flatplate/*_w06.dat`, the in-house V10 json), so CI replays it
without SU2.

## The patch (`tools/su2_patches/0002-wilcox2006-komega.patch`, applied after 0001)

Model: Wilcox, *Turbulence Modeling for CFD*, 3rd ed. (2006), as written on the NASA TMR page `wilcox.html`
("Wilcox2006"); papers.md `WilcoxTMCFD`, `Wilcox2008`, `TMRwilcox`. The book itself was not read: the equations and
constants are TMR's.

- μ_t = ρk/ω̂, ω̂ = max(ω, C_lim √(2 S̄:S̄/β*)), C_lim = 7/8, S̄ the deviatoric strain rate.
- k: P − β* ρωk + ∇·[(μ + σ* ρk/ω)∇k]. ω: γ(ω/k)P − βρω² + ∇·[(μ + σ ρk/ω)∇ω] + σ_d (ρ/ω) ∇k·∇ω, with σ_d = 1/8 where
  ∇k·∇ω > 0 and 0 elsewhere. The diffusion uses k/ω, not the limited μ_t (TMR).
- γ = 13/25, β = β₀ f_β with β₀ = 0.0708 and Pope's f_β = (1 + 85χ)/(1 + 100χ), χ = |Ω_ij Ω_jk Ŝ_ki|/(β*ω)³ (χ = 0 in
  2-D), β* = 0.09, σ = 1/2, σ* = 3/5.
- "m" form (TMR's naming): P = μ_t S² with S = √(2S:S), and the 2/3 ρk terms are not in the stress or the energy.
  SU2 adds ρk to the stress only for `TURB_MODEL::SST`, so KW2006 is the m form by construction.
- `KW2006_KLIM= YES` (default `NO`): the k production is min(P, 20 β* ρωk), TMR's "klim" (not part of the official
  model). TMR's flat-plate references are Wilcox2006-klim-m, so the plate runs use `YES`.
- Smooth wall: k = 0, ω = 60ν/(β₀ d₁²) (SU2's Menter wall value, with β₀ in place of SST's β₁ = 0.075).
- Free stream: SU2's `FREESTREAM_TURBULENCEINTENSITY` and `FREESTREAM_TURB2LAMVISCRATIO`, as for SST.
- Rejected configurations: `SST_OPTIONS` with KW2006, any transition model, `AXISYMMETRIC` (config error).

Implementation: KW2006 is in `TURB_FAMILY::KW` and reuses `CTurbSSTSolver`, `CTurbSSTVariable` and the SST convection
(unknowns, restart and output layout, boundary conditions, wall treatment). The model lives in:
- the constructor's constant block;
- an early-return `Postprocessing_KW2006` (eddy viscosity, F1 = 1, F2 = 0);
- `CAvgGrad_TurbKW2006` and `CSourcePieceWise_TurbKW2006`, in a new header `turb_kw2006.hpp` included only by
  `CDriver.cpp`.

The SST numerics headers and SST functions are not edited.

**A first version failed the identity check, and why.** Version 1 put `if (kw06)` branches inside the SST functions
(source, diffusion, μ_t loop, blending functions). S-A stayed byte-identical, but SST did not: the restart differed by
up to 3e-6 absolute (last bits) on the 137x97 plate after 1000 iterations (`su2_kw06/identity_v1.csv`). SU2 builds
with `-ffast-math`, so a branch inside a hot loop changes code generation. Version 2 moved every KW2006 line out of
the SST functions.

Build: `CPU_ARCH=haswell tools/su2_build_source.sh /opt/su2b patched` (patches 0001 + 0002, serial, gcc 13.3). The
sha256 values of both patches are in `su2_kw06/identity_build_info_new.txt`.

## Checks (criteria K1-K4 frozen in the validation script, commit 904f023, before the official-build runs)

Seen before the freeze: development-build runs of version 1 on grids 35, 69 and 137.

| item | what | result |
|---|---|---|
| K1 | S-A (TMR SA, SU2 default) and SST (TMR SST-Vm, SU2 default), 137x97, 1000 iterations, serial: `restart.dat`, `history.csv` and `surface_flow.csv` byte-equal between the 0001 build and the 0001+0002 build | **PASS**: 12 of 12 files identical |
| K2 | every KW2006 grid converged (rms[ρ] down 10 orders, or C_f(0.97) change < 1e-7 per 1000 iterations) | **PASS**: all 5 grids (35-137 by 10 orders; 273 and 545 by the C_f criterion, rms[ρ] down 9.7 orders from the uniform-start peak) |
| K3 | C_f(0.97) and C_D on 545x385 and 273x193 within 2 % of CFL3D and of FUN3D on the same grid; the two SU2 grids within 2 % of each other | **PASS**: largest gap 0.59 % (C_D, 273, CFL3D) |
| K4 | C_f at Re_θ 3969, 4061, 6000, 10000, 14000 on both grids within 2 % of the in-house k-ω 2006 march (`sigma.march`, V10 step R4); the two grids within 2 % of each other | **PASS**: largest gap 1.00 % (273, Re_θ 3969); 545 within 0.72 % |

### TMR C_f(x = 0.970084) and C_D (serial runs, official build)
| grid | iterations | C_f(0.97) | vs CFL3D | vs FUN3D | C_D | vs CFL3D | vs FUN3D |
|---|---|---|---|---|---|---|---|
| 35x25 | 1000 | 2.69903e-3 | +5.34 % | +5.12 % | 2.82462e-3 | +3.36 % | +7.45 % |
| 69x49 | 1000 | 2.68837e-3 | +1.40 % | +0.70 % | 2.83297e-3 | +0.15 % | +1.76 % |
| 137x97 | 2000 | 2.70147e-3 | +0.37 % | +0.27 % | 2.86013e-3 | -0.45 % | +0.58 % |
| 273x193 | 3000 | 2.71149e-3 | +0.15 % | +0.03 % | 2.87900e-3 | -0.59 % | -0.05 % |
| 545x385 | 3000 (from 273) | 2.71702e-3 | +0.07 % | -0.03 % | 2.88992e-3 | -0.45 % | -0.20 % |

The SA/SST audit's stricter reading, for comparison: the extrapolation from the three finest grids gives C_f 2.72380e-3
(p = 0.86), +0.07 % against CFL3D's extrapolated 2.72186e-3. It gives C_D 2.90495e-3 (p = 0.79), -0.04 % against
2.90611e-3. Both are within that audit's 0.1 % limit, which SST did not meet there. The coarse grids (35, 69) sit high,
as SU2's SST did; this is the node-centred code against the cell-centred CFL3D.

Other readings on 545x385:
- C_f(x) against CFL3D for 0.1 ≤ x ≤ 1.9: mean +0.22 %, max 0.52 %. Against FUN3D: mean -0.06 %, max 0.21 %.
- Peak μ_t/μ_∞ at x = 0.97: +0.27 % against CFL3D, +0.11 % against FUN3D.
- u⁺ at y⁺ = 30, 100 and 1000: within 0.05 % of CFL3D.

### C_f(Re_θ): SU2 against the in-house k-ω 2006 march
Re_θ from SU2's restart is the compressible momentum thickness to y = 0.15 (`tools/su2_tmr_bl.py`). The in-house
march (`sigma.march(closure="komega")`, V10, step R4) starts from the DNS inflow at Re_θ 677; SU2 starts at a sharp
leading edge.

| Re_θ | in-house | SU2 545 | diff | SU2 273 | diff | TMR CFL3D (validation curve) | SU2 545 vs CFL3D |
|---|---|---|---|---|---|---|---|
| 3969 | 3.12284e-3 | 3.10046e-3 | -0.72 % | 3.09151e-3 | -1.00 % | 3.10134e-3 | -0.03 % |
| 4061 | 3.10826e-3 | 3.08647e-3 | -0.70 % | 3.07761e-3 | -0.99 % | 3.08732e-3 | -0.03 % |
| 6000 | 2.87456e-3 | 2.86160e-3 | -0.45 % | 2.85431e-3 | -0.70 % | 2.86181e-3 | -0.01 % |
| 10000 | 2.60971e-3 | 2.60355e-3 | -0.24 % | 2.59817e-3 | -0.44 % | 2.60333e-3 | +0.01 % |
| 14000 | 2.45739e-3 | 2.45425e-3 | -0.13 % | 2.44931e-3 | -0.33 % | 2.45576e-3 | -0.06 % |

SU2 reproduces TMR's CFL3D curve to 0.06 %. The in-house march is +0.1 to +0.7 % above both, as V10 already found
(+0.1 to +0.7 % against CFL3D). The gap shrinks with Re_θ, which is consistent with the march's DNS-inflow history.

### Readings added after the runs (no criterion was frozen for them)

- **R11, 3-D.** The 69x49 plate extruded to 3 z planes with symmetry sides (`tools/su2_tmr_3d.py`) reproduces the
  2-D run. For KW2006, C_f(0.97) agrees to 2e-10 relative on every plane and C_D to 4e-10. SST gives the same.
  Pope's f_β is evaluated in this run, but χ ≈ 0 there. A flow with vortex stretching has not been run.
- **INC_RANS.** Incompressible (`tools/su2_tmr_inc.py`, constant ρ and μ of the M 0.2 free stream), 69x49: KW2006
  converges 9.4 orders. C_f(0.97) is +1.02 % against the compressible run, against +1.14 % for SST: the same
  compressibility/inflow shift for both models. This shows the model runs on the incompressible path the benchmark
  rows will use. It does not verify that path against a reference.

## What is not shown

- MPI. Every run here is serial; the patch adds no communication. SST's MPI path is SU2's own.
- The 2/3 ρk ("s"/"e" forms) and the official model without klim on a reference case. The plate used klim; klim is
  inactive in an equilibrium layer, but no run here shows it.
- Wall functions, rough walls, transition models, the adjoint: not tested. Transition and axisymmetric are refused
  by the config.
- f_β on a 3-D flow (round jet): the code path runs (3-D plate), but χ ≈ 0 there.
- The channel against the in-house 1-D `komega.solve` was not run: the plate comparison (K4) was the cheaper of the
  two the task allowed. Note that `komega.solve` has no stress limiter (solver audit, 2026-12-17).

## Run report
Times from `date -u` and commit times, 2026-12-19:
- 03:21-03:50: orientation, SU2 source study and patch version 1.
- 03:50-04:00: identity check found SST changed.
- 04:00-04:15: version 2 and rebuild.
- 04:15-08:01: runs.
- Active work about 2 h. The rest was waiting on the 545x385 run.

Compute (serial, 4-core container):
- 545x385: 11712 s for 3000 iterations from the 273 solution.
- 273x193: 2485 s.
- 137x97 and smaller: 5 min.
- Identity check: 8 runs of about 2-4 min, 3 at a time.
- Two official builds of about 5 min each.

Hiccups:
1. Version 1 changed SST's last bits. Cost about 25 min (rebuild, and a 273 run restarted). Prevention: put new
   model code in its own functions and headers from the start; never branch inside an SST/S-A function under
   `-ffast-math`.
2. The restart-ordering check used a 1e-12 tolerance against grid files carrying about 2e-12. Cost 3 min.
3. INC surface output needs `WRT_RESTART_COMPACT= NO` to carry C_f. Cost 5 min.
4. `pytest -n` needs xdist, which is not installed. Two claim tests fail in a shallow clone; `git fetch
   --unshallow` fixes them. Cost 5 min.

Speed-up for next time: a patched build with MPI (4 ranks) would cut the 545 run from 3.3 h to about 1 h. The serial
build was used so that the identity check and the runs share one binary.
