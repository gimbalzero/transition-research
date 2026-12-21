# 3d_baselines STATE (branch claude/3d-baselines)

HANDOVER (2026-12-21)
- Scope: (1) TMR 3-D bump-in-channel, SA / Wilcox2006-klim-m / SST-Vm in SU2 against published CFL3D and FUN3D; (2) incompressible square duct
  (Pirozzoli 2018) with SA, SA-QCR2000, k-omega, plus the wide-duct limit to the 1-D channel.
- Done: data/tmr_bump3d (reference files, grids, README); tools/su2_tmr_bump3d_mesh.py (port of make3d_bump.f90, boundary
  orientation checked); tools/su2_tmr_bump3d_run.py (cost mode only; the full chunked run is added after the plan go);
  cost measured (see plan section 3); plan frozen in 3d_baselines_plan.md.
- Waiting: the coordinator's go (judge GATE) on the plan. No scored SU2 run exists yet.
- Next after go: implement the chunked run + C_D,v split in the driver, launch L9 and L17 for sa, kw06, sst with
  tools/run_resumable.sh, then validation/turbmom_su2_bump3d.py and the comparison. Then the square-duct plan (step 2).
- Open risk: L33 needs about 11.5 GB (projected) of the 15 GB container: stretch only.

## Log (2026-12-21)
- GO received on plan ac19a16 (judge GATE rev2: frozen with limits). Driver committed dc5f021.
- DEVIATION / BUG, before any scored value was read as a result: the first launch (00:2x UTC, driver as in dc5f021 minus the fix below)
  built the inlet total pressure and the outlet pressure from the flat-plate Re = 5e6 while the freestream used Re = 3e6
  (config() replaced only the REYNOLDS_NUMBER line). Symptoms: SA L9 CL about -25 and CD 0.02 after 500 iterations; SA L17/SST L17
  NaN at attempt 1. All those runs were killed and their directories deleted; none enters any table. Fix: `T.RE = 3.0e6`
  in tools/su2_tmr_bump3d_run.py so freestream(), inlet and outlet follow Re 3e6. The cost runs (cost/ logs) used the buggy
  boundary pressures; they measure time and memory only. A stray old process was killed so that it could not write into the new
  run directories. All runs restarted from scratch at 00:31 UTC with the fixed driver.

## RESUME note (2026-12-21 05:15 UTC; everything paused on the coordinator's order; all my SU2 jobs killed, nothing running)
Branch claude/3d-baselines. Coordinator/owner sequence: 2-D bump gate first (then 2-D hump and NACA 4412 plans), no 3-D bump runs until the 2-D bump passes.
Done: data/tmr_bump3d (3-D and 2-D references, grids, TMR input files); 3-D plan sections 0-10 (amendment 2 = JST + Green-Gauss + CFL adaptation,
rms[Rho] <= -6 and C_D, C_L, C_D,v drift < 1e-4 per 1000 its, caps 30000/20000); tools: su2_tmr_bump3d_mesh.py, su2_tmr_bump3d_run.py (3-D driver,
ladder), su2_tmr_bump2d_check.py (2-D bump through the same config). No scored run exists.
2-D bump numbers so far (SA, JST + GG + CFL adapt 50..1000, lin 8, serial; all UNCONVERGED by the amendment-2 test: not run to 1e-4 drift; screen-grade):
- 2-D 177x81 (14 080 cells), 6000 its: rms[Rho] -6.16, C_D 3.791e-3, C_L 2.646e-2, C_D,v 3.222e-3, C_D,p 5.69e-4 (C_D still falling ~0.2% per 500 its).
  Published SA (force_convergence.dat, 14 080 cells): CFL3D C_D 3.739e-3 C_L 2.444e-2; FUN3D C_D 3.649e-3 C_L 2.467e-2. Gate band max(gap 2.4%, 1%)
  around the mean: C_D +2.7% vs mean (inside), C_L +8% vs mean (OUTSIDE).
- 2-D 89x41 (3 520 cells), 6000 its: C_D 5.167e-3, C_L 2.468e-2 (published C_D 4.70e-3 | 4.21e-3, C_L 2.350e-2 | 2.416e-2): outside on both.
- 2-D 177x81 with Roe + unlimited MUSCL + GG: diverges/wanders (C_D -2.2e-3..7.5e-3).
- 2-D 353x161 (56 320 cells), 4500 its when killed, rms[Rho] -6.9 / -7.1, UNCONVERGED: JST C_D 4.07e-3, C_L 2.70e-2, C_D,v 3.68e-3; Roe + unlimited MUSCL + GG C_D 3.51e-3,
  C_L 2.62e-2, C_D,v 3.15e-3. Published (56 320 cells) CFL3D C_D 3.597e-3 C_L 2.472e-2; FUN3D C_D 3.561e-3 C_L 2.484e-2. Roe is -2% on C_D (+6% C_L); JST is +13% on C_D.
- 3-D extruded (no spanwise shift) L9 test (3-D implementation vs 2-D L9): killed at 2500 its, unconverged (C_D 4.11e-3 still falling, C_L 2.69e-2); 2-D L9 JST gave C_D 5.17e-3: not comparable yet.
Open: the C_L +8% at 2-D L17 and the 3-D L9 C_D -15% are unexplained; setup checked against TMR CFL3D/FUN3D input files (M 0.2, Re 3e6/unit, T 540 R, SREF 1.5,
nu~/nu 3, Ptot 1.02828, Ttot 1.008, outlet p/pinf 1, wall j 49..129 adiabatic) and agrees. Suspects not yet tested: turbulence inflow/freestream values, JST vs Roe
UMUSCL difference on coarse grids, pressure/wall-extent details, SU2 CL definition (force axis).
Restart commands (from repo root, `export OMP_NUM_THREADS=1`; meshes are rebuilt automatically; 4 cores, serial runs):
  2-D gate:  python3 -I tools/su2_tmr_bump2d_check.py --level 17 --scheme jst --maxiter 20000      # levels 9/17/33/65 = 89x41/177x81/353x161/705x321
  3-D (only after the 2-D gate passes and the coordinator says go):
     tools/run_resumable.sh runs/su2_bump3d/logs/sa_17 runs/su2_bump3d/logs/sa_17.log "runs/su2_bump3d/sa_17/attempt*/state.json" -- python3 -I tools/su2_tmr_bump3d_run.py --model sa --level 17
  (models sa|kw06|sst, levels 9|17; the driver resumes from state.json; 3-D no-shift check: BUMP3D_SHIFT=0 python3 -I tools/su2_tmr_bump3d_run.py ... with --meshdir/--rundir in scratch).
Scratch (not in git): /tmp/claude-0/s/046844533740/scratchpad/runs/{diag,ext,amtest}. Diagnostics summary: reports/turbmom_ops/solver_audit/su2_bump3d_numerics_diag.md.
