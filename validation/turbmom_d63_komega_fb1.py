"""D63 diagnostic, variant (B) f_beta = 1 (split from turbmom_d63_komega_edge.py, whose 50-min timeout cut it off).
Round jet only at two grids; the planar rows pass chi = None by default (sigma.similarity computes chi for the round
jet only), so f_beta = 1 leaves them unchanged by construction."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402
_orig = SG.komega_step
SG.komega_step = lambda *a, **k: _orig(*a, **{**k, "chi": None})
for n in (1001, 2001):
    r = SG.similarity("round_jet", closure="komega", n=n, iters=3000, init=None)
    print(f"fb1      round_jet : n {n}: S {r['S']:.4f} (conv {r['converged']}, drift {r.get('S_drift', float('nan')):.1e})")
