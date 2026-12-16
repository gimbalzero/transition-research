"""D79 K2: intercept B of the k-omega (1988) skeleton's constant-stress inner layer, as frozen.

Frozen method: reports/turbmom_derivations.md D79 section 0 (f9f8110), section 12 (6f60925), section 13 (6066ce6).
Run once after the coordinator's go at 6066ce6. Nothing here may be changed to alter the verdict.

Wall units (nu = 1, u_tau = 1). Unknowns at the nodes: k and q = ln(omega).
  0 = nu_t S^2 - beta* k w + d/dy[(1 + sigma* nu_t) dk/dy]
  0 = alpha S^2 - beta w^2 + d/dy[(1 + sigma nu_t) dw/dy]
  S = 1/(1 + nu_t), nu_t = k/w
Grid: N nodes uniform in s = ln y on [ln y_a, ln Y]; central differences in s; face diffusivity = arithmetic mean of the
node values. Ends: k(y_a) = 0, w(y_a) = 6/(beta y_a^2); k(Y) = 1/sqrt(beta*), w(Y) = 1/(sqrt(beta*) kappa Y).
Newton with an exact (complex-step) Jacobian; damping by halving (at most 30) until every interior k >= 0 and the max
scaled residual does not increase; converged when max scaled residuals < 1e-9 and max|dk|/max k < 1e-10 and
max|dq| < 1e-10, within 200 Newton steps.
U+(y_a) = y_a, then the trapezoidal rule in y of S.
B = (1/ln 6) int (U+ - ln(y+)/kappa) d ln y+ over 50 <= y+ <= 300, trapezoidal in s on the nodes inside plus the two
end values by linear interpolation in s.
"""
import math
import re
from pathlib import Path

import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as spla

ROOT = Path(__file__).resolve().parents[1]
FP = ROOT / "reports" / "turbmom_ops" / "first_principles"
KAPPA = 0.384
B_REQ = 4.27
TOL_BAND = 0.3
SIG_S = 0.5


def parse_mean(path):
    txt = path.read_text()
    return float(re.search(r"b12\s+(\S+)\s+\S+", txt).group(1)), float(re.search(r"Sq2_eps\s+(\S+)\s+\S+", txt).group(1))


def parse_row(path, st):
    for line in path.read_text().splitlines():
        m = re.match(r"\s*St\s+(\S+)\s+b12\s+(\S+).*Sq2/eps\s+(\S+)", line)
        if m and abs(float(m.group(1)) - st) < 1e-9:
            return float(m.group(2)), float(m.group(3))
    raise SystemExit(f"row St {st} not found")


WIN = {
    "W_mean": parse_mean(FP / "fp31_edqnm_score_N48_kp6.log"),
    "W_8": parse_row(FP / "fp29_run_N48_kp6.log", 8.0),
    "W_14": parse_row(FP / "fp29_run_N48_kp6.log", 14.0),
    "W_box": parse_mean(FP / "fp31_edqnm_score.log"),
}
INV = {"Saffman": 6 / 5, "Loitsyansky": 10 / 7}


def constants(b12, sq, n, kappa=KAPPA):
    a1, ske = 2 * abs(b12), sq / 2
    bs = a1 / ske
    b = bs / n
    a = b / a1**2
    sig = (b / bs - a) * math.sqrt(bs) / kappa**2
    return dict(a=a, b=b, bs=bs, s=sig, ss=SIG_S, kappa=kappa)


def residual(k, q, s, h, c, kL, wL, kR, wR):
    """Residuals at the interior nodes (complex-safe). k, q interior arrays."""
    kk = np.concatenate(([kL], k, [kR]))
    ww = np.concatenate(([wL], np.exp(q), [wR]))
    y = np.exp(s)
    nut = kk / ww
    S = 1.0 / (1.0 + nut)
    yf = np.exp(0.5 * (s[1:] + s[:-1]))          # face y (midpoint in s)

    def diff(phi, gam):
        gf = 0.5 * (gam[1:] + gam[:-1])
        flux = gf * (phi[1:] - phi[:-1]) / (h * yf)   # Gamma dphi/dy at faces
        return (flux[1:] - flux[:-1]) / (h * y[1:-1])

    Dk = diff(kk, 1.0 + c["ss"] * nut)
    Dw = diff(ww, 1.0 + c["s"] * nut)
    Pk = nut[1:-1] * S[1:-1] ** 2
    Ek = c["bs"] * kk[1:-1] * ww[1:-1]
    Pw = c["a"] * S[1:-1] ** 2
    Ew = c["b"] * ww[1:-1] ** 2
    Rk = Pk - Ek + Dk
    Rw = Pw - Ew + Dw
    sk = np.abs(Pk) + np.abs(Ek) + np.abs(Dk)
    sw = np.abs(Pw) + np.abs(Ew) + np.abs(Dw)
    return Rk, Rw, np.maximum(sk, 1e-300), np.maximum(sw, 1e-300)


def jacobian(k, q, s, h, c, bc):
    m = len(k)
    rows, cols, vals = [], [], []
    eps = 1e-30
    for var in (0, 1):
        for col0 in range(3):
            idx = np.arange(col0, m, 3)
            kc = k.astype(complex)
            qc = q.astype(complex)
            if var == 0:
                kc[idx] += 1j * eps
            else:
                qc[idx] += 1j * eps
            Rk, Rw, _, _ = residual(kc, qc, s, h, c, *bc)
            dk, dw = Rk.imag / eps, Rw.imag / eps
            for j in idx:
                for i in range(max(j - 1, 0), min(j + 2, m)):
                    rows += [i, m + i]
                    cols += [var * m + j, var * m + j]
                    vals += [dk[i], dw[i]]
    return sps.csc_matrix((vals, (rows, cols)), shape=(2 * m, 2 * m))


def solve(c, N, ya, Y, max_newton=200):
    s = np.linspace(math.log(ya), math.log(Y), N)
    h = s[1] - s[0]
    y = np.exp(s)
    bc = (0.0, 6.0 / (c["b"] * ya**2), 1.0 / math.sqrt(c["bs"]), 1.0 / (math.sqrt(c["bs"]) * c["kappa"] * Y))
    # start (section 13)
    l = c["kappa"] * y * (1 - np.exp(-y / 26.0))
    S0 = (-1 + np.sqrt(1 + 4 * l**2)) / (2 * l**2)
    nut0 = l**2 * S0
    k0 = np.maximum(nut0 * S0 / math.sqrt(c["bs"]), 1e-12)
    w0 = np.where(nut0 < 1e-12, 6.0 / (c["b"] * y**2), k0 / np.maximum(nut0, 1e-300))
    k, q = k0[1:-1].copy(), np.log(w0[1:-1])
    m = len(k)

    def rmax(k, q):
        Rk, Rw, sk, sw = residual(k, q, s, h, c, *bc)
        return max(np.max(np.abs(Rk) / sk), np.max(np.abs(Rw) / sw)), Rk, Rw, sk, sw

    r0, Rk, Rw, sk, sw = rmax(k, q)
    for it in range(1, max_newton + 1):
        J = jacobian(k, q, s, h, c, bc)
        scale = np.concatenate((1 / sk, 1 / sw))
        Js = sps.diags(scale) @ J
        dx = spla.spsolve(Js.tocsc(), -np.concatenate((Rk, Rw)) * scale)
        dk, dq = dx[:m], dx[m:]
        lam, ok = 1.0, False
        for _ in range(31):
            kn, qn = k + lam * dk, q + lam * dq
            if np.all(kn >= 0) and np.all(np.isfinite(qn)):
                r1, Rk1, Rw1, sk1, sw1 = rmax(kn, qn)
                if np.isfinite(r1) and r1 <= r0:
                    ok = True
                    break
            lam *= 0.5
        if not ok:
            return dict(conv=False, it=it, why="no damped step reduced the residual")
        upd_k = np.max(np.abs(lam * dk)) / np.max(np.abs(kn))
        upd_q = np.max(np.abs(lam * dq))
        k, q, r0, Rk, Rw, sk, sw = kn, qn, r1, Rk1, Rw1, sk1, sw1
        if r0 < 1e-9 and upd_k < 1e-10 and upd_q < 1e-10:
            break
    else:
        return dict(conv=False, it=max_newton, why="200 Newton steps")
    kk = np.concatenate(([bc[0]], k, [bc[2]]))
    ww = np.concatenate(([bc[1]], np.exp(q), [bc[3]]))
    S = 1 / (1 + kk / ww)
    U = ya + np.concatenate(([0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))))
    return dict(conv=True, it=it, s=s, y=y, U=U, k=kk, w=ww, res=r0)


def b_window(sol, kappa, lo=50.0, hi=300.0):
    s, U = sol["s"], sol["U"]
    f = U - s / kappa
    sl, sh = math.log(lo), math.log(hi)
    inside = (s > sl) & (s < sh)
    ss = np.concatenate(([sl], s[inside], [sh]))
    ff = np.concatenate(([np.interp(sl, s, f)], f[inside], [np.interp(sh, s, f)]))
    B = np.sum(0.5 * (ff[1:] + ff[:-1]) * np.diff(ss)) / (sh - sl)
    return B, float(ff.max() - ff.min())


def run(label, c, N=4000, ya=1e-3, Y=1000.0, lo=50.0, hi=300.0):
    sol = solve(c, N, ya, Y)
    if not sol["conv"]:
        print(f"RUN {label:34s} N {N} y_a {ya:g} Y {Y:g}: NOT CONVERGED ({sol['why']}, step {sol['it']})")
        return None, sol
    B, flat = b_window(sol, c["kappa"], lo, hi)
    print(f"RUN {label:34s} N {N} y_a {ya:g} Y {Y:g}: converged in {sol['it']} Newton steps; "
          f"B = {B:.4f}; window max-min {flat:.4f}; k+ at Y {sol['k'][-1]:.3f}")
    return B, sol


if __name__ == "__main__":
    print("D79 K2 (frozen at 6066ce6): kappa 0.384, B_req 4.27, band +/-0.3 (chosen), sigma* 0.5 (fitted)\n")
    verdict_runs, Bs = {}, {}
    # primary verdict run and the three check runs
    cp = constants(*WIN["W_mean"], INV["Saffman"])
    print("primary W_mean x Saffman:", ", ".join(f"{k} {v:.5f}" for k, v in cp.items()))
    Bp, solp = run("W_mean x Saffman (verdict)", cp)
    verdict_runs["primary"] = Bp
    checks = {}
    for lab, kw in (("N 2000", dict(N=2000)), ("y_a 5e-4", dict(ya=5e-4)), ("Y 2000", dict(Y=2000.0))):
        checks[lab], sol = run(f"W_mean x Saffman check {lab}", cp, **kw)
        if lab == "Y 2000":
            sol_Y2000 = sol
    # other seven sets
    for wn, wv in WIN.items():
        for iname, n in INV.items():
            if (wn, iname) == ("W_mean", "Saffman"):
                Bs[(wn, iname)] = Bp
                continue
            Bs[(wn, iname)], _ = run(f"{wn} x {iname}", constants(*wv, n))
    # readings (no verdict role)
    print("\nreadings (no verdict role)")
    run("reading: W_mean x n = 1", constants(*WIN["W_mean"], 1.0))
    a, b, bs, sg = 5 / 9, 3 / 40, 0.09, 0.5
    kw88 = math.sqrt((b / bs - a) * math.sqrt(bs) / sg)
    run(f"reading: Wilcox 1988 (kappa {kw88:.4f})", dict(a=a, b=b, bs=bs, s=sg, ss=0.5, kappa=kw88))
    if sol_Y2000 is not None and sol_Y2000.get("conv"):
        B83, fl = b_window(sol_Y2000, KAPPA, 350.0, 830.0)
        print(f"RUN reading: primary, Y 2000, B over y+ 350-830 = {B83:.4f}; window max-min {fl:.4f}")
    else:
        print("RUN reading: primary, Y 2000, B over y+ 350-830: not available (run not converged)")

    # frozen rule, applied once
    print("\nverdict (frozen rule, section 0 with sections 12-13)")
    allruns = [Bp] + list(checks.values()) + [v for kk, v in Bs.items() if kk != ("W_mean", "Saffman")]
    if any(v is None for v in allruns):
        print("K2 VOID: a verdict, check or non-primary run did not converge (section 13 fix 2)")
        raise SystemExit(0)
    e_num = max(abs(v - Bp) for v in checks.values())
    print(f"e_num = {e_num:.4f} (max |dB| over N 2000, y_a 5e-4, Y 2000; required <= 0.02)")
    if e_num > 0.02:
        print("K2 VOID: e_num above 0.02")
        raise SystemExit(0)
    win_sf = [Bs[(w, "Saffman")] for w in WIN]
    inv_wm = [Bs[("W_mean", i)] for i in INV]
    r_win = max(win_sf) - min(win_sf)
    r_inv = max(inv_wm) - min(inv_wm)
    u_pred = max(Bs.values()) - min(Bs.values())
    dev = abs(Bp - B_REQ)
    pa, pb, pc = dev <= TOL_BAND, r_win <= TOL_BAND, r_inv <= TOL_BAND
    print(f"P79a |B(primary) - 4.27| = {dev:.4f} (B {Bp:.4f}; band 3.97-4.57): {'pass' if pa else 'FAIL'}")
    print(f"P79b range of B over the four windows (Saffman) = {r_win:.4f} (<= 0.3): {'pass' if pb else 'FAIL'}")
    print(f"P79c range of B over the two invariants (W_mean) = {r_inv:.4f} (<= 0.3): {'pass' if pc else 'FAIL'}")
    print(f"u_pred (max - min over all eight sets, no verdict role) = {u_pred:.4f}")
    print("K2 VERDICT:", "PASS" if (pa and pb and pc) else "KILL (D79 NEGATIVE)")
