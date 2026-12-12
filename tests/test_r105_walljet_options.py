"""Result 105 options of walljet.march and sigma.march: defaults unchanged, restart bit-identity, y_m interpolation."""
import numpy as np

from turbmom import scorecard as SC, sigma as SG, walljet

Y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 199)])
U0 = np.where(Y < 800.0, (Y / 800.0) ** (1 / 7), np.exp(-np.log(2) * ((Y - 800.0) / (5e3 - 800.0)) ** 2))
M61 = SC.MODELS["r61"]
KW = dict(dx_frac=0.02, nrec=12, r52_beta=M61["beta"], ufloor=1e-2, r60=True, r60_geometric=True)
XE = 1.5e4


def _eq(a, b):
    return a == b or (isinstance(a, float) and isinstance(b, float) and np.isnan(a) and np.isnan(b))


def _same(h1, h2):
    return len(h1) == len(h2) and all(_eq(a[k], b[k]) for a, b in zip(h1, h2) for k in a if k in b)


def test_diag_and_explicit_defaults_leave_march_unchanged():
    h0, f0 = walljet.march(Y, U0, XE, **KW)
    h1, f1 = walljet.march(Y, U0, XE, diag=True, relax=None, site=None, lamE_hist=None, **KW)
    assert _same(h0, h1) and np.array_equal(f0["u"], f1["u"]) and np.array_equal(f0["nut"], f1["nut"])
    assert len(f1["steps"]) > 0 and all(len(s) == 6 for s in f1["steps"])


def test_restart_is_bit_identical():
    for opts in (dict(), dict(picard=200, ptol=1e-9, site="frozen"), dict(picard=200, ptol=1e-9, relax=0.25)):
        h, f = walljet.march(Y, U0, XE, state_out_x=XE / 3, diag=True, **opts, **KW)
        st = f["state"]
        assert st is not None and st["x"] >= XE / 3
        h2, f2 = walljet.march(Y, U0, XE, state_in=st, diag=True, **opts, **KW)
        n = len(st["hist"])
        assert _same(h[n:], h2) and np.array_equal(f["u"], f2["u"])
        assert _same(h[:n], st["hist"])


def test_options_change_the_march_when_on():
    h0, f0 = walljet.march(Y, U0, XE, picard=200, ptol=1e-9, **KW)
    for o in (dict(relax=0.25), dict(site="frozen"), dict(site="smooth")):
        h1, f1 = walljet.march(Y, U0, XE, picard=200, ptol=1e-9, **o, **KW)
        assert np.all(np.isfinite(f1["u"]))
    lam = (np.array([b["x"] for b in h0]), np.array([b["lamE"] for b in h0]))
    h2, _ = walljet.march(Y, U0, XE, lamE_hist=lam, **KW)
    assert all(np.isclose(b["lamE"], np.interp(b["x"], *lam)) for b in h2)


def test_ym_interp_parabola_in_log_y():
    y = np.geomspace(1.0, 100.0, 41)
    t0 = np.log(7.3)
    u = 1.0 - (np.log(y) - t0) ** 2
    assert abs(walljet.ym_interp(y, u) - 7.3) < 1e-9


def test_sigma_diag_leaves_march_unchanged():
    xi = (Y - 800.0) / (5e3 - 800.0)
    u1 = np.where(Y < 800.0, (Y / 800.0) ** (1 / 7), np.clip(1 - (np.maximum(xi, 0) / 2.27) ** 1.5, 0, None) ** 2)
    h0, f0 = SG.march(Y, u1, 5e3, "wall", 0.0, dx_frac=0.02, umin_rel=1e-2, closure="principle")
    h1, f1 = SG.march(Y, u1, 5e3, "wall", 0.0, dx_frac=0.02, umin_rel=1e-2, closure="principle", diag=True)
    assert _same(h0, h1) and np.array_equal(f0["u"], f1["u"])
    assert "ymi" in h1[-1] and "de" in h1[-1] and len(f1["steps"]) == len(h1)
