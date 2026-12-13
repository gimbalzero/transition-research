"""I24 (SCREEN-GRADE; declared in ../../STATE.md "I24 declared"): k budgets, crest vs step, local (P) or non-local
(C + T + Dp + Dnu) supply; bounded shear-layer part; L4 primary, corrected L1 secondary. One run: python i24.py > i24.out"""
import pathlib, csv
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
src = (HERE / "i23c.py").read_text(); exec(compile(src.split("res = {}")[0], "i23c_defs", "exec"))   # bounded frame, norm, spread

def lmk_k(nnn):
    pth = D / "backstep_le_moin_kim1997" / f"rskk-{nnn}.dat"
    hdr = [l for l in open(pth) if l.lstrip().startswith("#")]
    need = ("Production", "Transport", "Viscous Diffusion", "Pressure", "Dissipation", "Convection")
    if not all(any(n.lower() in h.lower() for h in hdr) for n in need):
        raise SystemExit("rskk header does not list the six terms: " + " | ".join(h.strip() for h in hdr))
    a = np.array([[float(v) for v in l.split()] for l in open(pth) if l.strip() and not l.lstrip().startswith("#")]); a = a[np.argsort(a[:, 0])]
    cols = dict(P=a[:, 1], T=a[:, 2], Dnu=a[:, 3], Dp=a[:, 4], eps_raw=a[:, 5], C_raw=a[:, 6])
    ra = cols["P"] + cols["T"] + cols["Dnu"] + cols["Dp"] + cols["eps_raw"] + cols["C_raw"]
    rb = cols["P"] + cols["T"] + cols["Dnu"] + cols["Dp"] - cols["eps_raw"] - cols["C_raw"]
    sgn = 1.0 if np.sum(np.abs(ra)) <= np.sum(np.abs(rb)) else -1.0
    bud = dict(C=sgn * cols["C_raw"], P=cols["P"], T=cols["T"], Dp=cols["Dp"], Dnu=cols["Dnu"], eps=-sgn * cols["eps_raw"])
    bud["R"] = bud["C"] + bud["P"] + bud["T"] + bud["Dp"] + bud["Dnu"] - bud["eps"]
    p = read_lmk.profile(nnn); yb = a[:, 0]; f = lambda q: np.interp(yb, p["y_h"], q)
    k = 0.5 * (p["urms"]**2 + p["vrms"]**2 + p["wrms"]**2)
    bud["_k"] = f(k)
    fr = frame(yb, f(p["U"]), f(p["uv"]), f(p["vrms"]**2), bud); fr["x"] = p["x_h"]; fr["conv"] = "a" if sgn > 0 else "b"
    print("  LMK rskk-%d header: %s; sign convention %s" % (nnn, " | ".join(h.strip("# \n") for h in hdr[1:]), fr["conv"]))
    return fr

def crest_k(name, s):
    if name == "curved step LES":
        rows = list(csv.DictReader(l for l in open(D / "curvedstep_budgets_lardeau_les" / "columns_budgets.csv") if not l.startswith("#")))
        w = read_cbfs.wall(); neg = w["x"][w["tau_w"] < 0]; xs, xr = float(neg.min()), float(neg.max())
    else:
        rows = list(csv.DictReader(l for l in open(D / "periodic_hill_les_temmerman_budgets" / "columns.csv") if not l.startswith("#")))
        log = open(D / "periodic_hill_les_temmerman_budgets" / "make_columns.log").read()
        xs = float(log.split("x_sep ")[1].split()[0]); xr = float(log.split("x_reat ")[1].split()[0])
    tg = sorted({float(r["x_target"]) for r in rows}); xt = min(tg, key=lambda t: abs(t - (xs + s * (xr - xs))))
    rr = [r for r in rows if float(r["x_target"]) == xt]; g = lambda q: np.array([float(r[q]) for r in rr])
    if name == "curved step LES":
        y = g("y/H"); x = float(rr[0]["x/H"]); cols = read_cbfs.columns(); ck = min(cols, key=lambda kk: abs(float(np.median(cols[kk]["x"])) - x)); c = cols[ck]
        m = lambda q: np.interp(y, c["y"], c[q]); U, uv, vv, kk = m("U"), m("uv"), m("vv"), m("k")
        bud = dict(C=-g("convection_k"), P=g("production_k"), phi=g("pres_strain_k"), Dp=g("pres_diffusion_k"), T=g("turb_transport_k"),
                   Dnu=g("visc_diffusion_k"), eps=g("dissipation_k"))
    else:
        y = g("y"); U, uv, vv, kk = g("u/Ub"), g("uv/Ub^2"), g("vv/Ub^2"), g("k/Ub^2")
        bud = dict(C=g("convection_k"), P=g("production_k"), phi=g("pres_strain_k"), Dp=g("pres_diffusion_k"), T=g("turb_transport_k"),
                   Dnu=g("visc_diffusion_k"), eps=-g("dissipation_k"), sgs=g("sgsterm_k"))
    bud["R"] = sum(bud[q] for q in bud if q != "eps") - bud["eps"]; bud["_k"] = kk
    fr = frame(y, U, uv, vv, bud); fr["x"] = xt; fr["s"] = (xt - xs) / (xr - xs)
    return fr

NL = ("C", "T", "Dp", "Dnu")
def kr(c, st, mode):
    t, u = norm(c, mode), norm(st, mode); sc, ss = spread(c, mode), spread(st, mode)
    gains = ("P",) + NL
    Gc = sum(max(t[q], 0) for q in gains); Gs = sum(max(u[q], 0) for q in gains); dG = Gc - Gs
    sP = (max(t["P"], 0) - max(u["P"], 0)) / dG if dG > 0 else np.nan
    sN = sum(max(t[q], 0) - max(u[q], 0) for q in NL) / dG if dG > 0 else np.nan
    rP = t["P"] / u["P"]; floor = 2 * np.sqrt(sc["P"]**2 + ss["P"]**2 + u["R"]**2)
    loc_c = dG > 0 and sP >= 0.5 and rP >= 1.2; loc_k = rP <= 1.0 or (dG > 0 and sP < 0.3) or abs(t["P"] - u["P"]) < floor
    nl_c = dG > 0 and sN >= 0.5; nl_k = dG <= 0 or sN < 0.3
    vloc = "KILL" if loc_k else ("confirm" if loc_c else "neither"); vnl = "KILL" if nl_k else ("confirm" if nl_c else "neither")
    W = lambda f: f["win"][0.1]
    sh = (W(c)["_Sp"] if mode == "L4" else c["DU"] / c["dw"], W(st)["_Sp"] if mode == "L4" else st["DU"] / st["dw"])
    tau = (W(c)["_k"] / W(c)["eps"] * sh[0]) / (W(st)["_k"] / W(st)["eps"] * sh[1])
    print("    %s: P c|s %.4g|%.4g ratio %.2f floor %.3g | N c|s %.4g|%.4g | dG %+.3g shares P %.2f N %.2f | H-loc %s  H-nl %s | tau_k ratio %.2f"
          % (mode, t["P"], u["P"], rP, floor, sum(t[q] for q in NL), sum(u[q] for q in NL), dG, sP, sN, vloc, vnl, tau))
    print("        terms crest: " + " ".join("%s %+.4f" % (q, t[q]) for q in ("C", "P", "T", "Dp", "Dnu", "eps") + (("phi", "sgs") if "sgs" in t else ("phi",))))
    print("        terms step : " + " ".join("%s %+.4f" % (q, u[q]) for q in ("C", "P", "T", "Dp", "Dnu", "eps", "R")))
    return vloc, vnl, tau

res = {}; taus = []
for s, nnn in ((0.64, 360), (0.96, 411)):
    print("\n==== s = %.2f" % s); st = lmk_k(nnn)
    print("  LMK x/h %.0f: dU %.3f d_w %.3f offset %+.2f S_p %.3f" % (st["x"], st["DU"], st["dw"], st["off"], st["win"][0.1]["_Sp"]))
    for cn in ("curved step LES", "periodic hill LES"):
        c = crest_k(cn, s)
        print("  %s x %.2f s %.3f: dU %.3f d_w %.3f offset %+.2f%s S_p %.3f" % (cn, c["x"], c["s"], c["DU"], c["dw"], c["off"], "" if abs(c["off"]) <= 1 else " FLAG", c["win"][0.1]["_Sp"]))
        for mode in ("L4", "L1"):
            vl, vn, tau = kr(c, st, mode); res[(cn, s, mode)] = (vl, vn)
            if mode == "L4": taus.append(tau)

print("\nVERDICT (L4 decides; kill overrides confirm; stations then flows must agree)")
for h, idx in (("H-loc", 0), ("H-nl", 1)):
    per = []
    for cn in ("curved step LES", "periodic hill LES"):
        out = {}
        for mode in ("L4", "L1"):
            v = {res[(cn, s, mode)][idx] for s in (0.64, 0.96)}; out[mode] = v.pop() if len(v) == 1 else "mixed"
        per.append(out["L4"]); print("  %s %-18s L4 %s%s" % (h, cn, out["L4"], "" if out["L4"] == out["L1"] else "  [normalisation-dependent: L1 %s]" % out["L1"]))
    v = set(per); print("  %s OVERALL: %s" % (h, v.pop() if len(v) == 1 else "mixed between crest flows"))
med = float(np.median(taus))
print("  residence time tau_k = (k/eps) S_p, crest/step (L4): %s median %.2f -> %s" % (" ".join("%.2f" % t for t in taus), med, "same scale" if 1 / 1.3 <= med <= 1.3 else "scale differs"))
print("Caveats: Re 5100 vs 13700/10595; crest eps is the budget remainder; LMK pressure term is the velocity-pressure-gradient (pressure diffusion for k).")
