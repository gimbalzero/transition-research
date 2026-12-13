"""fpA4: homogeneous shear with the triad hand-over and a self-consistent catalyst, as frozen in LOOPA4_FREEZE.md.
No fitted number. Sandbox line A, screen-grade, not blind.

Usage: fpA4_selfconsistent.py PART, PART one of
  t3     phi = 1 must reproduce the LOOPA2 base (P/eps 2.473, growth 0.1487) within 0.5%
  base   scored fixed point (16 x 32 directions, bin 0.1725, dt 0.02, chi 0.25), started from the LOOPA2 spectrum
  bins   convergence (a): half bin width, started from the converged phi of base
  dirs   convergence (b): 24 x 48 directions, dt 0.01, started from the converged phi of base
  score  read the saved parts and print the frozen verdict (exits non-zero on FAIL)"""
import json
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REF = np.array([0.552, 0.160, 0.280, 0.156])
CONFIG = dict(t3=dict(), base=dict(), bins=dict(m=8), dirs=dict(ntheta=24, nphi=48, dt=0.01, sparse=True))
TOL, MAXIT = 0.01, 12
J = lambda p: os.path.join(HERE, f"fpA4_{p}.json")


def say(*a):
    print(*a, flush=True)


def summary(r):
    return (f"growth {r['lam']:.4f}, P/eps {r['PE']:.3f}, S q2/eps {1 / r['eps']:.2f}, uu vv ww -uv " + " ".join(f"{v:.3f}" for v in r["Rf"])
            + f", peak kappa {r['peak']:.3f}, comp {r['comp']:.3f}, identity {r['ident']:.4f}, low {r['low']:.1e}, "
            f"eigenvalue {r['ev'].real:.5f}{r['ev'].imag:+.1e}i, min eta {r['etamin']:.3f}")


def run(part):
    from la_shear_sc import ModelSC
    m = ModelSC(**CONFIG[part])
    say(f"{part}: {m.N} directions, {m.nb} bins of width {m.delta:.4f}, {len(m.groups)} catalyst groups, "
        f"{sum(len(g[1]) for g in m.groups)} group offsets, eta (phi = 1) {m.eta_K:.4f}, group trace error {m.trace_err:.1e}")
    base2 = json.load(open(os.path.join(HERE, "fpA2_base.json")))
    if part == "t3":
        r = m.solve((0.10, 0.20), log=say)
        say("t3: " + summary(r))
        ok = abs(r["PE"] / 2.473 - 1) < 0.005 and abs(r["lam"] / 0.1487 - 1) < 0.005
        say(f"self-check T3 (phi = 1 reproduces LOOPA2 base within 0.5%): {'PASS' if ok else 'FAIL'}")
        json.dump(dict(ok=bool(ok), PE=r["PE"], lam=r["lam"], trace_err=m.trace_err), open(J("t3"), "w"))
        return
    if part == "base":
        kap0, phi0 = np.array(base2["kap"]), 0.5 * np.array(base2["Eb"]) / base2["delta"] * np.array(base2["kap"])**(2 / 3) / 1.72
        lam0 = base2["lam"]
    else:
        b = json.load(open(J("base")))
        kap0, phi0, lam0 = np.array(b["kap"]), np.array(b["phi"]), b["lam"]
    phi = np.interp(np.log(m.kap), np.log(kap0), phi0)
    hist, r, conv = [], None, False
    for it in range(1, MAXIT + 1):
        m.set_phi(phi)
        w = 0.2 if (it == 1 and part == "base") else 0.05                # bracket half-width (search only; widened if needed)
        r = m.solve((lam0 * (1 - w), lam0 * (1 + w)), log=say)
        if r is None:
            say(f"   iteration {it}: no growth rate satisfies stationarity"); break
        d = float(np.max(np.abs(r["phi_new"] - phi)))
        hist.append(d)
        say(f"   iteration {it}: max |phi_new - phi| {d:.4f}; " + summary(r))
        if d < TOL:
            conv = True; break
        phi = 0.5 * (phi + r["phi_new"]); lam0 = r["lam"]
    out = dict(converged=conv, hist=hist, found=r is not None)
    if r is not None:
        sel = m.phi > 0.01
        out.update(lam=r["lam"], PE=r["PE"], eps=r["eps"], Rf=list(map(float, r["Rf"])), comp=r["comp"], ident=float(r["ident"]),
                   low=r["low"], peak=r["peak"], ev=[r["ev"].real, r["ev"].imag], etamin_active=float(m.etab[sel].min()),
                   trace_err=m.trace_err, kap=list(map(float, m.kap)), phi=list(map(float, m.phi)), Eb=list(map(float, r["Eb"])),
                   delta=m.delta, neg=r["neg"])
        say(f"{part}: converged {conv}; " + summary(r))
        say("   phi (kappa:phi): " + " ".join(f"{k:.3g}:{p:.3f}" for k, p in list(zip(m.kap, m.phi))[::4]))
        if part == "base":
            np.savez_compressed(os.path.join(HERE, "fpA4_base_state.npz"), b=r["b"].astype(np.float32), lam=r["lam"],
                                etab=m.etab, lk=m.lk)
    json.dump(out, open(J(part), "w"))


def score():
    L = lambda p: json.load(open(J(p))) if os.path.exists(J(p)) else None
    ok = True

    def line(name, good, text):
        nonlocal ok
        ok &= bool(good)
        say(f"{name}: {text}: {'PASS' if good else 'FAIL'}")

    t3, base = L("t3"), L("base")
    line("self-check T3, phi = 1 reproduces LOOPA2", t3 is not None and t3["ok"], "not run" if t3 is None else f"P/eps {t3['PE']:.4f}, growth {t3['lam']:.4f}")
    if base is None or not base["found"] or not base["converged"]:
        line("fixed point", False, "no self-consistent state found" if base else "not run")
        say("VERDICT: FAIL"); sys.exit(1)
    line("fixed point", True, f"converged in {len(base['hist'])} iterations, last change {base['hist'][-1]:.4f}")
    line("self-check, group kernels conserve the trace", base["trace_err"] < 1e-6, f"{base['trace_err']:.1e}")
    line("self-check, eta > 0 where phi > 0.01", base["etamin_active"] > 0, f"min {base['etamin_active']:.4f}")
    line("self-check, identity", abs(base["ident"] / base["lam"] - 1) < 0.02, f"{abs(base['ident'] / base['lam'] - 1):.2e} (limit 0.02)")
    line("self-check, compensated spectrum against K_o", abs(base["comp"] / 1.72 - 1) < 0.05, f"{base['comp']:.3f} against 1.72")
    line("self-check, energy below the bottom bin", abs(base["low"]) < 1e-3, f"{base['low']:.1e}")
    line("self-check, dominant eigenvalue real", abs(base["ev"][1]) < 1e-6, f"imaginary part {base['ev'][1]:.1e}")
    for part, name in (("bins", "(a) half bin width"), ("dirs", "(b) 24 x 48 directions, dt 0.01")):
        r = L(part)
        if r is None or not r["found"] or not r["converged"]:
            line(f"convergence {name}", False, "not run, no root or not converged")
        else:
            line(f"convergence {name}", abs(r["PE"] / base["PE"] - 1) < 0.02,
                 f"P/eps {r['PE']:.3f} against {base['PE']:.3f} ({r['PE'] / base['PE'] - 1:+.1%}); growth {r['lam']:.4f}; uu vv ww -uv " + " ".join(f"{v:.3f}" for v in r["Rf"]))
    line("P/eps in [1.3, 1.9]", 1.3 <= base["PE"] <= 1.9, f"{base['PE']:.3f}")
    for n, v, rf in zip(["uu/q2", "vv/q2", "ww/q2", "-uv/q2"], base["Rf"], REF):
        line(n, abs(v / rf - 1) <= 0.20, f"{v:.3f} against {rf:.3f} ({v / rf - 1:+.0%})")
    say(f"reported: growth {base['lam']:.4f}, S q2/eps {1 / base['eps']:.2f} (LOOPA2 19.5; seen targets about 9.2 and 11.4), "
        f"energy peak at kappa {base['peak']:.3f}")
    say("VERDICT: " + ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    p = sys.argv[1]
    score() if p == "score" else run(p)
