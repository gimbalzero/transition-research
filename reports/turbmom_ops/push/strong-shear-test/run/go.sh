#!/usr/bin/env bash
# The runs in their order, each resumable from its finished blocks (tools/run_resumable.sh). tau0 = 1.1261, S = 7.1042, last age 2 tau0 = 2.2522.
#   go.sh MAIN | NET32 | HALF | C3 | C1 | C2       call again after a stop: finished blocks are kept
cd "$(dirname "$0")"; T=../../../../../tools/run_resumable.sh; P=${PIDDIR:-/tmp/claude-0/s/035483195822/scratchpad}; export NREC=16
case $1 in
 MAIN)  a="6 7.1042 2.2522 24 96 200 8001";;
 NET32) a="6 7.1042 2.2522 32 96 20 8001 M=24";;
 HALF)  a="6 7.1042 2.2522 24 192 8 8001";;
 C3)    a="6 7.1042 2.2522 24 96 200 8003 fixed=1";;
 C2)    a="6 7.1042 2.2522 32 96 200 8001 full=1";;
 C1)    a="3 7.1042 2.2522 24 96 200 8013";;
esac
$T $P/$1 logs/$1.log "draws/$1/b*.npz" -- python run_exact.py $1 1 0 1 $a
