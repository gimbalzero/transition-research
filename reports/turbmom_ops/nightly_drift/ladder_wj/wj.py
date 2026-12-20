import sys, warnings, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "validation"))
import turbmom_ladder as LAD
from turbmom import scorecard as SC
warnings.filterwarnings("ignore")
rule = sys.argv[1]
m = LAD.resolve(rule)
res = {}
for lab, over in (("P", {}), ("dx2", dict(wj_dx=0.0025))):
    t=time.time()
    raw = {("walljet", None): SC._call(m, "walljet", None, dict(LAD.PRIMARY, **over))[1]}
    v = SC.values(raw)
    res[lab] = v
    print(lab, {k: v[k] for k in v if "wall_jet" in k}, f"{time.time()-t:.0f}s", flush=True)
for k in ("S:wall_jet", "ym:wall_jet"):
    a, b = res["P"][k][0], res["dx2"][k][0]
    print(k, repr(a), repr(b), "ratio-1 =", a/b-1)
