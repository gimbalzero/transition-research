"""I25 (SCREEN-GRADE; declared in ../../STATE.md "I25 declared"): a-priori phi22 = Rotta slow + IP rapid, local (LOC)
against a non-local exponential kernel with wall images (NL), on the crest LES budgets; LMK for information.
One run: python i25.py > i25.out"""
import pathlib, csv
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; D = HERE.parents[5] / "data"
import sys
for d in ("backstep_le_moin_kim1997", "curvedstep_bentaleb2012_les"): sys.path.insert(0, str(D / d))
import read_lmk, read_cbfs  # noqa: E402
C1, C2, CL, CE = 1.8, 0.6, 0.23, 0.52
WS = (0.05, 0.1, 0.2)

def nl_conv(y, P, Le):
    yw, yt = y[0], y[-1]; out = np.empty_like(P)
    for i, yi in enumerate(y):
        L = max(Le[i], 1e-6)
        K = lambda yp: np.exp(-np.abs(yi - yp) / L) / (2 * L)
        k = K(y) + K(2 * yw - y) + K(2 * yt - y)
        out[i] = np.trapezoid(k * P, y)
    return out

def column(y, U, uv, k, vv, Pk, eps, phi22):
    o = np.argsort(y); y, U, uv, k, vv, Pk, eps, phi22 = (a[o] for a in (y, U, uv, k, vv, Pk, eps, phi22))
    Lam = CL * np.maximum(k, 1e-12)**1.5 / np.maximum(eps, 1e-12); Le = CE * Lam
    slow = -C1 * eps * (vv / np.maximum(k, 1e-12) - 2.0 / 3.0)
    loc = slow + (2.0 / 3.0) * C2 * Pk
    nl = slow + (2.0 / 3.0) * C2 * nl_conv(y, Pk, Le)
    jm, jM = int(np.argmin(U)), int(np.argmax(U)); a, b = min(jm, jM), max(jm, jM)
    sel = (np.arange(len(y)) >= a) & (np.arange(len(y)) <= b)
    DU = U[jM] - U[jm]; Uy = np.gradient(U, y); dw = DU / np.max(np.abs(np.where(sel, Uy, 0)))
    yp = y[int(np.argmax(np.where(sel, -uv, -np.inf)))]
    W = {}
    for w in WS:
        yy = np.linspace(yp - w * dw, yp + w * dw, 41); yy = yy[(yy >= y[0]) & (yy <= y[-1])]
        m = lambda q: float(np.mean(np.interp(yy, y, q)))
        W[w] = dict(les=m(phi22), loc=m(loc), nl=m(nl), Sp=abs(m(Uy)), Le=m(Le), dw=dw)
    r = dict(W[0.1]); r["DU"] = DU
    r["ok"] = all(max(W[w][q] for w in WS) / min(W[w][q] for w in WS) <= 1.3 for q in ("les", "loc", "nl") if min(W[w][q] for w in WS) > 0)
    return r

def crest(name, s):
    if name == "curved":
        rows = list(csv.DictReader(l for l in open(D / "curvedstep_budgets_lardeau_les" / "columns_budgets.csv") if not l.startswith("#")))
        w = read_cbfs.wall(); neg = w["x"][w["tau_w"] < 0]; xs, xr = float(neg.min()), float(neg.max())
    else:
        rows = list(csv.DictReader(l for l in open(D / "periodic_hill_les_temmerman_budgets" / "columns.csv") if not l.startswith("#")))
        log = open(D / "periodic_hill_les_temmerman_budgets" / "make_columns.log").read()
        xs = float(log.split("x_sep ")[1].split()[0]); xr = float(log.split("x_reat ")[1].split()[0])
    tg = sorted({float(r["x_target"]) for r in rows}); xt = min(tg, key=lambda t: abs(t - (xs + s * (xr - xs))))
    rr = [r for r in rows if float(r["x_target"]) == xt]; g = lambda q: np.array([float(r[q]) for r in rr])
    if name == "curved":
        y = g("y/H"); x = float(rr[0]["x/H"]); cols = read_cbfs.columns(); ck = min(cols, key=lambda kk: abs(float(np.median(cols[kk]["x"])) - x)); c = cols[ck]
        m = lambda q: np.interp(y, c["y"], c[q])
        return column(y, m("U"), m("uv"), m("k"), m("vv"), g("production_k"), g("dissipation_k"), g("pres_strain_vv")), xt, (xt - xs) / (xr - xs)
    return column(g("y"), g("u/Ub"), g("uv/Ub^2"), g("k/Ub^2"), g("vv/Ub^2"), g("production_k"), -g("dissipation_k"), g("pres_strain_vv")), xt, (xt - xs) / (xr - xs)

def lmk(nnn):
    rd = lambda f: (lambda a: a[np.argsort(a[:, 0])])(np.array([[float(v) for v in l.split()] for l in open(D / "backstep_le_moin_kim1997" / f) if l.strip() and not l.lstrip().startswith("#")]))
    a22, akk = rd(f"rs22-{nnn}.dat"), rd(f"rskk-{nnn}.dat"); p = read_lmk.profile(nnn); y = a22[:, 0]; f = lambda q: np.interp(y, p["y_h"], q)
    k = f(0.5 * (p["urms"]**2 + p["vrms"]**2 + p["wrms"]**2))
    return column(y, f(p["U"]), f(p["uv"]), k, f(p["vrms"]**2), akk[:, 1], -akk[:, 5], a22[:, 4]), p["x_h"]

print("I25 a-priori phi22: LES (split pressure-strain) vs model = Rotta slow (C1 1.8) + IP rapid (C2 0.6); LOC local, NL kernel Le = 0.52*0.23 k^1.5/eps with wall images")
E = {"loc": [], "nl": []}; per = {}
for name in ("curved", "hill"):
    for s in (0.25, 0.5, 0.64, 0.96):
        r, xt, sa = crest(name, s); per[(name, s)] = r
        el, en = abs(np.log(r["loc"] / r["les"])) if r["loc"] > 0 else np.inf, abs(np.log(r["nl"] / r["les"])) if r["nl"] > 0 else np.inf
        E["loc"].append(el); E["nl"].append(en)
        print("  %-6s s %.2f (x %.3f, s_act %.3f): phi22 LES %.4g  LOC %.4g (e %.2f)  NL %.4g (e %.2f)  Le/d_w %.2f  windows ok %s"
              % (name, s, xt, sa, r["les"], r["loc"], el, r["nl"], en, r["Le"] / r["dw"], r["ok"]))
print("\nLMK (information only; compared with its unsplit velocity-pressure-gradient term Pi22)")
for nnn in (360, 411):
    r, xh = lmk(nnn); print("  x/h %d: Pi22 %.4g  LOC %.4g  NL %.4g  Le/d_w %.2f" % (xh, r["les"], r["loc"], r["nl"], r["Le"] / r["dw"]))
mL, mN = float(np.median(E["loc"])), float(np.median(E["nl"]))
print("\nmedian e over 8 crest stations: LOC %.3f  NL %.3f  (NL/LOC %.2f)" % (mL, mN, mN / mL if mL > 0 else np.nan))
rat = {}
for s in (0.64, 0.96):
    h, c = per[("hill", s)], per[("curved", s)]
    q = lambda r, key: r[key] / (r["DU"]**2 * r["Sp"])
    les = q(h, "les") / q(c, "les"); nl = q(h, "nl") / q(c, "nl"); lo = q(h, "loc") / q(c, "loc")
    rat[s] = nl / les
    print("  s %.2f hill/curved phi22 per dU^2 S_p: LES %.2f  NL %.2f (NL/LES %.2f)  LOC %.2f" % (s, les, nl, nl / les, lo))
conf = mN <= 0.75 * mL and all(abs(rat[s] - 1) <= 0.3 for s in rat) and mL >= 0.2
kill = mN > 0.9 * mL or all(abs(rat[s] - 1) > 0.3 for s in rat)
print("\nVERDICT (kill overrides confirm): NL %s%s" % ("KILLED" if kill else ("CONFIRMED" if conf else "neither"),
      "   [LOC median e < 0.2: local already good, NL cannot be confirmed]" if mL < 0.2 else ""))
print("Caveats: eps is the budget remainder in both LES sets (enters Rotta and Lambda); thin-layer (y-only) kernel; single images; LES phi includes SGS effects only through the resolved field.")
