#!/usr/bin/env bash
# Run the whole SU2 TMR flat-plate ladder, coarse to fine, models in the order sa, sst, sa-noft2.
# Each run resumes from its own restart (tools/su2_tmr_run.py), so this script can be relaunched at any time:
#   tools/run_resumable.sh runs/su2_tmr/all runs/su2_tmr/all.log 'runs/su2_tmr/*/state.json' -- tools/su2_tmr_all.sh
set -eu
cd "$(dirname "$0")/.."
PY=${PY:-.venv/bin/python}
for g in 35 69 137 273 545; do
  for m in sa sst; do $PY tools/su2_tmr_run.py --model $m --grid $g; done
done
for g in 35 69 137 273 545; do $PY tools/su2_tmr_run.py --model sa-noft2 --grid $g; done
