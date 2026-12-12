"""Audition 27 helpers (instrument check frozen at db38adc): the a24 per-flow statistic at the three windows, and R-rel."""
import numpy as np
import a24_common as C
src = open("a24_h6_wallblock.py").read(); src = src[: src.index("F = C.free_shear()")]
M = {}; exec(compile(src, "a24_h6_wallblock.py", "exec"), M)
A = C.A; WINDOWS = (0.05, 0.1, 0.2)
REF = {wf: M["reference"](wf) for wf in WINDOWS}
def read(stations, kind=None):
    """stations: list of (y, U, uv, nu); kind None = wall-type (already truncated), else a24 orient kind. Returns
    {wf: (statistic, n_points, n_stations)}; the a24 data rule (>= 8 raw points within +-delta_omega) applies."""
    out = {}
    for wf in WINDOWS:
        cs = []
        for y, U, uv, nu in stations:
            if kind is not None:
                y, U, uv = C.orient(y, U, uv, kind, +1)
            if len(y) < 4: continue
            try:
                n, dw, ypk = C.raw_points_in_window(np.asarray(y), np.asarray(U), np.asarray(uv))
            except Exception:
                continue
            if not np.isfinite(dw) or n < 8: continue
            cs.append(A.sep_set(np.asarray(y), np.asarray(U), np.asarray(uv), nu, wf))
        st, npt, how = M["flow_stat"](cs, REF[wf]) if cs else (np.nan, 0, "-")
        out[wf] = (st, npt, len(cs))
    return out
def rrel(r):
    v = [r[w][0] for w in WINDOWS]
    if not all(np.isfinite(v)) or min(v) <= 0: return False, np.inf
    f = max(v) / min(v); return f <= 1.3, f
