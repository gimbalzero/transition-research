# PAUSED 2026-12-21 (coordinator order, owner decision 05:07 UTC): state and restart

Batch stopped; nothing runs. Resume ONLY on the coordinator's go. (Written here, not in plan.md, which is frozen.)

Done and committed in `su2_wall/`: everything in the list below, plus k-omega G2 CP2, CP3 and pipe x6 (all six pipe
G2 rows NOT CONVERGED at the 60000 cap, as is `sa_pipe496_3d_G2`), ZPG sa 2-D G1, 2-D G2 and 3-D G1 (converged), ZPG
kw06 2-D G1 (NOT CONVERGED at 30000; its G2 refused, "--init-from needs a converged run").
In progress, stopped: `kw06_zpg_3d_G1` at iteration 6000 (resumes from its own state.json).
Left: kw06_zpg_3d_G1, then the 3d phase (channel550, open_channel541, couette509, CP1 at G1, both models).
Owed after that: plan_amendment_1 (one kw06_zpg_2d rerun at a 60000 cap on G1 then G2; G1 restart_30000.dat is
kept, so G1 continues from it; record that start; commit a declaration first; one attempt, `*` if it fails) -
NOT started. Then `--couette-matched`, regenerate and verify the log, check_repo, push, message the coordinator.
Open: the G3 check below is not approved.

Restart command (same as below; finished runs are skipped):

    tools/run_resumable.sh runs/v8_su2_wall/batch_all runs/v8_su2_wall/batch_all.log \
        'runs/v8_su2_wall/*/state.json' -- tools/su2_wall_all.sh all

The amendment rerun, when told to go: `python3 tools/su2_zpg_run.py --model kw06 --dim 2 --grid G1 --maxiter 60000`
(same chunk and cfl as the batch), then G2 with `--init-from runs/v8_su2_wall/kw06_zpg_2d_G1` only if G1 converges.

# v8 SU2 wall rows: resume note (2026-12-20, 17:15 UTC)

Branch `claude/v8-su2-wall-rows`. Plan (frozen before any run): [plan.md](plan.md). Port note (paper only):
[principle_su2_port.md](principle_su2_port.md). Outputs: `su2_wall/` (one summary `.csv` per run, plus `_track` and
`_prof`/`_curve`). In-house references: `su2_wall/inhouse*.csv` from `tools/v8_inhouse_wall.py` (they reproduce every
scorecard_k.log wall and ZPG cell to the printed digit).

## Runs

Done (summary csv committed):
- G1, both models: all 20 planar rows (channel x5, open channel x6, Couette x6, KKH CP1-3) and the pipe wedge x6 (3-D).
- G2, S-A: all 20 planar rows and the pipe x6. `sa_pipe496_3d_G2` stopped at the 60000-iteration cap: NOT CONVERGED
  (its last value is in the csv; the plan says such a run is reported as not converged, never tuned).
- G2, k-omega 2006: channel x5, open channel x6, Couette x6, CP1.

In progress when this session was archived (lost, will be redone): `kw06_CP2_2d_G2`.

Left, in batch order: k-omega G2 CP2, CP3 and pipe x6; then the zpg phase (sa and kw06: 2-D G1, 2-D G2 initialised
from G1, 3-D G1); then the 3d phase (channel550, open_channel541, couette509, CP1 at G1, both models).

## Resume

In a fresh container: set up the environment (skill turbmom-env-setup; `pip install -r requirements-turbmom.txt`),
then build SU2 with patches 0001+0002 if `/opt/su2/patched-haswell` is missing or its build_info lacks 0002:
`CPU_ARCH=haswell tools/su2_build_source.sh /opt/su2 patched`. Then, from the repository root:

    tools/run_resumable.sh runs/v8_su2_wall/batch_all runs/v8_su2_wall/batch_all.log \
        'runs/v8_su2_wall/*/state.json' -- tools/su2_wall_all.sh all

A run whose summary csv exists is skipped, so this redoes only the lost run and what is left. The ZPG G2 run reads
`runs/v8_su2_wall/<model>_zpg_2d_G1` (not committed); the ZPG G1 runs have not been made yet, so that directory will
exist when G2 needs it. Timing on one core: 2-D G1 about 3-4 s per 1000 iterations, pipe about 7 s, 3-D slab about
50 s, plate G1 150-250 s per 1000 iterations. Expect several hours for zpg and 3d.

After the batch: `python3 tools/v8_inhouse_wall.py --couette-matched` (in-house Couette at the Re_tau SU2 reached),
then regenerate `validation/turbmom_v8_su2_wall.log` from `validation/turbmom_v8_su2_wall.py`, check it with
`tools/verify_logs.py`, gate with `tools/check_repo.py`, commit, push, and message the parent (under 120 words: SHA,
per-row agreement per model and dimension, blockers).

## Open findings (screen-grade until the validation log is regenerated)

- S-A, G2 vs in-house fine: U_b within -0.05% on every channel, open-channel and pipe row (AGREE); G1 to G2 changes
  U_b by +0.06 to +0.19%, inside the 2% convergence test.
- k-omega 2006: the G1 gap (U_b about +1.5%, C_f about -3%) is mostly resolution. G2 vs in-house fine is +0.59 to
  +0.83% on channel and open-channel rows (CLOSE), and G1 to G2 moves U_b by -0.58 to -0.76%, so the k-omega SU2
  answer is not yet grid-independent at the 0.5% level; the in-house fine grid is y1+ 0.025 against SU2 G2's y1+ 0.25.
  Excluded earlier as the main cause: the stress limiter (<0.005% in-house) and the wall-omega condition (<=0.4% at
  y1+ 0.5). Patch 0002 constants match the in-house W06 set. A G3 (y1+ about 0.12) on one channel row would show
  whether the gap goes to zero; that run is not in the frozen plan and would be a disclosed addition.
- Couette: SU2 imposes U_w = 2 Uc (in-house fine), so Uc agrees by construction; the scored quantity is the wall
  stress / Re_tau reached, compared with `inhouse_couette_matched.csv`, not yet produced.
- KKH: k-omega CP1 Rf -0.3% at G1 against in-house; S-A has no in-house KKH reference (only DNS).
- Pipe has no 2-D run (SU2 refuses streamwise-periodic with AXISYMMETRIC; KW2006 refuses AXISYMMETRIC); it is run
  as a 1-degree 3-D wedge.

## Not yet scored

Nothing above is a verdict. Not scored: every Couette and KKH row (needs `--couette-matched` and the validation
script), the ZPG plate (not run), the 3-D vs 2-D identity checks (not run), and the k-omega G2 CP2, CP3 and pipe
rows. `validation/turbmom_v8_su2_wall.log` in the branch is partial (G1 era) and must be regenerated.
