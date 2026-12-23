"""W4 for all cards.  Writes out/w4.json.  Code A: laws.py at uniform y+.  Code B: the card's script on the whole station profile."""
import json

import numpy as np

from common import *  # noqa: F403

Re5, _, lmd = lm()
S5data = lambda z, col: np.interp(z, lmd[:, 1], lmd[:, col] if col == 3 else np.gradient(lmd[:, 2], lmd[:, 1]))
plates = {}
for tag in ("0670", "1000"):
    txt = (DATA / f"bl_dns/vel_{tag}_dns.prof").read_text()
    Re = float(txt.split("Re_{\\tau}")[1].split("=")[1].split()[0])
    d = np.loadtxt(DATA / f"bl_dns/vel_{tag}_dns.prof", comments="%")
    plates[round(Re)] = (Re, d[:, 1], d[:, 2], d[:, 12], d[:, 12] - d[:, 6])
res = {"data": {}, "cards": {}}
for k, (Re, y, U, S, tau) in plates.items():
    z = np.linspace(10, 40, 301)
    a = np.mean(np.log(np.interp(z, y, S) / S5data(z, 3)))
    b = np.mean(np.log(np.interp(z, y, np.gradient(U, y)) / S5data(z, 9)))
    res["data"][k] = dict(column=a, derivative_of_U=b, stress_max=float(tau.max()), stress_max_below_40=float(tau[y <= 40].max()))
    print("plate", k, res["data"][k])


def constant_of(card, handed):
    name, value, _ = laws.CONST[card]
    if name is None:
        return {}
    if handed:
        return {name: value}
    return {name: json.loads((HERE / "out" / f"lines_{card}.json").read_text())["constant"]["set_n16000"]}


for card in range(1, 9):
    mine = script(card)
    variants = {"set": ({}, False), "handed": ({}, True)}
    if card == 1:
        variants["set, plate upper limit H"] = (dict(plate_top=1.0), False)
    if card == 4:
        variants["set, internal grid doubled"] = (dict(n4=3000), False)
    if card == 6:
        variants["set, stress as given (not over its maximum)"] = (dict(over_max=False), False)
    for vname, (extra, handed) in variants.items():
        kw = constant_of(card, handed)
        p = laws.params(card, **kw, **extra)
        for k, (Re, y, U, S, tau) in plates.items():
            out = {}
            for npt in (301, 3001):
                z = np.linspace(10, 40, npt)
                Sm = laws.LAWS[card](z, np.interp(z, y, tau), Re, "plate", p, prof=(y, tau))
                S5 = laws.LAWS[card](z, 1 - z / Re5, Re5, "channel", p)
                model = np.mean(np.log(Sm / S5))
                data = np.mean(np.log(np.interp(z, y, S) / S5data(z, 3)))
                out[npt] = model - data
            miss = out[301]
            rec = dict(miss=miss, model=float(np.mean(np.log(Sm / S5))), grid=out[3001] - out[301],
                       miss_derivative_data=miss + res["data"][k]["column"] - res["data"][k]["derivative_of_U"],
                       state="dead" if abs(miss) > 0.051 else ("held" if abs(miss) < 0.017 else "undecided"))
            if vname in ("set", "handed"):
                kws = {("KAPPA" if n == "kappa" else n): v for n, v in kw.items()}
                law = mine.law("plate", **kws) if kws else mine.law("plate")
                Sp = law(y, tau, Re)
                law5 = mine.law("channel", **kws) if kws else mine.law("channel")
                gy = Re5 * np.expm1(6 * np.linspace(0, 1, 4000)) / np.expm1(6)
                S5s = law5(gy, 1 - gy / Re5, Re5)
                z = np.linspace(10, 40, 301)
                rec["script_miss"] = np.mean(np.log(np.interp(z, y, Sp) / np.interp(z, gy, S5s))) - np.mean(np.log(np.interp(z, y, S) / S5data(z, 3)))
            res["cards"].setdefault(str(card), {}).setdefault(vname, {})[str(k)] = rec
            print(card, vname, k, {a: (round(float(b), 5) if not isinstance(b, str) else b) for a, b in rec.items()}, flush=True)
(HERE / "out" / "w4.json").write_text(json.dumps(res, indent=1, default=float))
