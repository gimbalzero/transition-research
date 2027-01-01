#!/usr/bin/env bash
# One slope of plan.md on one net (plan cleared with conditions C1 to C9).
# usage, from the repository root:  run.sh SLOPE NET [STEP]     e.g.  run.sh .25 20
# Call again at any time: alive -> nothing; killed -> resumes from the saved batches; done -> says so and files the sealed reading.
set -eu
s=$1; K=$2; h=${3:-.025}; here=$(cd "$(dirname "$0")" && pwd); tag=s${s}_net$K; [ "$h" = .025 ] || tag=${tag}_half
out=${HELD_DIR:-/tmp/held}/$tag; mkdir -p "$out" "$here/sealed"
[ -x "$out/held" ] || { cp "$here/held.cpp.txt" "$out/held.cpp"; g++ -O3 -march=native -ffast-math -fopenmp "$out/held.cpp" -o "$out/held"; }
w=$(tools/run_resumable.sh "$out/job" "$out/run.log" "$out/r.bin.b*.ck" -- \
  env OMP_NUM_THREADS=4 NX=3 NY=2 HELD=1 HS="$s" CKEVERY=200 "$out/held" 1 0 .04 "$K" "$h" ${HELD_T:-75} ${HELD_T0:-30} 128 71 "$out/r.bin" .0166667)
echo "$w"; echo "saved batches: $(ls "$out"/r.bin.b*.ck 2>/dev/null | wc -l) of 16 begun"
if [ "$w" = "finished exit 0" ] && [ -z "${HELD_T:-}" ]; then
  cp "$out/r.bin.sealed" "$here/sealed/$tag.sealed"; cp "$out/run.log" "$here/sealed/$tag.log"; (cd "$here/sealed" && sha256sum "$tag.sealed" > "$tag.sha256"); echo "filed in held/sealed/"
fi
