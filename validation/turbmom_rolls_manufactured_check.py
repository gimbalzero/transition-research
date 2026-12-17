"""Manufactured-solution check of the turbulent rows of src/turbmom/rolls.py (judge report D81 rev3, fix 1).

    python validation/turbmom_rolls_manufactured_check.py     # -> turbmom_rolls_manufactured_check.log

(a) For analytic, z-varying fields u, psi, k, om (and Om = -lap psi exactly), the discrete residual
    Problem.residual is compared with an independent symbolic evaluation of the equations of D81 section 4
    (written here from the text, with sympy, not from the code) at the interior nodes, for the models
    'boussinesq', 'qcr' (c 0.3) and 'rdt2', on two grids (y: 40 and 80 cells per half; z: {NZ} points, so the z
    derivatives are spectrally exact). Second order in y: the error ratio must be about 4.
(b) Laminar plane Couette: the u-psi block of L(beta) must equal -i beta U'(y) on the diagonal (lift-up
    -v dU/dy with v = i beta psi), and nothing else, at every interior node, to round-off.
"""
import sys
from pathlib import Path

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
from turbmom import rolls  # noqa: E402

BETA = 2.0
NZ = 128     # z points: the nonlinear stresses of the manufactured fields carry many harmonics (QCR: slowly decaying)
CLOS = dict(a=0.5, b=1 / np.pi**2, bs=1 / np.pi**2, s=1.0, ss=1.0)
Y, Z = sp.symbols("y z", real=True)
amp = sp.Rational(3, 10)
# analytic fields on 0 <= y <= 2 (smooth; k vanishes at the walls, om > 0; otherwise no boundary conditions: interior rows)
U_s = 3 * Y / 2 + sp.Rational(1, 2) * sp.sin(sp.pi * Y / 2) + amp * sp.cos(Y) * sp.cos(BETA * Z)
PSI_s = amp * sp.sin(sp.pi * Y / 2) ** 2 * sp.sin(BETA * Z)
K_s = (Y * (2 - Y)) ** 2 / 5 * (1 + amp * sp.cos(BETA * Z + Y))      # k = 0 at both walls, as in every real case
W_s = (2 + sp.cos(Y)) * (1 + amp * sp.sin(BETA * Z))
LAP = lambda f: sp.diff(f, Y, 2) + sp.diff(f, Z, 2)
OM_s = -LAP(PSI_s)


def b_sym(model, A, om):
    S = (A + A.T) / 2; W = (A - A.T) / 2; I = sp.eye(3)
    bB = -S / om
    if model == "boussinesq":
        return bB
    if model == "qcr":
        nA = sp.sqrt(sum(A[i, j] ** 2 for i in range(3) for j in range(3)) + sp.Float(rolls.QCR_FLOOR) ** 2)
        O = 2 * W / nA
        return bB - sp.Rational(3, 10) * (O * bB - bB * O)
    if model == "rdt2":
        SS = S * S; SS = SS - I * SS.trace() / 3
        return bB - sp.Rational(75, 28) * SS / om**2 - sp.Rational(15, 8) * (S * W - W * S) / om**2
    raise ValueError(model)


def reference(model):
    v = sp.diff(PSI_s, Z); w = -sp.diff(PSI_s, Y)
    vel = [U_s, v, w]
    A = sp.Matrix(3, 3, lambda i, j: 0 if j == 0 else sp.diff(vel[i], Y if j == 1 else Z))
    b = b_sym(model, A, W_s)
    R = 2 * K_s * (b + sp.eye(3) / 3)
    conv = lambda f: v * sp.diff(f, Y) + w * sp.diff(f, Z)
    nut = K_s / W_s
    bA = sum(b[i, j] * A[i, j] for i in range(3) for j in range(3))
    P = -2 * K_s * bA
    div = lambda f, sig: sp.diff((1 + sig * nut) * sp.diff(f, Y), Y) + sp.diff((1 + sig * nut) * sp.diff(f, Z), Z)
    ru = -conv(U_s) + LAP(U_s) - sp.diff(R[0, 1], Y) - sp.diff(R[0, 2], Z)
    rOm = -conv(OM_s) + LAP(OM_s) + sp.diff(R[1, 2], Z, 2) - sp.diff(R[1, 2], Y, 2) - sp.diff(R[2, 2] - R[1, 1], Y, Z)
    rk = -conv(K_s) + P - CLOS["bs"] * K_s * W_s + div(K_s, CLOS["ss"])
    rw = -conv(W_s) + CLOS["a"] * (-2 * W_s * bA) - CLOS["b"] * W_s**2 + div(W_s, CLOS["s"])
    return [sp.lambdify((Y, Z), e, "numpy") for e in (ru, rOm, rk, rw)]


def fields_on(y, z):
    Yg, Zg = np.meshgrid(y, z, indexing="ij")
    out = []
    for e in (U_s, PSI_s, OM_s, K_s, W_s):
        f = sp.lambdify((Y, Z), e, "numpy")
        out.append(np.broadcast_to(f(Yg, Zg), Yg.shape).astype(float))
    return np.array(out), Yg, Zg


def main():
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    P("Manufactured-solution check of the turbulent rows of src/turbmom/rolls.py (D81 judge rev3, fix 1).")
    P(f"beta {BETA}; z: {NZ} points; y: rolls.half_grid(1, n, 0.4/n) mirrored; interior nodes; error = max|discrete - exact| / max|exact| per row")
    P("")
    P("(a) residual against the symbolic equations of D81 section 4")
    P("| model | row | error n 40 | error n 80 | ratio |")
    P("|---|---|---|---|---|")
    ok_a = True
    for model in ("boussinesq", "qcr", "rdt2"):
        ref = reference(model)
        errs = []
        for n in (40, 80):
            y = rolls.full_gap(rolls.half_grid(1.0, n, 0.4 / n))
            g = rolls.Grid(y, nz=NZ)
            z = np.arange(NZ) * (2 * np.pi / BETA) / NZ
            q, Yg, Zg = fields_on(y, z)
            pr = rolls.Problem(g, model, closure=CLOS, c_qcr=0.3)
            r = pr.residual(q, BETA)
            e = []
            for row, fi in zip(ref, (0, 2, 3, 4)):
                ex = np.broadcast_to(row(Yg, Zg), Yg.shape)[1:-1]
                lo = 2 if fi == 4 else 1                      # om rows 1 and n-2 are wall rows (fixed om)
                d = r[fi][lo: r.shape[1] - lo] - ex[lo - 1: ex.shape[0] - (lo - 1)]
                e.append(np.max(np.abs(d)) / np.max(np.abs(ex)))
            errs.append(e)
        for i, nm in enumerate(("u", "Om", "k", "om")):
            ratio = errs[0][i] / errs[1][i]
            good = errs[1][i] < 1e-2 and 3.0 < ratio < 5.5
            ok_a &= good
            P(f"| {model} | {nm} | {errs[0][i]:.2e} | {errs[1][i]:.2e} | {ratio:.2f} |")
    P(f"CHECK (a) (n 80 error < 1e-2 and ratio in (3, 5.5) on every row): {'PASS' if ok_a else 'FAIL'}")
    P("sensitivity (the check can see each model): max|exact_model - exact_boussinesq| / max|exact_model| per row, against the n 80 error")
    Yg = Zg = None
    y = rolls.full_gap(rolls.half_grid(1.0, 80, 0.005)); z = np.arange(NZ) * (2 * np.pi / BETA) / NZ
    _, Yg, Zg = fields_on(y, z)
    base = [np.broadcast_to(f(Yg, Zg), Yg.shape)[1:-1] for f in reference("boussinesq")]
    ok_s = True
    for model in ("qcr", "rdt2"):
        ex = [np.broadcast_to(f(Yg, Zg), Yg.shape)[1:-1] for f in reference(model)]
        s = [np.max(np.abs(a - b0)) / np.max(np.abs(a)) for a, b0 in zip(ex, base)]
        P(f"  {model}: u {s[0]:.2e}, Om {s[1]:.2e}, k {s[2]:.2e}, om {s[3]:.2e}")
        ok_s &= s[0] > 10 * 1.5e-4 and s[1] > 10 * 8e-4
    P(f"CHECK (a') (model contribution to the u and Om rows at least 10x the n 80 error): {'PASS' if ok_s else 'FAIL'}")
    ok_a &= ok_s
    P("")
    P("(b) laminar Couette u-psi block of L(beta) against -i beta U'")
    y = rolls.full_gap(rolls.half_grid(1.0, 60, 0.005))
    g = rolls.Grid(y, nz=8)
    pr = rolls.Problem(g, "laminar", walls=(0.0, 2.0))
    q0 = np.zeros((3, g.ny)); q0[0] = y + 0.3 * np.sin(np.pi * y)        # any base U(y); interior rows only
    L = pr.jacobian(q0, BETA, colour=False)
    n = g.ny
    B = L[1:n - 1, n + 1: 2 * n - 1]                                      # u rows, psi columns (interior)
    expect = np.diag(-1j * BETA * (g.Dy @ q0[0])[1:-1])
    eb = np.max(np.abs(B - expect)) / np.max(np.abs(expect))
    ok_b = eb < 1e-8
    P(f"   max|L_u,psi - diag(-i beta dU/dy)| / max|...| = {eb:.2e}; CHECK (b): {'PASS' if ok_b else 'FAIL'}")
    P("")
    P(f"MANUFACTURED CHECK: {'PASS' if (ok_a and ok_b) else 'FAIL'}")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")


if __name__ == "__main__":
    main()
