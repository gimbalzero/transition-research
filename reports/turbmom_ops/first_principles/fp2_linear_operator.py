"""fp2: the two-point statement, checked on the linearised Navier-Stokes operator (numpy/scipy).

Owner sandbox, 2026-12-13. Screen-grade. No law is tested: this checks that the linear part of the fluctuation
equation closes on the two-point covariance, and shows what the simplest guess for the nonlinear term (structureless
white forcing, molecular viscosity) gives.

Setting: one Fourier mode (kx, kz) between two walls at y = +-1, mean flow U(y), wall-normal velocity v and
wall-normal vorticity eta (the pressure is eliminated exactly; Orr-Sommerfeld and Squire equations). Chebyshev
collocation (Trefethen, Spectral Methods in MATLAB, programs 11 and 40).

Checks
V  The operator is right: plane Poiseuille flow, Re 10000, kx 1, kz 0 has the eigenvalue c = 0.23752649 + 0.00373967i
   (Orszag 1971).
L  Steady covariance X from the Lyapunov equation L X + X L^H + Q = 0 is Hermitian, positive, and satisfies it.
B  Independent energy budget of that covariance: production (from <u v> and U') minus dissipation plus the forcing
   input tends to zero as the grid is refined. Advection by the mean and the pressure contribute nothing. The
   convergence is algebraic, not spectral (the clamped condition dv/dy = 0 is built into the fourth derivative only),
   so this check is a resolution study with a stated tolerance, not a machine-precision identity.
M  An ensemble of noisy linear simulations has the covariance the moment equation predicts (no higher moments needed).
S  Streamwise-constant modes (kx = 0): the energy in v and w grows as Re, the energy in u as f Re + g Re^3
   (Bamieh & Dahleh 2001), so white forcing puts almost everything in the streamwise component.
"""
import sys
import numpy as np
from scipy.linalg import solve_continuous_lyapunov, solve_discrete_lyapunov, eig

ok = True


def report(tag, cond, note=""):
    global ok
    ok = ok and bool(cond)
    print(f"{tag}: {'PASS' if cond else 'FAIL'} {note}")


def cheb(N):
    x = np.cos(np.pi * np.arange(N + 1) / N)
    c = np.r_[2.0, np.ones(N - 1), 2.0] * (-1.0) ** np.arange(N + 1)
    dX = x[:, None] - x[None, :]
    D = np.outer(c, 1.0 / c) / (dX + np.eye(N + 1))
    return D - np.diag(D.sum(axis=1)), x


def clencurt(N):
    th = np.pi * np.arange(N + 1) / N
    w = np.zeros(N + 1)
    v = np.ones(N - 1)
    if N % 2 == 0:
        w[0] = w[N] = 1.0 / (N**2 - 1)
        for k in range(1, N // 2):
            v -= 2 * np.cos(2 * k * th[1:N]) / (4 * k**2 - 1)
        v -= np.cos(N * th[1:N]) / (N**2 - 1)
    else:
        w[0] = w[N] = 1.0 / N**2
        for k in range(1, (N - 1) // 2 + 1):
            v -= 2 * np.cos(2 * k * th[1:N]) / (4 * k**2 - 1)
    w[1:N] = 2 * v / N
    return w


def build(N, Re, kx, kz, flow):
    """Operator L on q = (v, eta) at the N-1 interior points, velocity map C (u, v, w from q), forcing map B."""
    D, x = cheb(N)
    yi = x[1:N]
    n = N - 1
    I = np.eye(n)
    D1 = D[1:N, 1:N]                                   # first derivative of a function that vanishes at both walls
    D2 = (D @ D)[1:N, 1:N]
    S = np.diag(np.r_[0.0, 1.0 / (1 - yi**2), 0.0])
    D4 = ((np.diag(1 - x**2) @ np.linalg.matrix_power(D, 4) - 8 * np.diag(x) @ np.linalg.matrix_power(D, 3)
           - 12 * D @ D) @ S)[1:N, 1:N]               # fourth derivative with v = dv/dy = 0 at the walls
    if flow == "poiseuille":
        U, Up, Upp = 1 - yi**2, -2 * yi, -2 * np.ones(n)
    else:                                               # plane Couette, walls at +-1 moving at +-1
        U, Up, Upp = yi.copy(), np.ones(n), np.zeros(n)
    k2 = kx**2 + kz**2
    M = D2 - k2 * I
    Minv = np.linalg.inv(M)
    Los = Minv @ ((D4 - 2 * k2 * D2 + k2**2 * I) / Re - 1j * kx * np.diag(U) @ M + 1j * kx * np.diag(Upp))
    Lsq = -1j * kx * np.diag(U) + M / Re
    Z = np.zeros((n, n))
    L = np.block([[Los, Z], [-1j * kz * np.diag(Up), Lsq]])
    C = np.block([[1j * kx * D1 / k2, -1j * kz * I / k2], [I, Z], [1j * kz * D1 / k2, 1j * kx * I / k2]])
    B = np.block([[Minv @ (-1j * kx * D1), Minv * (-k2), Minv @ (-1j * kz * D1)], [1j * kz * I, Z, -1j * kx * I]])
    w = clencurt(N)[1:N]
    return dict(L=L, C=C, B=B, w=w, y=yi, Up=Up, D1=D1, k2=k2, Re=Re, n=n, Los=Los)


def covariance(op):
    """Steady covariance under forcing that is white in time and in y, unit strength, on u, v and w."""
    Winv = np.diag(np.tile(1.0 / op["w"], 3))
    Q = op["B"] @ Winv @ op["B"].conj().T
    X = solve_continuous_lyapunov(op["L"], -Q)
    return X, Q


def one_point(op, X):
    n, w = op["n"], op["w"]
    R = op["C"] @ X @ op["C"].conj().T
    blk = lambda i, j: R[i * n:(i + 1) * n, j * n:(j + 1) * n]
    uu, vv, ww = (np.real(np.diag(blk(i, i))) for i in range(3))
    uv = np.real(np.diag(blk(0, 1)))
    return dict(uu=uu, vv=vv, ww=ww, uv=uv, R=R, Euu=w @ uu, Evv=w @ vv, Eww=w @ ww)


# ---------------------------------------------------------------- V
op = build(128, 1.0e4, 1.0, 0.0, "poiseuille")
lam = eig(op["Los"], right=False)
lam = lam[np.argmax(lam.real)]
c = 1j * lam / 1.0
report("V Orszag eigenvalue", abs(c - (0.23752649 + 0.00373967j)) < 1e-7, f"c = {c.real:.8f} + {c.imag:.8f}i")

# ---------------------------------------------------------------- L (Couette and Poiseuille, one oblique mode)
for flow in ("couette", "poiseuille"):
    op = build(64, 1000.0, 1.0, 2.0, flow)
    X, Q = covariance(op)
    res = np.linalg.norm(op["L"] @ X + X @ op["L"].conj().T + Q) / np.linalg.norm(Q)
    herm = np.linalg.norm(X - X.conj().T) / np.linalg.norm(X)
    emin = np.min(np.linalg.eigvalsh((X + X.conj().T) / 2))
    report(f"L {flow}: Lyapunov residual, Hermitian, positive", res < 1e-8 and herm < 1e-8 and emin > -1e-9 * np.abs(X).max(),
           f"(residual {res:.1e}, asymmetry {herm:.1e}, smallest eigenvalue {emin:.2e})")
    s = one_point(op, X)
    print(f"   {flow}: energy split uu : vv : ww = {s['Euu']/ (s['Euu']+s['Evv']+s['Eww']):.3f} : "
          f"{s['Evv']/(s['Euu']+s['Evv']+s['Eww']):.3f} : {s['Eww']/(s['Euu']+s['Evv']+s['Eww']):.3f}")

# ---------------------------------------------------------------- B (energy budget, resolution study)
def budget(N, flow):
    """Relative residual of production - dissipation + input, for forcing that is smooth in y and zero at the walls
    (white forcing has unbounded input per mode, so its budget cannot converge)."""
    op = build(N, 1000.0, 1.0, 2.0, flow)
    n, w, k2, Re, y = op["n"], op["w"], op["k2"], op["Re"], op["y"]
    D, _ = cheb(N)
    lap = (D @ D)[1:N, 1:N] - k2 * np.eye(n)
    G = np.exp(-(y[:, None] - y[None, :])**2 / (2 * 0.3**2)) * np.outer((1 - y**2)**3, (1 - y**2)**3)
    Q = op["B"] @ np.kron(np.eye(3), G) @ op["B"].conj().T
    X = solve_continuous_lyapunov(op["L"], -Q)
    s = one_point(op, X)
    prod = -w @ (op["Up"] * s["uv"])                                  # -int U' <u v> dy
    diss = -sum(w @ np.real(np.diag(lap @ s["R"][i * n:(i + 1) * n, i * n:(i + 1) * n])) for i in range(3)) / Re
    inp = 0.5 * np.real(np.trace(np.diag(np.tile(w, 3)) @ op["C"] @ Q @ op["C"].conj().T))
    return (prod - diss + inp) / inp, prod, diss, inp


for flow in ("couette", "poiseuille"):
    Ns = (48, 64, 96, 128)
    out = [budget(N, flow) for N in Ns]
    r = [abs(o[0]) for o in out]
    report(f"B {flow}: production - dissipation + input -> 0 as the grid is refined",
           all(r[i + 1] < r[i] for i in range(3)) and r[-1] < 5e-5,
           "(residual / input at N = 48, 64, 96, 128: " + ", ".join(f"{v:.1e}" for v in r)
           + f"; at N = 128 production {out[-1][1]:.5f}, dissipation {out[-1][2]:.5f}, input {out[-1][3]:.5f})")

# ---------------------------------------------------------------- M (ensemble against the moment equation)
rng = np.random.default_rng(20261213)
op = build(16, 200.0, 1.0, 2.0, "couette")
X, Q = covariance(op)
m = op["L"].shape[0]
dt, members = 0.05, 4000
A = np.linalg.inv(np.eye(m) - dt * op["L"])                          # backward Euler step
F = op["B"] @ np.diag(np.tile(1.0 / np.sqrt(op["w"]), 3))
Xd = solve_discrete_lyapunov(A, A @ (dt * Q) @ A.conj().T)           # exact covariance of this discrete scheme
decay = -np.max(np.linalg.eigvals(op["L"]).real)
steps = int(12.0 / decay / dt)
q = np.zeros((m, members), complex)
for _ in range(steps):
    xi = (rng.standard_normal((F.shape[1], members)) + 1j * rng.standard_normal((F.shape[1], members))) / np.sqrt(2)
    q = A @ (q + np.sqrt(dt) * (F @ xi))
Xmc = q @ q.conj().T / members
Wd = np.diag(np.tile(op["w"], 3))
energy = lambda Xc: float(np.real(np.trace(Wd @ op["C"] @ Xc @ op["C"].conj().T)))
e_mc, e_d, e_c = energy(Xmc), energy(Xd), energy(X)
report("M ensemble energy = moment-equation energy", abs(e_mc / e_d - 1) < 0.05,
       f"(ensemble {e_mc:.4f}, moment equation of the same scheme {e_d:.4f}, ratio {e_mc/e_d:.3f}; {members} members, "
       f"{steps} steps; continuous-time value {e_c:.4f}, time-step bias {e_d/e_c-1:+.1%})")

# ---------------------------------------------------------------- S (streamwise-constant modes)
Res = np.array([250.0, 500.0, 1000.0, 2000.0])
for flow in ("couette", "poiseuille"):
    eu, evw = [], []
    for Re in Res:
        op = build(48, Re, 0.0, 2.0, flow)
        s = one_point(op, covariance(op)[0])
        eu.append(s["Euu"])
        evw.append(s["Evv"] + s["Eww"])
    eu, evw = np.array(eu), np.array(evw)
    # exact form at kx = 0 (Bamieh & Dahleh 2001): energy = f Re + g Re^3, and v, w carry only the Re part
    f, g = np.linalg.solve(np.array([[Res[0], Res[0]**3], [Res[-1], Res[-1]**3]]), eu[[0, -1]])
    miss = np.max(np.abs((f * Res[1:3] + g * Res[1:3]**3) / eu[1:3] - 1))
    lin = np.max(np.abs(evw / Res / (evw[0] / Res[0]) - 1))
    report(f"S {flow}: kx = 0, kz = 2: energy of v, w = c Re; energy of u = f Re + g Re^3", miss < 1e-6 and lin < 1e-6,
           f"(two-term form fixed at Re 250 and 2000 predicts Re 500 and 1000 to {miss:.1e}; v, w linear to {lin:.1e}; "
           f"uu/(vv+ww) = {eu[0]/evw[0]:.0f} at Re 250, {eu[-1]/evw[-1]:.0f} at Re 2000)")

print("ALL PASS" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
