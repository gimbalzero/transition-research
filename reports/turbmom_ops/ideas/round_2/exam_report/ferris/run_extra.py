"""usage: run_extra.py CARD  -> step 3 (pipe term), step 7 (thought experiments), step 6 (the author's number moved).  out/extra_CARD.json"""
import json
import sys

import numpy as np

from common import *  # noqa: F403

card = int(sys.argv[1])
out = {}
Re5, Ub5, lmd = lm()
kw = {}
name = laws.CONST[card][0]
if name:
    kw = {name: json.loads((HERE / "out" / f"lines_{card}.json").read_text())["constant"]["set_n16000"]}
p = laws.params(card, **kw)


def save():
    (HERE / "out" / f"extra_{card}.json").write_text(json.dumps(out, indent=1, default=float))


# step 3
out["pipe_term"] = {}
for nom in (181, 361, 550, 1000):
    R, _ = flow_data("pipe", nom)
    y, S, U, Ub = solve("pipe", R, shear_of(card, "pipe", p), 16000, pipe_term=laws.HAS_PIPE_TERM[card])
    y0, S0, U0, Ub0 = solve("pipe", R, shear_of(card, "pipe", dict(p, pipe=False)), 16000)
    at = {str(a): float(np.log(np.interp(a, y0, S0) / np.interp(a, y, S))) for a in (5, 15, 40)}
    out["pipe_term"][nom] = dict(dlnS_off_minus_on=at, dUb_pct_off_minus_on=100 * (Ub0 / Ub - 1))
    print(card, "pipe term", nom, out["pipe_term"][nom], flush=True)
save()

# step 7
z = np.linspace(10, 40, 301)
S5 = laws.LAWS[card](z, 1 - z / Re5, Re5, "channel", p)
C5 = control()(z, 1 - z / Re5, Re5)
out["forced"] = {}
for which in ("E1", "E2", "E3"):
    res = {}
    try:
        y, tau, S = forced(which, shear_of(card, "forced", p))
        res["law"] = float(np.mean(np.log(np.interp(z, y, S) / S5)))
    except laws.NoSolution as e:
        res["law"] = str(e)
    y, tau, S = forced(which, control())
    res["control"] = float(np.mean(np.log(np.interp(z, y, S) / C5)))
    out["forced"][which] = res
    print(card, which, res, flush=True)
save()

# step 6: (label, override for a factor f)
MOVE = {1: ("floor threshold / A", lambda f: dict(floor=f)), 2: ("linear coefficient 11.25", lambda f: dict(c1=11.25 * f)),
        3: ("power on the tension 1.278", lambda f: dict(power=1.278 * f)), 4: ("width L 25", lambda f: dict(L=25.0 * f)),
        5: ("upper band end 40", lambda f: dict(band=(10.0, 40.0 * f))), 6: ("holding height 40", lambda f: dict(hold=40.0 * f)),
        7: ("life T 100", lambda f: dict(T=100.0 * f)), 8: ("holding number / damping number", lambda f: dict(k=f))}
label, over = MOVE[card]
out["moved"] = {"number": label}
plates = {}
for tag in ("0670", "1000"):
    txt = (DATA / f"bl_dns/vel_{tag}_dns.prof").read_text()
    Re = float(txt.split("Re_{\\tau}")[1].split("=")[1].split()[0])
    d = np.loadtxt(DATA / f"bl_dns/vel_{tag}_dns.prof", comments="%")
    plates[round(Re)] = (Re, d[:, 1], d[:, 12], d[:, 12] - d[:, 6])
for f in (1.5, 1 / 1.5):
    rec = {}
    out["moved"][f"x{f:.3f}"] = rec
    ov = over(f)
    try:
        c = set_constant(card, 4000, **ov)
    except laws.NoSolution as e:
        rec["constant"] = str(e)
        save()
        continue
    if name and c is None:
        rec["constant"] = "no value inside the stated bracket gives zero error at 5186"
        print(card, f, rec, flush=True)
        save()
        continue
    q = laws.params(card, **ov, **({name: c} if name else {}))
    rec["constant"] = c
    for line, flow, nom, limit in LINE_FLOWS:
        Re_d, Re_b = flow_data(flow, nom)
        try:
            r = my_at_bulk(flow, Re_b, Re_d, limit, shear_of(card, flow, q), laws.HAS_PIPE_TERM[card] if flow == "pipe" else "")
            v = dict(state=band_state(limit, r))
            if r["state"] == "inside":
                v["error_pct"] = 100 * r["error"]
        except laws.NoSolution as e:
            v = dict(state=str(e))
        except Exception as e:
            v = dict(state=f"not run: {type(e).__name__}")
        rec[f"{line} {flow} {nom}"] = v
        print(card, f, flow, nom, v, flush=True)
    for k, (Re, y, S, tau) in plates.items():
        try:
            Sm = laws.LAWS[card](z, np.interp(z, y, tau), Re, "plate", q, prof=(y, tau))
            S5q = laws.LAWS[card](z, 1 - z / Re5, Re5, "channel", q)
            rec[f"W4 plate {k}"] = float(np.mean(np.log(Sm / S5q)) - np.mean(np.log(np.interp(z, y, S) / np.interp(z, lmd[:, 1], lmd[:, 3]))))
        except laws.NoSolution as e:
            rec[f"W4 plate {k}"] = str(e)
        print(card, f, "W4", k, rec[f"W4 plate {k}"], flush=True)
    save()
