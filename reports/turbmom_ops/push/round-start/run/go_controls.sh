#!/usr/bin/env bash
# copies the judge's and Sieglinde's programs out of the repository, runs all parts side by side
set -eu; cd "$(dirname "$0")"; : "${RSBUILD:?a scratch directory}"; export JUDGE=$RSBUILD/judge OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; mkdir -p "$JUDGE" logs
P=../../possible-from-start/judge_programs; for f in own a a_nets; do cp $P/$f.py.txt "$JUDGE/$f.py"; done; for f in check_bare kernel; do cp ../../next-form/programs/$f.py.txt "$JUDGE/$f.py"; done
sed -i 's/pj(mm)); out=s.mi<0/pj(mm))*s.__dict__.get("LV",1.); out=s.mi<0/' "$JUDGE/own.py"      # LV = 0: linear answers beyond the net are zero (dead)
python -c "import joined"
for p in known second box00 box01 box10 box11; do python controls.py $p > logs/c_$p.log 2>&1 & done; wait; cat logs/c_*.log
