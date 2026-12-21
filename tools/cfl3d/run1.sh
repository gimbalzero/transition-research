#!/bin/bash
# run1.sh model grid(137|273|545|69) mseq ncyc_list
R=/tmp/claude-0/s/755704392552/scratchpad/cfl3d
m=$1; g=$2; ms=$3; nc=$4
case $g in 69) j=69;k=49;; 137) j=137;k=97;; 273) j=273;k=193;; 545) j=545;k=385;; esac
d=$R/runs/${m}_$g; mkdir -p $d; cd $d
ln -sf $R/grids/g$g.p3dbin flatplate_clust2.p3dbin
python3 -I $R/tools/gen_inp.py $m $j $k $ms $nc cfl3d.inp
export OMP_NUM_THREADS=1
( time $R/src/build/cfl/seq/cfl3d_seq < /dev/null > stdout.log 2>&1 ) 2> time.log
