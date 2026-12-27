#!/usr/bin/env bash
# go_runs.sh S...: every run of the reading for these shears, two at a time, two cores each. Finished ones are kept, so calling it again resumes.
cd "$(dirname "$0")"; : "${RSBUILD:?a scratch directory}"; export NTH=2 OPENBLAS_NUM_THREADS=1; mkdir -p saved logs
for S in "$@"; do for f in free cap; do for x in "5 64 lin" "5 64 dead" "5 32 dead" "4 64 dead" "3 64 dead"; do echo $S $x $f; done; done; echo $S 5 64 dead 1c; done | xargs -P2 -L1 python run.py
