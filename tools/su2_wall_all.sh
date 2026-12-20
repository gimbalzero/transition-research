#!/usr/bin/env bash
# Batch of the v8 SU2 wall-row runs (reports/turbmom_ops/v8/plan.md), sequential (the container has 1 core).
# Launch and re-launch it with tools/run_resumable.sh; a run whose summary csv exists is skipped, and a run in
# progress resumes from its own state.json/restart (tools/su2_wall_run.py), so a restart loses at most one chunk.
#   tools/run_resumable.sh runs/v8_su2_wall/batch_PHASE runs/v8_su2_wall/batch_PHASE.log 'runs/v8_su2_wall/*/state.json' \
#       -- tools/su2_wall_all.sh PHASE
# PHASE: 2d (every planar row, G1 and G2, both models; pipe wedge G1 and G2), 3d (one row per family per model, G1),
# zpg (plate 2-D G1, G2 from G1, 3-D G1, both models), all (2d, zpg, 3d in that order).
set -u
cd "$(dirname "$0")/.."
OUT=reports/turbmom_ops/v8/su2_wall
PAR="channel186 channel550 channel934 channel2000 channel4179 open_channel181 open_channel541 open_channel994
open_channel1996 open_channel3009 open_channel6010 couette170 couette258 couette509 couette989 couette1033 couette1975
CP1 CP2 CP3"
PIPE="pipe496 pipe1132 pipe1972 pipe3027 pipe6008 pipe12055"
run() {  # row model dim grid
  local tag="$2_$1_$3d_$4"
  if [ -f "$OUT/$tag.csv" ]; then echo "skip $tag"; return; fi
  echo "start $tag $(date -u +%FT%TZ)"
  python3 tools/su2_wall_run.py --row "$1" --model "$2" --dim "$3" --grid "$4" --cfl 1000 --maxiter 60000 \
    | grep -E '^(DONE|resumed)' || echo "FAILED $tag"
}
zpg() {  # model dim grid [init-from rundir]
  local tag="$1_zpg_$2d_$3"
  if [ -f "$OUT/$tag.csv" ]; then echo "skip $tag"; return; fi
  echo "start $tag $(date -u +%FT%TZ)"
  python3 tools/su2_zpg_run.py --model "$1" --dim "$2" --grid "$3" ${4:+--init-from "$4"} \
    | grep -E '^(DONE|resumed)' || echo "FAILED $tag"
}
PH=${1:-2d}
[ "$PH" = all ] && PH="2d zpg 3d"
for ph in $PH; do
case "$ph" in
  zpg)
    for m in sa kw06; do zpg "$m" 2 G1; zpg "$m" 2 G2 "runs/v8_su2_wall/${m}_zpg_2d_G1"; done
    for m in sa kw06; do zpg "$m" 3 G1; done ;;
  2d)
    for grid in G1 G2; do for m in sa kw06; do
      for r in $PAR; do run "$r" "$m" 2 "$grid"; done
      for r in $PIPE; do run "$r" "$m" 3 "$grid"; done
    done; done ;;
  3d)
    for m in sa kw06; do for r in channel550 open_channel541 couette509 CP1; do run "$r" "$m" 3 G1; done; done ;;
esac
done
echo "batch ${1:-2d} complete"
