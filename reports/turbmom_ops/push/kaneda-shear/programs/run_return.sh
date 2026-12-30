#!/usr/bin/env bash
# The runs of plan_return.md, section 4, and nothing else. run_return.sh workdir [again]     finished parts are kept, so call again after a break
#   first go: main run at step .05, 16 000 draws, seeds 1 to 8; step run at .025 beside .05, 2000 draws, seed 9
#   again (only if a batch of the main run ran off): main run at step .025, 8000 draws, seeds 11 to 18; the first is thrown away whole
set -e; w=$1; here=$(cd "$(dirname "$0")" && pwd); mkdir -p "$w"; g++ -O3 -march=native -fopenmp -ffast-math -std=c++17 -o "$w/draws_return" "$here/draws_return.cpp"; cd "$w"
one(){ [ -f "$1.log" ] && return; echo "draws_return $2 1 .03 .10 17.5 $3 40 16 $4 $5 $1.txt" > "$1.tmp"; ./draws_return $2 1 .03 .10 17.5 $3 40 16 $4 $5 "$1.txt" >> "$1.tmp"; mv "$1.tmp" "$1.log"; date -u +"%T $1" >> done.log; }
if [ "$2" = again ]; then for s in 11 12 13 14 15 16 17 18; do one main_$s main .025 1000 $s; done; else one step_9 step .025 2000 9; for s in 1 2 3 4 5 6 7 8; do one main_$s main .05 2000 $s; done; fi; echo done
