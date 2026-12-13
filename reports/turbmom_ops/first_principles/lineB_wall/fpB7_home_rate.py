"""fpB7: foot of a height-localised eddy with ONE damping rate per eddy (its home rate) in the Orr-Sommerfeld/Squire
operator about the Lee-Moser 5200 mean profile, as frozen in LOOPB7_FREEZE.md (df9fbc4).

Owner sandbox, line B, 2026-12-13. Screen-grade. B7-a/b not blind; B7-c blind (slopes in four unopened sets).
Reuses fpB4 (safe to import) with the local damping d(y) replaced by the constant d_h. Exits non-zero unless all
scored parts pass.
"""
import os
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.linalg import eig

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fpB4_localised_foot as b4                                                   # noqa: E402

DATA = b4.DATA
MEAS_SU, MEAS_SW = -0.907, -0.422


class HomeRateProfile:
    """Lee-Moser 5200 mean profile; damping uniform in y, d_h = DAMP |dU/dy| at the home height y_h (from the lower wall)."""

    def __init__(self, yh_d):
        self.base = b4.ChannelProfile()
        self.ret = self.base.ret
        self.dh = b4.DAMP * float(abs(self.base.sUp(yh_d)))

    def __call__(self, y):
        U, Up, Upp, _, _ = self.base(y)
        return U, Up, Upp, np.full_like(y, self.dh), np.zeros_like(y)


def foot_home(ex, N, nt, nph, cstar, yh_d, w_frac):
    return b4.foot(ex, HomeRateProfile(yh_d), N, nt, nph, cstar, yh_d, w_frac)


def stability(args):
    N, k, prof = args
    g = b4.Grid(N)
    U, Up, Upp, d, dp = prof(g.yi)
    L = b4.operator(g, prof.ret, k[0], k[2], U, Up, Upp, d, dp)[0]
    return float(np.max(eig(L, right=False).real))


# ---- measured slopes (readers as fpB6) ----
def rows(path, mincol=6):
    out = []
    for ln in open(path, errors="replace"):
        try:
            v = [float(t) for t in ln.split()]
        except ValueError:
            continue
        if len(v) >= mincol:
            out.append(v)
    n = max(set(len(r) for r in out), key=[len(r) for r in out].count)
    return np.array([r for r in out if len(r) == n])


def load(kind, path):
    """Returns Re_tau (largest y+), y+, uu+, ww+."""
    a = rows(path)
    if kind == "pipe":                                   # y+, Uz, P, uz2, ur2, ut2, uzur
        yp, uu, ww = a[:, 0], a[:, 3], a[:, 5]
    elif kind == "open":                                 # y+, U+, u2, v2, w2, uv
        yp, uu, ww = a[:, 0], a[:, 2], a[:, 4]
    elif kind == "lm":                                   # y/delta, y+, u'u', v'v', w'w', u'v'
        yp, uu, ww = a[:, 1], a[:, 2], a[:, 4]
    else:                                                # channel .prof: y/h, y+, U+, u', v', w' (r.m.s.)
        yp, uu, ww = a[:, 1], a[:, 3] ** 2, a[:, 5] ** 2
    return yp.max(), yp, uu, ww


def measured_slopes(kind, path):
    ret, yp, uu, ww = load(kind, path)
    sel = (yp > 3 * np.sqrt(ret)) & (yp < 0.15 * ret)
    ly = np.log(yp[sel])
    su = np.polyfit(ly, uu[sel], 1)[0]
    sw = np.polyfit(ly, ww[sel], 1)[0]
    return ret, int(sel.sum()), su, sw


if __name__ == "__main__":
    ok = True
    g = b4.Grid(128)
    y = g.yi
    lam = eig(b4.operator(g, 1.0e4, 1.0, 0.0, 1 - y**2, -2 * y, -2 * np.ones_like(y), 0 * y, 0 * y)[3], right=False)
    c = 1j * lam[np.argmax(lam.real)]
    s1 = abs(c - (0.23752649 + 0.00373967j)) < 1e-6
    ok &= bool(s1)
    print(f"S1 Orszag eigenvalue: c = {c.real:.8f} + {c.imag:.8f}i (0.23752649 + 0.00373967i): {'PASS' if s1 else 'FAIL'}")
    with ProcessPoolExecutor(4) as ex:
        gc = b4.Grid(200)
        R = b4.summed(ex, 200, 2.0e5, 12.0, 0.0, 3.0 / 12.0, b4.CouetteProfile(), 10, 12)
        wq = np.abs(np.gradient(gc.yi))
        tot = (R * wq[:, None]).sum(0)
        rat = tot / tot[:3].sum()
        ref = np.array([0.520, 0.156, 0.324, 0.114])
        s2 = bool(np.all(np.isfinite(rat)) and np.max(np.abs(rat / ref - 1)) < 0.08)
        ok &= s2
        print("S2 wall-free limit (Couette, uniform shear, home rate = local rate): " + ", ".join(f"{v:.3f}" for v in rat)
              + f" (LOOP2: 0.520, 0.156, 0.324, 0.114; worst {np.max(np.abs(rat/ref-1)):.1%}, limit 8%): {'PASS' if s2 else 'FAIL'}")
        prof = HomeRateProfile(0.5)
        print(f"mean profile: Re_tau = {prof.ret:.0f}; home y_h = 0.5 delta, |dU/dy|(y_h) = {prof.dh / b4.DAMP:.3f} u_tau/delta, "
              f"uniform damping d_h = {prof.dh:.4f} (LOOPB4 used {b4.DAMP} |dU/dy|(y), e.g. {b4.DAMP * float(abs(prof.base.sUp(0.042))):.2f} at y/delta 0.042)")
        dirs = b4.directions(10, 12, 1.648 / 0.5)
        mx = max(ex.map(stability, [(200, k, prof) for k, _ in dirs], chunksize=4))
        print(f"S4 largest real part of an eigenvalue of L - d_h over the 120 directions: {mx:.3e} ({'stable' if mx < 0 else 'NOT stable'})")
        # S4 is reported, not a pass condition (freeze: PASS only with S1-S3)
        win, Z, xi, rho = foot_home(ex, 200, 10, 12, 1.648, 0.5, 0.5)
        winf, Zf, _, _ = foot_home(ex, 300, 14, 16, 1.648, 0.5, 0.5)
        ratio, ratiof = win[2] / win[0], winf[2] / winf[0]
        su, sw = -win[0] / Z, -win[2] / Z
        suf, swf = -winf[0] / Zf, -winf[2] / Zf
        ch = max(abs(ratiof / ratio - 1), abs(suf / su - 1), abs(swf / sw - 1))
        s3 = ch < 0.02
        ok &= bool(s3)
        print(f"S3 refinement: ratio {ratio:.4f} (refined {ratiof:.4f}); slopes uu {su:.3f} ({suf:.3f}), ww {sw:.3f} ({swf:.3f}); "
              f"largest change {ch:.1e}: {'PASS' if s3 else 'FAIL'}")
        print("rho(y) of the scored eddy, normalised by Z (diagnostic):  y/delta    uu      vv      ww     -uv")
        for t in (0.002, 0.005, 0.01, 0.02, 0.042, 0.07, 0.1, 0.15, 0.25, 0.4, 0.5, 0.7, 1.0):
            print(f"   {t:8.3f}  " + "  ".join(f"{np.interp(t, xi, rho[:, j])/Z:7.3f}" for j in range(4)))
        meas_ratio = MEAS_SW / MEAS_SU
        ea = ratio / meas_ratio - 1
        pa = bool(ok and abs(ea) <= 0.30)
        pb = bool(ok and Z > 0 and abs(su / MEAS_SU - 1) <= 0.40 and abs(sw / MEAS_SW - 1) <= 0.40)
        print(f"B7-a slope ratio ww/uu: model {ratio:.3f}, measured {meas_ratio:.3f}, error {ea:+.0%} (limit 30%)")
        print(f"B7-b slopes: uu {su:.3f} against {MEAS_SU} ({su/MEAS_SU-1:+.0%}), ww {sw:.3f} against {MEAS_SW} ({sw/MEAS_SW-1:+.0%}) (limit 40%); Z = {Z:.3e}")
        print("B7-c (blind) measured slope ratios against the model value:")
        P = lambda *p: os.path.join(DATA, *p)
        blind = [("pipe", P("pipe_dns", "Pipe_profiles_Retau6000.dat")), ("pipe", P("pipe_dns", "Pipe_profiles_Retau12000.dat")),
                 ("channel", P("channel_dns", "lozano_jimenez_Re4200.prof")), ("open", P("open_channel_dns", "oc_Retau6000_profiles.dat"))]
        pc = bool(ok)
        for kind, path in blind:
            ret, n, msu, msw = measured_slopes(kind, path)
            mr = msw / msu
            e = ratio / mr - 1
            good = abs(e) <= 0.30 and msu < 0
            pc &= bool(good)
            print(f"   {kind:8s} {os.path.basename(path):30s} Re_tau {ret:6.0f}, {n:3d} pts: slopes uu {msu:+.3f}, ww {msw:+.3f}, "
                  f"ratio {mr:.3f}; model {ratio:.3f} ({e:+.0%}): {'within' if good else 'outside'} 30%")
        ret, n, msu, msw = measured_slopes("lm", P("wall_budget_dns", "channel_lee_moser", "LM_Channel_5200_vel_fluc_prof.dat"))
        print(f"   check (seen): Lee-Moser 5200 slopes uu {msu:+.3f}, ww {msw:+.3f}, ratio {msw/msu:.3f} (LOOPB2: -0.907, -0.422, 0.465)")
        print("reported, not scored:")
        for tag, cs, yh, wf in (("y_h = 0.3 delta", 1.648, 0.3, 0.5), ("w = y_h/4", 1.648, 0.5, 0.25), ("c* = 3", 3.0, 0.5, 0.5)):
            v, z, _, _ = foot_home(ex, 200, 10, 12, cs, yh, wf)
            print(f"   {tag}: ratio {v[2]/v[0]:.3f}, slopes uu {-v[0]/z:.3f}, ww {-v[2]/z:.3f}")
        print("   LOOPB4 (local rate, same births): ratio 1.072, slopes uu -0.286, ww -0.306")
    print("VERDICT B7-a (slope ratio): " + ("PASS" if pa else "FAIL"))
    print("VERDICT B7-b (slopes): " + ("PASS" if pb else "FAIL"))
    print("VERDICT B7-c (blind slope ratios): " + ("PASS" if pc else "FAIL"))
    sys.exit(0 if (pa and pb and pc) else 1)
