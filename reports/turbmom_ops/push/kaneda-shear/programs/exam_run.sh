#!/usr/bin/env bash
# Carrying exam (push/v3-motion/exam_22.md, sections 4 to 6). usage: exam_run.sh checks|ride|runs workdir      builds round.cpp fresh; finished runs are skipped, so call again after a break
set -e; what=$1; w=$2; here=$(cd "$(dirname "$0")" && pwd); mkdir -p "$w"; cd "$w"; [ -x round ] || g++ -O3 -march=native -fopenmp -ffast-math -std=c++17 -o round "$here/round.cpp"
start(){ [ -f "$1.txt" ] || python "$here/exam_start.py" "$2" "$3" "$1.txt" $4 | tee -a starts.log; }          # name dk sizes "V a b"
go(){ [ -f "$1.log" ] && return; ./round $2 .03 $3 $4 $5 1.2 $6.txt $7 ${8:-0} > "$1.tmp"; mv "$1.tmp" "$1.log"; echo "$1: $(tail -1 "$1.log" | cut -c1-22) ..." >> done.log; }   # name who dk sizes step start band ride
BR=".126 .386"; NA=".189 .329"; LO=".063 .193"
if [ "$what" = checks ]; then
  start s_n .025 280; start s_b .025 280 "1 $BR"; start l_n .0125 560; start l_b .0125 560 "1 $LO"
  for c in form pairs; do go ii_${c}_s0 $c .025 280 .025 s_n 1.5:7; go ii_${c}_s1 $c .025 280 .025 s_b 1.5:7; go ii_${c}_l0 $c .0125 560 .025 l_n 1.5:7; go ii_${c}_l1 $c .0125 560 .025 l_b 1.5:7; done
  go ii_ride pairs .025 280 .025 s_n 1.5:7 1
elif [ "$what" = ride ]; then
  start n_025 .025 560; go ride_0 pairs .025 560 .025 n_025 1.5:10; go ride_1 pairs .025 560 .025 n_025 1.5:10 1
else
  while read r dk n dt hump; do for V in 0 1 3; do h=$BR; [ $hump = narrow ] && h=$NA; s=start_${dk}_${n}_${V}_$hump; if [ $V = 0 ]; then s=start_${dk}_${n}_0; start $s $dk $n; else start $s $dk $n "$V $h"; fi
      for c in form pairs $([ $r = R0 ] && echo bare); do [ $r$V = R40 ] && continue; go ${r}_${c}_V$V $c $dk $n $dt $s 1.5:10; done; done; done <<X
R0 .025 560 .025 broad
R1 .05 280 .025 broad
R2 .05 280 .0125 broad
R3 .05 420 .025 broad
R4 .025 560 .025 narrow
X
fi; echo "$what done"
