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
