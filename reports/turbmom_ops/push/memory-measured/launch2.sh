#!/usr/bin/env bash
# launch2.sh SET DIR : starts or resumes the four chains of one set of the amendment (one core each). Call again after any stop.
set -eu
cd "$(dirname "$0")"; top=$(git rev-parse --show-toplevel); d=$2/set$1; mkdir -p "$d"
case $1 in
  4) a="96 0.0169";  b="21 0.48 0.006 20"; spin=12;;
  5) a="128 0.0118"; b="15 0.48 0.004 20"; spin=12;;
  6) a="128 0.0169"; b="12 0.48 0.004 20"; spin=12;;
esac
for s in 1 2 3 4; do seed=$(($1 * 10 + s)); "$top/tools/run_resumable.sh" "$d/c$seed" "$d/c$seed.log" "$d/state_$seed.npz" -- python -u run2.py $a $seed $b "$d" $spin; done
