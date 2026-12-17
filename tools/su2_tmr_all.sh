#!/usr/bin/env bash
# Run the whole SU2 TMR flat-plate ladder, coarse to fine. Grids 35..273 start from uniform freestream; 545x385 starts
# from the converged 273x193 solution interpolated onto it (grid sequencing; nested grids). Order: sa, sst, then the
# sa-noft2 sensitivity. Each run resumes from its own restart (tools/su2_tmr_run.py), so this can be relaunched:
#   tools/run_resumable.sh runs/su2_tmr/all runs/su2_tmr/all.log 'runs/su2_tmr/*/state.json' -- tools/su2_tmr_all.sh
set -eu
cd "$(dirname "$0")/.."
PY=${PY:-.venv/bin/python}
ladder() {
  for g in 35 69 137 273; do $PY tools/su2_tmr_run.py --model $1 --grid $g; done
  $PY tools/su2_tmr_run.py --model $1 --grid 545 --init-from runs/su2_tmr/$1_273
}
for m in sa sst sa-noft2; do ladder $m; done
