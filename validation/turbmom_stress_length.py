"""Stress-scaled mixing length:  l+ = kappa y+ tau^p (r/R)^q (1 - exp(-y+/A)),
r/R = 1 for planar flows, 1 - eta in the pipe.

Step 1: fit kappa, A, p on channel Re_tau 550-4179 only (q irrelevant).
Step 2: fit q on ONE pipe case (Re_tau 1132).
Step 3: freeze everything and score all profiles: channel (incl. Re_tau 180), Couette,
        open channel (free-slip surface, never used), pipe at all other Re.
Step 4: the same with rounded exponents p = 2/3, q = 1/3.

    python validation/turbmom_stress_length.py  -> .json, .log alongside
"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize, minimize_scalar
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.data import load_all
from turbmom import rans1d


def model(k, A, p, q=0.0):
    def f(yp, eta, S, ctx):
        t = np.maximum(ctx["tau"], 0.0) ** p
        if ctx["geometry"] == "pipe":
            t = t * (1.0 - eta) ** q
        l = k * yp * t * (1.0 - np.exp(-yp / A))
        return l**2 * np.abs(S)
    return f


def geom(p):                       # the open channel is solved as a channel half (tau = 1 - eta)
    return "channel" if p.geometry == "open_channel" else p.geometry


def score(f, profs):
    return {p.name: rans1d.compare(p, rans1d.solve(f, geom(p), p.Re_tau)) for p in profs}


P = load_all()
train = [p for p in P if p.geometry == "channel" and p.Re_tau > 500]
loss = lambda x: np.mean([v["U_rms"] ** 2 for v in score(model(*x), train).values()])
k, A, p = minimize(loss, [0.41, 26, 0.5], method="Nelder-Mead",
                   options=dict(xatol=1e-4, fatol=1e-7)).x
pipe1 = [q for q in P if q.name == "pipe1132"]
q = minimize_scalar(lambda q: score(model(k, A, p, q), pipe1)["pipe1132"]["U_rms"],
                    bounds=(0, 1.5), method="bounded").x
# rounded exponents: refit kappa, A on channel only with p = 2/3
k2, A2 = minimize(lambda x: loss([x[0], x[1], 2 / 3]), [k, A], method="Nelder-Mead").x

out = dict(fitted=dict(kappa=k, A=A, p=p, q=q), rounded=dict(kappa=k2, A=A2, p=2 / 3, q=1 / 3))
lines = [f"fitted : kappa={k:.4f} A+={A:.2f} p={p:.4f} (channel 550-4179)  q={q:.4f} (pipe1132)",
         f"rounded: kappa={k2:.4f} A+={A2:.2f} p=2/3 q=1/3"]
for tag, f in (("fitted", model(k, A, p, q)), ("rounded", model(k2, A2, 2 / 3, 1 / 3))):
    s = score(f, P); out[tag]["cases"] = s
    lines.append(f"== {tag}")
    for name, e in s.items():
        lines.append(f"  {name:17s} U_rms {e['U_rms']:5.2f}  U_max {e['U_max']:5.2f}  "
                     f"drag {100*e['Cf_err']:+6.1f}%")
txt = "\n".join(lines); print(txt)
Path(__file__).with_suffix(".log").write_text(txt + "\n")
Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1))
