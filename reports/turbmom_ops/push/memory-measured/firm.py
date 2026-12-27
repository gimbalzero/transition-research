"""python firm.py OUT4.json OUT5.json OUT6.json (a missing set: '-') : the words of joint.py twice, with the intervals as they are and widened by 1.35 about their middle.
1.35 = the t value for 16 groups instead of 1.96, times sqrt(16/15), times the 20% that blocks of 6 to 10 windows gave over blocks of 3 (judge, finding 6). Fixed before any window ran.
A word is firm only if both runs give it; else it is told as 'won by a hair'. joint.py itself is unchanged."""
import json, subprocess, sys
import numpy as np
w = []
for i, p in enumerate(sys.argv[1:4]):
    if p == "-": w.append(p); continue
    j = json.load(open(p))
    for v in j["rows"].values(): d = np.array(v["draws"]); m = np.median(d); v["draws"] = np.clip(m + 1.35 * (d - m), -np.log(4), np.log(4)).tolist()
    w.append(p + ".wide.json"); json.dump(j, open(w[-1], "w"))
for name, a in (("INTERVALS AS THEY ARE", sys.argv[1:4]), ("INTERVALS WIDENED BY 1.35", w)): print("== " + name, flush=True); subprocess.run([sys.executable, "joint.py"] + a, check=True)
