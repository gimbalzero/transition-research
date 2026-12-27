#!/usr/bin/env bash
# Box A, then box B, extended once by 100 time units (plan, M6: "both are extended once by 100"), after the first queue has ended.
#   tools/chdns_extend.sh SPINUP.npz       (the same start file as in chdns_queue.sh: the driver checks that the settings are the same)
set -eu
cd "$(dirname "$0")/.."
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1
R=runs/chdns
until grep -q '^DONE exit' $R/queue.log; do sleep 10; done
grep -q '^DONE exit 0' $R/queue.log
go() { n=$1; shift; echo "== $n $(date -u +%FT%TZ) commit $(git rev-parse --short HEAD)"; python tools/chdns_run.py $R/$n "$@"; }
go A --T 210 --start "$1"
go B --T 210 --Kx 47 --Kz 47 --N 80 --start "$1"
