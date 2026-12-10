"""Derivation D4 / roadmap stage 1 (reports/turbmom_derivations.md): does the free-shear rule contain the wall law?
Rule: nu_t = C sqrt(k) L, eps = C_D k^1.5 / L_eps, k transported by nu_t (sigma_k = 1), with the plane-wake constants
of Result 74 (C 0.1374, C_D 0.8371) UNCHANGED.  Wall-side length from the log layer alone: equilibrium with
L_eps = L gives k+ = 1/sqrt(C C_D) and L = kappa y / (C sqrt(k+)), kappa = 0.401 (the principle's).  No stress
exponent p, no pipe exponent q.  Outer cap from the free-shear rule (D1/D2): transport length <= W_half, the
stress-weighted width from the wall to the plane of symmetry or antisymmetry; dissipation length <= the
stress-weighted width of the whole one-signed-vorticity region.
  channel, pipe (vorticity changes sign at the centre, like one side of a jet):  both caps = h/2
  Couette (one sign across the gap, like a mixing layer):  transport cap = h, dissipation cap = 2h
Inner layer (y+ < 60): the principle's l = kappa y (1 - exp(-y+/A)), A 25.2, with tau^p dropped (tau > 0.9 there).
Parallel flows only; plus units; compared with DNS bulk (channel, pipe) or centreline (Couette) velocity."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import numpy as np
from turbmom import data as DT

C, CD, KAP, A, Y0 = 0.1374, 0.8371, 0.401, 25.2, 60.0
CK = 1.0 / np.sqrt(C * CD)                 # log-layer k+
LW = KAP / (C * np.sqrt(CK))               # L = LW * y in the log layer


def tri(a, b, c, d):
    n = len(d); cp = np.zeros(n); dp = np.zeros(n)
    cp[0] = c[0] / b[0]; dp[0] = d[0] / b[0]
    for i in range(1, n):
        m = b[i] - a[i] * cp[i - 1]
        cp[i] = c[i] / m if i < n - 1 else 0.0
        dp[i] = (d[i] - a[i] * dp[i - 1]) / m
    x = np.zeros(n); x[-1] = dp[-1]
    for i in range(n - 2, -1, -1):
        x[i] = dp[i] - cp[i] * x[i + 1]
    return x


def _nut(k, Ln, t, a1lim):
    """nu_t+ = C sqrt(k) L, optionally limited so that -uv <= a1lim k (D9)."""
    nut = C * np.sqrt(k) * Ln
    if a1lim is not None:
        d = t - a1lim * k
        nut = np.where(d > 1e-12, np.minimum(nut, a1lim * k / np.maximum(d, 1e-12)), nut)
    return nut


def solve(geom, Re, n=400, cap_nu=None, cap_eps=None, use_cap=True, blend=None, width=None, eps_ratio=1.0, a1lim=None, eps_cap=None):
    """Returns y+, U+ over the half domain (wall to centre)."""
    h = Re
    if cap_nu is None:
        cap_nu, cap_eps = (1.0, 2.0) if geom == "couette" else (0.5, 0.5)
    # inner grid (uniform in log) and outer grid, wall to centre
    yi = np.concatenate([[0.0], np.geomspace(0.05, Y0, 300)])
    s = np.linspace(0, 1, n) ** 1.3
    yo = Y0 + (h - Y0) * s
    tau = lambda y: (np.ones_like(y) if geom == "couette" else 1.0 - y / h)
    # inner: mixing length
    li = KAP * yi * (1 - np.exp(-yi / A))
    Si = (-1 + np.sqrt(1 + 4 * li**2 * tau(yi))) / (2 * li**2 + 1e-300)
    Si[0] = 1.0
    Ui = np.concatenate([[0], np.cumsum(0.5 * (Si[1:] + Si[:-1]) * np.diff(yi))])
    # outer: transported k
    y = yo; t = tau(y)
    cn = cap_nu * h if use_cap else 1e30
    ce = cap_eps * h if use_cap else 1e30
    Ln = np.minimum(LW * y, cn); Le = np.minimum(LW * y, ce)
    if blend is not None:                                       # D5: smooth blend of wall distance and width
        Ln = Le = LW * (np.maximum(y, 1e-30) ** -blend + (width * h) ** -blend) ** (-1.0 / blend)
    Le = eps_ratio * Le                                          # D6: dissipation length / transport length
    if eps_cap is not None:                                     # D23: dissipation length capped at eps_cap*h on its own
        Le = ((eps_ratio * LW * np.maximum(y, 1e-30)) ** -blend + (eps_cap * h) ** -blend) ** (-1.0 / blend)
    k = CK * np.maximum(t, 0.05)
    r = (h - y) if geom == "pipe" else np.ones_like(y)          # metric for cylindrical diffusion
    for it in range(4000):
        nut = _nut(k, Ln, t, a1lim)
        S = t / (1 + nut)
        yf = 0.5 * (y[1:] + y[:-1]); rf = 0.5 * (r[1:] + r[:-1]); nf = 0.5 * (nut[1:] + nut[:-1]) + 1.0
        g = rf * nf / np.diff(y)
        vol = np.zeros_like(y); vol[1:-1] = 0.5 * (y[2:] - y[:-2]) * r[1:-1]; vol[-1] = 0.5 * (y[-1] - y[-2]) * max(r[-1], 0.25 * (y[-1] - y[-2]) if geom == "pipe" else 1.0)
        a = np.zeros_like(y); c = np.zeros_like(y)
        a[1:] = -g; c[:-1] = -g
        sink = CD * np.sqrt(k) / Le
        b = -(a + c) + vol * sink * 1.5
        d = vol * (nut * S**2 + 0.5 * sink * k)
        a[0] = c[0] = 0; b[0] = 1; d[0] = CK * t[0]
        kn = np.maximum(tri(a, b, c, d), 1e-8)
        err = np.max(np.abs(kn - k) / (k + 1e-6)); k = 0.5 * k + 0.5 * kn
        if err < 1e-9:
            break
    nut = _nut(k, Ln, t, a1lim); S = t / (1 + nut)
    Uo = Ui[-1] + np.concatenate([[0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
    return np.concatenate([yi, y[1:]]), np.concatenate([Ui, Uo[1:]]), dict(k=k, y=y, nut=nut, S=S, it=it)


def bulk(geom, y, U, h):
    if geom == "pipe":
        r = h - y
        return 2 * np.trapezoid(U * r, y) / h**2
    return np.trapezoid(U, y) / h


if __name__ == "__main__":
    prof = DT.by_name(DT.load_all())
    print(f"constants: C {C}, C_D {CD} (plane wake, Result 74); kappa {KAP}; derived k+ = {CK:.3f}, a1 = {1/CK:.3f}, L/y = {LW:.3f}")
    print("case | DNS | rule (n 400) | rule (n 800) | error % in velocity | error with NO outer cap %")
    for name, p in prof.items():
        g = p.geometry
        if g not in ("channel", "pipe", "couette") or p.Re_tau < 500:
            continue
        out = []
        for n in (400, 800):
            y, U, _ = solve(g, p.Re_tau, n)
            out.append(U[-1] if g == "couette" else bulk(g, y, U, p.Re_tau))
        y, U, _ = solve(g, p.Re_tau, 400, use_cap=False)
        nc = U[-1] if g == "couette" else bulk(g, y, U, p.Re_tau)
        ref = float(np.interp(1.0, p.eta, p.U)) if g == "couette" else float(p.bulk())
        lab = "U_centre+" if g == "couette" else "U_bulk+"
        print(f"{name:14s} {lab} | {ref:.3f} | {out[0]:.3f} | {out[1]:.3f} | {100*(out[1]/ref-1):+.2f} | {100*(nc/ref-1):+.2f}")
