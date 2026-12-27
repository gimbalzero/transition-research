#!/usr/bin/env bash
# second setting up to the reading at S = 0; nothing sheared at full strength
cd "$(dirname "$0")"; export K="1 0 0"; ./go.sh B_S0; until grep -q "^DONE exit" logs/B_S0.log; do sleep 3; done
python verdict3.py s0 1 0 0 > logs/s0_B.log 2>&1
python ka_all.py 1 0 0 7.1042 2.2522 1,16 > logs/known_weak_B_100.log 2>&1; echo done > logs/before_main_done
