#!/usr/bin/env bash
# Result 114: run one job's cells in order, one process at a time, through tools/run_resumable.sh.
# Idempotent: call it again after a restart or from a watch loop. Prints the state of the cell it stopped at.
#   tools/sep_job.sh step_sa_l3 step_kw_l3 step_sa_l2 step_kw_l2
cd "$(dirname "$0")/.." || exit 1
mkdir -p validation/turbmom_sep_runs validation/turbmom_sep_ckpt
for c in "$@"; do
  # a finished cell is skipped before the launcher's pid test: after a container restart its old pid can be reused
  if grep -q '^DONE exit 0' "validation/turbmom_sep_runs/$c.out" 2>/dev/null; then rm -f "$c.pid"; continue; fi
  r=$(tools/run_resumable.sh "$c" "validation/turbmom_sep_runs/$c.out" "validation/turbmom_sep_ckpt/$c.ckpt.pkl" -- \
      sh -c "python3 validation/turbmom_sep_$c.py > validation/turbmom_sep_$c.log")
  case "$r" in
    "finished exit 0") continue ;;
    *) echo "$c: $r"; exit 0 ;;
  esac
done
echo "all done"
