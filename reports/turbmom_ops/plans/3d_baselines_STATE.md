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
