"""Sketch S2 (screen-grade): net inviscid amplification limited by spreading (declared in STATE.md).

J = int (-alpha_i b) dOmega/Omega (spatial, jets) or int (omega_i b/U_s) dk/k (temporal, wake and mixing layer).
Marginality in the spreading sense: S_b = J / (p N).
"""
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import os_solver as S
import rayleigh as R

LN2 = np.log(2.0)
cl = lambda y: np.clip(y, -300, 300)
sech2 = (lambda y: 1 / np.cosh(cl(y)) ** 2, lambda y: -2 * np.sinh(cl(y)) / np.cosh(cl(y)) ** 3)
schl = (lambda r: (1 + r * r) ** -2, lambda r: -4 * r * (1 + r * r) ** -3)
gauss = (lambda y: -np.exp(-LN2 * y * y), lambda y: 2 * LN2 * y * np.exp(-LN2 * y * y))
tanh = (lambda y: np.tanh(cl(y)), lambda y: 1 / np.cosh(cl(y)) ** 2)


def trapz_log(x, g):
    """int g dx/x on a grid, plus the linear-in-x tail from 0 to x[0] (g ~ x there)."""
    x, g = np.asarray(x), np.asarray(g)
    return float(np.sum(0.5 * (g[1:] + g[:-1]) * np.diff(np.log(x))) + g[0])


def J_spatial(prof, kind, a0, npts, Y):
    """Continuation in omega from a temporal mode at alpha = a0, both ways, until -alpha_i < 1e-4 or omega small."""
    w = S.round_jet(*prof, a0, 1e4, n=kind, N=90) if not isinstance(kind, str) else S.plane(*prof, a0, 1e5, sym=kind)
    wt = R.temporal(a0, w[np.argmax(w.imag)], *prof, kind, Y=Y)
    w0 = wt.real
    for fac in (0.7, 1.0, 0.4, 1.5):         # Gaster-type first guesses
        try:
            a_start = R.spatial(w0, a0 - 1j * wt.imag / (w0 / a0) * fac, *prof, kind, Y=Y)
            if a_start.imag < 0 and abs(a_start.real - a0) < 0.3 * a0:
                break
        except RuntimeError:
            continue
    else:
        raise RuntimeError("no spatial start")
    out = {w0: a_start}
    for fac in (1.0 + 1.0 / npts, 1.0 - 1.0 / npts):
        wq, a, aprev, wprev = w0, a_start, None, None
        for _ in range(40 * npts):
            wn = wq * fac
            g = a * wn / wq if aprev is None else a + (a - aprev) * (wn - wq) / (wq - wprev)
            try:
                an = R.spatial(wn, g, *prof, kind, Y=Y)
            except RuntimeError:
                break
            if -an.imag < 1e-4 or an.real <= 0 or abs(an - g) > 0.2 * abs(g):
                break
            aprev, wprev, wq, a = a, wq, wn, an
            out[wq] = a
            if wq < 2e-3 * w0:
                break
    ws = np.array(sorted(out))
    al = np.array([out[k] for k in ws])
    return ws, al, trapz_log(ws, -al.imag)


def J_temporal_shoot(prof, kind, ks, guess, Y):
    g, om = guess, []
    for k in ks:
        try:
            g = R.temporal(k, g, *prof, kind, Y=Y)
        except RuntimeError:
            break
        if g.imag < 1e-4:
            break
        om.append(g)
    om = np.array(om)
    ks = np.asarray(ks[:len(om)])
    o = np.argsort(ks)
    return ks[o], om[o], trapz_log(ks[o], om.imag[o])


res = {}
for npts in (20, 40):
    print(f"-- continuation density {npts} points per e-fold in frequency")
    for name, prof, kind, a0, Y in (("plane jet sinuous", sech2, "sinuous", 1.0, 14.0),
                                    ("plane jet varicose", sech2, "varicose", 0.5, 14.0),
                                    ("round jet n=1", schl, 1, 0.7, 40.0)):
        ws, al, J = J_spatial(prof, kind, a0, npts, Y)
        i = np.argmax(-al.imag)
        print(f"{name:20s} J = {J:.4f}  band Omega {ws[0]:.4f}-{ws[-1]:.3f}  max -alpha_i b = {-al.imag[i]:.4f} at Omega {ws[i]:.3f}")
        res[name] = J
try:
    ws, al, J0 = J_spatial(schl, 0, 0.5, 20, 40.0)
    print(f"round jet n=0        J = {J0:.4f}")
except Exception as e:
    print("round jet n=0: no unstable inviscid mode found (", type(e).__name__, ")")

for nk in (60, 120):
    print(f"-- temporal, {nk} wavenumbers")
    for name, kind, k0, guess in (("wake sinuous", "sinuous", 0.8, None), ("wake varicose", "varicose", 0.6, None)):
        w = S.plane(*gauss, k0, 1e5, sym=kind)
        g0 = w[np.argmax(w.imag)]
        up = np.linspace(k0, 3.0, nk)
        dn = np.geomspace(k0, 2e-3, nk)
        k1, o1, _ = J_temporal_shoot(gauss, kind, up, g0, 12.0)
        k2, o2, _ = J_temporal_shoot(gauss, kind, dn, g0, 12.0)
        ks = np.concatenate([k2[:-1], k1])
        om = np.concatenate([o2[:-1], o1])
        J = trapz_log(ks, om.imag)
        i = np.argmax(om.imag)
        print(f"{name:20s} J = {J:.4f}  band k {ks[0]:.4f}-{ks[-1]:.3f}  max omega_i y_1/2/U_s = {om.imag[i]:.4f} at k {ks[i]:.3f}")
        res[name] = J
    ks = np.concatenate([np.geomspace(2e-3, 0.05, nk // 3, endpoint=False), np.linspace(0.05, 0.999, nk)])
    for Re in (1e4, 1e5):
        gr = np.array([S.growth_plane(*tanh, k, Re, sym="full", N=160, H=min(40 / k, 4000.0), yi=3.0) for k in ks])
        gr = np.maximum(gr, 0)
        print(f"mixing layer tanh, Re {Re:.0e}: J = {trapz_log(ks, gr):.4f}  max = {gr.max():.4f} (Michalke 0.1897)")
    res["mixing"] = trapz_log(ks, gr)

print("\nN needed by each band, S_b = J/(p N)")
Jp, Jr, Jw, Jm = res["plane jet sinuous"], res["round jet n=1"], res["wake sinuous"], res["mixing"]
rows = [("plane jet", Jp / 1.5 * 0.8814, 0.100, 0.110),          # y_1/2 = 0.8814 b
        ("round jet", Jr / 2.0 * np.sqrt(np.sqrt(2) - 1), 0.086, 0.102),   # r_1/2 = 0.6436 r0
        ("plane wake", Jw, 0.060, 0.105),                        # profile already in y_1/2, S = (U_inf/U_s) dy_1/2/dx
        ("mixing layer", Jm * np.arctanh(0.8), 0.060, 0.110)]   # S = d(y.9-y.1)/dt / dU = 1.0986 (db/dt)/(dU/2)
for name, c, lo, hi in rows:
    print(f"{name:12s} S N = {c:.4f}   N in {c/hi:6.2f} - {c/lo:6.2f}")
print(f"constant-free ratios: round/plane = {rows[1][1]/rows[0][1]:.3f} (bands 0.78-1.02);  "
      f"wake/jet = {rows[2][1]/rows[0][1]:.3f} (bands 0.55-1.05);  mixing/plane jet = {rows[3][1]/rows[0][1]:.3f} (bands 0.55-1.10)")
