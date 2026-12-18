import sys, numpy as np
from pathlib import Path
sys.argv = [sys.argv[0], sys.argv[1], "/dev/null"]
D = Path(sys.argv[1]) / "data"
exec(open("/tmp/claude-0/s/755704392552/scratchpad/inv2/screens_ssl.py").read().split("ref = {}")[0].split("out = []")[0])
def crest(y, s, i0, contrast=0.10):
    n = len(s); best = None
    for j in range(1, n - 1):
        if s[j] >= s[j-1] and s[j] >= s[j+1] and s[j] >= (1 + contrast) * s[:j].min():
            if best is None: best = j
    return best
for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
    z = np.load(D / "apg_bl_dns" / f"bobke2017_{case}.npz"); xs = z["x"]; et = []; con = []; n = 0
    for k, ii in enumerate(z["idx"]):
        if xs[ii] < 500 or xs[ii] > 2400: continue
        n += 1
        y, U = z["y"][k].astype(float), z["U"][k].astype(float); d99 = z["delta99"][ii]
        m = (y > 0) & (y <= 1.118 * d99)
        s = np.abs(np.gradient(U, y))[m]; j = crest(y[m], s, 0)
        if j is not None: et.append(y[m][j] / d99); con.append(s[j] / s[:j].min())
    print(case, n, len(et), (f"eta {min(et):.3f}-{max(et):.3f} contrast {min(con):.3f}-{max(con):.3f}" if et else ""))
