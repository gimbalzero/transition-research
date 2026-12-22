"""Check script for reports/turbmom_ops/ideas/rough_wall.md (rough walls for principle-c1).

Canonical constant-stress layer and off-row channels only: no benchmark row is solved, no target or data file is read.
The length is sigma.length (the scored rule); the roughness enters only as d -> d + delta. All numbers are screen-grade.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import sigma  # noqa: E402

KAPPA, A = sigma.CONST["kappa"], sigma.CONST["A"]
BS = 8.5          # intercept that defines k_s (Nikuradse's sand)


def grid(top, n):
    """Nodes from 0 to top, clustered at 0 (about uniform in ln(y + 1))."""
    return np.expm1(np.linspace(0.0, np.log1p(top), n))


def integrate(y, S):
    return np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])


def layer(top, delta, n=400001):
    """Constant stress, wall units: (1 + l^2 U') U' = 1, one wall at distance y + delta."""
    y = grid(top, n)
    d = y + delta
    l = sigma.length(d, np.ones_like(y), d, d, np.inf)
    return y, integrate(y, 2.0 / (1.0 + np.sqrt(1.0 + 4.0 * l**2)))


def intercept(delta, top=1e6):
    """lim U+ - ln(y+)/kappa, with the leading tail term removed."""
    y, U = layer(top, delta)
    return U[-1] - np.log(y[-1] + delta) / KAPPA - 1.0 / (2.0 * KAPPA**2 * (y[-1] + delta))


B0 = intercept(0.0)
Y0, U0 = layer(2e5, 0.0, 800001)


def dU_law(ks, bs=BS):
    """Input roughness function: smooth and fully rough lengths add (Colebrook's form)."""
    return np.log1p(np.exp(-KAPPA * (bs - B0)) * ks) / KAPPA


def delta_plus(ks, bs=BS):
    return 0.0 if ks == 0 else float(np.interp(dU_law(ks, bs), U0, Y0))


def channel(Re, ks, n=200001, bs=BS):
    """Half channel in wall units: tau_hat = 1 - y/Re, wall distance y + delta."""
    y = grid(Re, n)
    d = y + delta_plus(ks, bs)
    th = 1.0 - y / Re
    l = sigma.length(d, th, d, d, np.inf)
    return y, integrate(y, 2.0 * th / (1.0 + np.sqrt(1.0 + 4.0 * l**2 * th)))


def window_mean(y, f, Re):
    m = (y >= 0.2 * Re) & (y <= 0.3 * Re)
    return np.trapezoid(f[m], y[m]) / (y[m][-1] - y[m][0])


print(f"kappa {KAPPA} A {A} Bs {BS}")
print(f"E1 smooth intercept B0 of the rule's constant-stress layer: {B0:.4f}")
print(f"E1 onset scale exp(kappa (Bs - B0)): k_s+ {np.exp(KAPPA * (BS - B0)):.3f}")

print("E2 shift identity: B(delta) = B0 - U0(delta)")
for d in (0.5, 5.0, 30.0, 100.0):
    print(f"  delta+ {d:6.1f}: B(delta) {intercept(d):8.4f}   B0 - U0(delta) {B0 - np.interp(d, Y0, U0):8.4f}")

print("E3 fully rough limit: delta+/k_s+ -> exp(-kappa Bs) =", f"{np.exp(-KAPPA * BS):.5f}")
for ks in (70.0, 100.0, 300.0, 1000.0, 3000.0, 30000.0):
    d = delta_plus(ks)
    print(f"  k_s+ {ks:8.0f}: delta+ {d:9.3f}  delta+/k_s+ {d / ks:.5f}  dU+ {dU_law(ks):7.3f}  "
          f"asymptote {np.log(ks) / KAPPA + B0 - BS:7.3f}")

y = grid(1000.0, 2001)
th = 1.0 - y / 1000.0
same = np.array_equal(sigma.length(y, th, y, y, np.inf),
                      sigma.length(y + delta_plus(0.0), th, y + delta_plus(0.0), y + delta_plus(0.0), np.inf))
print(f"E4 k_s = 0 gives the smooth length bit for bit: {same}")

print("S1 outer part leaves the shift alone (e = window mean of U+ smooth - rough, minus input dU+)")
for Re, ks in ((330, 22), (1500, 45), (2600, 130), (4000, 270), (9000, 90), (750, 150)):
    e = []
    for n in (100001, 200001):
        ys, Us = channel(Re, 0.0, n)
        yr, Ur = channel(Re, ks, n)
        e.append(window_mean(ys, Us - Ur, Re) - dU_law(ks))
    print(f"  Re_tau {Re:5d} k_s+ {ks:4d} k_s/h {ks / Re:.4f}: e {e[1]:+.4f}  (coarse grid {e[0]:+.4f})")


def asymmetric(Restar, h_ks, bs=BS, n=200001):
    """One rough and one smooth wall, half gap h = 1, G = 1 (mean friction velocity 1), nu = 1/Restar.
    Each side of the zero-stress plane is exactly a half channel of half height h_i, u_i = sqrt(h_i)."""
    def centre(hi, ks):
        u = np.sqrt(hi)
        return u * channel(hi * u * Restar, ks * u * Restar, n, bs)[1][-1]
    hr = brentq(lambda x: centre(x, 1.0 / h_ks) - centre(2.0 - x, 0.0), 0.5, 1.9, xtol=1e-10)
    return hr / (2.0 - hr)


print("P1 friction ratio tau_rough/tau_smooth, one rough wall, Re* = h sqrt(G h)/nu = 5000")
for h_ks in (25.0, 50.0, 100.0):
    mid = asymmetric(5000.0, h_ks)
    lo, hi = asymmetric(5000.0, h_ks, BS + 0.2), asymmetric(5000.0, h_ks, BS - 0.2)
    print(f"  h/k_s {h_ks:5.0f}: ratio {mid:.4f}  (Bs +0.2: {lo:.4f}, Bs -0.2: {hi:.4f}; "
          f"coarse grid {asymmetric(5000.0, h_ks, n=100001):.4f})")


# Judge report D90 (judge/D90_derivation.md): its findings' numbers, computed here too.
print("J1 length at the wall, l(0)/k_s (finding 1)")
for ks in (70.0, 300.0, 1000.0, 3000.0):
    d = delta_plus(ks)
    l0 = sigma.length(np.array([d]), np.ones(1), np.array([d]), np.array([d]), np.inf)[0]
    print(f"  k_s+ {ks:6.0f}: l(0)/k_s {l0 / ks:.4f}")
print(f"J2 transition law at k_s+ 3: dU+ {dU_law(3.0):.2f} (finding 2)")

print("J4 S1 split (finding 4): e from the constant-stress identity alone, e = -[U0(y+delta) - U0(y)]")
for Re, ks in ((330, 22), (1500, 45), (750, 150)):
    y = grid(Re, 200001)
    d = delta_plus(ks)
    print(f"  Re_tau {Re:5d} k_s+ {ks:4d}: identity {window_mean(y, np.interp(y, Y0, U0) - np.interp(y + d, Y0, U0), Re):+.4f}")
ys, Us = channel(330, 0.0)
yr, Ur = channel(330, 22)
bulk = (np.trapezoid(Us, ys) - np.trapezoid(Ur, yr)) / 330.0
print(f"J4 Re_tau 330 k_s+ 22, other measures: centre line e {Us[-1] - Ur[-1] - dU_law(22):+.4f}  bulk e {bulk - dU_law(22):+.4f}")


def two_log_laws(Restar, h_ks, bs=BS):
    """Finding 5: the two log laws with no wake, same kappa and intercepts, equal velocity where they meet."""
    def u_max(hi, ks):
        u = np.sqrt(hi)
        return u * (np.log(hi / ks) / KAPPA + bs) if ks else u * (np.log(hi * u * Restar) / KAPPA + B0)
    hr = brentq(lambda x: u_max(x, 1.0 / h_ks) - u_max(2.0 - x, 0.0), 0.5, 1.9, xtol=1e-12)
    return hr / (2.0 - hr)


for h_ks in (50.0, 25.0):
    print(f"J5 two textbook log laws, h/k_s {h_ks:.0f}: ratio {two_log_laws(5000.0, h_ks):.4f}")

# Finding 5, second part: in the frozen script's made-up case, how close is the plain mean of the two symmetric C_f?
import turbmom_d90_asymmetric_eval as frozen  # noqa: E402

re_b, cf, _ = frozen.channel(5000.0, 0.02, 0.0)
mean = 0.5 * (frozen.predict(re_b, 0.02, 0.02)[0] + frozen.predict(re_b, 0.0, 0.0)[0])
print(f"J5 frozen script's made-up case: mean of the two symmetric C_f over D90's C_f - 1 = {mean / cf - 1:+.4f}")
