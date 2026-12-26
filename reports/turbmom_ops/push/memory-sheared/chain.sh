#!/usr/bin/env bash
# chain.sh K DIR : sets A, C, B of the plan, one after the other, on one core. A resume skips what is done. No window starts after STOP (05:00 UTC, 27 December; a window takes under 10 minutes).
set -eu
cd "$(dirname "$0")"; k=$1; d=$2; export STOP=$(date -u -d "2026-12-27 05:00" +%s)
python -u srun.py  96 0.0169 0.5 $((110 + k)) 15 0.48 0.008 10 "$d/A" A 12
python -u srun.py 128 0.0118 0.5 $((130 + k)) 10 0.48 0.006 10 "$d/C" C 12
python -u srun.py  96 0.0169 0.5 $((120 + k)) 80 0.48 0.008 10 "$d/B" B 12
