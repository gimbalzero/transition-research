"""Exec a marginal-curvature-family script with the inner fsolve's ier and residual recorded at each solve() return."""
import sys, warnings, io, contextlib; warnings.simplefilter("ignore")
from pathlib import Path
p = Path(sys.argv[1]).resolve()
src = p.read_text()
old = "x = fsolve(lambda z: [profile(*z, F, cap)[0][-1], np.trapezoid(profile(*z, F, cap)[0], y) - 1], x, xtol=1e-12)"
new = old[:-1] + ", full_output=True); x, _inf, _ier, _m = x; LAST[:] = [_ier, float(np.max(np.abs(_inf['fvec'])))]"
ret = "    return abs(tau[0]), abs(tau[-1])"
if "turbmom_marginal_curvature.py\").read_text()" in src:      # curved_r1_marginal execs the solver's source
    src = src.replace('src = src.replace("Path(__file__)"', f'src = src.replace({old!r}, {new!r}).replace({ret!r}, {ret.replace("    return", "    FINAL.append((Rc, Re_b, beta, marginal, *LAST)); return")!r})\nsrc = src.replace("Path(__file__)"')
else:
    assert old in src and ret in src
    src = src.replace(old, new).replace(ret, "    FINAL.append((Rc, Re_b, beta, marginal, *LAST))\n" + ret)
LAST, FINAL = [], []
g = dict(__name__="__main__", __file__=str(p), LAST=LAST, FINAL=FINAL)
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src, str(p), "exec"), g)
bad = [f for f in FINAL if f[4] != 1 or f[5] > 1e-6]
print(f"{p.name}: {len(FINAL)} solves; final inner fsolve failed (ier!=1 or |residual|>1e-6) in {len(bad)}")
for f in bad:
    print(f"   r_c {f[0]:g} Re_b {f[1]:g} beta {f[2]:g} marginal {f[3]}: ier {f[4]} |residual| {f[5]:.1e}")
