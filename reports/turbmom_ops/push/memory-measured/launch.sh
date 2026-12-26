#!/usr/bin/env bash
# launch.sh SET DIR : starts or resumes the four chains of one set of the plan (one core each). Call again after any stop.
set -eu
cd "$(dirname "$0")"; top=$(git rev-parse --show-toplevel); d=$2/set$1; mkdir -p "$d"
case $1 in
  1) a="96 0.0169";  b="30 0.72 0.006 20";  spin=12;;
  2) a="128 0.0118"; b="20 0.60 0.005 20";  spin=12;;
  3) a="128 0.0169"; b="10 0.72 0.0045 20"; spin=12;;
esac
for s in 1 2 3 4; do seed=$(($1 * 10 + s)); "$top/tools/run_resumable.sh" "$d/c$seed" "$d/c$seed.log" "$d/state_$seed.npz" -- python -u run.py $a $seed $b "$d" $spin; done
