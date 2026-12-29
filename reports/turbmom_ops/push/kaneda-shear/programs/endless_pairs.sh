#!/usr/bin/env bash
# Checks of endless_pairs.cpp, rebuilt and rerun. Doesn't run it on version 10's flow with exchange on. usage: endless_pairs.sh workdir
set -e; w=$1; here=$(cd "$(dirname "$0")" && pwd); mkdir -p "$w"; F="-O3 -march=native -fopenmp -ffast-math -std=c++17"; for x in endless_pairs endless_pairs_test; do g++ $F -o "$w/$x" "$here/$x.cpp"; done; cd "$here"
python endless_pairs_check.py "$w/endless_pairs_test"
echo "# linear motion, version 10's start (mode 1): .1314 .2180 .2744 .3100"; "$w/endless_pairs" .03 .5 28 .05 1.6 1 | grep -E "^(0.4|0.8|1.2|1.6)000 u2"
echo "# made-up start, wd 1, viscosity .05, dk .4, 16 sizes: energy only moves"; "$w/endless_pairs" .05 .4 16 .05 .4 0 1 | grep " u2 "
echo "# stepping, made-up start wd 1, viscosity .08, dk .5, 20 sizes, t = .8, steps .1 .05 .025 .0125"; for d in .1 .05 .025 .0125; do "$w/endless_pairs" .08 .5 20 $d .8 0 1 | grep "^0.8000 u2"; done
