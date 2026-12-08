"""Minimal-input model selection for the eddy length of equilibrium (parallel) wall flows.

Nested mixing-length models  l+ = kappa y+ D(y+) F(inputs),  D = 1 - exp(-y+/A):
  M0 {y+}             F = 1
  M1 {y+, eta}        F = (1 - eta)^b
  M2 {y+, tau}        F = tau^p
  M3 {y+, tau, r/R}   F = tau^p (r/R)^q
  M4 {y+, eta, tau}   F = tau^p (1 - eta)^b
Parameters (kappa, A and the exponents) are fitted by least squares on U+ of the training
flows and scored on the held-out flow: leave-one-geometry-out over channel, pipe, Couette,
open channel (Re_tau >= 500; Re_tau ~ 180 is reported separately as a low-Re extrapolation).

    python validation/turbmom_minimal_inputs.py -> .log, .json
"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.data import load_all
from turbmom import rans1d

MODELS = {
    "M0 {y+}": (["kappa", "A"], [0.41, 26]),
    "M1 {y+,eta}": (["kappa", "A", "b"], [0.41, 26, 0.5]),
    "M2 {y+,tau}": (["kappa", "A", "p"], [0.41, 26, 0.6]),
    "M3 {y+,tau,r/R}": (["kappa", "A", "p", "q"], [0.41, 26, 0.6, 0.3]),
    "M4 {y+,eta,tau}": (["kappa", "A", "p", "b"], [0.41, 26, 0.6, 0.1]),
}


def closure(name, x):
    v = dict(zip(MODELS[name][0], x))
    def f(yp, eta, S, ctx):
        F = np.ones_like(yp)
        tau = np.maximum(ctx["tau"], 0.0)
        if "p" in v: F = F * tau ** v["p"]
        if "b" in v: F = F * np.maximum(1 - eta, 1e-12) ** v["b"]
        if "q" in v and ctx["geometry"] == "pipe": F = F * (1 - eta) ** v["q"]
        l = v["kappa"] * yp * (1 - np.exp(-yp / max(v["A"], 1.0))) * F
        return l**2 * np.abs(S)
    return f


geom = lambda p: "channel" if p.geometry == "open_channel" else p.geometry


def errors(name, x, profs):
    c = closure(name, x)
    return [rans1d.compare(p, rans1d.solve(c, geom(p), p.Re_tau)) for p in profs]


def fit(name, train):
    names, x0 = MODELS[name]
    # q (curvature) is not identifiable without a pipe in the training set: fix it at 0 then,
    # so the held-out pipe score carries no prior knowledge of the pipe
    free = [i for i, k in enumerate(names) if not (k == "q" and not any(p.geometry == "pipe" for p in train))]
    def full(z):
        x = np.zeros(len(names)); x[free] = z
        return x
    loss = lambda z: np.mean([e["U_rms"] ** 2 for e in errors(name, full(z), train)])
    r = minimize(loss, np.array(x0)[free], method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-7, maxiter=3000))
    return full(r.x)


P = load_all()
HI = [p for p in P if p.Re_tau >= 500]
LO = [p for p in P if p.Re_tau < 500 and p.geometry != "pipe"]
G = ["channel", "pipe", "couette", "open_channel"]
out = {}; lines = ["held-out flow: mean U_rms / max |drag error| (fitted on the other three geometries)"]
lines.append(f"{'model':18s} " + " ".join(f"{g:>22s}" for g in G) + f" {'all, mean U_rms':>16s}")
for name in MODELS:
    row = []; res = {}; allrms = []
    for g in G:
        train = [p for p in HI if p.geometry != g]; test = [p for p in HI if p.geometry == g]
        x = fit(name, train)
        e = errors(name, x, test)
        rms = np.mean([v["U_rms"] for v in e]); dmax = max(abs(v["Cf_err"]) for v in e)
        res[g] = dict(params=list(x), U_rms=rms, drag_max=dmax); allrms.append(rms)
        row.append(f"{rms:9.2f} / {100*dmax:5.1f}%     ")
    out[name] = res
    lines.append(f"{name:18s} " + " ".join(row) + f" {np.mean(allrms):10.2f}")
    print(lines[-1], flush=True)
lines.append("fitted parameters per held-out geometry:")
for name, res in out.items():
    lines.append(f"  {name}: " + "; ".join(f"{g}: " + ",".join(f"{v:.3g}" for v in r['params']) for g, r in res.items()))
# all-data fit of the best models, scored at low Re
for name in ("M2 {y+,tau}", "M3 {y+,tau,r/R}"):
    x = fit(name, HI); e = errors(name, x, LO)
    lines.append(f"{name} fitted on all Re_tau>=500, at Re_tau~180: " +
                 ", ".join(f"{p.name} {100*v['Cf_err']:+.1f}%" for p, v in zip(LO, e)))
txt = "\n".join(lines); print(txt)
Path(__file__).with_suffix(".log").write_text(txt + "\n")
Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1))
