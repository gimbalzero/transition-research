"""Do kept states belong to the basis this machine makes?  The same question as tools/v2_bench_basis.py (Emmeline), for along.py's and run.py's kept states: energy and largest <uv> worked out in today's basis against what the run wrote down.
usage: basis_check.py <A|first> <.one or .state files>     prints relative differences only"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import pickle, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "src"))
from turbmom import v2_bench as B, v2_bench_run as Go
Kx, Kz, box, Nv = Go.SIZES["test" if sys.argv[1] == "first" else sys.argv[1]]; ch = B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / (20. if sys.argv[1] == "first" else 150.)); worst = 0; n = 0
for f in sys.argv[2:]:
    a = pickle.load(open(f, "rb"))
    if "m" not in a: print(Path(f).name, "has no record beside it; keys", sorted(a)[:12]); continue
    m = a["m"]; e, u = abs(ch.total(a["R"]) / m["energy"] - 1), abs(np.abs(ch.stress(a["R"])).max() / m["share"] - 1); worst = max(worst, e, u); n += 1
    if max(e, u) > 1e-9: print(Path(f).name, "BASIS DIFFERS: energy off by %.0e, largest <uv> by %.0e" % (e, u))
flip = [i for i in range(a["R"].shape[-1])]; R = a["R"].copy(); R[..., 1::2, :] *= -1; R[..., :, 1::2] *= -1
print(f"{n} states, off by at most {worst:.0e}. Control, every second function's sign turned: largest <uv> off by {abs(np.abs(ch.stress(R)).max() / np.abs(ch.stress(a['R'])).max() - 1):.2f}")
