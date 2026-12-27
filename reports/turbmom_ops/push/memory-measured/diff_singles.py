"""ln f(answer) - ln f(two-time average), moving frame, from the json files of analyse.py (same draws for both). python diff_singles.py OUT1 OUT2 OUT3"""
import json, sys
import numpy as np
for i, p in enumerate(sys.argv[1:4]):
    r = json.load(open(p))["rows"]
    for w in ("2.5", "5", "8", "16"):
        a, q = (r[next(k for k in r if k.startswith("%s, waves %s to" % (n, w)))] for n in ("answer", "two-time average")); d = np.array(a["draws"]) - np.array(q["draws"]); m = np.median(d); lo, hi = np.percentile(d, [2.5, 97.5]); wl, wh = m + 1.35 * (np.percentile(d, [2.5, 97.5]) - m)
        print("set %d, waves from %-3s: %+.2f [%+.2f, %+.2f]; intervals widened by 1.35: [%+.2f, %+.2f]" % (i + 1, w, a["lnf"] - q["lnf"], lo, hi, wl, wh))
