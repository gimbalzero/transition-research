#!/bin/bash
# bash run_closures.sh ROUND OUT     finished lines in OUT are skipped
export OMP_NUM_THREADS=2; R=$1; O=$2; touch $O; H=$(dirname $0)
job(){ grep -q "^$1 $2 $3 $4 $5 " $O || { x=$(python $H/closures.py $R $1 $2 $3 $4 $5) && echo "$x" >> $O; }; }
export -f job; export R O H
for w in pairs form; do for c in M LM MS LMS S; do for s in "0.1 0.025 broad" "0.1 0.0125 broad" "0.05 0.025 broad" "0.05 0.025 narrow"; do
 case "$s:$c" in *narrow:M|*narrow:MS|*narrow:S) ;; *) echo $w $c $s;; esac; done; done; done | xargs -P 2 -L 1 bash -c 'job "$@"' _
