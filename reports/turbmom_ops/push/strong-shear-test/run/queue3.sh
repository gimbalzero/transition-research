#!/usr/bin/env bash
# second setting: the sheared draws, once; read only when net check and half step are there
cd "$(dirname "$0")"; export K="1 0 0"; for r in B_MAIN B_NET32 B_HALF; do ./go.sh $r; until grep -q "^DONE exit" logs/$r.log; do sleep 3; done; done
python verdict3.py main 1 0 0 > logs/verdict_B.log 2>&1; echo "exit $?" >> logs/verdict_B.log
