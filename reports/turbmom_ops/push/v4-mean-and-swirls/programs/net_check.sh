#!/bin/bash
# after the four full runs: time means and line 4 (a missing or broken run fails; nets 24 and 32 within 5%). Starts nothing.
# OLD 5% line of the first edition; verdict.py (2% rule) decides
R=$1; cd "$(dirname "$0")/.."; while pgrep -f "copies.py.*full_" >/dev/null; do sleep 5; done
python programs/read.py 100 $R/full_*053*.npz | tee logs/full.log.txt
python - <<'P'
import re
a={24:[],32:[]}
for l in open("logs/full.log.txt"):
    m=re.match(r"full_(\d+)_\S+ .*? A ([\d.]+)",l)
    if m: a[int(m[1])].append(float(m[2]))
ok=all(len(v)==2 for v in a.values())
if ok: x,y=[sum(v)/len(v) for v in a.values()]; ok=abs(x/y-1)<=.05; print("A",x,y,"ratio",x/y)
print("NET CHECK", "passed" if ok else "FAILED")
P
