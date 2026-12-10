"""Result 66: is the cross-stream normal stress v'^2 the missing state? A-priori constancy test on data.

Rule (committed in reports/turbmom_results/R66.md before this script was run):
  B   = -uv/v'^2
  C_v = nu_t eps/(v'^2 k) = (-uv)^2 eps/(P v'^2 k)      (= nu_t/(v'^2 T), T = k/eps)
  reference a1 = -uv/k, C_mu = nu_t eps/k^2.
  Integral over the stress-carrying region R (-uv >= 0.15 peak; channel also y+ >= 50), eps/P integral budget
  (free shear, R64) or from vorticity rms (channel). Peak: peak/peak (free shear), local at the -uv peak (channel).
  Decisive: B or C_v within 1.2x over {plane wake, plane jet, round jet, channel} in both forms.

    .venv/bin/python validation/turbmom_r66_vprime.py   -> .log and .json alongside
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_round_wake_budget as R64  # noqa: E402  (R64 profiles and integral budgets)
from turbmom_unify_invariant import _tecplot_curves  # noqa: E402

LOG, OUT = [], {}
MASK = R64.MASK
BOUND = 1.2
DECISIVE = ("plane wake", "plane jet", "round jet", "channel Re2000")
R_BM = 0.016          # Bell & Mehta momentum-thickness growth r = (Uc/dU) d delta_m/dx (R&M 1994 README)
LAM = 0.6             # U2/U1


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


trap = R64.trap


# ------------------------------------------------------------------------------------------------ loaders
def plane_jet(n):
    blocks, cur = {}, None
    for line in open(D / "free_shear_agard" / "SHL31_planejet.dat"):
        if line.startswith("# eta"):
            cur = line.split()[-1]
            blocks[cur] = []
        elif not line.startswith("#") and line.strip() and cur:
            blocks[cur].append([float(v) for v in line.split()])
    b = {kk: np.array(v) for kk, v in blocks.items()}
    xmax = min(b["U"][:, 1].max(), b["u'v'"][:, 1].max(), b["w'"][:, 1].max(), b["v'"][:, 1].max())
    eta = np.linspace(0, xmax, n)
    U = np.interp(eta, b["U"][:, 1], b["U"][:, 2])
    U = U / U[0]
    uv = np.abs(np.interp(eta, b["u'v'"][:, 1], b["u'v'"][:, 2]))
    st = {c: np.interp(eta, b[c][:, 1], b[c][:, 2]) ** 2 for c in ("u'", "v'", "w'")}
    k = 0.5 * (st["u'"] + st["v'"] + st["w'"])
    w = max(1, int(round(5 * n / 400))) | 1
    Us = np.convolve(np.pad(U, w // 2, mode="edge"), np.ones(w) / w, mode="valid")
    return eta, U, np.gradient(Us, eta), uv, k, st["v'"]


def round_jet(n, S=0.094):
    xi = np.linspace(0, 0.25 / S, n)
    e = xi * S
    f = R64._round_fit
    U = f("U", e)
    U = U / U[0]
    uv = np.abs(f("uv", e))
    v2 = f("v^2", e)
    k = 0.5 * (f("u^2", e) + v2 + f("w^2", e))
    r12 = float(np.interp(-0.5, -U, xi))
    eta = xi / r12
    return eta, U, np.gradient(U, eta), uv, k, v2


def wm_peaks():
    p = np.loadtxt(D / "plane_wake_weygandt_mehta1989" / "stations_turb.dat")
    far = p[p[:, 0] > 400]
    return dict(u2=far[:, 1].mean(), v2=far[:, 2].mean(), w2=far[:, 3].mean(), uv=far[:, 4].mean(),
                k=float(np.mean(0.5 * (far[:, 1] + far[:, 2] + far[:, 3]))))


def mixing_layer(n):
    allc = _tecplot_curves(D / "free_shear_agard" / "SHL01_C01.dat")
    z = np.linspace(-3.0, 3.0, n)
    avg = lambda cs: np.mean([np.interp(z, c[:, 0], c[:, 1]) for c in cs], axis=0)
    U = avg(allc[1:8])
    uu, vv, ww = avg(allc[10:17]), avg(allc[18:25]), avg(allc[26:33])
    uv = np.abs(avg(allc[34:41]))
    from scipy.signal import savgol_filter
    win = max(7, int(31 * n / 400) | 1)
    Us = savgol_filter(U, win, 3)
    return z, Us, np.gradient(Us, z), uv, 0.5 * (uu + vv + ww), vv


def channel(name, stride=1):
    a = np.loadtxt(D / "channel_dns" / name, comments="%")[::stride]
    yh, yp, dU = a[:, 0], a[:, 1], a[:, 6]
    up, vp, wp = a[:, 3], a[:, 4], a[:, 5]
    eps = a[:, 7] ** 2 + a[:, 8] ** 2 + a[:, 9] ** 2
    uv = -a[:, 10]
    m = yh <= 1.0
    return yh[m], yp[m], dU[m], uv[m], 0.5 * (up ** 2 + vp ** 2 + wp ** 2)[m], (vp ** 2)[m], eps[m]


# ------------------------------------------------------------------------------------------------ metrics
def coeffs(x, uv, k, v2, eps_over_P, w=None, mask=None):
    w = np.ones_like(x) if w is None else w
    m = (uv >= MASK * uv.max()) if mask is None else mask
    I = lambda g: trap(np.where(m, g * w, 0.0), x)
    ip = int(np.argmax(uv))
    d = dict(
        a1_int=I(uv) / I(k), B_int=I(uv) / I(v2),
        Cmu_int=I(uv ** 2) / I(k ** 2) * eps_over_P, Cv_int=I(uv ** 2) / I(v2 * k) * eps_over_P,
        v2k_int=I(v2) / I(k),
        a1_pk=uv.max() / k.max(), B_pk=uv.max() / v2.max(), v2k_pk=v2.max() / k.max(),
        a1_loc=uv[ip] / k[ip], B_loc=uv[ip] / v2[ip], v2k_loc=v2[ip] / k[ip],
        eps_over_P=eps_over_P)
    d["Cmu_pk"] = d["a1_pk"] ** 2 * eps_over_P
    d["Cv_pk"] = d["a1_pk"] * d["B_pk"] * eps_over_P
    d["Cmu_loc"] = d["a1_loc"] ** 2 * eps_over_P
    d["Cv_loc"] = d["a1_loc"] * d["B_loc"] * eps_over_P
    return d


def free_shear(nw, nj, wake_shape="A"):
    out = {}
    pk = wm_peaks()
    eta = np.linspace(0, 4.0, nw)
    f, df, uv, k = R64.plane_wake(0.085, eta, pk["k"], wake_shape)
    mt = R64.wake_metrics(eta, f, df, uv, k, 0.085, "plane")
    v2 = k * pk["v2"] / pk["k"]               # assumption declared in the rule: v'^2/k uniform = v2max/kmax
    d = coeffs(eta, uv, k, v2, 1 / mt["P_over_eps"])
    # peak/peak from the measured W&M peaks (not from the assumed shapes)
    d.update(a1_pk=pk["uv"] / pk["k"], B_pk=pk["uv"] / pk["v2"], v2k_pk=pk["v2"] / pk["k"])
    d["Cmu_pk"] = d["a1_pk"] ** 2 * d["eps_over_P"]
    d["Cv_pk"] = d["a1_pk"] * d["B_pk"] * d["eps_over_P"]
    for kk in ("a1_loc", "B_loc", "v2k_loc", "Cmu_loc", "Cv_loc"):
        d[kk] = float("nan")                  # no local v'^2 profile for the plane wake
    out["plane wake"] = d
    e, U, dU, uv, k, v2 = plane_jet(nj)
    mt = R64.jet_metrics(e, U, dU, uv, k, 0.100, "plane")
    out["plane jet"] = coeffs(e, uv, k, v2, 1 / mt["P_over_eps"])
    e, U, dU, uv, k, v2 = round_jet(nj)
    mt = R64.jet_metrics(e, U, dU, uv, k, 0.094, "round")
    out["round jet"] = coeffs(e, uv, k, v2, 1 / mt["P_over_eps"], w=2 * np.pi * e)
    # mixing layer: integral k budget eps = P - (d delta_m/dx / delta_m,xi) * int (U/dU) k dxi
    z, U, dU, uv, k, v2 = mixing_layer(nj)
    P = trap(uv * np.abs(dU), z)
    dm = trap(np.clip(U, 0, 1) * (1 - np.clip(U, 0, 1)), z)
    ddm_dx = R_BM * (1 - LAM) / (0.5 * (1 + LAM))
    A = ddm_dx / dm * trap((LAM / (1 - LAM) + U) * k, z)
    eps = P - A
    d = coeffs(z, uv, k, v2, eps / P)
    d.update(P=P, A=A, delta_m_xi=dm)
    out["mixing layer"] = d
    return out


def channel_rows(stride=1):
    out = {}
    for lab, fn in (("channel Re950", "hoyas_jimenez_Re950.prof"), ("channel Re2000", "hoyas_jimenez_Re2000.prof"),
                    ("channel Re4200", "lozano_jimenez_Re4200.prof")):
        yh, yp, dU, uv, k, v2, eps = channel(fn, stride)
        P = uv * dU
        R = (yp >= 50) & (uv >= MASK * uv.max())
        I = lambda g: trap(np.where(R, g, 0.0), yh)
        eP = I(eps) / I(P)
        d = coeffs(yh, uv, k, v2, eP, mask=R)
        # local at the -uv peak with LOCAL eps/P
        # the -uv peak is flat: locate it by a parabola through the 3 points around the discrete maximum (in
        # ln y+) and interpolate the local quantities there, so the value does not depend on the grid
        ip = int(np.argmax(uv))
        X = np.log(yp[ip - 1:ip + 2])
        c2, c1, _ = np.polyfit(X, uv[ip - 1:ip + 2], 2)
        ypk = float(np.exp(-c1 / (2 * c2)))
        at = lambda g: float(np.interp(np.log(ypk), np.log(yp[1:]), g[1:]))
        uvp, kp, v2p, eloc = at(uv), at(k), at(v2), at(eps) / at(P)
        d.update(a1_loc=uvp / kp, B_loc=uvp / v2p, v2k_loc=v2p / kp, Cmu_loc=uvp ** 2 / kp ** 2 * eloc,
                 Cv_loc=uvp ** 2 / (v2p * kp) * eloc, yplus_peak=ypk, epsP_loc_peak=eloc)
        # the channel "peak" form is local at the -uv peak (peak/peak is meaningless with the wall peaks)
        for q in ("a1", "B", "v2k", "Cmu", "Cv"):
            d[q + "_pk"] = d[q + "_loc"]
        # log-region and R medians of local values
        with np.errstate(divide="ignore", invalid="ignore"):
            nut = uv / dU
            loc = dict(a1=uv / k, B=uv / v2, v2k=v2 / k, Cmu=nut * eps / k ** 2, Cv=nut * eps / (v2 * k), epsP=eps / P)
        lg = (yp >= 100) & (yh <= 0.3)
        for q, arr in loc.items():
            d[q + "_logmed"] = float(np.median(arr[lg]))
            d[q + "_Rmed"] = float(np.median(arr[R]))
        out[lab] = d
    return out


def spread(rows, key, names):
    v = np.array([rows[n][key] for n in names])
    return float(v.max() / v.min())


def main():
    emit("Result 66: a-priori constancy of v'^2-based transport coefficients (rule committed in R66.md, 2b89094)")
    emit(f"Region R: -uv >= {MASK} peak (channel also y+ >= 50). Bound {BOUND}. Decisive set: {', '.join(DECISIVE)}")
    rows = free_shear(4001, 400)
    rows.update(channel_rows())
    rowsB = free_shear(4001, 400, wake_shape="G")
    rows2 = free_shear(2001, 800)
    rows2.update(channel_rows(stride=2))
    names = ["plane wake", "plane jet", "round jet", "mixing layer", "channel Re950", "channel Re2000",
             "channel Re4200"]

    emit("\n== Integral form (over R) ==")
    emit(f"{'flow':16s} {'eps/P':>6s} {'v2/k':>6s} {'a1':>6s} {'B':>6s} {'C_mu':>7s} {'C_v':>7s}")
    for n in names:
        d = rows[n]
        emit(f"{n:16s} {d['eps_over_P']:6.3f} {d['v2k_int']:6.3f} {d['a1_int']:6.3f} {d['B_int']:6.3f} "
             f"{d['Cmu_int']:7.4f} {d['Cv_int']:7.4f}")
    d = rowsB["plane wake"]
    emit(f"{'plane wake (G)':16s} {d['eps_over_P']:6.3f} {d['v2k_int']:6.3f} {d['a1_int']:6.3f} {d['B_int']:6.3f} "
         f"{d['Cmu_int']:7.4f} {d['Cv_int']:7.4f}   (Gaussian-1.6L k shape bracket)")
    pk = wm_peaks()
    emit("W&M peaks, mean of x/theta > 400 stations: " + ", ".join(f"{q} {pk[q]:.4f}" for q in ("u2", "v2", "w2", "uv", "k")))
    m = rows["mixing layer"]
    emit(f"mixing layer budget: P {m['P']:.5f}, advection {m['A']:.5f}, delta_m/xi-unit {m['delta_m_xi']:.4f} "
         f"(r = {R_BM}, U2/U1 = {LAM})")
    emit(f"mixing layer bound independent of the growth rate: advection >= 0 so eps/P <= 1 and "
         f"C_v <= {m['Cv_int'] / m['eps_over_P']:.4f} (integral), C_mu <= {m['Cmu_int'] / m['eps_over_P']:.4f}")

    emit("\n== Peak form (free shear peak/peak; channel local at the -uv peak, local eps/P) ==")
    emit(f"{'flow':16s} {'v2/k':>6s} {'a1':>6s} {'B':>6s} {'C_mu':>7s} {'C_v':>7s}")
    for n in names:
        d = rows[n]
        emit(f"{n:16s} {d['v2k_pk']:6.3f} {d['a1_pk']:6.3f} {d['B_pk']:6.3f} {d['Cmu_pk']:7.4f} {d['Cv_pk']:7.4f}")
    for n in ("channel Re950", "channel Re2000", "channel Re4200"):
        emit(f"  {n}: -uv peak at y+ {rows[n]['yplus_peak']:.1f}, local eps/P there {rows[n]['epsP_loc_peak']:.3f}")

    emit("\n== Jets: local values at the -uv peak (integral eps/P) ==")
    for n in ("plane jet", "round jet", "mixing layer"):
        d = rows[n]
        emit(f"{n:16s} v2/k {d['v2k_loc']:.3f}  a1 {d['a1_loc']:.3f}  B {d['B_loc']:.3f}  C_mu {d['Cmu_loc']:.4f}  "
             f"C_v {d['Cv_loc']:.4f}")

    emit("\n== Channel: medians of local values (log 100 <= y+, y/h <= 0.3 | over R) ==")
    for n in ("channel Re950", "channel Re2000", "channel Re4200"):
        d = rows[n]
        emit(f"{n:16s} " + "  ".join(f"{q} {d[q + '_logmed']:.3f}|{d[q + '_Rmed']:.3f}"
                                      for q in ("epsP", "v2k", "a1", "B", "Cmu", "Cv")))

    emit("\n== Spreads (max/min) ==")
    sets = {"decisive (PW, PJ, RJ, channel 2000)": list(DECISIVE),
            "free shear only (PW, PJ, RJ, ML)": ["plane wake", "plane jet", "round jet", "mixing layer"],
            "wake + jets (PW, PJ, RJ)": ["plane wake", "plane jet", "round jet"],
            "all incl. ML": list(DECISIVE) + ["mixing layer"]}
    sp = {}
    for lab, ns in sets.items():
        line = []
        for form in ("int", "pk"):
            for q in ("a1", "Cmu", "B", "Cv"):
                s = spread(rows, f"{q}_{form}", ns)
                sp[f"{lab}|{q}_{form}"] = s
                line.append(f"{q}_{form} {s:.2f}")
        emit(f"{lab:38s} " + "  ".join(line))

    emit("\n== Is the jets' low a1 explained by low v'^2/k? ==")
    for form in ("int", "pk"):
        pw, pj, rj = (rows[n] for n in ("plane wake", "plane jet", "round jet"))
        emit(f"{form}: a1 wake/jet {pw['a1_' + form] / pj['a1_' + form]:.3f} (plane) "
             f"{pw['a1_' + form] / rj['a1_' + form]:.3f} (round); v2/k wake/jet {pw['v2k_' + form] / pj['v2k_' + form]:.3f} "
             f"{pw['v2k_' + form] / rj['v2k_' + form]:.3f}; B wake/jet {pw['B_' + form] / pj['B_' + form]:.3f} "
             f"{pw['B_' + form] / rj['B_' + form]:.3f}")

    emit("\n== Resolution check (wake 4001 -> 2001, jets/ML 400 -> 800, channel every point -> every 2nd) ==")
    worst = 0.0
    for n in names:
        for q in ("a1_int", "B_int", "Cmu_int", "Cv_int", "a1_pk", "B_pk", "Cmu_pk", "Cv_pk"):
            a, b = rows[n][q], rows2[n][q]
            if np.isfinite(a):
                worst = max(worst, abs(a - b) / abs(a))
    emit(f"largest relative change of any coefficient: {100 * worst:.2f}% (criterion 2%) -> "
         f"{'CONVERGED' if worst < 0.02 else 'NOT CONVERGED'}")

    emit("\n== Decisive criterion ==")
    passed = []
    for q in ("B", "Cv"):
        si, spk = sp[f"decisive (PW, PJ, RJ, channel 2000)|{q}_int"], sp[f"decisive (PW, PJ, RJ, channel 2000)|{q}_pk"]
        ok = si <= BOUND and spk <= BOUND
        emit(f"{q:3s}: integral {si:.2f}, peak {spk:.2f} (<= {BOUND} both?) -> {'PASS' if ok else 'FAIL'}")
        if ok:
            passed.append(q)
    emit(f"DECISIVE: {'PASS (' + ','.join(passed) + ')' if passed else 'FAIL'}")
    OUT.update(rows=rows, plane_wake_G=rowsB["plane wake"], spreads=sp, resolution_worst=worst,
               decisive="PASS" if passed else "FAIL")


if __name__ == "__main__":
    main()
    base = Path(__file__).with_suffix("")
    base.with_suffix(".log").write_text("\n".join(LOG) + "\n")
    base.with_suffix(".json").write_text(json.dumps(OUT, indent=1, default=float))
