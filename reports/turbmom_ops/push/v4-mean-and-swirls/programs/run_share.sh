# run_share.sh DIR: the runs of share_lines.md, longest first, 4 at a time; called again, finished runs return at once and others go on.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; mkdir -p $1
{ for s in 1 2; do for a in all share; do echo C $a 8 $s; done; done
  for s in 1 2; do for a in all share own; do echo A $a 16 $s; done; done
  for s in 1 2; do echo B all 8 $s; echo B share 8 $s; echo B share 8 $s --border 1; done
  for s in 1 2; do for a in all share own; do echo A $a 8 $s; done; echo A true 1 $s; echo B true 1 $s; echo C true 1 $s; done
} | while read n a m s r; do echo "$n $a $m $s 600 $1 $r"; done | xargs -P 4 -L 1 python share_run.py
echo SHARE DONE
