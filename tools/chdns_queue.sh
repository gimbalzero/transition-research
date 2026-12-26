#!/usr/bin/env bash
# The production runs of reports/turbmom_ops/push/truth-library/plan.md, one after the other in the judged order D, A, B, C.
# Call it again after a stop: finished runs are passed over, a broken one goes on from its last save.  The states land in runs/chdns.
#   tools/chdns_queue.sh SPINUP.npz       (A and B start from this state)
set -eu
cd "$(dirname "$0")/.."
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1
R=runs/chdns; mkdir -p $R
go() { n=$1; shift; echo "== $n $(date -u +%FT%TZ) commit $(git rev-parse --short HEAD)"; python tools/chdns_run.py $R/$n "$@"; }
go D --T 310 --Lx 1 --Lz 0.5 --Kx 21 --Kz 21 --N 80 --seed 12
while [ ! -e "$1" ]; do sleep 10; done
go A --T 110 --start "$1"
go B --T 110 --Kx 47 --Kz 47 --N 80 --start "$1"
go C --T 210 --Lx 2 --Lz 1 --Kx 31 --Kz 31 --N 96 --seed 11
