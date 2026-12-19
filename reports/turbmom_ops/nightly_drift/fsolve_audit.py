"""Run a validation script with scipy.optimize.fsolve wrapped: record ier and max |residual| of every call."""
import runpy, sys, warnings, collections
import numpy as np
import scipy.optimize as so
warnings.simplefilter("ignore")
orig = so.fsolve
CALLS = []
def wrapped(func, x0, args=(), **kw):
    full = kw.pop("full_output", False)
    r = orig(func, x0, args=args, full_output=True, **kw)
    CALLS.append((r[2], float(np.max(np.abs(r[1]["fvec"])))))
    return r if full else r[0]
so.fsolve = wrapped
script = sys.argv[1]
sys.argv = [script]
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    runpy.run_path(script, run_name="__main__")
bad = [c for c in CALLS if c[0] != 1]
big = [c for c in CALLS if c[1] > 1e-6]
print(f"{script}: {len(CALLS)} fsolve calls, ier!=1 in {len(bad)}, |residual|>1e-6 in {len(big)}, max residual {max(c[1] for c in CALLS):.1e}")
