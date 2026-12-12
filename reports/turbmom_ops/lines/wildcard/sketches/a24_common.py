"""Audition 24 (H6, wall blocking; frozen in STATE.md at 0dc586c): shared loaders. No statistic is computed here.
Free-shear stations are returned oriented as the a17 code expects (U increasing with y, production positive at the stress
peak); wall-bounded stations are the columns earlier auditions scored (a17, a18, a20, a22, a23), with the wall positions
needed for d_wall."""
import csv, glob, io, contextlib, importlib.util, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("a17", os.path.join(HERE, "a17_class_i.py")); A = importlib.util.module_from_spec(spec)
_src = open(os.path.join(HERE, "a17_class_i.py")).read(); _src = _src[: _src.index("LO, HI = 1 / 1.44, 1.44")]   # functions and load only
_cwd = os.getcwd(); os.chdir(HERE)
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(_src, "a17_class_i.py", "exec"), A.__dict__)
os.chdir(_cwd)
R = os.path.join(HERE, A.R)
NU0 = 1e-9      # stands for "viscous stress negligible" where the data carry no Reynolds number in their own units


# ---------------------------------------------------------------- free shear: orientation (declared conventions)
def orient(y, U, uv, kind, side=+1):
    """kind 'ml': the monotone U segment between argmin U and argmax U. kind 'jet'/'wake': the half-profile from the
    centreline (U max for a jet, U min for a wake) outward on side (+1: +y, -1: -y). Then y is mirrored if needed so that
    U increases with y, and the sign of uv is set so that -uv > 0 at the |uv| peak (production positive)."""
    y, U, uv = map(np.asarray, (y, U, uv)); o = np.argsort(y); y, U, uv = y[o], U[o], uv[o]
    if kind == "ml":
        i, j = sorted((int(np.argmin(U)), int(np.argmax(U)))); y, U, uv = y[i: j + 1], U[i: j + 1], uv[i: j + 1]
    else:
        c = int(np.argmax(U)) if kind == "jet" else int(np.argmin(U))
        s = slice(c, None) if side > 0 else slice(0, c + 1); y, U, uv = y[s], U[s], uv[s]
    if U[-1] < U[0]:
        y = -y[::-1]; U = U[::-1]; uv = uv[::-1]
    k = int(np.argmax(np.abs(uv)))
    if uv[k] > 0: uv = -uv
    return y, U, uv


def _shl05(case):
    out = []
    files = sorted(glob.glob(R + f"free_shear_r85/rogers_moser1994_shl05/{case}/uvw.*"), key=lambda f: int(f.rsplit(".", 1)[1]))
    for f in files:
        txt = open(f).read().split("---End of Header---", 1)[1]
        rows = [l.split() for l in txt.splitlines() if l.strip() and not l.lstrip().startswith("#")]
        a = np.array([[float(v) for v in r[:7]] for r in rows])
        out.append(dict(label=os.path.basename(f), y=a[:, 0], U=a[:, 1], uv=a[:, 6], nu=1 / 800.0))
    return out


def _mehta(n):
    out = []; cur = None; lab = None
    for l in open(R + f"mixing_layer_mehta1991/SHL02_C0{n}.dat"):
        if "LEGEND" in l:
            if cur: out.append((lab, np.array(cur)))
            lab = l.split("=", 1)[1].strip().strip("'"); cur = []
        elif cur is not None:
            p = l.split()
            try: cur.append([float(v) for v in p[:9]])
            except ValueError: pass
    if cur: out.append((lab, np.array(cur)))
    return [dict(label=lb, y=a[:, 0], U=a[:, 1], uv=a[:, 5], nu=NU0) for lb, a in out if len(a)]


def _hcg():
    a = np.genfromtxt(R + "round_jet_hcg1994/profiles_lda.csv", delimiter=",", names=True)
    return [dict(label="LDA fit", y=a["eta"], U=a["U_Uc"], uv=a["uv_Uc2"], nu=NU0)]


def _vrh():
    rows = [r for r in csv.reader(l for l in open(R + "plane_jet_temporal/vrh2014_fig4.csv") if not l.startswith("#"))][1:]
    b = {round(float(x), 3): float(v) for p, x, v in rows if p == "b"}; c = {round(float(x), 3): float(v) for p, x, v in rows if p == "c"}
    ys = sorted(set(b) & set(c))
    return [dict(label="fig4 b,c", y=np.array(ys), U=np.array([b[k] for k in ys]), uv=np.array([c[k] for k in ys]), nu=NU0)]


def _cim():
    a = np.genfromtxt([l for l in open(R + "plane_jet_temporal/cimarelli2021_fig4.csv") if not l.startswith("#")], delimiter=",", names=True)
    return [dict(label="fig4 t=120", y=a["z"], U=a["U"], uv=a["phi13"], nu=1.0)]


def free_shear():
    """name -> dict(tier, kind, plane, stations: list of raw stations, primary: indices)"""
    F = {}
    for case in ("case1", "case2", "case3"):
        st = _shl05(case); n = len(st)
        F[f"RM94 SHL05 {case}"] = dict(tier="A", kind="ml", plane=True, stations=st, primary=list(range(n // 2, n)))
    for n in range(1, 6):
        st = _mehta(n); F[f"Mehta SHL02 C0{n}"] = dict(tier="A", kind="ml", plane=True, stations=st, primary=list(range(len(st))))
    F["HCG94 round jet"] = dict(tier="A-round", kind="jet", plane=False, stations=_hcg(), primary=[0])
    F["vRH14 temporal jet"] = dict(tier="B", kind="jet", plane=True, stations=_vrh(), primary=[0])
    F["Cimarelli21 temporal jet"] = dict(tier="B", kind="jet", plane=True, stations=_cim(), primary=[0])
    return F


def raw_points_in_window(y, U, uv):
    """the frozen data precondition: raw points within +-delta_omega of the stress peak (same delta_omega and peak as sep_set)"""
    dU = np.convolve(np.gradient(U, y), [.25, .5, .25], "same"); kmin, kmax = int(np.argmin(U)), int(np.argmax(U))
    dw = (U[kmax] - U[kmin]) / np.max(dU[kmin:kmax + 1]); ypk = y[int(np.argmax(-uv))]
    return int(np.sum(np.abs(y - ypk) <= dw)), dw, ypk


# ---------------------------------------------------------------- wall-bounded stations (Part 2)
def _imp(sub, mod):
    sys.path.insert(0, R + sub); return __import__(mod)


def wall_cases():
    """case -> list of dict(x, y, U, uv, nu, y_wall, U0, y_top, U_top, Umax); profiles truncated at argmax U as before"""
    out = {}
    def add(case, x, y, U, uv, nu, y_wall):
        y, U, uv = map(np.asarray, (y, U, uv)); km = int(np.argmax(U))
        out.setdefault(case, []).append(dict(x=x, y=y[: km + 1], U=U[: km + 1], uv=uv[: km + 1], nu=nu, y_wall=y_wall,
                                             U0=U[0], y_top=y[-1], U_top=U[-1], Umax=U[km]))
    RK = _imp("periodic_hill_krank2018", "read_krank")
    for re_ in (5600, 10595):
        for n in (2, 3, 4, 5, 6):
            d = RK.station(re_, n); add(f"hill {re_}", float(np.ravel(d["x_H"])[0]), d["y_H"], d["U"], d["uv"], 1.0 / re_, None)
    RU = _imp("hump_uzun2017_wrles", "read_uzun"); C = RU.columns()
    for xt in np.round(np.arange(0.66, 1.101, 0.02), 2):
        c = C[xt]; add("hump WRLES", float(xt), c["y_c"], c["U"], c["uv"], 1.0 / 936000, float(c["y_wall_c"][0]))
    RL = _imp("backstep_le_moin_kim1997", "read_lmk")
    for n in (360, 411):
        p = RL.profile(n); add("step DNS", float(np.ravel(p["x_h"])[0]), p["y_h"], p["U"], p["uv"], 1.0 / 5100, None)
    RC = _imp("curvedstep_bentaleb2012_les", "read_cbfs"); C = RC.columns()
    for x in [x for x in sorted(C) if 0.812 < x < 4.348]:
        c = C[x]; add("curved step", x, c["y"], c["U"], c["uv"], 1.0 / 13700, float(c["y"][0] - c["d"][0]))
    RS = _imp("separation_bubble_coleman2018", "read_crs")
    for CASE, XS, LB, nu in (("C", -1.439, 1.838, 1 / 80000), ("A", -0.849, 1.272, 1 / 40000), ("B", -1.198, 1.415, 1 / 40000)):
        C = RS.columns(CASE); keys = np.array(sorted(C))
        for x in [float(keys[np.argmin(abs(keys - (XS + k * LB / 20)))]) for k in range(1, 20)]:
            c = C[x]; add(f"Coleman {CASE}", x, c["y"], c["U"], c["uv"], nu, 0.0)
    RP = _imp("periodic_hills_parameterized_xiao2020", "read_phx")
    for name in RP.cases():
        r = RP.case(name)
        if "columns" not in r: continue
        for c in r["columns"][1:20]:
            x = float(np.ravel(c["x"])[0]); add(f"Xiao {name}", x, c["y"], c["U"], c["uv"], 1 / RP.RE, float(np.interp(x, r["x"], r["y_wall"])))
    return out


def d_wall(st, reader_wall=False):
    """frozen rule (STATE 0dc586c): distance from the stress peak to the nearest bounding wall. Lower wall: the profile's
    first point y[0] (fork reader_wall=True: the reader's wall position where it gives one). Upper wall (the hills' channel
    top) counted where the full profile ends at a no-slip wall (|U_top| < 0.05 U_max)."""
    n, dw, ypk = raw_points_in_window(np.sort(st["y"]), st["U"][np.argsort(st["y"])], st["uv"][np.argsort(st["y"])])
    yw = st["y_wall"] if (reader_wall and st["y_wall"] is not None) else st["y"][0]
    d = ypk - yw
    if abs(st["U_top"]) < 0.05 * abs(st["Umax"]): d = min(d, st["y_top"] - ypk)
    return d, dw, ypk
