#!/usr/bin/env bash
# One slope of plan.md on one net. NOT to be started before the judge has cleared the plan.
# usage, from the repository root:  run.sh SLOPE NET      e.g.  run.sh .25 20
# Call again at any time: alive -> nothing; killed -> resumes from the saved batches; done -> says so.
set -eu
s=$1; K=$2; here=$(cd "$(dirname "$0")" && pwd); out=/tmp/held_s${s}_net$K; mkdir -p "$out"
[ -x "$out/held" ] || { cp "$here/held.cpp.txt" "$out/held.cpp"; g++ -O3 -march=native -ffast-math -fopenmp "$out/held.cpp" -o "$out/held"; }
tools/run_resumable.sh "$out/job" "$out/run.log" "$out/r.bin.b*.ck" -- \
  env OMP_NUM_THREADS=4 NX=3 NY=2 HELD=1 HS="$s" CKEVERY=200 "$out/held" 1 0 .04 "$K" .025 75 30 128 71 "$out/r.bin" .0166667
