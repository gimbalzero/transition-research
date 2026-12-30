#!/bin/bash
# CLOSED. bash make_draws.sh WORK checks|draws     NOT before Ada's word. Finished files are skipped; a hash of each goes to WORK/HASHES.txt
W=$1; H=$(cd $(dirname $0); pwd); R=$(git -C $H rev-parse --show-toplevel); mkdir -p $W; cd $W; cp $H/draws.py .
git -C $R show 645b27782:reports/turbmom_ops/push/v10-gas-of-swirls/yardstick/flow_D.py.txt > flowD.py
one(){ f=$3.npz; [ -f $f ] && exit 0; OMP_NUM_THREADS=1 python draws.py $1 $2 part_$f $4 $5 $6 && mv part_$f $f && sha256sum $f >> HASHES.txt || { echo "FAILED $f" >> HASHES.txt; exit 255; }; }      # 255: xargs starts nothing more
export -f one
{ if [ "$2" = checks ]; then for c in M LM MS LMS; do echo 61101 $c 61101_${c}_lo 128 2/3 1; echo 61101 $c 61101_${c}_fine 128 2/3 2; echo 61101 $c 61101_${c}_hi 192 2/3 2; done
  else for s in 61001 61002 61003 61004 61005 61006; do for c in M LM MS LMS; do echo $s $c ${s}_$c 256 1/3 1; done; done; fi; } | xargs -P 3 -L 1 bash -c 'one "$@"' _
