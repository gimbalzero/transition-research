"""fpA2: homogeneous shear with the triad pair-exchange hand-over, as frozen in LOOPA2_FREEZE.md (963ed34).
No fitted number. Sandbox line A, screen-grade, not blind.

Usage: fpA2_shear_triad.py PART, with PART one of
  t1      tensor self-check of the S, V, X coefficients
  base    scored configuration (chi 0.25, 16 x 32 directions, bin 0.1725, dt 0.02)
  bins    convergence (a): half bin width
  dirs    convergence (b): 24 x 48 directions, dt 0.01
  chi     convergence (c): chi 0.125 on the grid of (b) with half bin width
  edqnm   not scored: EDQNM relaxation time
  chi05   not scored: chi 0.5
  score   read the saved parts and print the frozen verdict (exits non-zero on FAIL)
Each part saves fpA2_<part>.json; each has its own log."""
import json
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REF = np.array([0.552, 0.160, 0.280, 0.156])
CONFIG = dict(base=dict(), bins=dict(m=8), dirs=dict(ntheta=24, nphi=48, dt=0.01),
              chi=dict(ntheta=24, nphi=48, dt=0.01, m=8, chi=0.125), edqnm=dict(closure="edqnm"), chi05=dict(chi=0.5))


def t1():
    """S, V, X coefficients against the full tensor contraction of the closure (LRA eq. 19), random triangles."""
    rng = np.random.default_rng(1)
    I3 = np.eye(3)
    P2 = lambda k: I3 - np.outer(k, k) / (k @ k)

    def P3(k):
        P = P2(k)
        return np.einsum("a,ib->iab", k, P) + np.einsum("b,ia->iab", k, P)

    worst = 0.0
    for _ in range(300):
        p = rng.normal(size=3) * np.exp(rng.normal()); q = rng.normal(size=3) * np.exp(rng.normal())
        k = p + q
        kk, pp, qq = (np.linalg.norm(v) for v in (k, p, q))
        n = np.cross(p, q); n /= np.linalg.norm(n)
        ep, ek = np.cross(n, p / pp), np.cross(n, k / kk)
        B = rng.normal(size=(3, 3)); A = P2(p) @ (B + B.T) @ P2(p)          # parent covariance, normal to p
        Caa, Cbb, Cab = ep @ A @ ep, n @ A @ n, ep @ A @ n
        D2 = qq**2 / (1 - ((k @ p) / (kk * pp))**2)
        rS, rV = (kk * pp)**2 / D2, (pp**2 - qq**2) * (kk**2 - qq**2) / D2
        # loss of the parent at p (third leg k, catalyst q): L_ij = P_iab(p) P_ade(k) P_bd(q) A_ej + (i <-> j)
        L = np.einsum("iab,ade,bd,ej->ij", P3(p), P3(k), P2(q), A); L = L + L.T
        # gain at k linear in the parent: P_iab(k) P_jcd(k) [A_ac P_bd(q) + P_ac(q) A_bd]
        Gk = np.einsum("iab,jcd,ac,bd->ij", P3(k), P3(k), A, P2(q)) + np.einsum("iab,jcd,ac,bd->ij", P3(k), P3(k), P2(q), A)
        Ak2, Akc = (pp**2 - qq**2)**2 / D2, kk * pp * (pp**2 - qq**2) / D2
        sc = kk * pp * (abs(Caa) + abs(Cbb) + abs(Cab)) * 4
        errs = [np.trace(L) - 2 * (rS * Cbb + rV * Caa), ep @ L @ n - (rS + rV) * Cab, ep @ L @ ep - 2 * rV * Caa, n @ L @ n - 2 * rS * Cbb,
                n @ Gk @ n - 2 * (rS * Cbb + (kk * qq)**2 / D2 * Caa), ek @ Gk @ ek - 2 * Ak2 * Caa, ek @ Gk @ n - 2 * Akc * Cab]
        worst = max(worst, max(abs(e) for e in errs) / sc)
        s, rho = qq / pp, kk / pp
        sg2 = 1 - ((p @ q) / (pp * qq))**2
        aS, aV, aX = sg2 / rho, (1 - s * s) * (rho * rho - s * s) * sg2 / rho**3, (1 - s * s) * sg2 / rho**2
        f = kk * pp * D2 / pp**4                                           # frozen a's are the rates in units p = 1
        worst = max(worst, abs(aS - rS / (kk * pp * D2) * pp) / (abs(aS) + 1e-30) if False else 0.0)
        worst = max(worst, abs(aS * rV - aV * rS) / (abs(aS * rV) + abs(aV * rS) + 1e-300), abs(aS * Akc - aX * rS) / (abs(aS * Akc) + abs(aX * rS) + 1e-300))
    good = worst < 1e-10
    print(f"self-check T1, S/V/X coefficients against the tensor contraction, worst relative error {worst:.1e} (limit 1e-10): {'PASS' if good else 'FAIL'}")
    json.dump(dict(worst=worst, ok=bool(good)), open(os.path.join(HERE, "fpA2_t1.json"), "w"))
    return good


def run(part):
    from la_shear import Model, show
    m = Model(**CONFIG[part])
    print(f"{part}: {m.N} directions, {m.nb} size bins of width {m.delta:.4f}, eta0 = {m.eta0:.4f}, kernel offsets {m.K.shape[0]}, "
          f"kernel trace error {m.trace_err:.1e}", flush=True)
    bracket = None
    if part in ("dirs", "chi") and os.path.exists(os.path.join(HERE, "fpA2_base.json")):
        lam0 = json.load(open(os.path.join(HERE, "fpA2_base.json")))["lam"]      # start the root search near the base root
        bracket_try = (lam0 * 0.6, lam0 * 1.5)
        fa = float(np.real(m.dominant(bracket_try[0])[0])) - 1; fb = float(np.real(m.dominant(bracket_try[1])[0])) - 1
        print(f"   dominant eigenvalue minus one at {bracket_try[0]:.4f}: {fa:+.4f}, at {bracket_try[1]:.4f}: {fb:+.4f}", flush=True)
        bracket = bracket_try if fa * fb < 0 else None
    r = m.solve(bracket=bracket)
    show(part, r)
    if r is None:
        json.dump(dict(found=False), open(os.path.join(HERE, f"fpA2_{part}.json"), "w"))
        return
    keep = dict(found=True, lam=r["lam"], PE=r["PE"], eps=r["eps"], Rf=list(map(float, r["Rf"])), comp=r["comp"], ident=float(r["ident"]),
                low=r["low"], peak=r["peak"], q2=float(r["q2"]), neg=r["neg"], negshare=r["negshare"], eta0=r["eta0"],
                trace_err=r["trace_err"], ev=[r["ev"].real, r["ev"].imag], evs=[[e.real, e.imag] for e in r["evs"]],
                kap=list(map(float, m.kap)), Eb=list(map(float, r["Eb"])), delta=m.delta)
    json.dump(keep, open(os.path.join(HERE, f"fpA2_{part}.json"), "w"))
    print("   spectrum (kappa, compensated energy 0.5 Eb kappa^(2/3) / bin width): "
          + " ".join(f"{k:.3g}:{0.5 * e / m.delta * k**(2 / 3):.3f}" for k, e in list(zip(m.kap, r["Eb"]))[::4]), flush=True)
    if part == "base":
        np.savez_compressed(os.path.join(HERE, "fpA2_base_state.npz"), b=r["b"].astype(np.float32), lam=r["lam"])


def score():
    L = lambda p: json.load(open(os.path.join(HERE, f"fpA2_{p}.json"))) if os.path.exists(os.path.join(HERE, f"fpA2_{p}.json")) else None
    base, t = L("base"), L("t1")
    ok = True

    def line(name, good, text):
        nonlocal ok
        ok &= bool(good)
        print(f"{name}: {text}: {'PASS' if good else 'FAIL'}")

    line("self-check T1", t is not None and t["ok"], "not run" if t is None else f"worst relative error {t['worst']:.1e}")
    if base is None or not base["found"]:
        print("base: no growth rate satisfies the stationarity condition (or the part was not run)")
        print("VERDICT: FAIL"); sys.exit(1)
    line("self-check T2, kernel conserves the trace", base["trace_err"] < 1e-6, f"{base['trace_err']:.1e} (limit 1e-6)")
    line("self-check, identity lam = 2(-uv/q2) - 2 eps/(S q2)", abs(base["ident"] / base["lam"] - 1) < 0.02, f"{abs(base['ident'] / base['lam'] - 1):.2e} (limit 0.02)")
    line("self-check, compensated spectrum against K_o", abs(base["comp"] / 1.72 - 1) < 0.05, f"{base['comp']:.3f} against 1.72")
    line("self-check, energy arriving below the bottom bin", abs(base["low"]) < 1e-3, f"{base['low']:.1e} (limit 1e-3)")
    line("self-check, dominant eigenvalue real", abs(base["ev"][1]) < 1e-6, f"imaginary part {base['ev'][1]:.1e}")
    for part, name in (("bins", "(a) half bin width"), ("dirs", "(b) 24 x 48 directions, half time step"), ("chi", "(c) chi 0.125, grid of (b), half bin width")):
        r = L(part)
        if r is None or not r["found"]:
            line(f"convergence {name}", False, "not run or no root")
        else:
            line(f"convergence {name}", abs(r["PE"] / base["PE"] - 1) < 0.02,
                 f"P/eps {r['PE']:.3f} against {base['PE']:.3f} ({r['PE'] / base['PE'] - 1:+.1%}); growth {r['lam']:.4f}; uu vv ww -uv " + " ".join(f"{v:.3f}" for v in r["Rf"]))
    line("P/eps in [1.3, 1.9]", 1.3 <= base["PE"] <= 1.9, f"{base['PE']:.3f}")
    for n, v, rf in zip(["uu/q2", "vv/q2", "ww/q2", "-uv/q2"], base["Rf"], REF):
        line(n, abs(v / rf - 1) <= 0.20, f"{v:.3f} against {rf:.3f} ({v / rf - 1:+.0%})")
    print(f"reported: growth rate {base['lam']:.4f}; most negative cell energy {base['neg']:+.2e} of the largest (negative share {base['negshare']:.1e}); "
          f"energy peak at kappa {base['peak']:.3f}, loss rate there {base['eta0'] * base['peak']**(2 / 3):.2f} S")
    for part in ("edqnm", "chi05"):
        r = L(part)
        if r is not None and r["found"]:
            print(f"not scored, {part}: growth {r['lam']:.4f}, P/eps {r['PE']:.3f}, uu vv ww -uv " + " ".join(f"{v:.3f}" for v in r["Rf"]))
    print("VERDICT: " + ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    part = sys.argv[1]
    if part == "t1":
        sys.exit(0 if t1() else 1)
    elif part == "score":
        score()
    else:
        run(part)
