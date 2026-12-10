"""Result 95 (reports/turbmom_results/R95.md): shared pieces of the high-Reynolds-number boundary-layer marches.
Treatment (W) (klbl.march wall="klwidth"), inflow = Schlatter & Orlu DNS at Re_theta 670 (Result 88 recipe) on
bl.make_grid(ymax, n, y1=0.3), march to Re_theta 52000. Target: data/bl_zpg_oilfilm_nagib2007 (committed first)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
sys.path.insert(0, str(ROOT / "data" / "bl_zpg_oilfilm_nagib2007"))
import numpy as np
from turbmom import bl, klbl
import turbmom_r88_bl_march as R
import make_targets as T

_w = klbl.width
F = 2 ** -0.5
END = 52000.0
YMAX = 1.5e6
Y1 = 0.3
STATIONS = T.STATIONS
GRIDS = {"A": (320, 0.02), "B": (640, 0.02), "C": (640, 0.01)}
PAIRS = {"D7": ("D7  (T, 2T)", 1.0, None), "D23": ("D23 (T, T)", 1.0, 1.0), "D24": ("D24 (0.707T, 0.707T)", F, 1.0)}


def inflow(n, ymax=YMAX, rt="0670"):
    a, m = R.dns(rt)
    ut = np.sqrt(m["cf"] / 2); eta, yp, U = a[:, 0], a[:, 1], a[:, 2]
    kk = 0.5 * (a[:, 3]**2 + a[:, 4]**2 + a[:, 5]**2); kk[eta > 1.3] = 0.0
    y = bl.make_grid(ymax=ymax, n=n, y1=Y1); Y = y * ut
    u = np.interp(Y, yp, U, right=U[-1]) * ut; u /= u[-1]
    k = np.interp(Y, yp, kk, right=0.0) * ut**2
    return y, u, k


def march(f, ec, n, dxf, ymax=YMAX, end=END):
    klbl.width = lambda y, u, nut: f * _w(y, u, nut)
    y, u, k = inflow(n, ymax)
    with np.errstate(all="ignore"):
        r = klbl.march(u, k, y, end, a1=None, dx_frac=dxf, kinf=1e-8, const=dict(eps_cap=ec), wall="klwidth")
    return dict(Rt=np.array(r["Re_theta"]), cf=np.array(r["cf"]), H=np.array(r["H"]), d99=np.array(r["d99"]),
                it=int(np.max(r["it"])), y1=float(y[1]), ymax=float(y[-1]))


def at(res, rts):
    return {q: np.array([float(np.interp(rt, res["Rt"], res[q])) for rt in rts]) for q in ("cf", "H", "d99")}


def targets():
    out, _ = T.targets()
    return (np.array([r["cf"] for r in out]), np.array([r["H"] for r in out]),
            {k: np.array([r[k] for r in out]) for k in ("cf_osterlund", "cf_hrtf_nstap", "cf_hrtf_pitot")})


def dns_targets():
    tg = [R.dns(s)[1] for s in R.STATIONS]
    return np.array([t["Re_theta"] for t in tg]), np.array([t["cf"] for t in tg]), np.array([t["H"] for t in tg])


def fmt(v, w="+7.2f"):
    return " ".join(format(x, w) for x in v)


def report(key, res):
    """Print the table of one pair for grids A, B, C (res: grid -> march output). Returns fine-grid errors and flags."""
    lab = PAIRS[key][0]
    cft, Ht, sec = targets()
    rts = np.array(STATIONS, float)
    V = {g: at(res[g], rts) for g in res}
    print(f"== {lab}: errors % against the oil-film target (C_f) and the H target, Re_theta " + " ".join(f"{s:7d}" for s in STATIONS))
    for g in ("A", "B", "C"):
        n, dx = GRIDS[g]
        print(f"   grid {g} (n {n}, dx_frac {dx})  C_f " + fmt(100 * (V[g]["cf"] / cft - 1)))
        print(f"   grid {g} (n {n}, dx_frac {dx})  H   " + fmt(100 * (V[g]["H"] / Ht - 1)))
    conv = {}
    for q in ("cf", "H"):
        gA = 100 * np.abs(V["B"][q] / V["A"][q] - 1); gS = 100 * np.abs(V["C"][q] / V["B"][q] - 1)
        conv[q] = (gA <= 2.0) & (gS <= 2.0)
        print(f"   {q:2s} |B/A-1| % " + fmt(gA, "7.3f") + "   |C/B-1| % " + fmt(gS, "7.3f"))
    c = V["C"]
    ecf = 100 * (c["cf"] / cft - 1); eH = 100 * (c["H"] / Ht - 1)
    print("   grid C, C_f error vs secondary: Osterlund fit " + fmt(100 * (c["cf"] / sec["cf_osterlund"] - 1))
          + " | HRTF NSTAP " + fmt(100 * (c["cf"] / sec["cf_hrtf_nstap"] - 1)) + " | HRTF Pitot " + fmt(100 * (c["cf"] / sec["cf_hrtf_pitot"] - 1)))
    yp1 = res["C"]["y1"] * np.sqrt(c["cf"] / 2)
    print("   grid C first-point y+ " + fmt(yp1, "7.4f") + f" | ymax/delta99 at Re_theta 50000: {res['C']['ymax'] / c['d99'][-1]:.2f}"
          + f" | max Picard iterations {max(res[g]['it'] for g in res)}")
    print(f"   drift 27000->50000 (points): C_f {ecf[-1] - ecf[-2]:+.2f}, H {eH[-1] - eH[-2]:+.2f}"
          f" -> C_f {'stopped' if abs(ecf[-1] - ecf[-2]) < 1 else 'drifting'}, H {'stopped' if abs(eH[-1] - eH[-2]) < 1 else 'drifting'}")
    drt, dcf, dH = dns_targets()
    Vd = at(res["C"], drt)
    print("   continuity, Result 88 DNS stations Re_theta " + " ".join(f"{x:5.0f}" for x in drt))
    print("     C_f " + fmt(100 * (Vd["cf"] / dcf - 1), "+5.1f") + "\n     H   " + fmt(100 * (Vd["H"] / dH - 1), "+5.1f"))
    return ecf, eH, conv, yp1
