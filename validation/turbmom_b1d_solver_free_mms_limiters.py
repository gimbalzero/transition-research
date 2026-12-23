"""B1D free-shear solver, check (b), second set: manufactured solutions with the limiters on and off (SPEC section 8).

src/turbmom/b1d_free.py is solved with a source added to each transport equation.  The source is this script's own
statement of the equations (solver_equations_free.md section 2), evaluated on the manufactured fields with analytic
derivatives and averaged over each node's control volume (the stress limiter makes d(g)/d(eta) jump, so a point value
would add a first-order error of its own).  No row is solved.

Plan: solver_verification_plan.md, "Free shear" (b): n = 100, 200, 400, 800; error relative to the field's maximum
below 1e-3 at n = 800, observed order log2(e400/e800) >= 1.8.
"""
import sys
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_free as free  # noqa: E402
from turbmom import b1d_splu_guard  # noqa: E402
b1d_splu_guard.install(free)       # SuperLU's breakdowns are a singular matrix (judge/b1d_splu_guard_gate.md)
sys.path.insert(0, str(ROOT / "tools"))
from b1d_free_tag import tag  # noqa: E402

BS = 0.09
GRIDS = (100, 200, 400, 800)
S_WAKE = 0.1
X = sp.Symbol("x", real=True)

# name: (kind, m, r, domain)
FORMS = {"plane_jet": ("jet", 0, None, 1.0), "round_jet": ("jet", 1, None, 1.0),
         "plane_wake": ("wake", 0, None, 2.0), "round_wake": ("wake", 1, None, 2.0),
         "mixing_r03": ("mixing", 0, 0.3, 1.0), "mixing_r0": ("mixing", 0, 0.0, 1.0)}
CASES = [("sa", "low"), ("kw", "low"), ("kw", "high"), ("sst", "low"), ("sst", "high")]


def fields(form, fieldset):
    kind, m, r, L = FORMS[form]
    if kind == "jet":
        f = sp.cos(sp.pi * X / 2) ** 2
        c = sp.cos(sp.pi * X)
    elif kind == "wake":
        f = sp.cos(sp.pi * X / 4) ** 2
        c = sp.cos(sp.pi * X / 2)
    else:
        f = r / (1 - r) + (1 + sp.sin(sp.pi * X / 2)) / 2
        c = sp.cos(sp.pi * X) + sp.Rational(3, 10) * sp.sin(sp.pi * X)     # equal at both ends
    out = dict(f=f, k=0.05 * (2 + c), n=0.05 * (2 + c), w=10 * (2 + c) if fieldset == "low" else 0.1 * (2 - c))
    out["F"] = None
    if kind != "wake":
        anti = sp.integrate(X**m * f, X)
        out["F"] = anti - sp.limit(anti, X, 0)
    return out


def evaluator(exprs):
    funs = {}
    for name, e in exprs.items():
        if e is None:
            continue
        for order, d in enumerate((e, sp.diff(e, X), sp.diff(e, X, 2))):
            funs[name, order] = sp.lambdify(X, d, "numpy")

    def ev(name, order, x):
        return np.broadcast_to(np.real(funs[name, order](x)), x.shape).astype(float)

    return ev


def statement(form, model, ev, x):
    """left-hand sides of solver_equations_free.md section 2 at points x != 0; also the limiter activity."""
    kind, m, _, _ = FORMS[form]
    p = (m + 1) / 2
    f, df, d2f = (ev("f", i, x) for i in range(3))
    S = np.abs(df)
    F = ev("F", 0, x) if kind != "wake" else None

    def D(h, dh, dphi, d2phi):
        return dh * dphi + h * d2phi + (m * h * dphi / x if m else 0.0)

    if kind == "jet":
        a = p * F / x**m
    elif kind == "wake":
        a = S_WAKE * x
    else:
        a = F
    act = {}
    E = {}
    if model == "sa":
        n, dn, d2n = (ev("n", i, x) for i in range(3))
        g, dg = n, dn
        cb1, cb2, sig = 0.1355, 0.622, 2.0 / 3.0
        add = -(1 - p) * f * n if kind == "jet" else (S_WAKE * m * n if kind == "wake" else -f * n)
        E["nt"] = cb1 * S * n + (D(n, dn, dn, d2n) + cb2 * dn**2) / sig + a * dn + add
    else:
        k, dk, d2k = (ev("k", i, x) for i in range(3))
        w, dw, d2w = (ev("w", i, x) for i in range(3))
        r, dr = k / w, dk / w - k * dw / w**2
        if model == "kw":
            lim = (7.0 / 8.0) * S / np.sqrt(BS)
            on = lim > w
            wh = np.where(on, lim, w)
            dwh = np.where(on, (7.0 / 8.0) / np.sqrt(BS) * np.sign(df) * d2f, dw)
            act["stress"] = on
        else:
            wh, dwh = w, dw
        g, dg = k / wh, dk / wh - k * dwh / wh**2
        P = g * df**2
        act["production"] = P > 20 * BS * w * k
        Pk = np.minimum(P, 20 * BS * w * k)
        if kind == "jet":
            add_k, add_w = 2 * p * f * k, (1 + p) * f * w
        elif kind == "wake":
            add_k, add_w = S_WAKE * 2 * (m + 1) * k, S_WAKE * (m + 2) * w
        else:
            add_k, add_w = 0.0 * k, f * w
        if model == "kw":
            sk, sw = 0.6, 0.5
            beta = 0.0708
            if form == "round_jet":
                chi = np.abs(0.25 * df**2 * (f - p * F / x**2) / (BS * w) ** 3)
                beta = 0.0708 * (1 + 85 * chi) / (1 + 100 * chi)
            prod_w = (13.0 / 25.0) * df**2 * w / wh
            cross = 0.125 * np.maximum(dk * dw, 0.0) / w
            act["cross"] = dk * dw > 0
        else:
            sk, sw = 1.0, 0.856
            beta = 0.0828
            prod_w = (0.0828 / BS - 0.856 * 0.41**2 / np.sqrt(BS)) * df**2
            cross = 2 * 0.856 * dk * dw / w
        E["k"] = D(sk * r, sk * dr, dk, d2k) + Pk - BS * w * k + a * dk + add_k
        E["w"] = D(sw * r, sw * dr, dw, d2w) + prod_w - beta * w**2 + cross + a * dw + add_w
    src = p * f**2 if kind == "jet" else (S_WAKE * (m + 1) * f if kind == "wake" else 0.0 * f)
    E["f"] = D(g, dg, df, d2f) + a * df + src
    return E, act


def volume_average(form, model, ev, x, h, sub=64):
    """average of the statement over each node's control volume, weight eta^m (half cell at the axis)."""
    kind, m, _, L = FORMS[form]
    lo = np.maximum(x - h / 2, -L if kind == "mixing" else 0.0)
    hi = np.minimum(x + h / 2, L)
    t = (np.arange(sub) + 0.5) / sub
    pts = lo[:, None] + (hi - lo)[:, None] * t[None, :]
    pts = np.where(np.abs(pts) < 1e-12, 1e-12, pts)
    E, _ = statement(form, model, ev, pts.ravel())
    wgt = np.abs(pts) ** m
    return {k: (v.reshape(pts.shape) * wgt).sum(1) / wgt.sum(1) for k, v in E.items()}


class Manufactured(free.Layer):
    def __init__(self, form, model, n, ev):
        kind, m, r, L = FORMS[form]
        super().__init__(form, model, L, n)
        self.q = volume_average(form, model, ev, self.x, self.h)

    def residual(self, U, g, edge):
        R = super().residual(U, g, edge)
        for i, name in enumerate(self.names):
            if name == "F":
                continue
            q = -self.q[name]
            q = q.copy()
            if name == "f" and self.kind != "mixing":     # row i holds the balance of node i - 1; row 0: f(0) = 1
                q = np.r_[0.0, q[:-1]]
            else:
                q[-1] = 0.0                               # Dirichlet rows
                if self.kind == "mixing":
                    q[0] = 0.0
            R[:, i] += q
        return R


def solve(form, model, fieldset, n, ev, fixed_momentum=False):
    kind = FORMS[form][0]
    layer = Manufactured(form, model, n, ev)
    x = layer.x
    exact = {name: ev("n" if name == "nt" else name, 0, x).copy() for name in layer.names}
    end = np.array([FORMS[form][3]])
    edge = free.Edge(omega=ev("w", 0, end)[0], k=ev("k", 0, end)[0], nt=ev("n", 0, end)[0])
    U = {k: v.copy() for k, v in exact.items()}
    g = {"S": S_WAKE} if kind == "wake" else {}
    freeze = ()
    if fixed_momentum:                                    # f, F held exact: the turbulence equations alone
        freeze = ("f",) if kind == "wake" else ("f", "F")
        layer.gnames = []
    ok, _ = layer.newton(U, g, edge, tol=1e-10, cfl=1e8, maxit=200, freeze=freeze)
    err = {name: np.max(np.abs(U[name] - exact[name])) / np.max(np.abs(exact[name]))
           for name in layer.names if name not in freeze}
    if kind == "wake" and not fixed_momentum:
        err["S"] = abs(g["S"] / S_WAKE - 1)
    return err, ok


def shown(res, name):
    """errors by grid; a grid on which Newton did not converge has no error, only noise: "diverged"."""
    return " ".join(f"{r[0][name]:.2e}" if r[1] else "diverged" for r in res)


def main(argv):
    np.seterr(all="ignore")
    bad = 0
    print("B1D free shear, manufactured solutions; err = max error / max of field, order = log2(e400/e800)" + tag())
    for form in FORMS:
        for model, fieldset in CASES:
            ev = evaluator(fields(form, fieldset))
            L = FORMS[form][3]
            probe = np.linspace(-L if FORMS[form][0] == "mixing" else 0.0, L, 2001)
            probe = np.where(probe == 0, 1e-9, probe)
            _, act = statement(form, model, ev, probe)
            active = " ".join(f"{k}:{np.mean(v):.2f}" for k, v in act.items())
            res = [solve(form, model, fieldset, n, ev) for n in GRIDS]
            ok = all(r[1] for r in res)
            print(f"{form} {model} {fieldset}  limiter fraction of domain [{active}]"
                  + ("" if ok else "  (NOT CONVERGED on some grid)"))
            for name in res[-1][0]:
                e = [r[0][name] for r in res]
                order = np.log2(e[-2] / e[-1])
                passed = ok and e[-1] < 1e-3 and order >= 1.8
                bad += not passed
                tail = f"order {order:5.2f}" if res[-2][1] and res[-1][1] else "order  none"
                print(f"   {name:3s} err " + shown(res, name)
                      + f"  {tail}  {'PASS' if passed else 'FAIL'}", flush=True)
    print(f"failed: {bad}")
    supplement()


def line(form, model, fieldset, ev, grids, **kw):
    res = [solve(form, model, fieldset, n, ev, **kw) for n in grids]
    print(f"{form} {model} {fieldset} n = " + " ".join(map(str, grids))
          + " converged " + " ".join("y" if r[1] else "n" for r in res))
    for name in res[-1][0]:
        e = [r[0][name] for r in res]
        tail = f"last order {np.log2(e[-2] / e[-1]):5.2f}" if res[-2][1] and res[-1][1] else "last order  none"
        print(f"   {name:3s} err " + shown(res, name) + f"  {tail}", flush=True)


def supplement():
    """Added after the first run; information only, no line counts as pass or fail.  Where the k-omega stress limiter
    is active, g = kap/(c |f'|), so the momentum flux g f' does not depend on f': the momentum equation degenerates."""
    print("\nSUPPLEMENT (added after the first run; not part of the pass criterion)")
    print("A. k-omega 'high' with f, F held exact: the turbulence equations and both limiters alone")
    for form in FORMS:
        line(form, "kw", "high", evaluator(fields(form, "high")), GRIDS, fixed_momentum=True)
    print("B. round jet 'low' on finer grids")
    for model in ("kw", "sst"):
        line("round_jet", model, "low", evaluator(fields("round_jet", "low")), (800, 1600, 3200))


if __name__ == "__main__":
    main(sys.argv[1:])
