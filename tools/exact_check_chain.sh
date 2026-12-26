#!/usr/bin/env bash
# S2 to S5 of reports/turbmom_ops/push/exact-check/plan.md on one run, in the order and with the settings of condition C2.
#   tools/exact_check_chain.sh RUN OUT T1 EVERYTHING-IS-CLEARED      (T1: 310 for box D, 210 for box C)
# The last word is typed by hand, after Bertrand's marks have passed.  Finished parts are passed over, a broken form goes on from its last save.
set -eu
cd "$(dirname "$0")/.."
[ "${4:-}" = EVERYTHING-IS-CLEARED ] || { echo "the marks must have passed first (plan, section 2)"; exit 2; }
RUN=$1 OUT=$2 T1=$3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
t="python tools/exact_check.py"
echo "commit $(git rev-parse --short HEAD) $(date -u +%FT%TZ)"
for Nv in 48 64; do
    pids=()
    for ((i = 0; i < ${JOBS:-4}; i++)); do $t sample "$RUN" "$OUT" --Nv $Nv --t0 10 --t1 "$T1" --blocks 20 --share $i ${JOBS:-4} & pids+=($!); done    # JOBS=2 where memory is short
    for p in "${pids[@]}"; do wait "$p"; done                                    # set -e: a block that isn't whole stops the chain
done
f() { echo "== $1 $(date -u +%FT%TZ)"; $t form "$OUT" --name "$@"; }
side="--first 0.005 --ratio 1.21"
f main --Nv 48
f ages --Nv 48 $side
for g in 0 1 2 3 4; do f left$g --Nv 48 $side --leave $g; done
f modes --Nv 64 $side
f border5 --Nv 48 $side --border 1e-5
f border7 --Nv 48 $side --border 1e-7
echo "all forms done $(date -u +%FT%TZ); now: $t word $OUT"
