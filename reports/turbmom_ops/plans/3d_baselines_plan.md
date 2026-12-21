# Plan: 3-D baseline reproduction in SU2 (owner request 2026-12-20), step 1: TMR 3-D bump-in-channel

Branch `claude/3d-baselines`. Frozen BEFORE any scored SU2 run. No scored run has been made: only cost runs of 12
iterations on the SA model that read s/iteration and memory and nothing else (their C_D was not read). The reference
files are in `data/tmr_bump3d/` (README: citation, URLs, checksums).

## 1. Case and tools
TMR VERIF/3DB, https://tmbwg.github.io/turbmodels/bump3d.html: M 0.2, Re 3e6 on length 1, T = 300 K, adiabatic
no-slip bump wall, symmetry on the flat lower wall, top and sides, total-condition inflow (Pt/Pref 1.02828, Tt/Tref
1.008), static-pressure outflow, reference area 1.5 and length 1, SU2 8.5.0 patched build `/opt/su2/patched-haswell`
(serial: no MPI in this build; 4 cores). Mesh: `tools/su2_tmr_bump3d_mesh.py` builds the TMR grid from the TMR 2-D
PLOT3D files exactly as TMR's `make3d_bump.f90` (viscous wall j = 49..129 of 177 as in the TMR neutral map; boundary
quads outward, checked). Driver: `tools/su2_tmr_bump3d_run.py` (chunked, resumable, run with `tools/run_resumable.sh`).

## 2. Models (SU2 options, named exactly; the TMR variant is the same in all three)
| Model | SU2 options | TMR model |
|---|---|---|
| SA | `KIND_TURB_MODEL= SA`, `SA_OPTIONS= WITHFT2`, `FREESTREAM_NU_FACTOR= 3` | SA (with f_t2) |
| k-omega | `KIND_TURB_MODEL= KW2006`, `KW2006_KLIM= YES` (patch 0002-wilcox2006-komega, `tools/su2_patches`), Tu 0.0387298 %, mu_t/mu 0.009 | Wilcox2006-klim-m (the TMR k-omega page, exactly) |
| SST | `KIND_TURB_MODEL= SST`, `SST_OPTIONS= V1994m, VORTICITY`, same inflow turbulence | SST-Vm (extra; uses the third core) |
Numerics as `tools/su2_tmr_run.py` (the TMR flat plate, already reproduced there): Roe, MUSCL without limiter on the
mean flow, first-order upwind turbulence, implicit Euler, weighted least squares gradients; here `LINEAR_SOLVER_ITER= 8`
(measured: residual history equal to three digits for the first 12 iterations, 3x cheaper per iteration). CFL is a
numerical choice (start 50 with the flat-plate ramp unavailable; raised only if stable); every CFL used is logged and the
frozen criteria below do not depend on it. No SU2 source change except the committed patches.

## 3. Grid levels and measured cost
Cells (i x j x k nodes): L9 = 9x89x41 = 28 160; L17 = 17x177x81 = 225 280; L33 = 33x353x161 = 1 802 240 (TMR names the
levels by spanwise nodes). Measured here (serial, SA, 2 jobs at a time, 12 iterations, `LINEAR_SOLVER_ITER= 8`):

| Level | cells | s/iteration | peak RSS |
|---|---|---|---|
| L5 (informational) | 3 520 | 0.025 | 0.04 GB |
| L9 | 28 160 | 0.28 | 0.21 GB |
| L17 | 225 280 | 2.05 | 1.44 GB |
| L33 | 1 802 240 | not measured | projected 11.5 GB by linear scaling of the L9/L17 values (container has 15 GB): too risky to measure alongside other jobs |

Run: L9 and L17 for SA, k-omega and SST-Vm (6 runs; L5 as a free third level, informational only). Iterations needed
are unknown until run; cap 8000, i.e. at most 4.6 h per L17 run. L33 (SA only, alone in the container, about 16 s/iteration
extrapolated from L17 x 8 cells: an extrapolation, not a measurement) is a stretch goal that I will attempt only if the
coordinator asks after L9 and L17 are done. The finest published grid (65x705x321, 14.4 M cells) is out of reach (about 90 GB).

## 4. Iterative convergence criteria (frozen)
Chunks of 500 iterations from uniform free stream, restart between chunks. A run is converged when, over the last 500
iterations, C_D, C_L and C_D,v each change by less than 1e-6 relative AND rms[Rho] is at least 6 orders below its peak.
Otherwise it is reported "iteratively unconverged" at its last value with the drift. Residual history, C_D and C_L per
chunk are committed (`reports/turbmom_ops/solver_audit/su2_bump3d_runs/`).

## 5. Reference values per grid level (from `force_convergence_*.dat`, published CFL3D | FUN3D)
SA: L9 C_D 5.1687e-3 | 5.2334e-3, C_D,p 1.9810e-3 | 2.1451e-3, C_D,v 3.1877e-3 | 3.0883e-3, C_L 2.3469e-2 | 2.4413e-2.
L17 C_D 3.8918e-3 | 3.8597e-3, C_D,p 6.961e-4 | 7.169e-4, C_D,v 3.1958e-3 | 3.1428e-3, C_L 2.4611e-2 | 2.4816e-2.
SST-Vm and Wilcox2006-klim-m values are in the same files (L9 and L17 rows, `ref/force_convergence_sstv.dat`, `_w06.dat`).
Finest published (65x705x321) SA: C_D 3.5897e-3 | 3.5741e-3, C_L 2.5006e-2 | 2.5046e-2 (for the grid-trend report only).

## 6. Reproduction criterion (frozen; applied separately to each model, level L9 and L17, quantity q)
m = mean of the CFL3D and FUN3D values of that model on that level, s = |CFL3D - FUN3D|. PASS if
|q_SU2 - m| <= max(s, f_q |m|), with f = 1% for C_D, 1.5% for C_D,v, 1.5% for C_L and 3% for C_D,p
(the larger of the published code-to-code gap and a floor). The model passes a level if all four quantities pass.
Quantity definitions: C_D and C_L are the SU2 wall-marker forces over reference area 1.5 (drag along x, lift along z);
C_D,v is the integral of the SU2 wall skin-friction vector (x component) over the wall using dual-cell areas
(1/4 of each adjacent quad's area vector), C_D,p = C_D - C_D,v. Check: the same integration of the pressure must
agree with C_D,p to 0.5% of C_D, or C_D,p is reported as "split unresolved".
Surface pressure: SU2 L17 wall Cp at the nodes it shares with the published 33x353x161 grid (every second node of
that grid; wall nodes of the viscous wall) is compared with the published CFL3D and FUN3D Cp (`cp_surface_*`). PASS if
the relative L2 difference over those nodes is <= 5% against each code and the minimum Cp differs by <= 5%. This is a
grid-offset comparison (L17 against L33); a miss is reported as "not separable from grid error", not as a model error.
Cp(y=0) on the same nodes is reported with it.

## 7. Grid check (honest statement of what is possible)
The owner's rule is two resolutions within 2%. For C_D and C_D,p this cannot hold on L9 and L17: the published CFL3D
value of C_D falls 25% from L9 to L17 (and C_D,p by 65%). So the 2% rule is applied to the quantities that converge
this fast (C_D,v, C_L at L17 vs L9 for each model: marked converged only if within 2%), and every other number is marked
"grid-unconverged; verified against the published value on the same level" with the criterion above. A grid-sequence
check (the SU2 difference L9 -> L17 against the published difference of the same model, within the same tolerance
rule) and a Richardson estimate with L5, L9, L17 are reported beside it. If L33 is run, the 2% rule is tested on it too.

## 8. Outputs
`validation/turbmom_su2_bump3d.py` plus `.log` (reads the committed run summaries, applies sections 5 and 6, prints the
table), the comparison in `reports/turbmom_ops/solver_audit/su2_bump3d.md`, state in `3d_baselines_STATE.md`. Negative
results are reported as negative. Any deviation from this plan (CFL, a restart, a changed grid level) is logged there.
