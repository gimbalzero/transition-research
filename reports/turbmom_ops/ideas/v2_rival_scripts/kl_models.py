"""k-kL and k-sqrt(k)L models with published constants: square-root layer, log law, shear-free decay (../v2_supply.md, section 12).
k-kL-MEAH2015: constants and limiter from the NASA Turbulence Modeling Resource page. KSKL: constants from the repository's
prior-art report on Menter's slides. L = lam d or beta y; eps = Cmu^(3/4) k^(3/2)/L; phi = k^p L. sk, sf multiply nu_t; KSKL prints
sigma = 2/3 as a divisor (multiplying would leave the log law unbalanced by -0.47)."""
import numpy as np

CMU, KAP = .09, .41
C34, SQ = CMU**.75, np.sqrt(CMU)
MODELS = {"k-kL-MEAH2015": dict(p=1, z1=1.2, z2=.97, z3=.13, sk=1., sf=1., c12=1.3),
          "KSKL (no limiter)": dict(p=.5, z1=.8, z2=1.47, z3=.0288, sk=1.5, sf=1.5, c12=None)}
x = np.linspace(1e-4, 1, 200001)                   # lam
for name, m in MODELS.items():
    c2 = m["z3"] / C34
    Yl = KAP**2 / SQ
    log = m["z1"] - m["z2"] - c2 + m["sf"] * Yl
    print(f"{name}: c1 without the shear-curvature term {m['z1']}, with it in a log layer {m['z1']-m['z2']:.2f}; c2 {c2:.3f}; log-law balance {log:+.3f} (0)")
    r = m["p"] + 1
    Y = x**2 / SQ
    pe = 1 - 1.5 * m["sk"] * Y
    for lim in ((True, False) if m["c12"] else (False,)):
        lvk = 2 * KAP if not lim else np.minimum(2 * KAP, m["c12"] * KAP * np.clip(pe, .5, 1))
        f = (m["z1"] - m["z2"] * (x / lvk)**2) * pe - c2 + m["sf"] * r * (r + .5) * Y
        ok = pe > 0
        s = np.where((f[:-1] * f[1:] < 0) & ok[1:])[0]
        print(f"   square-root layer, wall-distance limiter {'on ' if lim else 'off'}: "
              + ("NONE, smallest source %+.3f" % f[ok].min() if len(s) == 0 else "yes, L/d " + ", ".join(f"{x[i]:.3f} (P/eps {pe[i]:.2f})" for i in s)))
    # shear-free: k ~ y^-2n, phi ~ y^(1-2pn), nu_t ~ y^(1-n); no production

    n = np.linspace(.01, 20, 400001)
    a = 1 - 2 * m["p"] * n
    g = m["sf"] * a * (a - n) - c2 * 6 * n * n * m["sk"]
    s = np.where(g[:-1] * g[1:] < 0)[0]
    print("   shear-free decay n: " + ", ".join(f"{n[i]:.2f} (phi exponent {a[i]:+.2f})" for i in s))

# Mellor-Yamada q2l, constants as printed by Kantha 2004 eq. 18; Sq = .2 for q2 as well (assumed equal). q2 = 2k, eps = q^3/(B1 l).
E1, E2, E4, S, B1, K = 1.8, 1.0, 1.33, .2, 16.6, .4
print(f"Mellor-Yamada q2l: log-law balance {E1 - E2*(1+E4) + B1*K*K*S:+.3f} (0); without the wall term {E1 - E2 + B1*K*K*S:+.3f}")
G = S * B1 * x**2
pe = 1 - .75 * G
for w in (E4, 0):
    f = (E1 * pe - E2 * (1 + w * (x / K)**2) + 5 * G)[pe > 0]
    # decay in space, wall distance taken as the distance from the source when the term is on
    n = np.linspace(.6, 20, 200001); lam2 = 1 / (3 * n * n * S * B1)
    g = S * B1 * lam2 * (1 - 2 * n) * (1 - 3 * n) - E2 * (1 + w * lam2 / K**2)
    i = np.where(g[:-1] * g[1:] < 0)[0]
    print(f"   wall term {'on ' if w else 'off'}: square-root layer {'NONE, smallest source %+.2f' % f.min() if f.min() > 0 else 'yes'}; shear-free n {', '.join('%.2f' % n[j] for j in i)}")

# Kantha's general equation = eps equation: c1 1.5, c2 2, s_k .624, s_eps 1.04, r = 1/2
print(f"Kantha 2004 (any m, n): condition R needs {.5/1.04:.2f} > {1.5*1.5/.624:.2f}")


def plain(p, q, m, X, n):
    """psi = k^p l^q, four constants from: decay in time k~t^-m, homogeneous shear P/eps = X, log law, shear-free k~y^-2n.
    Y_log = 1 (cancels). Returns (c1, c2, s_k, s_psi, Y, P/eps) of the square-root layer or None if a sign is wrong."""
    rp = p + q / 2
    c2 = rp - q / m
    c1 = rp - (rp - c2) / X
    if c2 <= c1:
        return None                                # no log law
    sp = q * q / (c2 - c1)
    e = q - 2 * p * n
    sk = 6 * n * n * c2 * sp / (e * (e - n)) if e * (e - n) != 0 else -1
    if sk <= 0:
        return None
    r = p + q
    den = r * (r + .5) / sp - 1.5 * c1 / sk
    if den <= 0:
        return None
    Y = (c2 - c1) / den
    PE = 1 - 1.5 * Y / sk
    if PE <= 0:
        return None
    # residuals: k balance and psi balance (square-root layer), log law, shear-free
    res = max(abs(c1 * PE - c2 + r * (r + .5) * Y / sp), abs(c1 - c2 + q * q / sp), abs(e * (e - n) / sp - c2 * 6 * n * n / sk))
    assert res < 1e-9, res
    return c1, c2, sk, sp, Y, PE


print("\nPlain equation psi = k^p l^q, five flows at once (decay in time, homogeneous shear, log law, shear-free decay, square-root layer)")
rng = [(m, X, n) for m in (1.0, 1.2, 1.4) for X in (1.4, 1.6, 1.8) for n in (1.05, 1.2, 1.35, 1.5)]
ps = np.arange(-20, 21) / 4
print("   q > 0, p -5 to 5, q .25 to 4: solutions", sum(plain(p, q, *c) is not None for p in ps for q in np.arange(1, 17) / 4 for c in rng))
print("   q = -1, share of the 36 combinations (m 1-1.4, P/eps 1.4-1.8, n 1.05-1.5):")
for p, nm in ((-1, "1/(k l)"), (-.5, ""), (-.25, ""), (0, "1/l"), (.1, ""), (.25, ""), (.5, "omega"), (1.5, "epsilon"), (3, "")):
    print(f"      p = {p:5.2f} {nm:8s} {sum(plain(p, -1, *c) is not None for c in rng):2d}/36")
c = plain(0, -1, 1.2, 1.6, 1.35)
print("   psi = 1/l at m 1.2, P/eps 1.6, n 1.35: c1 %.3f c2 %.3f s_k/Y_log %.2f s_psi/Y_log %.2f; layer Y/Y_log %.2f, P/eps %.2f" % c)
print("   psi = 1/l with c1 = 0 (shear does not act on l): P/eps in homogeneous shear = 2/m = %.2f at m 1.2" % (2 / 1.2))
