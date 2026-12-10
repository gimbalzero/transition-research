"""Derivation D28 (reports/turbmom_derivations.md): is the wall-normal share of the energy, v2/k, one function of
y/Lambda across wall flows, Couette included?  Lambda = C_D k^1.5/eps with eps from the k budget where a budget file
exists (channel 550, 950, 2003) and from production elsewhere (0.1 <= y/delta <= 0.6, where P/eps is near 1; for
Couette to the centre).  Data only; nothing fitted.  Printed per case at fixed y/delta, then binned in y/Lambda.
Also printed: c' = (uv/k)(uv/v2)/(P/eps), the constant of nu_t = c' v2 k/eps (Durbin 1991), with P/eps = 1 where
the proxy is used."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
import turbmom_d5_width_length as D5

CD = 0.8371
E = (0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6)
CASES = [("channel 550", "channel", "channel_dns/hoyas_jimenez_Re550.prof"), ("channel 950", "channel", "channel_dns/hoyas_jimenez_Re950.prof"),
         ("channel 2003", "channel", "channel_dns/hoyas_jimenez_Re2000.prof"), ("channel 4179", "channel", "channel_dns/lozano_jimenez_Re4200.prof"),
         ("pipe 3027", "pipe", "pipe_dns/Pipe_profiles_Retau3000.dat"), ("pipe 6008", "pipe", "pipe_dns/Pipe_profiles_Retau6000.dat"),
         ("open ch 3009", "open", "open_channel_dns/oc_Retau3000_profiles.dat"), ("open ch 6010", "open", "open_channel_dns/oc_Retau6000_profiles.dat"),
         ("couette 507", "couette", "couette_dns/coue507.dat"), ("couette 986", "couette", "couette_dns/coue986.dat"),
         ("BL 2540", "bl", "bl_dns/vel_2540_dns.prof"), ("BL 4060", "bl", "bl_dns/vel_4060_dns.prof")]


def load(kind, f_):
    a = D5.rows(ROOT / "data" / f_)
    if kind == "channel":
        m = a[:, 0] <= 1; return a[m, 0], a[m, 1], a[m, 2], a[m, 3]**2, a[m, 4]**2, a[m, 5]**2, np.abs(a[m, 10])
    if kind == "pipe":
        return a[:, 0] / a[-1, 0], a[:, 0], a[:, 1], a[:, 3], a[:, 4], a[:, 5], np.abs(a[:, 6])
    if kind == "open":
        return a[:, 0] / a[-1, 0], a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 4], np.abs(a[:, 5])
    return a[:, 0], a[:, 1], a[:, 2], a[:, 3]**2, a[:, 4]**2, a[:, 5]**2, np.abs(a[:, 6])


if __name__ == "__main__":
    pts = []
    print("case          source of eps | at y/delta = " + " ".join(f"{e:.2f}" for e in E))
    for nm, kind, f_ in CASES:
        eta, yp, U, u2, v2, w2, uv = load(kind, f_)
        kk = 0.5 * (u2 + v2 + w2); S = np.maximum(np.gradient(U, yp), 1e-12); P = uv * S
        bud = ROOT / "data" / f_.replace(".prof", ".bal.kbal")
        true = kind == "channel" and bud.exists()
        eps = np.interp(eta, *(lambda b: (b[:, 0], -b[:, 2]))(D5.rows(bud))) if true else P
        with np.errstate(all="ignore"):
            xi = yp * eps / (CD * kk**1.5); vk = v2 / kk; cp = (uv / kk) * (uv / v2) / (P / eps)
        g = lambda q: [float(np.interp(e, eta[1:], q[1:])) for e in E]
        X, V, Cp = g(xi), g(vk), g(cp)
        print(f"{nm:13s} {'budget' if true else 'production':10s} | y/Lam " + " ".join(f"{x:.3f}" for x in X))
        print(f"{'':24s} | v2/k  " + " ".join(f"{x:.3f}" for x in V))
        print(f"{'':24s} | c'    " + " ".join(f"{x:.3f}" for x in Cp))
        pts += [(x, v, c, kind) for x, v, c in zip(X, V, Cp)]
    print("\nBinned in y/Lambda: v2/k min-max (number of points; families present)")
    edges = [0.15, 0.25, 0.35, 0.45, 0.55, 0.7, 0.9, 1.2, 1.6]
    for lo, hi in zip(edges[:-1], edges[1:]):
        b = [p for p in pts if lo <= p[0] < hi]
        if b:
            v = [p[1] for p in b]
            print(f"   {lo:.2f}-{hi:.2f}: {min(v):.3f}-{max(v):.3f}  spread {max(v) / min(v):.2f}  ({len(b)}; {', '.join(sorted(set(p[3] for p in b)))})")
    for fam in ("channel", "pipe", "open", "couette", "bl"):
        c = [p[2] for p in pts if p[3] == fam]
        print(f"   c' {fam:8s} {min(c):.3f}-{max(c):.3f}")
