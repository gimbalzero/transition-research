#!/usr/bin/env bash
# the rest in its order, one after the other
cd "$(dirname "$0")"; w(){ ./go.sh $1; until grep -q "^DONE exit" logs/$1.log; do sleep 3; done; }
w NET32; python controls.py net > logs/net.log 2>&1; python verdict.py S0 > logs/verdict_S0.log 2>&1; python verdict.py MAIN net=1 > logs/verdict_MAIN.log 2>&1
w HALF; python -c "
from read0 import *
a,_=load('MAIN');b,_=load('HALF');print('half the step, 8 pairs, both signs: largest difference of any entry',abs(a[:8]-b).max())" > logs/half.log 2>&1
w C3; python controls.py C3 > logs/control_C3.log 2>&1
w C1; python verdict.py C1 > logs/verdict_C1.log 2>&1
