"""Loaders for the committed DNS files used by cleanslate tests T1-T3 (screen-grade sketch lane).

Every array is returned on the file's own grid, ordered from the wall outward, in wall units of that file.
"""
import os
import sys
import numpy as np
import scipy

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *([os.pardir] * 5)))
D = os.path.join(ROOT, "data")


def header():
    return (f"# python {sys.version.split()[0]}, numpy {np.__version__}, scipy {scipy.__version__}\n"
            f"# SCREEN-GRADE (cleanslate sketch lane); never a result, never evidence for a law")


def _num(path, ncol):
    rows = []
    with open(path) as fh:
        for line in fh:
            s = line.strip()
            if not s or s[0] in "%#":
                continue
            parts = s.split()
            if len(parts) != ncol:
                continue
            try:
                rows.append([float(p) for p in parts])
            except ValueError:
                continue
    return np.array(rows)


def lm_channel(re):
    b = os.path.join(D, "wall_budget_dns", "channel_lee_moser", f"LM_Channel_{re}_")
    m = _num(b + "mean_prof.dat", 6)
    f = _num(b + "vel_fluc_prof.dat", 9)
    k = _num(b + "RSTE_k_prof.dat", 9)
    assert np.allclose(m[:, 1], f[:, 1]) and np.allclose(m[:, 1], k[:, 1])
    return dict(yd=m[:, 0], yp=m[:, 1], U=m[:, 2], S=m[:, 3], uv=-f[:, 5], k=f[:, 8],
                P=k[:, 2], eps=k[:, 7])


def lm_couette():
    b = os.path.join(D, "couette_dns_lee_moser2018", "LM_Couette_R0500_100PI_")
    m = _num(b + "mean_prof.txt", 6)
    f = _num(b + "vel_fluc_prof.txt", 9)
    k = _num(b + "RSTE_k_prof.txt", 9)
    assert np.allclose(m[:, 1], f[:, 1]) and np.allclose(m[:, 1], k[:, 1])
    return dict(yd=m[:, 0], yp=m[:, 1], U=m[:, 2], S=m[:, 3], uv=-f[:, 5], k=f[:, 8],
                P=k[:, 2], eps=k[:, 7])


def ek_pipe(re=1000):
    a = _num(os.path.join(D, "wall_budget_dns", "pipe_el_khoury", f"pipe_{re}.dat"), 10)
    S = -a[:, 6]
    uv = a[:, 5]  # -u'v'+ in wall coordinates (README)
    return dict(yd=a[:, 0], yp=a[:, 1], S=S, uv=uv, P=uv * S, eps=-(a[:, 7] + a[:, 8] + a[:, 9]) / 2)


def zpg_bl(tag="4060"):
    a = _num(os.path.join(D, "wall_budget_dns", "zpg", f"bud_{tag}_dns_k.prof"), 9)
    return dict(yd=a[:, 0], yp=a[:, 1], P=a[:, 3], eps=-a[:, 4])


def hj_channel(re):
    a = _num(os.path.join(D, "channel_dns", f"hoyas_jimenez_Re{re}.prof"), 17)
    return dict(yd=a[:, 0], yp=a[:, 1], U=a[:, 2], k=0.5 * (a[:, 3] ** 2 + a[:, 4] ** 2 + a[:, 5] ** 2))


def thin(d):
    """The source grid thinned to every other point (resolution check)."""
    return {key: v[::2] for key, v in d.items()}
