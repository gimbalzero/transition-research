"""D41 check script and assumption tests (data only; no march, no solver, no law scored).

Question (reports/turbmom_derivations.md D41): what sets the mixing length in the OUTER part of a wall layer
(eta = y/delta99 about 0.3-1), in zero and adverse pressure gradient together, and does the same statement give the
forms used in channels, pipes and free shear layers?

Exact consequences checked here (Part 1):
  E1  l = sqrt(-uv)/S and nu_t = -uv/S are diagnostic definitions; on a given profile they are fixed by the
      momentum-integrated stress and the shear. A closure for l is a closure for nu_t (and vice versa).
  E2  band identity: int_a^b nu_t S dy / int_a^b S dy = int_a^b (-uv) dy / (U(b) - U(a)).
  E3  energy identity: l = a1^(3/2) L_eps (eps/P), nu_t = a1^2 (k^2/eps)(eps/P), a1 = -uv/k, L_eps = k^(3/2)/eps,
      P = -uv S.
  E5  zero-stress surface with tau ~ c y, S ~ s y (channel centreline, jet or wake axis): nu_t -> c/s (finite),
      l -> infinity.
Assumption tests (data only; NOT evidence for any law):
  A26 outer nu_t = N u_m W Gamma(eta), u_m = sqrt(peak stress of the owned region), W = owned width (delta99)
  A27 Clauser: nu_t = alpha U_e delta* (alpha constant)
  A28 geometric: l/delta99 = f(eta) (R61's family; R61's own parabola printed for reference)
  A29 the structure parameter a1 = -uv/k is the same in ZPG and APG outer layers
  A30 Gamma(eta) = Klebanoff's gamma(y/delta99) in ZPG and APG
  A31 one N across flow families (BL, channel, pipe, free shear)
Every constant is fixed on the ZPG DNS profile at Re_theta 2001 (the designated case of R61's beta).

    python validation/turbmom_d41_outer_length.py > validation/turbmom_d41_outer_length.log
"""
import contextlib
import io
import sys
import warnings
from math import erfc
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
from turbmom.data import _numeric_rows  # noqa: E402
from turbmom.principle import CONST as K, length as principle_length  # noqa: E402
import turbmom_d40_outer_cap as d40  # noqa: E402
import turbmom_unify_invariant as UI  # noqa: E402

warnings.filterwarnings("ignore")
KAP, A_VD, C_ZPG = K["kappa"], K["A"], K["c"]
ETAS = (0.3, 0.5, 0.7)
XS = d40.XS
CASES = ("b1n", "b2n", "m13n", "m16n", "m18n")


def gamma_kleb(eta):
    """Klebanoff (1955) fit, data/zpg_klebanoff1955: gamma = 0.5 erfc[5 (y/delta - 0.78)]."""
    return 0.5 * erfc(5.0 * (eta - 0.78))


# ---------------------------------------------------------------- Part 1: exact identities
def part1():
    print("Part 1. Exact identities (sympy)")
    y, a, b = sp.symbols("y a b", real=True)
    U = sp.Function("U")(y); nut = sp.Function("nu_t")(y)
    uv = -nut * sp.diff(U, y)                                   # E1 definition: -uv = nu_t S
    lhs = sp.Integral(nut * sp.diff(U, y), (y, a, b))
    rhs = sp.Integral(-uv, (y, a, b))
    print("  E2: int nu_t S dy - int (-uv) dy =", sp.simplify(lhs.doit() - rhs.doit()),
          "; denominator int_a^b S dy = U(b) - U(a):",
          sp.simplify(sp.Integral(sp.diff(U, y), (y, a, b)).doit() - (U.subs(y, b) - U.subs(y, a))))
    tau, S, k, eps = sp.symbols("tau S k epsilon", positive=True)
    a1, Le, P = tau / k, k ** sp.Rational(3, 2) / eps, tau * S
    print("  E3: sqrt(tau)/S - a1^(3/2) L_eps eps/P =",
          sp.simplify(sp.sqrt(tau) / S - a1 ** sp.Rational(3, 2) * Le * eps / P),
          "; tau/S - a1^2 (k^2/eps)(eps/P) =", sp.simplify(tau / S - a1 ** 2 * k ** 2 / eps * eps / P))
    c, s, yy = sp.symbols("c s y", positive=True)
    print("  E5: tau = c y, S = s y:  lim nu_t =", sp.limit((c * yy) / (s * yy), yy, 0),
          "; lim l =", sp.limit(sp.sqrt(c * yy) / (s * yy), yy, 0, "+"))


# ---------------------------------------------------------------- profile quantities
def quant(y, U, uv, nu, ut, D, Ue, etas=ETAS):
    """nu_t, l and their normalisations at the given eta = y/delta99 (fixed profile)."""
    S = np.gradient(U, y); tau = nu * S - uv
    m = (y > 0) & (y <= D)
    uD = float(np.interp(D, y, U))
    ds = float(np.trapezoid(np.append(1 - U[m] / Ue, 1 - uD / Ue), np.append(y[m], D)))
    tR = float(tau[m].max()); um = np.sqrt(tR)
    with np.errstate(all="ignore"):
        nut = -uv / S
        l = np.sqrt(np.clip(-uv, 0, None)) / S
    out = {}
    for e in etas:
        yy = e * D
        n, L, s = (float(np.interp(yy, y, q)) for q in (nut, l, S))
        out[e] = dict(nut=n, l=L, S=s, lod=L / D, N=n / (um * D), alpha=n / (Ue * ds),
                      yp=yy * ut / nu)
    return out, dict(Ret=D * ut / nu, um=um, ut=ut, D=D, Ue=Ue, ds=ds, tRw=tR / ut ** 2, tau=tau, S=S, y=y, U=U)


def zpg_rows():
    rows = []
    for f in sorted((ROOT / "data/bl_dns").glob("vel_*_dns.prof")):
        a = _numeric_rows(f)
        eta, yp, U, ur, vr, wr, uv, S = (a[:, i] for i in (0, 1, 2, 3, 4, 5, 6, 12))
        D = float(yp[1] / eta[1]); Ue = float(U[-1])
        txt = f.read_text(errors="replace")
        Reth = float(txt.split("Re_{\\theta}")[1].split("=")[1].split()[0])
        q, s = quant(yp, U, uv, 1.0, 1.0, D, Ue, etas=ETAS + (0.85,))
        rows.append(dict(f=f, Reth=Reth, q=q, s=s, a=a))
    return rows


def zpg_interp(rows, Ret, key, e):
    lr = np.log([r["s"]["Ret"] for r in rows]); v = np.array([r["q"][e][key] for r in rows])
    o = np.argsort(lr)
    return float(np.interp(np.log(Ret), lr[o], v[o]))


def zref(rows):
    return min(rows, key=lambda r: abs(r["Reth"] - 2000))


# ---------------------------------------------------------------- Part 2: ZPG
def part2(rows):
    print("\nPart 2. ZPG DNS (Schlatter & Orlu 2010): outer quantities against Re (fixed profiles)")
    print("  Re_theta Re_tau | eta .3: l/d99  N=nu_t/(u_m d99)  alpha=nu_t/(U_e d*) | eta .5: same | eta .7: same"
          " | eta .85: N")
    for r in rows:
        q = r["q"]
        print(f"  {r['Reth']:7.0f} {r['s']['Ret']:6.0f} | " + " | ".join(
            f"{q[e]['lod']:.4f} {q[e]['N']:.4f} {q[e]['alpha']:.4f}" for e in ETAS) + f" | {q[0.85]['N']:.4f}")
    lo = [r for r in rows if r["s"]["Ret"] > 300]
    for e in ETAS:
        for key, sq, name in (("lod", 2, "l/d99 (A28; as nu_t, squared)"), ("N", 1, "N (A26)"),
                              ("alpha", 1, "alpha (A27)")):
            v = np.array([r["q"][e][key] for r in lo]) ** sq
            print(f"  eta {e}: {name:30s} change Re_tau 360 -> 1270 (nu_t units): {v[-1] / v[0] - 1:+.3f}")
    z = zref(rows)
    print(f"  constants fixed on Re_theta {z['Reth']:.0f}: " + "; ".join(
        f"eta {e}: l/d99 {z['q'][e]['lod']:.4f} N {z['q'][e]['N']:.4f} alpha {z['q'][e]['alpha']:.4f}"
        for e in ETAS))
    rz = z["q"]
    lr61 = {e: KAP * e * (1 - np.exp(-rz[e]["yp"] / A_VD)) * (1 - e / C_ZPG) for e in ETAS}
    print("  R61 outer length on the same profile (c = 1.118): l_R61/l_DNS " + " ".join(
        f"eta {e}: {lr61[e] / rz[e]['lod']:.3f}" for e in ETAS) + "; as nu_t (l^2 S): " + " ".join(
        f"{(lr61[e] / rz[e]['lod']) ** 2:.3f}" for e in ETAS))


# ---------------------------------------------------------------- Part 3: APG model/data nu_t ratios
def apg_stations(zrows):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rows40 = d40.part2()
        Ws_Z, zs_Z, _ = d40.zpg_ref(rows40)
        st40 = {c: d40.bobke_case(c, rows40, d40.BETA / Ws_Z, d40.BETA * zs_Z) for c in CASES}
    out = []
    for c in CASES:
        d = np.load(ROOT / f"data/apg_bl_dns/bobke2017_{c}.npz")
        nu = float(d["nu"][0]); xs = d["x"][d["idx"]]
        for k, X in enumerate(XS):
            j = int(np.argmin(np.abs(xs - X))); i = int(d["idx"][j])
            q, s = quant(d["y"][j].astype(float), d["U"][j].astype(float), d["uv"][j].astype(float), nu,
                         float(d["ut"][i]), float(d["delta99"][i]), float(d["Ue"][i]), etas=ETAS + (0.85,))
            k3 = None if c == "b2n" else 0.5 * (d["uu"][j] + d["vv"][j] + d["ww"][j]).astype(float)
            out.append(dict(name=f"{c} x={xs[j]:.0f}", case=c, beta=float(d["beta"][i]), q=q, s=s,
                            ceff=st40[c][k]["c"]["R61"], k=k3, uv=d["uv"][j].astype(float),
                            y=d["y"][j].astype(float)))
    return out


def kitsios_stations():
    st = {}
    for line in (ROOT / "data/apg_kitsios2017/stations.dat").read_text().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        p = line.split(); st.setdefault(p[0], []).append([float(v) for v in p[1:]])
    nu = 0.000285714
    out = []
    for case, tags in (("beta1", ("268.9", "280.0", "291.1")), ("beta39", ("310.7", "329.8", "348.9"))):
        S = np.array(st[case])
        for kk, t in enumerate(tags):
            P = np.loadtxt(ROOT / f"data/apg_kitsios2017/kitsios2017_{case}_x{t}.dat")
            ep = np.loadtxt(ROOT / f"data/apg_kitsios2017/kitsios2017_{case}_x{t}.eps")
            y, U, uu, vv, ww, uv = P.T
            ut, D, Ue = S[kk, 1], S[kk, 2], S[kk, 7]
            q, s = quant(y, U, uv, nu, ut, D, Ue, etas=ETAS + (0.85,))
            out.append(dict(name=f"{case} x={S[kk, 0]:.1f}", case=case, beta=S[kk, 6], q=q, s=s,
                            k=0.5 * (uu + vv + ww), uv=uv, y=y,
                            eps=-np.interp(y, ep[:, 0], ep[:, 1])))
    return out


def ratios(st, z, zrows, e):
    """model nu_t / data nu_t at a fixed profile, constant fixed on the ZPG Re_theta 2001 profile; and the
    same divided by the model's own ZPG ratio at matched Re_tau (the A25-type normalisation)."""
    q, s = st["q"][e], st["s"]
    zq = z["q"][e]; Ret = s["Ret"]
    r = {}
    r["A26"] = zq["N"] / q["N"]
    r["A27"] = zq["alpha"] / q["alpha"]
    r["A28"] = (zq["lod"] / q["lod"]) ** 2
    lr = KAP * e * s["D"] * (1 - np.exp(-q["yp"] / A_VD)) * max(1 - e / max(st.get("ceff", C_ZPG), 1.0), 0.0)
    r["R61"] = (lr / q["l"]) ** 2
    zm = dict(A26=zq["N"] / zpg_interp(zrows, Ret, "N", e), A27=zq["alpha"] / zpg_interp(zrows, Ret, "alpha", e),
              A28=(zq["lod"] / zpg_interp(zrows, Ret, "lod", e)) ** 2)
    lrz = KAP * e * (1 - np.exp(-e * Ret / A_VD)) * (1 - e / C_ZPG)
    zm["R61"] = (lrz / zpg_interp(zrows, Ret, "lod", e)) ** 2
    rn = {k: r[k] / zm[k] for k in r}
    return r, rn


MODELS = ("A26", "A27", "A28", "R61")


def part3(zrows, apg, kit):
    z = zref(zrows)
    print("\nPart 3. Model nu_t / data nu_t on fixed profiles (constant fixed on ZPG Re_theta 2001;"
          " R61 with its station c_eff from D40)")
    print("  'raw' = with the Re_theta 2001 constant; 'norm' = divided by the same model's ZPG ratio at matched"
          " Re_tau (removes the ZPG Re drift, as D40's A25)")
    print("  ZPG profiles (raw):")
    for r in zrows:
        rr = [ratios(dict(q=r["q"], s=r["s"]), z, zrows, e)[0] for e in ETAS]
        print(f"   Re_theta {r['Reth']:5.0f}: " + " | ".join(
            " ".join(f"{m} {x[m]:.3f}" for m in MODELS) for x in rr))
    print("  Bobke APG stations, eta .3 | .5 | .7 (raw):")
    tab = {e: {m: [] for m in MODELS} for e in ETAS}
    tabn = {e: {m: [] for m in MODELS} for e in ETAS}
    for st in apg:
        rr = []
        for e in ETAS:
            r, rn = ratios(st, z, zrows, e); rr.append(r)
            for m in MODELS:
                tab[e][m].append(r[m]); tabn[e][m].append(rn[m])
        print(f"   {st['name']:12s} beta {st['beta']:5.2f} Ret {st['s']['Ret']:4.0f} c_eff {st['ceff']:.3f}: "
              + " | ".join(" ".join(f"{m} {x[m]:.3f}" for m in MODELS) for x in rr))
    print("  Summary over the 25 Bobke stations: min / median / max of model/data nu_t")
    for e in ETAS:
        for lab, T in (("raw ", tab), ("norm", tabn)):
            print(f"   eta {e} {lab}: " + "  ".join(
                f"{m} {np.min(T[e][m]):.3f}/{np.median(T[e][m]):.3f}/{np.max(T[e][m]):.3f}" for m in MODELS))
    print("  |log(model/data)| median over the 25 stations and eta .3/.5/.7 (raw; smaller is more invariant): "
          + " ".join(f"{m} {np.median(np.abs(np.log(np.concatenate([tab[e][m] for e in ETAS])))):.3f}"
                     for m in MODELS))
    print("  Kitsios et al. 2017 (held out from every D41 choice; beta 39: delta99 in a rotational free stream,"
          " reported only):")
    for st in kit:
        st = dict(st, ceff=C_ZPG if st["case"] == "beta39" else st.get("ceff", np.nan))
        rr = [ratios(st, z, zrows, e) for e in ETAS]
        print(f"   {st['name']:14s} beta {st['beta']:5.2f} Ret {st['s']['Ret']:5.0f}: raw " + " | ".join(
            " ".join(f"{m} {x[0][m]:.3f}" for m in ("A26", "A27", "A28")) for x in rr)
            + "   norm " + " | ".join(" ".join(f"{m} {x[1][m]:.3f}" for m in ("A26", "A27", "A28")) for x in rr))
    return tab, tabn


# ---------------------------------------------------------------- Part 4: energy route (A29)
def part4(zrows, apg, kit):
    print("\nPart 4. Energy identity E3, l = a1^1.5 L_eps (eps/P): which factor moves (A29)")
    print("  ZPG (Schlatter & Orlu budgets, data/wall_budget_dns/zpg): eta .3 | .5 | .7 : a1  L_eps/d99  P/eps"
          "  l/d99  l/(a1^1.5 L_eps eps/P) [budget P vs -uv S]")
    zf = {}
    for r in zrows:
        a = r["a"]; eta, yp, ur, vr, wr, uv, S = (a[:, i] for i in (0, 1, 3, 4, 5, 6, 12))
        D = r["s"]["D"]; k = 0.5 * (ur ** 2 + vr ** 2 + wr ** 2)
        b = _numeric_rows(ROOT / "data/wall_budget_dns/zpg" / r["f"].name.replace("vel", "bud").replace(
            "dns.prof", "dns_k.prof"))
        eps = -np.interp(yp, b[:, 1], b[:, 4]); P = np.interp(yp, b[:, 1], b[:, 3])
        vals = []
        for e in ETAS:
            i = lambda f: float(np.interp(e, eta, f))
            a1 = -i(uv) / i(k); Le = i(k) ** 1.5 / i(eps) / D; pe = i(P) / i(eps); lo = np.sqrt(-i(uv)) / i(S) / D
            vals.append((a1, Le, pe, lo, lo / (a1 ** 1.5 * Le / pe)))
        zf[r["s"]["Ret"]] = vals
        print(f"   Re_theta {r['Reth']:5.0f}: " + " | ".join(" ".join(f"{v:.3f}" for v in t) for t in vals))
    print("  Kitsios beta 1 (eps from the archive budgets; held out):")
    rets = np.array(sorted(zf));
    for st in [s for s in kit if s["case"] == "beta1"]:
        y, uv, k, eps = st["y"], st["uv"], st["k"], st["eps"]; S = st["s"]["S"]; D = st["s"]["D"]
        vals = []
        for jj, e in enumerate(ETAS):
            i = lambda f: float(np.interp(e * D, y, f))
            a1 = -i(uv) / i(k); Le = i(k) ** 1.5 / i(eps) / D; pe = -i(uv) * i(S) / i(eps)
            lo = np.sqrt(-i(uv)) / i(S) / D
            zz = [np.interp(np.log(st["s"]["Ret"]), np.log(rets), [zf[R][jj][n] for R in rets]) for n in range(4)]
            vals.append(f"{a1:.3f} {Le:.3f} {pe:.2f} {lo:.4f} (ZPG matched Re_tau: {zz[0]:.3f} {zz[1]:.3f} {zz[2]:.2f}"
                        f" {zz[3]:.4f}; factors a1^1.5 {(a1 / zz[0]) ** 1.5:.3f} L_eps {Le / zz[1]:.3f}"
                        f" eps/P {zz[2] / pe:.3f})")
        print(f"   {st['name']}: " + " | ".join(vals))
    print("  Bobke a1 = -uv/k at eta .3 .5 .7 against ZPG at matched Re_tau (b2n excluded: vv defective):")
    ra = []
    for st in apg:
        if st["k"] is None:
            continue
        D = st["s"]["D"]
        a1 = [float(np.interp(e * D, st["y"], -st["uv"]) / np.interp(e * D, st["y"], st["k"])) for e in ETAS]
        az = [float(np.interp(np.log(st["s"]["Ret"]), np.log(rets), [zf[R][jj][0] for R in rets]))
              for jj in range(3)]
        ra += [x / y for x, y in zip(a1, az)]
        print(f"   {st['name']:12s} beta {st['beta']:5.2f}: a1 " + " ".join(f"{v:.3f}" for v in a1)
              + "  ratio to ZPG " + " ".join(f"{x / y:.3f}" for x, y in zip(a1, az)))
    ra = np.array(ra)
    print(f"  a1(APG)/a1(ZPG): min {ra.min():.3f} median {np.median(ra):.3f} max {ra.max():.3f};"
          f" as a factor on l (^1.5): {ra.min() ** 1.5:.3f}-{ra.max() ** 1.5:.3f};"
          f" in nu_t units (^2, at fixed k^2/eps and eps/P): min {ra.min() ** 2:.3f} median {np.median(ra) ** 2:.3f}"
          f" max {ra.max() ** 2:.3f}  [Bobke resolved LES k against the ZPG DNS reference]")


# ---------------------------------------------------------------- Part 5: band identity E2
def part5(zrows, apg):
    print("\nPart 5. E2 on the band eta 0.3-0.7: Nbar = int(-uv)dy/(U(.7d)-U(.3d)); Nbar/(u_m d99) ="
          " I_tau / D_m, I_tau = int (-uv)/tau_R d eta, D_m = (U(.7d)-U(.3d))/u_m")
    def band(s, uv):
        y, U, D, um = s["y"], s["U"], s["D"], s["um"]
        m = (y >= 0.3 * D) & (y <= 0.7 * D)
        yy = np.concatenate([[0.3 * D], y[m], [0.7 * D]])
        f = np.interp(yy, y, -uv)
        It = float(np.trapezoid(f, yy)) / um ** 2 / D
        Dm = float(np.interp(0.7 * D, y, U) - np.interp(0.3 * D, y, U)) / um
        S = np.gradient(U, y); nut = -uv / S
        g = np.interp(yy, y, nut * S); h = np.interp(yy, y, S)
        direct = float(np.trapezoid(g, yy) / np.trapezoid(h, yy)) / (um * D)
        return It, Dm, It / Dm, direct
    print("  ZPG:")
    for r in zrows:
        a = r["a"]
        It, Dm, Nb, dr = band(r["s"], a[:, 6])
        print(f"   Re_theta {r['Reth']:5.0f}: I_tau {It:.4f} D_m {Dm:.3f} Nbar/(u_m d) {Nb:.4f}"
              f" (direct shear-weighted mean {dr:.4f})")
    print("  APG (Bobke):")
    rr = []
    for st in apg:
        It, Dm, Nb, dr = band(st["s"], st["uv"])
        rr.append((It, Dm, Nb))
        print(f"   {st['name']:12s} beta {st['beta']:5.2f}: I_tau {It:.4f} D_m {Dm:.3f} Nbar/(u_m d) {Nb:.4f}"
              f" (direct {dr:.4f})")
    rr = np.array(rr)
    print(f"  APG ranges: I_tau {rr[:, 0].min():.4f}-{rr[:, 0].max():.4f}, D_m {rr[:, 1].min():.3f}-"
          f"{rr[:, 1].max():.3f}, Nbar/(u_m d) {rr[:, 2].min():.4f}-{rr[:, 2].max():.4f}")


# ---------------------------------------------------------------- Part 6: cross-family (A31)
def owned(y, U, uv, y0, W, Uedge, nu=0.0):
    """nu = 1 for wall flows in wall units: u_m from the peak TOTAL stress (= u_tau), as in Parts 2-3."""
    S = np.gradient(U, y)
    sg = np.sign(np.interp(y0 + 0.5 * W, y, S)); S = S * sg; tau = -uv * sg + nu * S
    m = (y >= y0) & (y <= y0 + W)
    um = float(np.sqrt(tau[m].max()))
    Ws = float(np.trapezoid(tau[m], y[m])) / um ** 2
    with np.errstate(all="ignore"):
        nut = (tau - nu * S) / S
    I = abs(float(np.trapezoid(Uedge - U[m], y[m])))
    r = {}
    for e in ETAS:
        n = float(np.interp(y0 + e * W, y, nut))
        r[e] = dict(N=n / (um * W), Ns=n / (um * Ws), lW=np.sqrt(max(float(np.interp(y0 + e * W, y, tau - nu * S)), 0))
                    / float(np.interp(y0 + e * W, y, S)) / W, alpha=n / I)
    return r, Ws / W


def edge99(y, U, y0, Ue, Uin):
    d = np.abs(U - Ue) / abs(Uin - Ue); m = y > y0
    yy, dd = y[m], d[m]
    k = int(np.argmax(dd <= 0.01))
    return float(np.interp(0.01, [dd[k], dd[k - 1]], [yy[k], yy[k - 1]]))


def part6(zrows):
    print("\nPart 6. One statement across flow families (A31). Owned region: from the inner bounding surface"
          " (wall, symmetry plane; mixing layer: stress peak) to its outer end (BL: delta99; channel/pipe: centre;"
          " free flows: where |U - U_edge| = 1% of its inner value).")
    print("  N = nu_t/(u_m W), Ns = nu_t/(u_m W_s) with W_s = int tau dy / tau_max (R60's width), l/W,"
          " alpha_gen = nu_t / int |U_edge - U| dy;  at eta = (y - y0)/W = .3 | .5 | .7")
    fam = []
    z = zref(zrows)
    s = z["s"]; a = z["a"]
    r, ws = owned(a[:, 1], a[:, 2], a[:, 6], 0.0, s["D"], s["Ue"], nu=1.0)
    fam.append((f"BL ZPG Re_theta {z['Reth']:.0f}", r, ws))
    for p in UI.load_channel():
        y = p["y"]; h = y[-1] / 2; m = y <= h
        r, ws = owned(y[m], p["U"][m], p["uv"][m], 0.0, h, float(np.interp(h, y, p["U"])), nu=1.0)
        fam.append(("channel " + p["case"], r, ws))
    for p in UI.load_pipe():
        y = p["y"]; h = p["axis"]; m = y <= h
        r, ws = owned(y[m], p["U"][m], p["uv"][m], 0.0, h, float(np.interp(h, y, p["U"])), nu=1.0)
        fam.append(("pipe " + p["case"], r, ws))
    for p, nm in ((UI.load_plane_jet()[0], "plane jet (G&W 1976)"), (UI.load_round_jet()[0], "round jet (HCG fits)"),
                  (UI.load_wake()[0], "plane wake (Gaussian, W&M S)")):
        y, U, uv = p["y"], p["U"], p["uv"]; m = y >= 0; y, U, uv = y[m], U[m], uv[m]
        Ue = float(U[-1]); W = edge99(y, U, 0.0, Ue, float(U[0]))
        r, ws = owned(y, U, uv, 0.0, W, Ue)
        fam.append((nm, r, ws))
    p = UI.load_mixing_layer()[0]; y, U, uv = p["y"], p["U"], p["uv"]
    iR = int(np.argmax(np.abs(uv))); sl = y >= y[iR]
    yy, UU, vv = y[sl], U[sl], uv[sl]; Ue = float(UU[-1]); W = edge99(yy, UU, float(y[iR]), Ue, float(U[iR]))
    r, ws = owned(yy, UU, vv, float(y[iR]), W, Ue)
    fam.append(("mixing layer (B&M, low side)", r, ws))
    for nm, r, ws in fam:
        print(f"   {nm:30s} W_s/W {ws:.3f}: " + " | ".join(
            f"N {r[e]['N']:.4f} Ns {r[e]['Ns']:.4f} l/W {r[e]['lW']:.4f} a {r[e]['alpha']:.4f}" for e in ETAS))
    print("  spread (max/min) at eta .5 over the listed profiles:")
    for key in ("N", "Ns", "lW", "alpha"):
        sq = 2 if key == "lW" else 1
        wall = [r[0.5][key] ** sq for nm, r, ws in fam if nm.startswith(("BL", "channel", "pipe"))]
        allv = [r[0.5][key] ** sq for nm, r, ws in fam]
        print(f"   {key:5s} (l/W squared, nu_t units): wall flows {max(wall) / min(wall):.2f}x, all {max(allv) / min(allv):.2f}x")
    ch = {nm: r for nm, r, ws in fam if nm.startswith("channel")}
    pi = {nm: r for nm, r, ws in fam if nm.startswith("pipe")}
    pairs = (("channel Re_tau 547", "pipe Re_tau 496"), ("channel Re_tau 934", "pipe Re_tau 1132"),
             ("channel Re_tau 2004", "pipe Re_tau 1972"), ("channel Re_tau 4179", "pipe Re_tau 6008"))
    print("  channel/pipe at near-matched Re_tau (identical tau(eta) = 1 - eta and W): N_channel/N_pipe at eta .3 .5 .7")
    for c, pp in pairs:
        print(f"   {c} / {pp}: " + " ".join(f"{ch[c][e]['N'] / pi[pp][e]['N']:.3f}" for e in ETAS))
    for fam_name in ("channel", "pipe"):
        v = [r[0.5]["N"] for nm, r, ws in fam if nm.startswith(fam_name)]
        print(f"  within-family scatter of N at eta .5, {fam_name}: {min(v):.4f}-{max(v):.4f} ({max(v) / min(v):.2f}x)")
    # would one N fixed on the ZPG BL bind in the channel / pipe?
    # (i) the principle's own nu_t in its own parallel solution: tau = 1 - eta = nu_t S (viscous part neglected) and
    #     nu_t = l^2 S give nu_t = l sqrt(tau); (ii) the mixed quantity l_principle^2 S_DNS (labelled as such).
    # Premises: min-type blending of the principle with the cap; N taken flat at its eta 0.5 value, no Gamma.
    NZ = z["q"][0.5]["N"]
    print(f"  Would a single cap N u_tau h, N = {NZ:.4f} (ZPG BL, eta .5, flat, no Gamma; min-type blending) bind?"
          " (i) principle's own nu_t = l sqrt(tau) [its parallel solution, viscous part neglected];"
          " (ii) mixed l_principle^2 S_DNS")
    for p in UI.load_channel() + UI.load_pipe():
        y = p["y"]; h = p["axis"] if p["axis"] is not None else y[-1] / 2; m = (y > 0) & (y <= h)
        yp, U = y[m], p["U"][m]; eta = yp / h
        S = np.gradient(U, yp)
        geo = "pipe" if p["cls"] == "pipe" else "channel"
        l = principle_length(yp, 1.0 - eta, geometry=geo, eta=eta)
        own = l * np.sqrt(np.maximum(1.0 - eta, 0.0)) / h
        mix = l ** 2 * S / h
        w37 = (eta >= 0.3) & (eta <= 0.7); w2 = eta >= 0.2
        print(f"   {p['cls']:7s} {p['case']:12s}: (i) at eta .3 .5 .7 "
              + " ".join(f"{float(np.interp(e, eta, own)):.4f}" for e in ETAS)
              + f", fraction > cap on eta .3-.7 {float(np.mean(own[w37] > NZ)):.2f}, on eta >= .2 {float(np.mean(own[w2] > NZ)):.2f}"
              + " | (ii) " + " ".join(f"{float(np.interp(e, eta, mix)):.4f}" for e in ETAS)
              + f", fraction > cap on eta >= .2 {float(np.mean(mix[w2] > NZ)):.2f}")


# ---------------------------------------------------------------- Part 7: intermittency (A30)
def part7(zrows, apg):
    print("\nPart 7. Outer fall-off against Klebanoff's gamma (A30): N(eta)/N(0.5) against gamma(eta)/gamma(0.5)")
    g = {e: gamma_kleb(e) / gamma_kleb(0.5) for e in (0.7, 0.85)}
    print(f"  Klebanoff: gamma(.7)/gamma(.5) {g[0.7]:.3f}, gamma(.85)/gamma(.5) {g[0.85]:.3f}")
    zz = np.array([[r["q"][0.7]["N"] / r["q"][0.5]["N"], r["q"][0.85]["N"] / r["q"][0.5]["N"]] for r in zrows])
    aa = np.array([[s["q"][0.7]["N"] / s["q"][0.5]["N"], s["q"][0.85]["N"] / s["q"][0.5]["N"]] for s in apg])
    for lab, v in (("ZPG (10)", zz), ("APG Bobke (25)", aa)):
        print(f"  {lab:15s}: N(.7)/N(.5) {v[:, 0].min():.3f}-{v[:, 0].max():.3f} (median {np.median(v[:, 0]):.3f});"
              f" N(.85)/N(.5) {v[:, 1].min():.3f}-{v[:, 1].max():.3f} (median {np.median(v[:, 1]):.3f})")


# ---------------------------------------------------------------- spread of the processing
def spread(zrows, apg):
    print("\nPart 8. Processing spread: S from a 5-point smoothed U (moving average of the gradient) instead of the"
          " raw gradient; max |relative change| of N at eta .3 .5 .7 over the 25 Bobke stations and 10 ZPG profiles")
    mx = 0.0
    for st in apg:
        s = st["s"]; y, U, D, um = s["y"], s["U"], s["D"], s["um"]
        S2 = np.convolve(np.pad(np.gradient(U, y), 2, mode="edge"), np.ones(5) / 5, mode="valid")
        for e in ETAS:
            n2 = float(np.interp(e * D, y, -st["uv"] / S2)) / (um * D)
            mx = max(mx, abs(n2 / st["q"][e]["N"] - 1))
    for r in zrows:
        s = r["s"]; a = r["a"]; y, U, D, um = s["y"], s["U"], s["D"], s["um"]
        S2 = np.convolve(np.pad(np.gradient(U, y), 2, mode="edge"), np.ones(5) / 5, mode="valid")
        for e in ETAS:
            n2 = float(np.interp(e * D, y, -a[:, 6] / S2)) / (um * D)
            mx = max(mx, abs(n2 / r["q"][e]["N"] - 1))
    print(f"  max |dN/N| = {mx:.4f}")
    mc = 0.0
    for p in UI.load_channel() + UI.load_pipe():
        y = p["y"]; h = p["axis"] if p["axis"] is not None else y[-1] / 2; m = (y > 0) & (y <= h)
        yy, U, uv = y[m], p["U"][m], p["uv"][m]
        S1 = np.gradient(U, yy)
        S2 = np.convolve(np.pad(S1, 2, mode="edge"), np.ones(5) / 5, mode="valid")
        for e in ETAS:
            n1 = float(np.interp(e * h, yy, -uv / S1)); n2 = float(np.interp(e * h, yy, -uv / S2))
            mc = max(mc, abs(n2 / n1 - 1))
    print(f"  channel and pipe (10 profiles), same check: max |dN/N| = {mc:.4f}")


def main():
    part1()
    zrows = zpg_rows()
    part2(zrows)
    apg = apg_stations(zrows)
    kit = kitsios_stations()
    part3(zrows, apg, kit)
    part4(zrows, apg, kit)
    part5(zrows, apg)
    part6(zrows)
    part7(zrows, apg)
    spread(zrows, apg)


if __name__ == "__main__":
    main()
