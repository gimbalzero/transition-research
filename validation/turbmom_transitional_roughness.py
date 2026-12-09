"""Result 49: transitional roughness with a second geometry input.

Rule (fixed before solving, see the plan report): Result 39 rule 2 (origin d0 = 0.0396 k_s in the length,
damping shifted by k_s) multiplied by the fraction of Rayleigh-distributed roughness peaks of r.m.s. k_rms
that protrude through a viscous sublayer of height cv*A:
    g = exp(-(cv A / krms+)^2 / 2),   krms+ = (krms/ks) ks+.
One constant cv, fixed on ONE surface: G24 at Re_tau = 250 (ks+ = 26.25, Delta U+ = 3.30).
Held out: grit-blasted (8 DNS points), graphite (7), G24 (3), sinusoid Lambda = 0.18 (1),
Barros et al. 2018 (3 surfaces, digitised), Nikuradse (323 rows, sand geometry idealised).

    python validation/turbmom_transitional_roughness.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import rans1d, principle

ROOT = Path(__file__).resolve().parents[1]
DD = ROOT / "data/rough_wall_transitional"
C = dict(principle.CONST, q=0.352)
A = C["A"]
D0 = 0.0396                       # Result 39 rule 2, fixed on Nikuradse r/k = 60 (fully rough)
out = []
say = lambda s="": (print(s), out.append(s))

# ------------------------------------------------------------------ sand idealisation
def monolayer_stats(n=400):
    """Hexagonally close-packed monolayer of unit spheres on a plate: krms/D, Sk, ES of the top envelope."""
    r = 0.5
    X, Y = np.meshgrid(np.linspace(0, 1, n, endpoint=False),
                       np.linspace(0, np.sqrt(3), int(n * np.sqrt(3)), endpoint=False))
    Z = np.zeros_like(X)
    for i in range(-2, 4):
        for j in range(-2, 5):
            cx, cy = i + 0.5 * j, j * np.sqrt(3) / 2
            d2 = (X - cx) ** 2 + (Y - cy) ** 2
            Z = np.maximum(Z, np.where(d2 < r * r, r + np.sqrt(np.clip(r * r - d2, 0, None)), 0.0))
    h = Z.ravel()
    gx = np.clip(np.abs(np.gradient(Z, X[0, 1] - X[0, 0], axis=1)), 0, 50)
    return h.std(), ((h - h.mean()) ** 3).mean() / h.std() ** 3, gx.mean()


# ------------------------------------------------------------------ data
surf = {}
for line in open(DD / "surfaces.dat"):
    if line.startswith("#") or not line.strip():
        continue
    w = line.split()
    surf[w[0]] = dict(r=float(w[1]), Sk=float(w[2]), ES=float(w[3]))
pts = []                                           # (id, Re_tau, ks+, dU, Ub0)
for line in open(DD / "dns_points.dat"):
    if line.startswith("#") or not line.strip():
        continue
    w = line.split()
    pts.append((w[0], float(w[1]), float(w[3]), float(w[4]), float(w[6])))
H_HALF_UM = 12500.0                                # Barros: H = 25 mm channel
ks_um = dict(barros_p05=53.0, barros_p10=33.5, barros_p15=21.0)
for line in open(DD / "barros2018_digitized.dat"):
    if line.startswith("#") or not line.strip():
        continue
    w = line.split()
    ksp, dU = float(w[1]), float(w[2])
    if ksp < 0.4:
        continue
    pts.append((w[0], ksp * H_HALF_UM / ks_um[w[0]], ksp, dU, np.nan))

# ------------------------------------------------------------------ model
_smooth = {}


def smooth_Ub(rt, geom="channel"):
    key = (round(rt, 3), geom)
    if key not in _smooth:
        _smooth[key] = rans1d.solve(principle.closure(C, None), geom, rt, yp=rans1d.grid(rt, n=500))["Ub"]
    return _smooth[key]


def rough_dict(rule, ksp, ratio, cv):
    if rule == "rule2":
        return dict(ks_plus=ksp, d0=D0, dD=1.0)
    if rule == "rule1":
        return dict(ks_plus=ksp, d0=0.0513)
    if rule == "switch":
        return dict(ks_plus=ksp, d0=D0, dD=1.0, krms_plus=ratio * ksp, cv=cv)
    if rule == "switch_ks":                    # control: every surface gets G24's krms/ks (g depends on ks+ only)
        return dict(ks_plus=ksp, d0=D0, dD=1.0, krms_plus=R_CONTROL * ksp, cv=cv)
    if rule == "cebeci":
        dy = max(0.9 * (np.sqrt(ksp) - ksp * np.exp(-ksp / 6.0)), 0.0)
        return dict(ks_plus=ksp, d0=dy / ksp)
    raise ValueError(rule)


def dU_model(rule, ksp, ratio, rt, cv=None, geom="channel"):
    rt = max(rt, 90.0)
    s = rans1d.solve(principle.closure(C, rough_dict(rule, ksp, ratio, cv)), geom, rt, yp=rans1d.grid(rt, n=500))
    return smooth_Ub(rt, geom) - s["Ub"]


def colebrook_dU(ksp):
    return np.log(1 + 0.3 * ksp) / 0.4


# ------------------------------------------------------------------ calibration (one surface)
mono = monolayer_stats()
say(f"Sand idealisation (hex close-packed sphere monolayer, gaps to the plate): krms/D = {mono[0]:.3f}, "
    f"Sk = {mono[1]:+.2f}, ES = {mono[2]:.2f}")
cal = ("g24", 250.0, 26.25, 3.30)
r_g24 = surf["g24"]["r"]
R_CONTROL = r_g24
CV = brentq(lambda c: dU_model("switch", cal[2], r_g24, cal[1], c) - cal[3], 0.05, 3.0, xtol=1e-5)
say(f"Calibration: G24, Re_tau 250, ks+ 26.25, Delta U+ 3.30 -> cv = {CV:.4f}  "
    f"(sublayer height cv*A = {CV * A:.1f} wall units; g = 1/2 at krms+ = {CV * A / np.sqrt(2 * np.log(2)):.1f})")
say(f"   check: rule 2 (g = 1) gives {dU_model('rule2', 26.25, 0, 250):.2f} on the calibration point")
say("")

# ------------------------------------------------------------------ A. held-out surfaces (DNS + experiment)
RULES = [("switch", "switch rule (cv fixed)"), ("switch_ks", "control: no geometry"), ("rule2", "R39 rule 2"), ("rule1", "R39 rule 1"),
         ("cebeci", "Cebeci-Chang"), ("colebrook", "Colebrook")]
rows = []
for sid, rt, ksp, dU, Ub0 in pts:
    if (sid, rt, ksp) == ("g24", 250.0, 26.25):
        continue
    ratio = surf[sid]["r"]
    pred = {}
    for key, _ in RULES:
        pred[key] = colebrook_dU(ksp) if key == "colebrook" else dU_model(key, ksp, ratio, rt, CV)
    ub0 = Ub0 if np.isfinite(Ub0) else smooth_Ub(max(rt, 90.0))
    rows.append(dict(sid=sid, rt=rt, ksp=ksp, dU=dU, ub0=ub0, pred=pred, g=np.exp(-0.5 * (CV * A / (ratio * ksp)) ** 2)))

say("A. Held-out points (DNS tables and digitised experiment). Delta U+ model - data; Cf error = Cf_model/Cf_data - 1")
say("   at matched Re_tau with Cf = 2/(Ub0+ - Delta U+)^2 (Ub0+ the source's smooth bulk velocity, else the smooth principle's).")
say(f"   {'surface':11s} {'Re_tau':>7s} {'ks+':>6s} {'krms+':>6s} {'g':>5s} | {'dU data':>7s} {'switch':>6s} {'noGeo':>6s} {'rule2':>6s} {'rule1':>6s} {'CebCh':>6s} {'Colebr':>6s}")
for r in rows:
    if r["sid"].startswith("barros"):
        continue
    p = r["pred"]
    say(f"   {r['sid']:11s} {r['rt']:7.0f} {r['ksp']:6.1f} {surf[r['sid']]['r'] * r['ksp']:6.1f} {r['g']:5.2f} | {r['dU']:7.2f} "
        f"{p['switch']:6.2f} {p['switch_ks']:6.2f} {p['rule2']:6.2f} {p['rule1']:6.2f} {p['cebeci']:6.2f} {p['colebrook']:6.2f}")
say("   Barros et al. 2018 (digitised), binned by ks+:")
for sid in ("barros_p05", "barros_p10", "barros_p15"):
    rr = [r for r in rows if r["sid"] == sid]
    for a, b in [(0.4, 2), (2, 5), (5, 10), (10, 20), (20, 40)]:
        m = [r for r in rr if a <= r["ksp"] < b]
        if not m:
            continue
        f = lambda k: np.mean([r["pred"][k] if k != "dU" else r["dU"] for r in m])
        say(f"   {sid:11s} ks+ {a:4.1f}-{b:<4.0f} n={len(m):2d} krms+ {surf[sid]['r'] * np.mean([r['ksp'] for r in m]):5.1f} | "
            f"{f('dU'):7.2f} {f('switch'):6.2f} {f('switch_ks'):6.2f} {f('rule2'):6.2f} {f('rule1'):6.2f} {f('cebeci'):6.2f} {f('colebrook'):6.2f}")
say("")


def cf_err(r, key):
    cfd = 2 / (r["ub0"] - r["dU"]) ** 2
    cfm = 2 / (r["ub0"] - r["pred"][key]) ** 2
    return cfm / cfd - 1


groups = [("grit", lambda r: r["sid"] == "grit"), ("graphite", lambda r: r["sid"] == "graphite"),
          ("G24 (3 held out)", lambda r: r["sid"] == "g24"), ("sinusoid L=0.18", lambda r: r["sid"] == "sinus018"),
          ("Barros P=-0.5", lambda r: r["sid"] == "barros_p05"), ("Barros P=-1.0", lambda r: r["sid"] == "barros_p10"),
          ("Barros P=-1.5", lambda r: r["sid"] == "barros_p15")]
say("   Summary, transitional range 5 <= ks+ < 70 only: mean |Delta U+ error| (mean signed) and mean |Cf error| %")
say(f"   {'group':17s} {'n':>3s} | " + " | ".join(f"{lab:>20s}" for _, lab in RULES))
summ = {}
for lab, sel in groups + [("ALL held out", lambda r: True)]:
    m = [r for r in rows if sel(r) and 5 <= r["ksp"] < 70]
    if not m:
        continue
    cells = []
    for key, _ in RULES:
        e = np.array([r["pred"][key] - r["dU"] for r in m])
        c = np.array([cf_err(r, key) for r in m]) * 100
        summ[(lab, key)] = np.mean(np.abs(e))
        cells.append(f"{np.mean(np.abs(e)):4.2f} ({np.mean(e):+5.2f}) {np.mean(np.abs(c)):4.1f}%")
    say(f"   {lab:17s} {len(m):3d} | " + " | ".join(f"{c:>20s}" for c in cells))
say("   Same, all ks+ (hydraulically smooth to fully rough):")
for lab, sel in groups + [("ALL held out", lambda r: True)]:
    m = [r for r in rows if sel(r)]
    cells = []
    for key, _ in RULES:
        e = np.array([r["pred"][key] - r["dU"] for r in m])
        c = np.array([cf_err(r, key) for r in m]) * 100
        cells.append(f"{np.mean(np.abs(e)):4.2f} ({np.mean(e):+5.2f}) {np.mean(np.abs(c)):4.1f}%")
    say(f"   {lab:17s} {len(m):3d} | " + " | ".join(f"{c:>20s}" for c in cells))
say("")

# ------------------------------------------------------------------ B. Nikuradse (pipe), held out
N = np.loadtxt(ROOT / "data/rough_wall/nikuradse_friction.dat")
rk_all, Re, lam, ksp_d = N[:, 0], 10 ** N[:, 1], 10 ** N[:, 2] / 100, 10 ** N[:, 3]


def prandtl_smooth(Re_):
    x = 0.02
    for _ in range(100):
        x = (2.0 * np.log10(Re_ * np.sqrt(x)) - 0.8) ** -2
    return x


def delta_U(Re_, lams):
    o = []
    for R_, l in zip(Re_, lams):
        rt = R_ * np.sqrt(l / 8) / 2
        Rs = brentq(lambda R: R * np.sqrt(prandtl_smooth(R) / 8) / 2 - rt, 300, 1e9)
        o.append(np.sqrt(8 / prandtl_smooth(Rs)) - np.sqrt(8 / l))
    return np.array(o)


def nik_lambda(rough_of_ksp):
    out_ = np.zeros_like(lam)
    grid = np.geomspace(60, 40000, 36)
    for rk in sorted(set(rk_all)):
        m = rk_all == rk
        Reb, lm = [], []
        for rt in grid:
            s = rans1d.solve(principle.closure(C, rough_of_ksp(rt / rk)), "pipe", rt, yp=rans1d.grid(rt, n=500))
            Reb.append(2 * s["Ub"] * rt); lm.append(8 / s["Ub"] ** 2)
        out_[m] = np.exp(np.interp(np.log(Re[m]), np.log(Reb), np.log(lm)))
    return out_


say("B. Nikuradse sand, all 324 rows held out (pipe). lambda error = model/data - 1; Delta U+ as in Result 39.")
nik = {"switch, krms/ks = %.3f (monolayer)" % mono[0]: lambda k: rough_dict("switch", k, mono[0], CV),
       "switch, krms/ks = 0.247 (grit surrogate)": lambda k: rough_dict("switch", k, 0.247, CV),
       "control: krms/ks = G24 value": lambda k: rough_dict("switch", k, R_CONTROL, CV),
       "R39 rule 2": lambda k: rough_dict("rule2", k, 0, None)}
nl = {nm: nik_lambda(f) for nm, f in nik.items()}
dUd = delta_U(Re, lam)
dUn = {nm: delta_U(Re, L) for nm, L in nl.items()}
for nm, L in nl.items():
    say(f"   {nm}")
    for lab, m in [("ks+ < 5", ksp_d < 5), ("5 <= ks+ < 70", (ksp_d >= 5) & (ksp_d < 70)), ("ks+ >= 70", ksp_d >= 70)]:
        e = 100 * (L[m] / lam[m] - 1)
        say(f"      {lab:14s} n={m.sum():3d}  lambda {np.mean(e):+6.1f}% [{e.min():+6.1f},{e.max():+6.1f}]  mean|e| {np.mean(np.abs(e)):5.1f}%"
            f"   Delta U+ mean|err| {np.mean(np.abs(dUn[nm][m] - dUd[m])):4.2f}")
say(f"   Delta U+ per ks+ bin: {'bin':>9s} {'n':>4s} {'data':>6s} " + " ".join(f"{nm[:14]:>14s}" for nm in nl))
for a, b in [(1, 3), (3, 5), (5, 8), (8, 12), (12, 20), (20, 35), (35, 70), (70, 150), (150, 400), (400, 3000)]:
    m = (ksp_d >= a) & (ksp_d < b)
    say(f"                          {a:4d}-{b:<5d}{m.sum():4d} {np.mean(dUd[m]):6.2f} " + " ".join(f"{np.mean(dUn[nm][m]):14.2f}" for nm in nl))
say("")

# ------------------------------------------------------------------ C. exploratory: residuals vs other statistics
say("C. Exploratory (after the test): mean signed Delta U+ error of the switch rule per surface, 5 <= ks+ < 70,")
say("   against the statistics that were NOT used. A residual trend would point to a missing input.")
say(f"   {'surface':11s} {'krms/ks':>7s} {'Sk':>6s} {'ES':>5s} {'n':>3s} {'mean err':>8s}")
res = []
for sid in ("grit", "graphite", "g24", "sinus018", "barros_p05", "barros_p10", "barros_p15"):
    m = [r for r in rows if r["sid"] == sid and 5 <= r["ksp"] < 70]
    if not m:
        continue
    e = np.mean([r["pred"]["switch"] - r["dU"] for r in m])
    res.append((surf[sid]["Sk"], surf[sid]["ES"], e))
    say(f"   {sid:11s} {surf[sid]['r']:7.3f} {surf[sid]['Sk']:+6.2f} {surf[sid]['ES']:5.2f} {len(m):3d} {e:+8.2f}")
res = np.array(res)
for j, nm in ((0, "Sk"), (1, "ES")):
    say(f"   correlation of the per-surface residual with {nm}: r = {np.corrcoef(res[:, j], res[:, 2])[0, 1]:+.2f} (n = {len(res)})")
say("")

# ------------------------------------------------------------------ verdict line against the declared criterion
crit = summ[("ALL held out", "switch")] < 0.5 and all(
    summ[(lab, "switch")] < min(summ[(lab, "rule2")], summ[(lab, "colebrook")]) for lab, _ in groups if (lab, "switch") in summ)
say(f"Declared criterion (transitional mean |err| < 0.5 overall AND below rule 2 and Colebrook in every group): "
    f"{'MET' if crit else 'NOT MET'}")
for lab, _ in groups + [("ALL held out", None)]:
    if (lab, "switch") in summ:
        say(f"   {lab:17s} switch {summ[(lab, 'switch')]:.2f}  control (no geometry) {summ[(lab, 'switch_ks')]:.2f}  rule 2 {summ[(lab, 'rule2')]:.2f}  Colebrook {summ[(lab, 'colebrook')]:.2f}")

(Path(__file__).with_suffix(".log")).write_text("\n".join(out) + "\n")
