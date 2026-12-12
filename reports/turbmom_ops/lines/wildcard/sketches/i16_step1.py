"""I16 audition, step 1 (screen-grade): D&S alpha = 6 deg, post-reattachment stations, L_a/(kappa y) and P/eps with eps
from the 2-D k-budget residual. Declared variants: w'^2 estimator (vv / (uu+vv)/2 / uu), v'w'^2 factor f (1/2 or 1;
also used for u'w'^2 = f u'^3 in T_x), pressure transport p (0 or -0.4 of the turbulent transport), x-differences
(central or forward). The verdict uses the central variant: w'^2 = (uu+vv)/2, f = 1/2, p = 0, central."""
import csv, itertools
from collections import defaultdict
import numpy as np

D = "../../../../../data/backstep_driver1985_profiles/"
K = 0.41
rows = list(csv.DictReader(l for l in open(D + "profiles_alpha6.csv") if not l.startswith("#")))
S = defaultdict(list)
for r in rows:
    S[float(r["x_H"])].append({k: float(v) for k, v in r.items() if k not in ("station", "LR")})
ST = {x: {k: np.array([p[k] for p in sorted(v, key=lambda q: q["y_H"])]) for k in v[0]} for x, v in S.items()}
XS = sorted(ST)
cf = [(float(r["x_H"]), float(r["Cf"])) for r in csv.DictReader(l for l in open(D + "cf_table3.csv") if not l.startswith("#")) if r["roof_angle_deg"] == "6"]
cx, cv = np.array(cf).T


def fields(x, ww, f):
    s = ST[x]; y = s["y_H"]
    uu, vv, uv = s["uu"], s["vv"], s["uv"]
    w2 = {"vv": vv, "mean": 0.5 * (uu + vv), "uu": uu}[ww]
    k = 0.5 * (uu + vv + w2)
    Ty = 0.5 * (s["vuu"] + s["vvv"] + f * s["vuu"])
    Tx = 0.5 * (s["uuu"] + s["uvv"] + f * s["uuu"])
    return y, dict(U=s["U"], V=s["V"], uu=uu, vv=vv, uv=uv, k=k, Tx=Tx, Ty=Ty)


def at(y, q, yq):
    return float(np.interp(yq, y, q))


def ddy(y, q, yq):
    return float(np.interp(yq, y, np.gradient(q, y)))


def ddx(x, name, yq, ww, f, scheme):
    i = XS.index(x)
    xm, xp = XS[i - 1], XS[i + 1]
    def val(xx):
        y, F = fields(xx, ww, f); return at(y, F[name], yq)
    if scheme == "central":
        return (val(xp) - val(xm)) / (xp - xm)
    return (val(xp) - val(x)) / (xp - x)


def budget(x, yq, ww="mean", f=0.5, p=0.0, scheme="central"):
    y, F = fields(x, ww, f)
    U, V = at(y, F["U"], yq), at(y, F["V"], yq)
    Ux, Vx = ddx(x, "U", yq, ww, f, scheme), ddx(x, "V", yq, ww, f, scheme)
    Uy, Vy = ddy(y, F["U"], yq), ddy(y, F["V"], yq)
    uu, vv, uv = at(y, F["uu"], yq), at(y, F["vv"], yq), at(y, F["uv"], yq)
    P = -uu * Ux - uv * (Uy + Vx) - vv * Vy
    adv = U * ddx(x, "k", yq, ww, f, scheme) + V * ddy(y, F["k"], yq)
    turb = (1 + p) * (ddx(x, "Tx", yq, ww, f, scheme) + ddy(y, F["Ty"], yq))
    eps = P - adv - turb
    tau = -uv
    La = tau ** 1.5 / eps if eps > 0 else np.nan
    tw = 0.5 * abs(float(np.interp(x, cx, cv)))
    return dict(P=P, eps=eps, adv=adv, turb=turb, La_kappay=La / (K * yq), Pe=P / eps if eps > 0 else np.nan, tauhat=tau / tw)


stations = [9.1, 10.0, 12.0, 14.0]
print("near-floor y_H grid at x/H 10:", np.round(ST[10.0]["y_H"][:6], 3).tolist())
fails_La = fails_Pe = 0
for x in stations:
    for yq in (0.15, 0.2):
        b = budget(x, yq)
        line = (f"x/H {x:5}, y/H {yq}: central variant: L_a/(kappa y) {b['La_kappay']:.2f}  P/eps {b['Pe']:.2f}  tau_hat {b['tauhat']:.2f}  "
                f"(P {b['P']:.4f}, adv {b['adv']:.4f}, turb {b['turb']:.4f}, eps {b['eps']:.4f})")
        allv = [budget(x, yq, ww, f, p, sch) for ww, f, p, sch in itertools.product(("vv", "mean", "uu"), (0.5, 1.0), (0.0, -0.4), ("central", "forward"))]
        La = [v["La_kappay"] for v in allv if np.isfinite(v["La_kappay"])]; Pe = [v["Pe"] for v in allv if np.isfinite(v["Pe"])]
        line += f"\n      24 variants: L_a/(kappa y) {min(La):.2f}-{max(La):.2f}  P/eps {min(Pe):.2f}-{max(Pe):.2f}  (eps <= 0 in {24 - len(La)})"
        print(line, flush=True)
        if yq == 0.15:
            fails_La += not (0.6 <= b["La_kappay"] <= 1.7)
            fails_Pe += b["Pe"] > 0.6 or not np.isfinite(b["Pe"])
print(f"\nstep 1 (central variant, y/H 0.15): stations with L_a/(kappa y) outside [0.6, 1.7]: {fails_La}; with P/eps > 0.6: {fails_Pe}")
print("step 1:", "KILL" if fails_La >= 2 or fails_Pe >= 2 else "pass")
