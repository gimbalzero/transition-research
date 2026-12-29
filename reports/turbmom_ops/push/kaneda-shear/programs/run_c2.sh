cd /tmp/claude-0/s/452970497064/scratchpad/c2; export OMP_NUM_THREADS=2
while read r dk N dt; do echo "$r .03 $dk $N $dt"; ./endless .03 $dk $N $dt 1.6 lin_$r.txt 1 > linear_$r.log; ./endless_pairs .03 $dk $N $dt 1.6 > pairs_$r.log; ./endless .03 $dk $N $dt 1.6 form_$r.txt 0 > form_$r.log; done <<X
R5 .5 42 .05
R4 .5 56 .05
R2 .25 84 .05
R0 .25 84 .025
R1 .125 168 .05
R3 .25 84 .0125
X
echo done
