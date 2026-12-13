"""fpB8: -uv/vv in the log layer predicted as rho_0 * min(1, P/eps) from local measured budgets, as frozen in
LOOPB8_FREEZE.md (df9fbc4). rho_0 = -uv/vv of Tavoularis & Corrsin (1981), last three stations (as fp14).

Owner sandbox, line B, 2026-12-13. Screen-grade. No model is run. B8-a/b not blind for the ratios (blind for P/eps);
B8-c blind (El Khoury pipe 1000). Exits non-zero unless every scorable part passes.
"""
import csv
import glob
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "..", "data")
P = lambda *p: os.path.join(DATA, *p)


def rows(path, mincol=6):
    out = []
    for ln in open(path, errors="replace"):
        if ln.lstrip().startswith("%"):
            continue
        try:
            v = [float(t) for t in ln.replace(",", " ").split()]
        except ValueError:
            continue
        if len(v) >= mincol:
            out.append(v)
    n = max(set(len(r) for r in out), key=[len(r) for r in out].count)
    return np.array([r for r in out if len(r) == n])


def tc_rho0():
    f = P("homogeneous_shear_tavoularis_corrsin1981", "HOM21A.DAT")
    a = np.array([[float(t) for t in ln.split()] for ln in open(f).read().splitlines()[5:] if ln.strip()])[-3:]
    q2 = a[:, 1] + a[:, 2] + a[:, 3]
    uu, vv, cc = np.mean(a[:, 1] / q2), np.mean(a[:, 2] / q2), np.mean(a[:, 4])
    return cc * np.sqrt(uu * vv) / vv


# Each loader returns dict: ret, yd (y/delta), yp, vv, uv (= |uv|), dudy (dU+/dy+), eps (positive), all wall units.
def lee_moser(ret_tag):
    d = P("wall_budget_dns", "channel_lee_moser")
    m = rows(os.path.join(d, f"LM_Channel_{ret_tag}_mean_prof.dat"))
    f = rows(os.path.join(d, f"LM_Channel_{ret_tag}_vel_fluc_prof.dat"))
    b = rows(os.path.join(d, f"LM_Channel_{ret_tag}_RSTE_k_prof.dat"))
    return dict(ret=m[-1, 1] / m[-1, 0], yd=m[:, 0], yp=m[:, 1], vv=f[:, 3], uv=np.abs(f[:, 5]), dudy=m[:, 3], eps=np.abs(b[:, 7]),
                prod_budget=b[:, 2])


def lm_couette500():
    d = P("couette_dns_lee_moser2018")
    m = rows(os.path.join(d, "LM_Couette_R0500_100PI_mean_prof.txt"), 4)
    f = rows(os.path.join(d, "LM_Couette_R0500_100PI_vel_fluc_prof.txt"))
    b = rows(os.path.join(d, "LM_Couette_R0500_100PI_RSTE_k_prof.txt"))
    return dict(ret=m[-1, 1] / m[-1, 0], yd=m[:, 0], yp=m[:, 1], vv=f[:, 3], uv=np.abs(f[:, 5]), dudy=m[:, 3], eps=np.abs(b[:, 7]),
                prod_budget=b[:, 2])


def hoyas_couette():
    a = rows(P("couette_dns", "Cou2000.16pi.avg.txt"))           # y/h, y+, U+, u', v', w', uv'+, dU/dy+
    low = a[:, 0] <= 1.0 + 1e-12
    a = a[low]
    eps = 0.0
    for c in ("uu", "vv", "ww"):
        bb = rows(P("couette_budget_hoyas2024", f"Cou2000.16pi6pi.{c}.txt"))   # y/h, y+, dissip, prod, ...
        bb = bb[bb[:, 0] <= 1.0 + 1e-12]
        eps = eps + 0.5 * np.interp(a[:, 0], bb[:, 0], np.abs(bb[:, 2]))
    yp = a[:, 0] * 1976.0 if a[:, 1].max() < 1.0 else a[:, 1]
    return dict(ret=yp.max() / a[:, 0].max(), yd=a[:, 0], yp=yp, vv=a[:, 4] ** 2, uv=np.abs(a[:, 6]), dudy=a[:, 7], eps=eps)


def schlatter_bl(tag):
    v = rows(P("bl_dns", f"vel_{tag}_dns.prof"))                   # y/d99, y+, U+, urms, vrms, wrms, uv, ..., dU+/dy+ (12)
    b = rows(P("wall_budget_dns", "zpg", f"bud_{tag}_dns_k.prof"))  # y/d99, y+, conv, prod, diss (negative), ...
    eps = np.interp(v[:, 1], b[:, 1], -b[:, 4])
    k = int(np.argmax(v[:, 1]))
    return dict(ret=v[k, 1] / abs(v[k, 0]), yd=v[:, 0], yp=v[:, 1], vv=v[:, 4] ** 2, uv=np.abs(v[:, 6]), dudy=v[:, 12], eps=eps,
                prod_budget=np.interp(v[:, 1], b[:, 1], b[:, 3]))


def sillero_bl(tag):
    d = P("wall_budget_dns", "zpg_sillero")
    m = rows(os.path.join(d, f"Re_theta.{tag}.prof"))               # y/d99, y+, urms, vrms, wrms, uv, ..., dumdy (C18)
    eps, prod = 0.0, 0.0
    for c in ("uu", "vv", "ww"):
        bb = rows(os.path.join(d, f"Re_theta.{tag}.bal.{c}"))       # y/d99, y+, Produc, Advect, Tur.flux, Pres.flux, Dissip, ...
        eps = eps - 0.5 * np.interp(m[:, 0], bb[:, 0], bb[:, 6])
        prod = prod + 0.5 * np.interp(m[:, 0], bb[:, 0], bb[:, 2])
    k = int(np.argmin(np.abs(m[:, 0] - 1)))
    return dict(ret=m[k, 1] / m[k, 0], yd=m[:, 0], yp=m[:, 1], vv=m[:, 3] ** 2, uv=np.abs(m[:, 5]), dudy=m[:, 17], eps=eps, prod_budget=prod)


def el_khoury(tag):
    a = rows(P("wall_budget_dns", "pipe_el_khoury", f"pipe_{tag}.dat"))   # y/R, y+, ur, ut, uz (rms), uzur, dUzdr, D_RR, D_TT, D_ZZ
    return dict(ret=a[:, 1].max() / a[:, 0].max(), yd=a[:, 0], yp=a[:, 1], vv=a[:, 2] ** 2, uv=np.abs(a[:, 5]), dudy=-a[:, 6],
                eps=-(a[:, 7] + a[:, 8] + a[:, 9]) / 2)


def pirozzoli_pipe(tag):
    """Digitised: r taken as P/D from the figure (D = eps - nu lap k); reported only."""
    a = rows(P("pipe_dns", f"Pipe_profiles_Retau{tag}.dat"))     # y+, Uz, P, uz2, ur2, ut2, uzur
    ret = a[:, 0].max()
    rc = np.array([[float(x) for x in r] for r in list(csv.reader(open(P("wall_budget_dns", "pipe_pirozzoli2021", f"ratio_{tag}.csv"))))[1:]])
    yd = a[:, 0] / ret
    r = 1 + np.interp(yd, rc[:, 0], rc[:, 1])
    return dict(ret=ret, yd=yd, yp=a[:, 0], vv=a[:, 4], uv=np.abs(a[:, 6]), r=r)


def pirozzoli_couette(tag):
    """Digitised: eps = P - excess/y+, excess = y+(P - eps) from the figure; reported only."""
    a = rows(P("couette_dns", f"coue{tag}.dat"), 7)
    ex = np.array([[float(x) for x in r] for r in list(csv.reader(open(P("wall_budget_dns", "couette_pirozzoli", f"excess_{tag}.csv"))))[1:]])
    yd, yp, U = a[:, 0], a[:, 1], a[:, 2]
    k = int(np.argmax(yp))
    ret = yp[k] / abs(yd[k])
    dudy = np.gradient(U, yp)
    uv = np.abs(a[:, 6])
    prod = uv * dudy
    eps = prod - np.interp(yp, ex[:, 0], ex[:, 1]) / yp
    return dict(ret=ret, yd=np.abs(yd), yp=yp, vv=a[:, 4] ** 2, uv=uv, dudy=dudy, eps=eps)


def window(d, lo=None, hi=None, inner=False, outer=False):
    yp, yd, ret = d["yp"], np.abs(d["yd"]), d["ret"]
    sel = (yp > 3 * np.sqrt(ret)) & (yp < 0.15 * ret) & (yd < 0.15 + 1e-12)
    if inner:
        sel = (yp >= 100) & (yd <= 0.06)
    if outer:
        sel = (yd >= 0.10) & (yd <= 0.15)
    return sel


def evaluate(d, rho0, sel, thin=False):
    idx = np.where(sel)[0]
    if thin:
        idx = idx[::2]
    if len(idx) < 3:
        return None
    r = d["r"][idx] if "r" in d else d["uv"][idx] * d["dudy"][idx] / d["eps"][idx]
    meas = np.median(d["uv"][idx] / d["vv"][idx])
    pred = np.median(rho0 * np.minimum(1.0, r))
    return dict(n=len(idx), meas=meas, pred=pred, r=np.median(r), rmin=r.min(), rmax=r.max())


if __name__ == "__main__":
    rho0 = tc_rho0()
    print(f"rho_0 = -uv/vv of Tavoularis & Corrsin (last three stations) = {rho0:.4f}; LOOP4 0.698")
    print("prediction at each height: -uv/vv = rho_0 * min(1, P/eps), P = |uv+| dU+/dy+, eps from the published dissipation")
    scored = [("channel", "Lee-Moser 1000", lambda: lee_moser("1000")), ("channel", "Lee-Moser 5200", lambda: lee_moser("5200")),
              ("Couette", "Hoyas-Oberlack 2000", hoyas_couette)]
    scored += [("boundary layer", f"Schlatter-Orlu {t}", (lambda t=t: schlatter_bl(t))) for t in ("3030", "3270", "3630", "3970", "4060")]
    scored += [("boundary layer", f"Sillero {t}", (lambda t=t: sillero_bl(t))) for t in ("4000", "6500")]
    print("flow            set                     Re_tau  pts   r median [min, max]    measured  predicted  error   constant-rho_0 error  thinning change")
    errs, errs0, ok_a, ok_thin, ok_read = [], [], True, True, True
    loaded = {}
    for flow, name, fn in scored:
        try:
            d = fn()
            loaded[name] = d
            e = evaluate(d, rho0, window(d))
            et = evaluate(d, rho0, window(d), thin=True)
        except Exception as ex:
            print(f"{flow:15s} {name:22s} could not be read: {ex!r}")
            ok_read = False
            continue
        if e is None:
            print(f"{flow:15s} {name:22s} window has fewer than 3 points")
            ok_read = False
            continue
        err = e["pred"] / e["meas"] - 1
        err0 = rho0 / e["meas"] - 1
        tch = max(abs(et["pred"] / e["pred"] - 1), abs(et["meas"] / e["meas"] - 1))
        errs.append(abs(err)); errs0.append(abs(err0))
        ok_a &= abs(err) <= 0.04
        ok_thin &= tch <= 0.02
        extra = ""
        if "prod_budget" in d:
            sel = window(d)
            extra = f"  (P from mean/stress over published production, median {np.median(d['uv'][sel]*d['dudy'][sel]/d['prod_budget'][sel]):.3f})"
        print(f"{flow:15s} {name:22s} {d['ret']:6.0f} {e['n']:4d}   {e['r']:.3f} [{e['rmin']:.3f}, {e['rmax']:.3f}]    {e['meas']:.3f}     {e['pred']:.3f}   {err:+.1%}   {err0:+.1%}   {tch:.1e}{extra}")
    mae, mae0 = float(np.mean(errs)), float(np.mean(errs0))
    ok_b = bool(ok_read and mae <= 0.75 * mae0)
    print(f"B8-a: every scored set within 4%: {'PASS' if (ok_a and ok_read) else 'FAIL'}")
    print(f"B8-b: mean absolute error {mae:.2%} against {mae0:.2%} for the constant rho_0 (limit 0.75 of it, {0.75*mae0:.2%}): {'PASS' if ok_b else 'FAIL'}")
    print(f"thinning (every second point) changes no median by more than 2%: {'yes' if ok_thin else 'NO'}")
    ok_c, scorable_c = True, True
    try:
        d = el_khoury("1000")
        e = evaluate(d, rho0, window(d))
        if e is None:
            scorable_c = False
            print("B8-c (blind) El Khoury pipe 1000: window has fewer than 3 points: not scorable")
        else:
            err = e["pred"] / e["meas"] - 1
            ok_c = abs(err) <= 0.04
            print(f"B8-c (blind) El Khoury pipe 1000: Re_tau {d['ret']:.0f}, {e['n']} pts, r median {e['r']:.3f} [{e['rmin']:.3f}, {e['rmax']:.3f}], "
                  f"measured {e['meas']:.3f}, predicted {e['pred']:.3f} ({err:+.1%}); constant rho_0 {rho0/e['meas']-1:+.1%}: {'PASS' if ok_c else 'FAIL'}")
    except Exception as ex:
        print(f"B8-c (blind) El Khoury pipe 1000 could not be read: {ex!r}")
        ok_c = False
    print("reported, not scored:")
    for name in ("Lee-Moser 5200", "Hoyas-Oberlack 2000", "Sillero 6500"):
        if name not in loaded:
            continue
        d = loaded[name]
        parts = []
        for tag, kw in (("inner", dict(inner=True)), ("outer", dict(outer=True))):
            e = evaluate(d, rho0, window(d, **kw))
            parts.append(f"{tag}: r {e['r']:.3f}, measured {e['meas']:.3f}, predicted {e['pred']:.3f}" if e else f"{tag}: <3 pts")
        print(f"   sub-windows {name:22s} " + ";  ".join(parts))
    for name, fn in (("Lee-Moser Couette 500 (100 pi, unused)", lm_couette500), ("El Khoury pipe 550", lambda: el_khoury("550")),
                     ("Pirozzoli pipe 2000 (digitised P/D)", lambda: pirozzoli_pipe("2000")), ("Pirozzoli pipe 3000 (digitised P/D)", lambda: pirozzoli_pipe("3000")),
                     ("Pirozzoli pipe 6000 (digitised P/D)", lambda: pirozzoli_pipe("6000")), ("Pirozzoli Couette 986 (digitised excess)", lambda: pirozzoli_couette("986"))):
        try:
            d = fn()
            e = evaluate(d, rho0, window(d))
            if e is None:
                print(f"   {name}: window has fewer than 3 points")
                continue
            print(f"   {name}: Re_tau {d['ret']:.0f}, {e['n']} pts, r median {e['r']:.3f}, measured {e['meas']:.3f}, predicted {e['pred']:.3f} ({e['pred']/e['meas']-1:+.1%})")
        except Exception as ex:
            print(f"   {name}: could not be read: {ex!r}")
    passed = bool(ok_a and ok_read and ok_b and (ok_c or not scorable_c))
    print("VERDICT: " + ("PASS" if passed else "FAIL"))
    sys.exit(0 if passed else 1)
