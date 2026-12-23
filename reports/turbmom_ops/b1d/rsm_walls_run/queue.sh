#!/bin/sh
# parts 17..23 of the per-wall run, in order, at most 4 part processes on the machine; each once
cd /home/user/rsm_run_walls_checkout || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 B1D_SCORED_RUN=/home/user/.b1d_scored_run_walls.json
OUT=/home/user/rsm_run_walls_out
for i in 17 18 19 20 21 22 23; do
  while [ "$(ps -eo args | grep -E 'b1d_rsm_(rows|walls)\.py part ' | grep -v grep | wc -l)" -ge 4 ]; do sleep 30; done
  if python -c "import json,sys; sys.exit(any(json.loads(x)['index']==$i for x in open('reports/turbmom_ops/b1d/rsm_walls_runs.jsonl') if x.strip()))"; then
    echo "$(date -u +%T) start part $i"
    nohup sh -c "python tools/b1d_rsm_walls.py part --index $i --out $OUT --run-rows > $OUT/part$i.log 2>&1; echo \"part $i exit \$?\" >> $OUT/exits.txt" >/dev/null 2>&1 &
    sleep 20
  else
    echo "$(date -u +%T) part $i has a start event already"
  fi
done
echo "queue done"
