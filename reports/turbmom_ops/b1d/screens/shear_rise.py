"""Rise of S+ at fixed y+ as Re_tau falls: ../carried_wall_pattern.md section 4 (line committed first). Simulated data only; no solve, no fit.
g = mean over y+ 10, 15, 20, 30, 40 of ln(S+/S+_ref)."""
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

D = Path(__file__).resolve().parents[4] / "data"
AT = np.array([10, 15, 20, 30, 40.])
txt = lambda f: np.loadtxt(D / f, comments=("%", "#"))


def table(f, ncol):
    rows = []
    for s in (D / f).read_text(errors="replace").splitlines():
        try:
            v = [float(x) for x in s.split()]
        except ValueError:
            continue
        if len(v) == ncol:
            rows.append(v)
    return np.array(rows)


def slope(y, U):
    """S+ from the velocity: ln U+ over ln y+ by a cubic spline, wall point left out"""
    m = (y > .3) & (U > 0)
    y, U = y[m], U[m]
    c = CubicSpline(np.log(y), U)
    return c(np.log(AT), 1) / AT


def interp(y, S):
    m = (y > 2) & (y < 80)
    return np.exp(CubicSpline(np.log(y[m]), np.log(np.abs(S[m])))(np.log(AT)))


def lee(f):
    m = txt(f)
    return m[-1, 1] / m[-1, 0], interp(m[:, 1], m[:, 3])


def hoyas(n):
    m = txt(f"channel_dns/hoyas_jimenez_Re{n}.prof")
    return m[-1, 1] / m[-1, 0], slope(m[:, 1], m[:, 2])


def pirozzoli(f, ncol):
    m = table(f, ncol)
    y, yp = m[:, 0], m[:, 1]
    return float(np.median(yp[2:] / np.abs(y[2:]))), slope(yp, m[:, 2])


def khoury(n):
    a = txt(f"wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
    a = a[np.argsort(a[:, 1])]
    return a[:, 1].max() / a[:, 0].max(), interp(a[:, 1], a[:, 6])


def pipe21(n):
    t = txt(f"wall_budget_dns/pipe_pirozzoli2021/Pipe_profiles_Retau{n}.dat")
    S = slope(t[:, 0], t[:, 1])
    y, uv = t[:, 0], np.abs(t[:, 6])
    full = CubicSpline(np.r_[0, y], np.r_[0, t[:, 1]])(y, 1) + uv
    mid = (y > 5) & (y < .8 * n)
    return float(-1 / np.polyfit(y[mid], full[mid], 1)[0]), S


def rome(n):
    t = txt(f"rotating_pipe_dns/stats_inn_Retau{n}_N0.dat")
    y, S, uv = t[:, 0], np.abs(t[:, 9]), np.abs(t[:, 8])
    return float(-1 / np.polyfit(y, S + uv, 1)[0]), interp(y, S)


def layer(n):
    t = txt(f"bl_dns/vel_{n}_dns.prof")
    return float(np.median(t[2:, 1] / t[2:, 0])), interp(t[:, 1], t[:, 12])


def models():
    """the published models of section 2; their S+ at y+ 10 to 40 against their own channel at 5186"""
    import contextlib
    import io
    import sys
    import carried_wall_pattern as C
    from multiprocessing import Pool
    keep = C.AT
    jobs = [(m, k, x, 400) for m in C.F.MODELS for k, x in (("channel", 5186.), ("channel", 200.), ("pipe", 200.))]
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()), Pool(4) as pool:
        out = {j: (rt, l) for j, rt, l, _, _ in pool.map(C.length, jobs, chunksize=1)}
    g = {}
    for (m, k, x, n), (rt, l) in out.items():
        t = 1 - keep / rt                                        # S + l^2 S^2 = total stress, exact
        g[m, k, x] = (np.sqrt(1 + 4 * l**2 * t) - 1) / (2 * l**2)
    pick = [int(np.flatnonzero(keep == a)[0]) for a in AT]
    return {(m, k): float(np.mean(np.log(g[m, k, 200.][pick] / g[m, "channel", 5186.][pick]))) for m in C.F.MODELS for k in ("channel", "pipe")}


if __name__ == "__main__":
    ref, ref2 = lee("wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat")[1], hoyas(2000)[1]
    B = "channel_dns_bpo2014/bpo_chann"
    ch = [("Lee & Moser", *lee("channel_dns_lm2015/LM_Channel_0180_mean_prof.txt")), ("Bernardini et al.", *pirozzoli(B + "180.dat", 10)), ("Hoyas & Jimenez", *hoyas(180)),
          ("Lee & Moser", *lee("channel_dns_lm2015/LM_Channel_0550_mean_prof.txt")), ("Hoyas & Jimenez", *hoyas(550)), ("Bernardini et al.", *pirozzoli(B + "550.dat", 10)),
          ("Hoyas & Jimenez", *hoyas(950)), ("Lee & Moser", *lee("wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat"))]
    pi = [("El Khoury et al.", *khoury(180)), ("Xiao et al., N 0", *rome(180)), ("Pirozzoli 2021", *pipe21(180)), ("El Khoury et al.", *khoury(360)),
          ("Xiao et al., N 0", *rome(500)), ("Pirozzoli 2021", *pipe21(500)), ("El Khoury et al.", *khoury(550)), ("El Khoury et al.", *khoury(1000))]
    ot = [("Couette, Pirozzoli", *pirozzoli("couette_dns/coue171.dat", 7)), ("Couette, Pirozzoli", *pirozzoli("couette_dns/coue260.dat", 7)), ("flat plate", *layer("0670")), ("flat plate", *layer("1000"))]
    g = lambda S, r=ref: float(np.mean(np.log(S / r)))
    print(f"{'':30s} Re_tau      p+      g (ref 5186)  g (ref 2003)   ln(S/ref) at y+ 10, 15, 20, 30, 40")
    for kind, group, c in (("channel", ch, 1), ("pipe", pi, 2), ("", ot, 0)):
        for n, rt, S in group:
            print(f"{kind + ' ' + n:30s} {rt:6.1f}  {c / rt:.5f}    {g(S):+.3f}        {g(S, ref2):+.3f}         " + " ".join(f"{v:+.3f}" for v in np.log(S / ref)))
    for r, name in ((ref, "5186"), (ref2, "2003")):
        a, b = [g(S, r) for _, rt, S in ch if rt < 200], [g(S, r) for _, rt, S in pi if rt < 200]
        e = max(np.ptp(a), np.ptp(b), .01)
        p361 = [g(S, r) for _, rt, S in pi if 340 < rt < 380][0]
        lo, hi = np.mean(a), np.mean([g(S, r) for _, rt, S in ch if 500 < rt < 600])
        m = np.log(lo / hi) / np.log(np.mean([rt for _, rt, _ in ch if 500 < rt < 600]) / np.mean([rt for _, rt, _ in ch if rt < 200])) if hi > 0 else np.nan
        low = [g(S, r) for n, rt, S in ot if rt < 180 or n == "flat plate"][:2]
        print(f"\nreference {name}: error e = {e:.3f} (channels {np.ptp(a):.3f}, pipes {np.ptp(b):.3f})")
        print(f"   P1 equal p+: pipe 361 {p361:+.3f}, channels at 182 to 186 {lo:+.3f}; difference {p361 - lo:+.3f}: " + ("DEAD" if abs(p361 - lo) > e else "holds"))
        print(f"   equal Re_tau, about 182: pipe {np.mean(b):+.3f}, channel {lo:+.3f}; ratio {np.mean(b) / lo:.2f}; differ by more than e: {abs(np.mean(b) - lo) > e}")
        print(f"   the channel alone: g as Re_tau^-m with m = {m:.2f}; a law in p+ alone then asks for a ratio of {2**m:.2f}")
        for n, rt, S in pi:
            if 480 < rt < 600 and hi > 0:
                print(f"   P2 pipe {n} {rt:.0f}: {g(S, r):+.3f}; channel at half that {lo * (rt / 2 / 183)**-m:+.3f}")
        print(f"   P3 lowest Couette, lowest flat plate: {low[0]:+.3f}, {low[1]:+.3f}: " + ("holds" if max(map(abs, low)) <= e else "BROKEN"))
        print("   after the fact, the rival: the rise follows 1/Re_tau with a free pipe-to-channel ratio r; zero of g as defined, and moved to -0.018")
        for z in (0., -.018):
            mm = np.log((lo - z) / (hi - z)) / np.log(545 / 184)
            at = lambda rt: (lo - z) * (rt / 184)**-mm
            out = []
            for txt_, gp, rt in (("182", np.mean(b), 182), ("361", p361, 361)):
                ends = [(gp - z + s1 * e) / (at(rt) + s2 * e * at(rt) / at(184)) for s1 in (-1, 1) for s2 in (-1, 1)]
                out.append(f"r at {txt_}: {(gp - z) / at(rt):.2f} ({min(ends):.1f} to {max(ends):.1f}); p+ alone asks for {2**mm:.1f}")
            print(f"      zero {z:+.3f}, m {mm:.2f}: " + "; ".join(out))
        if name == "5186":
            want = lo * (200 / 183)**-m
    print(f"\nM. Models at Re_tau 200 against their own channel at 5186; simulations' channel brought to 200: {want:+.3f}")
    for (m, k), v in (R := models()).items():
        if k == "channel":
            q = R[m, "pipe"]
            print(f"   {m:7s} channel {v:+.3f}, pipe {q:+.3f}" + (f", ratio {q / v:.2f}" if v > 0 else ", no rise in the channel") + ("   shows it" if v > 0 and want / 1.5 <= v <= 1.5 * want and 1.5 <= q / v <= 2.8 else "   doesn't"))
