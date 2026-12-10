"""Result 85: blind test of the excursion-velocity peak ratio M2 = max|uv| / (U_ex sqrt(k_max)) on planar free shear
flows never used for M2, plus the post hoc kinematic decomposition of M2.

Rule committed in reports/turbmom_results/R85.md (8714eda) before any dataset below was obtained:
  band 0.102-0.124 (0.113 +- 10%) for temporal flows or spatial flows with U_ex/U_conv <= 0.35;
  FALSIFIED if >= 2 independent in-scope datasets have their whole interval outside the band;
  SUPPORTED if none does, >= 2/3 of centrals inside, >= 3 datasets from >= 2 classes; else INCONCLUSIVE.
Data: data/free_shear_r85/ (README there has the citations and the figure readings).
Two resolutions: profile peaks by PCHIP at n 400 / 800 and the shape integrals at n 4000 / 8000.

    python3 validation/turbmom_r85_m2_band.py   -> .log and .json alongside
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.special import erf

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data" / "free_shear_r85"
LOG, OUT = [], {"rows": {}, "posthoc": {}}
BAND = (0.102, 0.124)
DIG = 0.03                      # committed digitisation error on each digitised stress peak


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


def load2(p):
    a = np.loadtxt(p)
    return a[:, 0], a[:, 1]


def peak(x, y, n):
    """Peak of a digitised profile via PCHIP on n points (sign-free)."""
    o = np.argsort(x)
    x, y = np.asarray(x)[o], np.abs(np.asarray(y)[o])
    keep = np.r_[True, np.diff(x) > 0]
    z = np.linspace(x[keep][0], x[keep][-1], n)
    return float(PchipInterpolator(x[keep], y[keep])(z).max())


def m2_row(uv, k, Uex, e_uv, e_k):
    """M2 with relative errors e_uv, e_k (1 sigma-like, combined in quadrature)."""
    m = uv / (Uex * math.sqrt(k))
    e = math.sqrt(e_uv ** 2 + (0.5 * e_k) ** 2)
    return m, m * (1 - e), m * (1 + e)


def record(name, cls, scope, indep, uv, k, Uex, lo, hi, m, note):
    T, K = uv / Uex ** 2, k / Uex ** 2
    inside = BAND[0] <= m <= BAND[1]
    whole_out = hi < BAND[0] or lo > BAND[1]
    OUT["rows"][name] = dict(cls=cls, scope=scope, indep=indep, M2=m, lo=lo, hi=hi, T=T, K=K, a=uv / k,
                             central_in=inside, whole_out=whole_out, note=note)
    emit(f"{name:44s} | {cls:6s} | {scope:5s} | {indep:5s} | {m:.4f} [{lo:.4f}, {hi:.4f}] | "
         f"{'in' if inside else ('OUT (whole)' if whole_out else 'out (overlaps)'):14s} | T {T:.4f} | K {K:.4f} | "
         f"a {uv / k:.3f} | {note}")


def per_res(fn):
    """Evaluate fn(n) at n = 400 and 800, check agreement, return the 800 value."""
    a, b = fn(400), fn(800)
    d = max(abs(x - y) / abs(y) for x, y in zip(np.atleast_1d(a), np.atleast_1d(b)) if y != 0)
    CONV.append(d)
    return b


CONV = []

# ----------------------------------------------------------------------------------- in scope, independent
emit("Result 85: M2 = max|uv| / (U_ex sqrt(k_max)); band 0.102-0.124 (committed 8714eda)")
emit("columns: dataset | class | scope | independent | M2 [interval] | vs band | T = uv/U_ex^2 | K = k/U_ex^2 | "
     "a = uv/k | note")
emit("")
emit("== In scope, independent (obtained after the rule commit) ==")

# (1) Oster & Wygnanski 1982, unforced, U2/U1 = 0.6 (AGARD SHL03), all /dU, digitised figures
O = D / "oster1982_shl03"


def ow(n):
    u = peak(*load2(O / "c31.dat"), n)                                  # u'/dU, stations x > 200 mm collapsed
    v_st = [peak(*load2(O / f"c{i}.dat"), n) for i in (157, 158, 159, 160, 161)]   # x = 700-1500 mm
    w_ul = [peak(*load2(O / f"c{i}.dat"), n) for i in (162, 163)]      # upper / lower curve of the scatter
    uv_ul = [peak(*load2(O / f"c{i}.dat"), n) for i in (164, 165)]
    return np.array([u, np.mean(v_st), np.std(v_st), np.mean(w_ul), np.diff(w_ul)[0] / 2, np.mean(uv_ul),
                     abs(np.diff(uv_ul)[0]) / 2])


u, v, sv, w, sw, uv, suv = per_res(ow)
k = 0.5 * (u ** 2 + v ** 2 + w ** 2)
e_uv = math.hypot(DIG, suv / uv)
# k error: digitisation on each component (2x on rms -> variance) plus the v' station spread and the w' curve spread
dk = math.sqrt((2 * DIG * u ** 2) ** 2 + (2 * DIG * v ** 2 + 2 * v * sv) ** 2 + (2 * DIG * w ** 2 + 2 * w * abs(sw)) ** 2)
m, lo, hi = m2_row(uv, k, 0.5, e_uv, 0.5 * dk / k)
emit(f"  O&W raw: u'/dU {u:.4f}, v'/dU {v:.4f} (+-{sv:.4f} over x 700-1500 mm), w'/dU {w:.4f} (+-{abs(sw):.4f}), "
     f"uv/dU^2 {uv:.4f} (+-{suv:.4f} upper/lower curve), k/dU^2 {k:.4f}")
record("spatial ML Oster&Wygnanski1982 r0.6", "ML", "in", "yes", uv, k, 0.5, lo, hi, m,
       "U_ex/U_conv 0.25; digitised (AGARD SHL03); uv scatter band dominates")

# (2) Delville, Garem & Bonnet (AGARD SHL04): tabulated k and uv at x = 650, 800, 950 mm, /dU^2, w' measured
g = {l.split(",")[1].strip(): float(l.split(",")[0]) for l in open(D / "delville_shl04" / "gen.dat")
     if "," in l and not l.startswith("#")}
r_del = g["Ub [m/s]"] / g["Ua [m/s]"]
kuv = np.loadtxt(D / "delville_shl04" / "kuv.800")


def dv(n):
    ks = [peak(kuv[:, 3 * j], kuv[:, 3 * j + 1], n) for j in range(3)]
    us = [peak(kuv[:, 3 * j], kuv[:, 3 * j + 2], n) for j in range(3)]
    return np.array(ks + us)


vals = per_res(dv)
ks, us = vals[:3], vals[3:]
m_st = us / (0.5 * np.sqrt(ks))
m = float(m_st.mean())
half = float((m_st.max() - m_st.min()) / 2)
emit(f"  Delville: r = Ub/Ua = {r_del:.3f} (U_ex/U_conv {(1 - r_del) / (1 + r_del):.3f}); k_max/dU^2 "
     f"{', '.join(f'{x:.4f}' for x in ks)}; uv_max/dU^2 {', '.join(f'{x:.4f}' for x in us)} (x 650/800/950); "
     f"M2 per station {', '.join(f'{x:.4f}' for x in m_st)}")
# cross-check the tabulated k against the second-order moments (k = (u2 + v2 + w2)/2)
m2f = np.loadtxt(D / "delville_shl04" / "0800.m2")
kchk = 0.5 * (m2f[:, 1] + m2f[:, 2] + m2f[:, 4]).max()
emit(f"  Delville check: k_max from 0800.m2 = {kchk:.4f} vs kuv x=800 {ks[1]:.4f}")
record("spatial ML Delville SHL04 r0.54", "ML", "in", "yes", float(us.mean()), float(ks.mean()), 0.5,
       m - half, m + half, m, "tabulated, w' measured; interval = station half-spread")

# (3,4) Wygnanski, Champagne & Marasli 1986 (JFM 168): figure readings (README); k = c u'^2_max, c from W&M
W = json.load(open(D / "wygnanski1986_readings.json"))
wm = np.loadtxt(ROOT / "data" / "plane_wake_weygandt_mehta1989" / "stations_turb.dat")
far = wm[wm[:, 0] >= 300]
c_wm = float(np.mean(0.5 * (far[:, 1] + far[:, 2] + far[:, 3]) / far[:, 1]))
c_lo, c_hi = W["k_over_u2_interval"]
emit(f"  Wygnanski 1986: k_max/u'^2_max closure c = {c_wm:.3f} (Weygandt & Mehta far stations, x/theta >= 300), "
     f"interval {c_lo}-{c_hi}")
for gen in ("airfoil", "solid_strip"):
    rd = W[gen]
    uv = rd["uv_over_u02"]
    u2 = rd["urms_max_over_u0"] ** 2
    e_uv = math.hypot(DIG, rd["uv_half_spread"] / uv)
    e_u2 = math.hypot(2 * DIG, 2 * rd["urms_half_spread"] / rd["urms_max_over_u0"])
    m = uv / math.sqrt(c_wm * u2)
    lo = (uv * (1 - e_uv)) / math.sqrt(c_hi * u2 * (1 + e_u2))
    hi = (uv * (1 + e_uv)) / math.sqrt(c_lo * u2 * (1 - e_u2))
    emit(f"  {gen}: uv/u0^2 {uv:.4f} (+-{rd['uv_half_spread']:.4f}), u'max/u0 {rd['urms_max_over_u0']:.3f} "
         f"(+-{rd['urms_half_spread']:.3f}), k/u0^2 {c_wm * u2:.4f}")
    record(f"plane wake Wygnanski1986 {gen}", "wake", "in", "yes*", uv, c_wm * u2, 1.0, lo, hi, m,
           "u0/U_inf 0.03-0.15; figure readings; k from u'^2 x c (closure); same lab as the other wake row")

# (5) Lusher et al. 2026 (JAXA open statistics): temporal ML, shear-layer phase before the vortex roll-up
L = np.genfromtxt(D / "lusher2026_jaxa_timeseries.csv", delimiter=",", names=True)
t, th, uvm, km = L["t_hat"], L["delta_theta_over_delta_theta0"], np.abs(L["max_uv_over_dU2"]), L["max_TKE_over_dU2"]
rate = np.gradient(th, t)
# shear-layer phase = the first growth-rate plateau, before the roll-up (the rate's first local maximum, then
# samples within 15% of it on either side); later maxima belong to vortex formation and merging
i1 = next(i for i in range(2, len(t) - 1) if rate[i] >= rate[i - 1] and rate[i] > rate[i + 1] and t[i] > 0.3)
j0 = i1
while j0 > 0 and rate[j0 - 1] >= 0.85 * rate[i1]:
    j0 -= 1
j1 = i1
while j1 < len(t) - 1 and rate[j1 + 1] >= 0.85 * rate[i1]:
    j1 += 1
win = np.zeros(len(t), bool)
win[j0:j1 + 1] = True
alt = (t >= 1.7) & (t <= 2.1)
m_alt = uvm[alt] / (0.5 * np.sqrt(km[alt]))
emit(f"  Lusher 2026: d(theta)/dt (units theta_0 per t_hat) first maximum {rate[i1]:.2f} at t_hat {t[i1]:.2f}; "
     f"roll-up later (second rate peak {rate[t < 2.4].max():.2f} at t_hat {t[t < 2.4][np.argmax(rate[t < 2.4])]:.2f})")
emit(f"  Lusher 2026 sensitivity: vortex-formation window t_hat 1.7-2.1 gives M2 {m_alt.mean():.4f} "
     f"({m_alt.min():.4f}-{m_alt.max():.4f}); not the shear-layer phase, not used")
m_t = uvm[win] / (0.5 * np.sqrt(km[win]))
m = float(m_t.mean())
half = float((m_t.max() - m_t.min()) / 2)
emit(f"  Lusher 2026: shear-layer window (rate within 15% of its first maximum): t_hat {t[win].min():.2f}-"
     f"{t[win].max():.2f} ({win.sum()} samples); max uv/dU^2 {uvm[win].mean():.4f}, max TKE/dU^2 {km[win].mean():.4f}")
record("temporal ML Lusher2026 (JAXA, max over x)", "ML", "in", "yes~", float(uvm[win].mean()),
       float(km[win].mean()), 0.5, m - half, m + half, m,
       "maxima over the z-averaged (x,y) field, not of an x-mean profile (biased high, unbounded); forced roll-up")

# ----------------------------------------------------------------------------------- checks (not independent)
emit("")
emit("== Checks on rows already in R83 (not independent) ==")
for case, lab in (("case1", "unforced"), ("case2", "weakly forced"), ("case3", "strongly forced")):
    ms, us_, ks_ = [], [], []
    for f in sorted((D / "rogers_moser1994_shl05" / case).glob("uvw.*"), key=lambda p: int(p.suffix[1:])):
        tt = None
        rows = []
        for l in open(f):
            if "time =" in l:
                tt = float(l.split("time =")[1].split(",")[0])
            elif not l.startswith("#") and len(l.split()) == 10:
                try:
                    rows.append([float(x) for x in l.split()])
                except ValueError:
                    pass
        if tt is None or tt < 100 or not rows:
            continue
        a = np.array(rows)
        kk = 0.5 * (a[:, 3] + a[:, 4] + a[:, 5]).max()
        uu = np.abs(a[:, 6]).max()
        us_.append(uu)
        ks_.append(kk)
        ms.append(uu / (0.5 * math.sqrt(kk)))
    ms = np.array(ms)
    emit(f"  R&M SHL05 {case} ({lab}), profiles t >= 100: n {len(ms)}, uv/dU^2 {np.mean(us_):.4f}, "
         f"k/dU^2 {np.mean(ks_):.4f}, M2 {ms.mean():.4f} (range {ms.min():.4f}-{ms.max():.4f})")
    record(f"check: temporal ML R&M DNS {lab}", "ML", "in", "no", float(np.mean(us_)), float(np.mean(ks_)), 0.5,
           float(ms.min()), float(ms.max()), float(ms.mean()), "DNS uv and w' (R83 used momentum-balance uv)")
uvw, kw = far[:, 4].mean(), (0.5 * (far[:, 1] + far[:, 2] + far[:, 3])).mean()
mw = far[:, 4] / np.sqrt(0.5 * (far[:, 1] + far[:, 2] + far[:, 3]))
record("check: plane wake W&M measured peaks", "wake", "in", "no", uvw, kw, 1.0, float(mw.min()), float(mw.max()),
       float(mw.mean()), "sum of component peaks (k_max overestimated); R83 used momentum-balance uv")

# ----------------------------------------------------------------------------------- out of scope
emit("")
emit("== Out of scope (large velocity excess), reported ==")
F = D / "wygnanski_fiedler1970_shl00"


def wf(n):
    u = np.mean([peak(*load2(F / f"c{i}.dat"), n) for i in (62, 63, 64)])
    v = np.mean([peak(*load2(F / f"c{i}.dat"), n) for i in (65, 66, 67)])
    w = np.mean([peak(*load2(F / f"c{i}.dat"), n) for i in (68, 69, 70)])
    uvs = [peak(*load2(F / f"c{i}.dat"), n) / 100 for i in (71, 72, 73)]   # files hold 100 x uv/U1^2 (README)
    return np.array([u, v, w, np.mean(uvs), np.std(uvs)])


u, v, w, uv, suv = per_res(wf)
k = 0.5 * (u ** 2 + v ** 2 + w ** 2)
m, lo, hi = m2_row(uv, k, 0.5, math.hypot(DIG, suv / uv), 2 * DIG)
emit(f"  W&F: u' {u:.4f}, v' {v:.4f}, w' {w:.4f} (/U1), uv/U1^2 {uv:.4f}, k/U1^2 {k:.4f}")
record("single-stream ML Wygnanski&Fiedler1970", "ML", "out", "yes", uv, k, 0.5, lo, hi, m,
       "U_ex/U_conv 1; digitised (AGARD SHL00); uv unit (x100) inferred")

C = json.load(open(D / "cafiero2019_readings.json"))
mc, tc, kc = [], [], []
for st in C["stations"]:
    if st["x_over_h"] < 25 or st["K_over_R"] is None:
        continue
    mc.append(math.sqrt(st["R_over_u02"] / st["K_over_R"]))
    tc.append(st["R_over_u02"])
    kc.append(st["R_over_u02"] * st["K_over_R"])
mc = np.array(mc)
# w'^2 closure: the paper's K uses w' = v'; with w'^2 between 0.8 v'^2 and (u'^2+v'^2)/2, K changes by about -3/+12%
lo, hi = mc.min() / math.sqrt(1.12), mc.max() / math.sqrt(0.97)
record("still-air plane jet Cafiero&Vassilicos2019", "jet", "out", "yes", float(np.mean(tc)), float(np.mean(kc)),
       1.0, lo, hi, float(mc.mean()), "figure readings, x/h 25-50; Rxy/u0^2 drifts 0.0156->0.0126 (non-equilibrium)")
emit("  (G&W in R83: M2 0.081, T 0.023, K 0.085)")

# ----------------------------------------------------------------------------------- round flows (no pass/fail)
emit("")
emit("== Round flows (U_ex = centreline excess/deficit; no pass/fail; from R83's json) ==")
A83 = json.load(open(ROOT / "validation" / "turbmom_r83_shapefree.json"))["partA"]
for nm in ("round jet HCG", "round wake disk", "round wake DNS"):
    v_ = A83[nm]
    emit(f"  {nm:20s} M2 {v_['M2']:.4f}  T {v_['uv_max']:.4f}  K {v_['k_max']:.4f}  (R64/R83 assumptions: wake uv "
         f"from momentum balance, k/u'^2 1.25)")
    OUT["rows"][nm] = dict(cls="round", scope="round", M2=v_["M2"], T=v_["uv_max"], K=v_["k_max"])

# ----------------------------------------------------------------------------------- verdict
emit("")
emit("== Verdict by the committed rule ==")
ind = {k_: r for k_, r in OUT["rows"].items() if r.get("scope") == "in" and r.get("indep", "no") != "no"}
n_out = sum(r["whole_out"] for r in ind.values())
n_in = sum(r["central_in"] for r in ind.values())
classes = {r["cls"] for r in ind.values()}
emit(f"independent in-scope datasets: {len(ind)} ({', '.join(sorted(classes))}); whole interval outside: {n_out}; "
     f"central inside: {n_in}/{len(ind)}")
if n_out >= 2:
    verdict = "FALSIFIED"
elif n_in >= math.ceil(2 * len(ind) / 3) and len(ind) >= 3 and len(classes) >= 2:
    verdict = "SUPPORTED"
else:
    verdict = "INCONCLUSIVE"
emit(f"VERDICT (all five): {verdict}")
strict = {k_: r for k_, r in ind.items() if r["indep"] == "yes"}
n_in_s = sum(r["central_in"] for r in strict.values())
emit(f"without the caveated rows (Lusher max-over-x, Wygnanski closure): {len(strict)} datasets, central inside "
     f"{n_in_s}, whole outside {sum(r['whole_out'] for r in strict.values())}")
OUT["verdict"] = verdict
jets = [r for k_, r in OUT["rows"].items() if "still-air" in k_]
emit(f"still-air jet question: independent still-air datasets with M2 <= 0.095: "
     f"{sum(r['M2'] <= 0.095 for r in jets)} of {len(jets)} (need 2 to decide) -> undecided by the rule; "
     f"Cafiero's M2 is {jets[0]['M2']:.3f}, below G&W's 0.081")

# ----------------------------------------------------------------------------------- post hoc: kinematics
emit("")
emit("== POST HOC: how much of M2 is kinematics? ==")
emit("Temporal self-similar flow, U - U_inf = U_ex f(y/b), b = half-excursion width (f(1) = 1/2 for jet/wake;")
emit("|U - U_c| = U_ex/2 at y = b for the mixing layer). Mean momentum dU/dt = d(-uv)/dy gives exactly")
emit("  jet/wake (U_ex b = const):  -uv/U_ex^2 = S_ex eta f(eta),            S_ex = (1/U_ex) db/dt")
emit("  mixing layer (U_ex const):  -uv/U_ex^2 = S_ex int_eta^inf eta' F' deta' (F = (U - U_c)/U_ex)")
emit("so T = uv_max/U_ex^2 = C_shape x S_ex and M2 = sqrt(a T) = sqrt(a C_shape S_ex), a = uv_max/k_max.")


def shapes(n):
    eta = np.linspace(0, 8, 10 * n)
    fj = np.exp(-math.log(2) * eta ** 2)                               # Gaussian jet / wake, f(1) = 1/2
    Cj = (eta * fj).max()
    F = erf(eta * 0.476936276)                                         # F(1) = 1/2
    dF = np.gradient(F, eta)
    integ = np.cumsum((eta * dF)[::-1])[::-1] * (eta[1] - eta[0])
    Cm = integ[0]                                                      # max at the centre plane
    # momentum thickness of the full layer in units of b, U* = (1 + F)/2 on both sides
    th = 2 * np.trapezoid(0.25 * (1 - F ** 2), eta)
    return np.array([Cj, Cm, th])


Cj, Cm, th_b = per_res(shapes)
emit(f"  C_shape: Gaussian jet/wake {Cj:.4f}; erf mixing layer {Cm:.4f}; mixing-layer theta/b = {th_b:.4f}")
S_rows = {
    "temporal jet vRH2014 (S 0.0715)": (0.0715, Cj, A83["temporal jet vRH2014"]),
    "temporal jet Cimarelli2021 (S 0.071)": (0.071, Cj, A83["temporal jet Cimarelli2021"]),
    "plane wake MRE unforced (S 0.060)": (0.060, Cj, A83["plane wake MRE unforced"]),
    "plane wake MRE weakly forced (S 0.105)": (0.105, Cj, A83["plane wake MRE weakly forced"]),
    "temporal ML R&M TBL (r 0.014)": (2 * 0.014 / th_b, Cm, A83["temporal ML R&M TBL"]),
    "temporal ML R&M GTBL (r 0.017)": (2 * 0.017 / th_b, Cm, A83["temporal ML R&M GTBL"]),
}
emit("  flow | S_ex | T = C S_ex (kinematic) | T data (R83, U_ex) | a = uv/k (data) | sqrt(a C S_ex)")
logs = {"S": [], "C": [], "a": [], "M2": [], "T": [], "K": []}
for nm, (S, Cs, v_) in S_rows.items():
    f = 0.5 if " ML " in nm else 1.0
    Td, Kd = v_["uv_max"] / f ** 2, v_["k_max"] / f ** 2
    a = Td / Kd
    emit(f"  {nm:40s} | {S:.4f} | {Cs * S:.4f} | {Td:.4f} | {a:.3f} | {math.sqrt(a * Cs * S):.4f}")
    if "forced" not in nm and "GTBL" not in nm:
        for key, val in (("S", S), ("C", Cs), ("a", a), ("M2", math.sqrt(a * Td)), ("T", Td), ("K", Kd)):
            logs[key].append(math.log(val))
emit("  Unforced temporal set (2 jets, MRE wake, R&M TBL): max/min of each factor")
for key in ("S", "C", "T", "K", "a", "M2"):
    x = np.array(logs[key])
    emit(f"    {key:3s}: max/min {math.exp(x.max() - x.min()):.3f}, sd(ln) {x.std():.4f}")
x_a, x_T, x_M = (np.array(logs[q]) for q in ("a", "T", "M2"))
cov = np.cov(x_a, x_T, bias=True)[0, 1]
emit(f"  var(ln M2) = (var ln a + var ln T + 2 cov)/4: {x_M.var():.5f} = ({x_a.var():.5f} + {x_T.var():.5f} + "
     f"2 x {cov:.5f})/4")
OUT["posthoc"] = dict(C_jet=Cj, C_ml=Cm, theta_over_b=th_b)

# compression: what spread in M2 the square root alone gives for the in-scope independent rows
emit("  In-scope rows of this result: spread of T, K, a and M2 (max/min)")
for grp, sel in (("independent in-scope", lambda r: r.get("scope") == "in" and r.get("indep") != "no"),
                 ("all in-scope incl. checks", lambda r: r.get("scope") == "in")):
    rs = [r for r in OUT["rows"].values() if sel(r)]
    for q in ("T", "K", "a", "M2"):
        x = [r[q] for r in rs]
        emit(f"    {grp:28s} {q:3s}: {min(x):.4f}-{max(x):.4f}, max/min {max(x) / min(x):.3f}")

rs = [r for r in OUT["rows"].values() if r.get("scope") == "in" and r.get("indep") != "no"]
la, lT = np.log([r["a"] for r in rs]), np.log([r["T"] for r in rs])
emit(f"  independent in-scope rows: var(ln M2) = (var ln a {la.var():.5f} + var ln T {lT.var():.5f} + 2 cov "
     f"{np.cov(la, lT, bias=True)[0, 1]:.5f})/4 = {np.log([r['M2'] for r in rs]).var():.5f}; "
     f"the square root alone would give sd(ln M2) = {math.sqrt((la.var() + lT.var()) / 4):.4f} with no covariance")
emit("")
emit(f"Convergence: worst relative change n 400 -> 800 (peaks) and 4000 -> 8000 equivalents: {max(CONV) * 100:.3f}% "
     f"(limit 2%)")
OUT["convergence_max_rel"] = max(CONV)

stem = Path(__file__).with_suffix("")
Path(str(stem) + ".log").write_text("\n".join(LOG) + "\n")
Path(str(stem) + ".json").write_text(json.dumps(OUT, indent=1, default=float))
