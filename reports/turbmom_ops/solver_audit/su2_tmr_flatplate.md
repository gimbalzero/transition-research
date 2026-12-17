# SU2 8.5.0 on the NASA TMR 2-D zero-pressure-gradient flat plate (plan step 1)

Helper session, branch `claude/su2-tmr-verification`, 2026-12-17. Owner decision of 2026-12-17: SU2 becomes the
project's reference RANS code once it reproduces the TMR flat-plate verification case with S-A and SST. Criteria V1-V3
were fixed by the coordinator before any run and are not loosened here.

**Verdict: V1 PASS and V2 PASS for both models. V3 FAIL for both models.** The finest-grid values pass for every
quantity. The extrapolated comparison passes only for SA C_f(0.97). It fails for SA C_D (SU2's drag has no asymptotic
order on these grids), for SST C_f (+0.117 %, limit 0.1 %) and for SST C_D (+0.152 %).
On the finest grid every SU2 value lies within the CFL3D-FUN3D difference or within 0.5 % of CFL3D.

Reproduce: `validation/turbmom_su2_tmr_flatplate.py` (log `validation/turbmom_su2_tmr_flatplate.log`) reads only the
committed summaries in `su2_tmr_runs/` and the TMR files in `data/tmr_flatplate/`.

## What was run
- **Environment.** `tools/su2_env.sh DIR` creates SU2 8.5.0 (conda-forge, Python 3.11, OpenMPI 5.0.11) with
  micromamba. It is idempotent. This container has 4 CPUs, and every run used 4 MPI ranks.
- **Grids.** The five TMR nested grids, 35x25 to 545x385, from `flatplategrids-grids.zip` (NASA). They are converted
  by `tools/su2_plot3d_mesh.py` (numpy, run with `-I`). The markers follow the TMR boundary-condition sketch and the
  `.nmf` files:
  - symmetry for x < 0;
  - adiabatic no-slip `wall` for 0 <= x <= 2 (449 nodes on 545x385, as TMR states);
  - `inlet` with Pt/p = 1.02828 and Tt/T = 1.008;
  - `outlet` with p/p_ref = 1;
  - Riemann `farfield` at y = 1.

  The converter checks that a node sits at x = 0 exactly. x = 0.970084071 is a node on every grid, so SU2
  (node-centred) reads C_f there without interpolation. SHA-256 of the `.p2dfmt` files:
  - 545x385: `3aee0ccb…141d7b`
  - 273x193: `89f23a19…8c6d`
  - 137x97: `55ae965f…ac44`
  - 69x49: `18c1d1c8…b7ee52ba223`
  - 35x25: `41c409f4…00b0`
- **Conditions.** M 0.2, Re 5e6 per unit length, T = 540 R = 300 K, compressible RANS. Sutherland viscosity (SU2
  defaults), Pr 0.72, Pr_t 0.9. The freestream pressure is 114455 Pa, computed from Re; SU2's printout and SU2's own
  V&V configuration give the same value. C_D uses reference length 2.
- **Models.** The SU2 options that match TMR's equations:
  - **SA.** TMR's "version SA" (`spalart.html#sa`, with f_t2, c_t3 = 1.2, c_t4 = 0.5) is what CFL3D and FUN3D ran for
    the references.
    - SU2: `KIND_TURB_MODEL= SA`, `SA_OPTIONS= WITHFT2`. SU2's default SA has no f_t2: it is TMR's SA-noft2
      (`config_template.cfg`: "NEGATIVE, EDWARDS, WITHFT2, …"; `turb_sources.hpp`: production `(1 - ft2) cb1 S~ nu~`).
    - Freestream ν~/ν = 3 (TMR).
    - **Deviation from the task text.** The task said "S-A exactly as TMR specifies (no ft2)", but TMR's reference
      runs include f_t2. I ran the TMR form (with f_t2). TMR's SA page states that "SA-noft2 yields essentially
      identical results for this case as SA". The SA-noft2 ladder was started as a sensitivity and then stopped,
      to deliver on time. No SA-noft2 number is reported.
  - **SST.** TMR's SST-Vm (`sst.html#sst-v`) is the 1994 Menter SST with:
    - production limiter min(P, 20 β* ρ ω k);
    - CD_kω floor 1e-20;
    - μ_t = ρ a1 k / max(a1 ω, Ω F2);
    - vorticity production P = μ_t Ω²;
    - the (2/3) ρ k δ_ij term dropped.

    SU2: `KIND_TURB_MODEL= SST`, `SST_OPTIONS= V1994m, VORTICITY`. In SU2 8.5.0 source (`option_structure.hpp`,
    `CTurbSSTSolver.cpp`, `turb_sources.hpp`, `CTurbSSTVariable.cpp`), V1994m selects:
    - the 1994 constants (α from β/β* − σ κ²/√β*);
    - limiter constant 20 and CD_kω floor 10^-20;
    - μ_t with the vorticity magnitude;
    - the "m" form.

    VORTICITY sets P_base = Ω. SU2's default SST since v8 is V2003m, which is not TMR's reference model.
    - Freestream (TMR): k = 9e-9 a², ω = 1e-6 ρ a²/μ. As input: Tu = 0.0387298 % and μ_t/μ = 0.009. SU2 printed
      k = 1.08508e-3 m²/s² and ω = 8680.59 s⁻¹, which equal TMR's values.
- **Numerics.**
  - Matched to TMR's codes where SU2 has the option: Roe with MUSCL (second order, no limiter) for the mean flow,
    first-order upwind for the turbulence model, weighted least squares gradients.
  - Solver: implicit Euler, FGMRES with ILU(0) (25 iterations, 1e-15). CFL 2000 for SA and 1000 for SST.
  - CFL 1e4 was tried on 137x97 with SA and stalls on a wrong state (C_f(0.97) = 5.4e-4), so it was not used.
- **Driver.** `tools/su2_tmr_run.py` runs SU2 in chunks of 1000 iterations from the last good binary restart. Each
  chunk records C_f(0.97) and C_D, and the run stops on V2a or V2b. A killed run loses at most one chunk.
  `tools/su2_tmr_all.sh` runs the ladder under `tools/run_resumable.sh`.
  - Grids 35-273 start from uniform freestream.
  - 545x385 starts from the converged 273x193 solution, interpolated onto it (grid sequencing). The grids are nested,
    so the shared nodes are copied exactly (2e-12) and the others are bilinear in x and y (log-linear for ω).
  - Its V2a reference is the peak residual of the uniform-start 273x193 run, because a sequenced start has no
    uniform-flow transient.

## Numbers (from the log)
C_f at x = 0.970084071 and C_D, with the percentage difference from CFL3D and FUN3D on the same grid.

**SA (WITHFT2) vs TMR SA**

| grid | iters | orders | C_f(0.97) | vs CFL3D | vs FUN3D | C_D | vs CFL3D | vs FUN3D |
|---|---|---|---|---|---|---|---|---|
| 35x25 | 1000 | 12.13 | 2.80263e-3 | +0.249 % | +5.071 % | 2.91576e-3 | -1.307 % | +5.116 % |
| 69x49 | 1000 | 11.96 | 2.73000e-3 | +0.061 % | +1.300 % | 2.85262e-3 | -1.101 % | +1.062 % |
| 137x97 | 1000 | 10.88 | 2.71016e-3 | -0.037 % | +0.296 % | 2.84137e-3 | -0.867 % | +0.047 % |
| 273x193 | 2000 | 11.07 | 2.70564e-3 | -0.040 % | +0.043 % | 2.84309e-3 | -0.637 % | -0.170 % |
| 545x385 | 1000 | 10.02 | 2.70489e-3 | **-0.027 %** | -0.019 % | 2.84682e-3 | **-0.456 %** | -0.198 % |

**SST-Vm (V1994m, VORTICITY) vs TMR SST-Vm**

| grid | iters | orders | C_f(0.97) | vs CFL3D | vs FUN3D | C_D | vs CFL3D | vs FUN3D |
|---|---|---|---|---|---|---|---|---|
| 35x25 | 1000 | 12.19 | 2.67768e-3 | +4.932 % | +6.442 % | 2.79029e-3 | +3.106 % | +11.079 % |
| 69x49 | 1000 | 11.24 | 2.65707e-3 | +1.174 % | +1.823 % | 2.78562e-3 | +0.020 % | +3.992 % |
| 137x97 | 2000 | 11.07 | 2.67261e-3 | +0.294 % | +0.532 % | 2.81220e-3 | -0.487 % | +1.403 % |
| 273x193 | 4000 | 11.21 | 2.68669e-3 | +0.138 % | +0.187 % | 2.83375e-3 | -0.415 % | +0.441 % |
| 545x385 | 3000 | 9.54 | 2.69352e-3 | **+0.099 %** | +0.111 % | 2.84611e-3 | **-0.253 %** | +0.068 % |

**Richardson extrapolation (545, 273, 137; ratio 2):**

| quantity | SU2 p | SU2 f_ext | CFL3D p | CFL3D f_ext | FUN3D p | FUN3D f_ext | SU2 vs CFL3D ext. | V3b (limit 0.1 %) |
|---|---|---|---|---|---|---|---|---|
| SA C_f(0.97) | 2.58 | 2.70473e-3 | 1.98 | 2.70524e-3 | 1.34 | 2.70600e-3 | -0.019 % | PASS |
| SA C_D | -1.11 | none (increments grow) | 1.75 | 2.85924e-3 | 0.80 | 2.85861e-3 | undefined | FAIL |
| SST C_f(0.97) | 1.04 | 2.69997e-3 | 1.21 | 2.69682e-3 | 1.39 | 2.69605e-3 | +0.117 % | FAIL |
| SST C_D | 0.80 | 2.86274e-3 | 1.34 | 2.85840e-3 | 1.07 | 2.86497e-3 | +0.152 % | FAIL |

How far apart the two reference codes' own extrapolated values are (FUN3D vs CFL3D): SA C_f +0.028 %, SA C_D
-0.022 %, SST C_f -0.028 %, SST C_D +0.230 %. For SST C_D, the 0.1 % limit is tighter than the reference codes'
own difference. SU2's extrapolated SST C_D is -0.078 % from FUN3D's.

## Pass or fail
| criterion | SA | SST |
|---|---|---|
| V1 grids 137, 273, 545 (all 5 run) | PASS | PASS |
| V2 iterative convergence | PASS: V2a (10+ orders) on every grid | PASS: V2a on 35-273; on 545, V2b (C_f(0.97) changed 7.6e-9 relative over iterations 2000-3000; rms[Rho] -12.56, 9.54 orders below the peak) |
| V3a finest within 0.5 % of CFL3D | PASS (C_f -0.027 %, C_D -0.456 %) | PASS (C_f +0.099 %, C_D -0.253 %) |
| V3b extrapolated within 0.1 % of CFL3D's | C_f PASS (-0.019 %); C_D FAIL (no asymptotic order) | C_f FAIL (+0.117 %); C_D FAIL (+0.152 %) |
| **V3** | **FAIL** | **FAIL** |

## Reading (no pass/fail)
- **C_f(x) on 545x385 against `cf_plate*.dat`.**
  - For 0.1 <= x <= 1.9, SA has mean -0.058 % and max 0.145 % against CFL3D, and mean -0.025 % and max 0.057 %
    against FUN3D. SST has mean +0.028 % and max 0.239 % against CFL3D, and mean +0.154 % and max 0.287 % against
    FUN3D.
  - Down to x = 0.01 the maximum rises to 0.8 % (SA) and 2.0 % (SST), near the leading edge. That is where TMR
    reports the two codes themselves differ: singular C_f, and turbulence "activation" for 0 < x < 0.01.
  - SU2 puts C_f = 0 at the leading-edge node x = 0.
- **Why SA drag has no order.** SU2's C_D rises by 1.7e-6 from 137 to 273 and by 3.7e-6 from 273 to 545, so the
  increments grow. It approaches CFL3D from below on every grid (-0.87, -0.64, -0.46 %).
  - TMR warns that formal order for C_D "may not be generally achievable" because C_f is singular at the leading edge,
    and that node-centred codes (FUN3D, like SU2) solve at the leading edge and are more sensitive to it. FUN3D's
    own drag order here is 0.80.
  - The likely cause is SU2's leading-edge node, not the turbulence model, because C_f(0.97) converges at order 2.6.
    This is not shown.
- **Cross-check with SU2's own V&V** (SU2 7.0.0, CFL 400, 15k iterations; `su2code/VandV` `rans/flatplate`), on
  545x385:
  - SA: C_f(0.97) 2.704736e-3 (ours 2.704887e-3, +0.006 %); C_D 2.853195e-3 (ours 2.846818e-3, -0.22 %).
  - SST: C_f 2.690586e-3 and C_D 2.849538e-3. Their SST variant is not stated, so this is not compared.
  - The SA drag difference between SU2 versions is not traced. It is the same size as SU2's grid-to-grid drag
    increment.
- **Wall time** (4 MPI ranks, this container):

  | model | 35x25 | 69x49 | 137x97 | 273x193 | 545x385 |
  |---|---|---|---|---|---|
  | SA | 3 s | 9 s | 34 s | 368 s | 944 s (sequenced, 1000 iterations) |
  | SST | 4 s | 9 s | 83 s | 884 s | 3341 s (sequenced, 3000 iterations) |

  The cost per iteration is about 0.94 s (SA) and about 1.1 s (SST) on 545x385. Grid sequencing cut SA on 545 from
  an expected ~3000 iterations to 1000.

## What this means for "SU2 as the reference code"
SU2 8.5.0 reproduces CFL3D and FUN3D on every grid of this case to within 0.5 %. At finest-grid level SU2 is as close
to each reference code as the two references are to each other for C_f. It does not meet the fixed extrapolated test
(V3b) for three of the four quantities.
- Two of those three are within 0.16 % of CFL3D's extrapolated value.
- SA drag has no asymptotic order on these grids.

Under the criteria as frozen, SU2 is **not yet verified** on this case. The coordinator decides whether that blocks
its use as a referee for C_f-type quantities.

Open items, not done here:
1. The SA-noft2 ladder (sensitivity).
2. A leading-edge study of SU2's C_D order: wall-node C_f treatment, or cell-centred-equivalent integration.
3. SST with uniform start on 545, to rule out the sequenced start. The sequenced SA start reproduces SU2's own V&V
   C_f to 0.006 %.
4. The TMR bump-in-channel case.

## Files
- `tools/su2_env.sh`: SU2 environment.
- `tools/su2_plot3d_mesh.py`: converter.
- `tools/su2_tmr_run.py`: driver.
- `tools/su2_tmr_all.sh`: ladder.
- `reports/turbmom_ops/solver_audit/su2_tmr_runs/`: per run, `<model>_<grid>.csv` (summary), `_track.csv` (per
  chunk) and `_cf.csv` (C_f(x)).
- `validation/turbmom_su2_tmr_flatplate.{py,log}`.
- `data/tmr_flatplate/` (2026-12-17 README section): SST convergence files, `cf_plate*.dat`, 545x385 coordinate
  lines, terms of use (mirror CC0 1.0; NASA content, US Government work).
- Sources are in `reports/turbmom_ops/papers.md` (TMRflatplateVerif, Economon2016, SU2VandVflatplate). Papers needed:
  none beyond open web pages. Economon et al. 2016 (the SU2 paper) is cited and not read; it is listed as wanted.
