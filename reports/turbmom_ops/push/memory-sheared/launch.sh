#!/usr/bin/env bash
# launch.sh DIR : starts or resumes the four chains (one core each). Call again after any stop.
set -eu
cd "$(dirname "$0")"; top=$(git rev-parse --show-toplevel); d=$1; mkdir -p "$d"
for k in 1 2 3 4; do "$top/tools/run_resumable.sh" "$d/chain$k" "$d/chain$k.log" "$d/A/state_*.npz" -- ./chain.sh $k "$d"; done
