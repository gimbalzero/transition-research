"""Result 90, after the decisive pass: the round jet's energy level and profiles, and the round wake, with
L = G W (G from the solution's own stress every iteration; sigma.similarity(closure="kl", kl["G"] = "self")).
Committed constants C 0.1374, C_D 0.8371, sigma_k 1; grids n 1001 / 2001.
A. Round jet: sqrt(k_max)/Uc, sqrt(k_axis)/Uc, P/eps against 0.30 and 0.74; nu_t, k and -uv profiles against
   Hussein, Capp & George 1994 LDA (data/round_jet_hcg1994), at the model's own S and at the measured S 0.094.
   Model -> data units: eta = S xi, k/Uc^2 = K, -uv/Uc^2 = N |f'|, nu_t/(Uc (x - x0)) = S N.
B. Round wake (expected to fail, D18): no input, and q imposed (disk / DNS, Result 74); target S 0.27-0.68.
    python3 -I validation/turbmom_r90_jets.py -> .log
"""
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402

C0, CD0, SK = 0.1374, 0.8371, 1.0
DOM = {"round_jet": 20.0, "round_wake": 8.0}
SIM = dict(iters=3000, inner=100, tol=1e-10)
NS = (1001, 2001)
Q_RW = {"none": None, "disk": 1.13 * np.sqrt(1.25), "dns": 0.60 * np.sqrt(1.25)}   # Result 74
S_PW = 0.0851                                   # plane wake S at the committed constants (G = 1; Result 74 log)
ETA = (0.0, 0.02, 0.04, 0.065, 0.08, 0.10, 0.125, 0.15, 0.2)


def run(job):
    kind, n, qn = job
    kl = dict(C=C0, CD=CD0, sk=SK, G="self")
    if Q_RW.get(qn) is not None:
        kl["q"] = Q_RW[qn]
    r = SG.similarity(kind, closure="kl", kl=kl, L=DOM[kind], n=n, **SIM)
    xi = r["xi"]; K, N, fp, Lw = r["K"], r["N"], r["fp"], r["W"]
    P = float(np.trapezoid(xi * N * fp**2, xi)); E = float(np.trapezoid(xi * CD0 * K**1.5 / Lw, xi))
    return job, dict(S=float(r["S"]), conv=bool(r["converged"]), G=r["G"], Gmin=r["G_last_min"], Gmax=r["G_last_max"],
                     qmax=float(np.sqrt(K.max())), qaxis=float(np.sqrt(K[0])), Peps=P / E,
                     xi=xi, K=K, N=N, uv=N * np.abs(fp), f=r["f"])


if __name__ == "__main__":
    lines = []

    def out(s=""):
        lines.append(s); print(s, flush=True)

    jobs = [("round_jet", n, "none") for n in NS] + [("round_wake", n, q) for q in Q_RW for n in NS]
    with Pool(4) as pool:
        R = dict(pool.map(run, jobs))
    d = np.genfromtxt(ROOT / "data/round_jet_hcg1994/profiles_lda.csv", delimiter=",", names=True)
    out("A. ROUND JET, L = G W, committed constants")
    for n in NS:
        o = R[("round_jet", n, "none")]
        out(f"  n {n}: S {o['S']:.5f} conv {o['conv']} G {o['G']:.4f} | sqrt(k_max)/Uc {o['qmax']:.4f} sqrt(k_axis)/Uc {o['qaxis']:.4f}"
            f" (measured axis 0.294, target 0.30) | P/eps {o['Peps']:.4f} (target 0.74)")
    a, b = R[("round_jet", 1001, "none")], R[("round_jet", 2001, "none")]
    out(f"  grid change: q {100 * (b['qmax'] / a['qmax'] - 1):+.2f}%, P/eps {100 * (b['Peps'] / a['Peps'] - 1):+.2f}%")
    out(f"  q error vs 0.30: {100 * (b['qmax'] / 0.30 - 1):+.1f}%; P/eps error vs 0.74: {100 * (b['Peps'] / 0.74 - 1):+.1f}%")
    out("  profiles at eta = r/(x - x0): " + " ".join(f"{e:6.3f}" for e in ETA))
    dk = [float(np.interp(e, d["eta"], d["k_Uc2"])) for e in ETA]
    duv = [float(np.interp(e, d["eta"], d["uv_Uc2"])) for e in ETA]
    dnu = [float(np.interp(e, d["eta"], d["nut_over_Uc_x"])) for e in ETA]
    out("  HCG k/Uc^2            " + " ".join(f"{v:6.4f}" for v in dk))
    out("  HCG -uv/Uc^2          " + " ".join(f"{v:6.4f}" for v in duv))
    out("  HCG nu_t/(Uc x)       " + " ".join("   nan" if not np.isfinite(v) else f"{v:6.4f}" for v in dnu))
    m = (d["eta"] >= 0.02) & (d["eta"] <= 0.10) & np.isfinite(d["nut_over_Uc_x"])
    out(f"  HCG mean nu_t/(Uc x) over eta 0.02-0.10: {np.mean(d['nut_over_Uc_x'][m]):.5f}; -uv peak {d['uv_Uc2'].max():.4f}"
        f" at eta {d['eta'][np.argmax(d['uv_Uc2'])]:.3f}")
    for n in NS:
        o = R[("round_jet", n, "none")]
        for tag, s in (("own S", o["S"]), ("S 0.094", 0.094)):
            eta = s * o["xi"]
            out(f"  model n {n} {tag:8s} k     " + " ".join(f"{float(np.interp(e, eta, o['K'])):6.4f}" for e in ETA))
            out(f"  model n {n} {tag:8s} -uv   " + " ".join(f"{float(np.interp(e, eta, o['uv'])):6.4f}" for e in ETA))
            nut = s * o["N"]
            out(f"  model n {n} {tag:8s} nu_t  " + " ".join(f"{float(np.interp(e, eta, nut)):6.4f}" for e in ETA))
            k = int(np.argmax(o["uv"]))
            out(f"  model n {n} {tag:8s} mean nu_t 0.02-0.10 {np.mean(np.interp(d['eta'][m], eta, nut)):.5f}"
                f" ({100 * (np.mean(np.interp(d['eta'][m], eta, nut)) / np.mean(d['nut_over_Uc_x'][m]) - 1):+.1f}%);"
                f" -uv peak {o['uv'][k]:.4f} ({100 * (o['uv'][k] / d['uv_Uc2'].max() - 1):+.1f}%) at eta {eta[k]:.3f};"
                f" nu_t/(sqrt(k) r_1/2) on axis {o['N'][0] / np.sqrt(o['K'][0]):.4f} (HCG 0.10)")
    out("")
    out(f"B. ROUND WAKE, L = G W (target S 0.27-0.68; round/plane wake 2.6-9.4, plane wake S {S_PW} at G = 1)")
    for q in Q_RW:
        a, b = R[("round_wake", 1001, q)], R[("round_wake", 2001, q)]
        ok = a["conv"] and b["conv"] and abs(b["S"] / a["S"] - 1) <= 0.02
        out(f"  input {q:5s}: S {a['S']:.4f} / {b['S']:.4f} ({100 * (b['S'] / a['S'] - 1):+.2f}%) conv {a['conv'] and b['conv']}"
            f" G {b['G']:.4f} (last {b['Gmin']:.4f}/{b['Gmax']:.4f}) q {b['qmax']:.3f} | round/plane {b['S'] / S_PW:.2f}"
            f" | in 0.27-0.68: {0.27 <= b['S'] <= 0.68 and ok}")
    Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
