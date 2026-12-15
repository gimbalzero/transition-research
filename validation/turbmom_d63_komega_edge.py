"""D63 diagnostic (assumption test of ledger #79: "k-omega's jet/wake ratio is carried by edge cross-diffusion").
Existing Wilcox 2006 similarity solvers, defaults except: (A) sigma_d = 0 (KW06['sd']), (B) f_beta = 1 (chi dropped).
Plane jet, round jet, plane wake (sigma.similarity, n 1001 and 2001) and the r = 0.6 mixing layer
(sigma.mixing_layer_sim, n 2401 and 4801). Prediction frozen in reports/turbmom_derivations.md D63 before the run."""
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402

_orig_step = SG.komega_step
SD0 = SG.KW06["sd"]


def variant(v):
    SG.KW06["sd"] = SD0 if v != "sd0" else 0.0
    if v == "fb1":
        SG.komega_step = lambda *a, **k: _orig_step(*a, **{**k, "chi": None})
    else:
        SG.komega_step = _orig_step


def sim(kind, n):
    r = SG.similarity(kind, closure="komega", n=n, iters=3000, init=None)
    return r["S"], r["converged"], r.get("S_drift", float("nan"))


def ml(n):
    r = SG.mixing_layer_sim("komega", r=0.6, n=n)
    return r["S"], r.get("converged", None)


out = {}
for v in ("default", "sd0"):    # fb1: turbmom_d63_komega_fb1.py (split after the 50-min timeout)
    variant(v)
    row = {}
    for kind in ("plane_jet", "round_jet", "plane_wake"):
        a, b = sim(kind, 1001), sim(kind, 2001)
        row[kind] = (a, b)
        print(f"{v:8s} {kind:10s}: S {a[0]:.4f} (conv {a[1]}, drift {a[2]:.1e}) / {b[0]:.4f} (conv {b[1]}, drift {b[2]:.1e})")
    a, b = ml(2401), ml(4801)
    row["ml0.6"] = (a, b)
    print(f"{v:8s} ML r=0.6  : S {a[0]:.4f} (conv {a[1]}) / {b[0]:.4f} (conv {b[1]})")
    for g in (0, 1):
        print(f"{v:8s} grid {g}: wake/plane jet {row['plane_wake'][g][0] / row['plane_jet'][g][0]:.3f}; "
              f"round/plane jet {row['round_jet'][g][0] / row['plane_jet'][g][0]:.3f}")
    out[v] = row
variant("default")
