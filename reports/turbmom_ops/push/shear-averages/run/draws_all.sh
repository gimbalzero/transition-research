#!/bin/bash
# all exact draws of one start, in the frozen order: S = 0 first, then shear (page.md section 4); ages from read.py last (1.5 tau0 everywhere). usage: draws_all.sh START
set -e
for d in 1 2; do for f in 1 2; do python draws.py $1 $d 0 $f 1.5 wide; done; done
for sh in 2 4; do for d in 1 2; do for st in wide low; do for f in 1 2; do python draws.py $1 $d $sh $f 1.5 $st; done; done; done; done
