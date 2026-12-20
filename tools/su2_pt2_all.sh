#!/usr/bin/env bash
# Launch the principle-pt2 SU2 cross-check runs (reports/turbmom_ops/pt2_implement.md) through tools/run_resumable.sh.
#   tools/su2_pt2_all.sh channel|zpg|all      idempotent: call again after a restart to resume what is not DONE
cd "$(dirname "$0")/.." || exit 1
PY=.venv/bin/python
launch() {  # tag case dim grid chunk
  tools/run_resumable.sh "runs/pt2_su2/$1" "runs/pt2_su2/$1.log" "runs/pt2_su2/$1/restart_*.dat" -- \
    $PY tools/su2_pt2_run.py --case "$2" --dim "$3" --grid "$4" --chunk "$5" --cfl 1000 --maxiter "${6:-60000}" \
    --rundir "runs/pt2_su2/$1"
}
case "${1:-all}" in
  channel|all)
    launch pt2_channel550_2d_G1 channel550 2 G1 500
    launch pt2_channel550_2d_G2 channel550 2 G2 500
    launch pt2_channel550_3d_G1 channel550 3 G1 500 ;;&
  zpg|all)
    launch pt2_zpg_2d_G1 zpg 2 G1 1000 30000
    echo "pt2_zpg_2d_G2: start by hand after G1 converged: tools/su2_pt2_run.py --init-from runs/pt2_su2/pt2_zpg_2d_G1 ..." ;;
esac
