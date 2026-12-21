#!/bin/bash
# runc.sh BIN dir : run cfl3d in dir (cfl3d.inp present), time it
export OMP_NUM_THREADS=1
cd $2; ( time $1 < /dev/null > stdout.log 2>&1 ) 2> time.log
