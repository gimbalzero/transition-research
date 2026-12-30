"""Scores the carrying exam by ../exam_22.md, section 6.   python score.py CLOSURES.json VALUES.json HASH   |   python score.py test
CLOSURES: {"form": {"R0": {"V0": [E at t=.8, 1.2], "V1": [..]}, "R1": .., "R2": .., "R3": .., "R4": ..}, "pairs": {the same}, "ride": [..]}
  E: band energy 1.5 <= k <= 10 as round.cpp prints it (per component); ride: pairs, V0 start of R0, with a ride of V = 1.  rho and n are made here, by the page's formula.
VALUES: version 10's bed_D.py output; HASH: the one pushed before the values were opened.   Nothing here can be chosen after the values are open."""
import hashlib
import json
import math
import sys

SAME = '"In band energy at V = 1, in this box, at t = .8 and 1.2; carrying, the drain of the carriers, the form\'s fault without carriers and the box are not told apart, and errors may cancel."'


def closures(j):
    out = {}
    for c in ("form", "pairs"):
        q = {k: [b / a for a, b in zip(v["V0"], v["V1"])] for k, v in j[c].items()}
        n = [sum(abs(q[a][i] - q[b][i]) for a, b in (("R0", "R1"), ("R1", "R2"), ("R1", "R3"), ("R0", "R4"))) / q["R0"][i] for i in (0, 1)]
        parts = {f"|{a}-{b}|": [abs(q[a][i] - q[b][i]) for i in (0, 1)] for a, b in (("R1", "R2"), ("R1", "R3"))}
        out[c] = dict(rho=q["R0"], n=n, parts=parts, E0=[1.5 * x for x in j[c]["R0"]["V0"]], E1=[1.5 * x for x in j[c]["R0"]["V1"]])  # 1.5: round.cpp per component, the draws in all three
    out["rho_ride"] = [b / a for a, b in zip(j["pairs"]["R0"]["V0"], j["ride"])]
    return out


def hashed(o):                                    # as in bed_D.py
    flat = lambda x: [z for y in x for z in flat(y)] if isinstance(x, list) else [x]
    return hashlib.sha256("".join("%s:%s;" % (k, ",".join("%.5f" % z for z in flat(o[k]))) for k in sorted(o)).encode()).hexdigest()


def verdict(rho, n, draws, e, ride):
    d = [a / b - 1 for a, b in zip(rho, draws)]
    L = [2.6 * x + y for x, y in zip(e, n)]
    F = [4.0 * x + y for x, y in zip(e, n)]
    over, far = [abs(x) > y for x, y in zip(d, L)], [abs(x) > y for x, y in zip(d, F)]
    big = max((0, 1), key=lambda i: abs(d[i]) / L[i])
    if not all(math.isfinite(x) for x in (*rho, *n)) or max(n) > 0.02:
        w = "NO WORD"
    elif all(over) or any(far):
        w = "MISS"
    elif not any(over) and L[1] <= (ride - 1) / 2:
        w = "NONE SEEN"
    else:
        w = "NO WORD"
    return dict(w=w, d=d, L=L, F=F, side="+" if d[big] > 0 else "-", big=big, opposite=w == "MISS" and d[0] * d[1] < 0)


def exam(c, draws, e):
    ride = c["rho_ride"][1]
    assert all(math.isfinite(x) for x in (*draws, *e, *c["rho_ride"])), "draws or ride not finite: no scoring"
    f, p = (verdict(c[k]["rho"], c[k]["n"], draws, e, ride) for k in ("form", "pairs"))
    d, L, half = p["d"][1], p["L"][1], (ride - 1) / 2
    claimed = p["w"] == "MISS" and p["side"] == "+" and d > L and L <= half and c["pairs"]["rho"][1] - 1 >= half and half <= d <= ride - 1 + L
    apart = abs(f["d"][1] - d) > max(f["L"][1], L)
    pair = (f["w"], p["w"])
    if f["w"] == "NO WORD":
        row = "Can't tell for the form; pairs: " + p["w"]
    elif "NO WORD" in pair:
        row = "Form not seen to miss; pairs can't be told." if f["w"] == "NONE SEEN" else "The form misses; pairs can't be told."
    elif pair == ("NONE SEEN", "NONE SEEN"):
        row = "Both fine: nothing earned over pairs, a second time."
    elif pair == ("MISS", "MISS"):
        row = "Both fail" + (", and the same way" if f["side"] == p["side"] else ", on opposite sides")
    elif not apart:
        a, b = ("form", "pairs") if f["w"] == "MISS" else ("pairs", "form")
        row = f"{a} lies outside its limit and {b} inside, but they aren't told apart."
        claimed = False
    elif f["w"] == "MISS":
        row = "The form misses where pairs don't, under the carrying it was built for."
    elif claimed:
        row = "With carriers as strong as the small swirls, the form isn't seen to miss, and pairs miss by the size that carrying alone would cause."
    else:
        row = "Pairs miss, not by the amount lost to carrying."
    return f, p, row, claimed, apart


def show(c, draws, e, raw=None):
    f, p, row, claimed, apart = exam(c, draws, e)
    pc = lambda x: " ".join(f"{100 * a:+.2f}" for a in x)
    print("draws: rho - 1", pc([x - 1 for x in draws]), "| e", pc(e), "| per cent, t = .8 1.2")
    for k, v in (("form", f), ("pairs", p)):
        print(f"{k:6s} rho - 1 {pc([x - 1 for x in c[k]['rho']])} | d {pc(v['d'])} | L {pc(v['L'])} | F {pc(v['F'])} | {v['w']}{' ' + v['side'] if v['w'] == 'MISS' else ''}{' (opposite sides)' if v['opposite'] else ''}")
        if "parts" in c[k]:
            print("       beside: change of rho with the step", pc(c[k]["parts"]["|R1-R2|"]), "| with the largest size", pc(c[k]["parts"]["|R1-R3|"]))
        if raw:
            print("       raw miss of band energy: without carriers", pc([a / b - 1 for a, b in zip(c[k]["E0"], raw[0])]), "| with", pc([a / b - 1 for a, b in zip(c[k]["E1"], raw[1])]))
    print("FIRST SENTENCE:", row)
    print("SAID WITH IT:", SAME)
    print("n is no bound: its step part holds about 3/4 of the step error (seen without carriers), nothing beyond size 21; rho_ride and the raw misses have no measured resolution error (levels without carriers: .1 to .15%). The second coder's check wasn't passed at the page's setting; cause: resolution.")
    print("told apart at 1.2:", "not asked" if "NO WORD" in (f["w"], p["w"]) else apart, "| rho_ride - 1", pc([x - 1 for x in c["rho_ride"]]))
    if p["w"] == "MISS":
        print("pairs' miss the claimed one:", claimed, f"| rho_ride-1 {c['rho_ride'][1] - 1:+.4f}, rho_pairs-1 {c['pairs']['rho'][1] - 1:+.4f}, d_pairs {p['d'][1]:+.4f}, rho_draws-1 {draws[1] - 1:+.4f}: no evidence of the cause, doesn't separate drain from carrying")
    i = f["big"]
    if f["w"] == "MISS" and abs(f["d"][i]) - f["L"][i] < 0.01:
        print(f"form: over its limit by less than 1%, and its known fault may add something of that size (.6% through the drain, and an unknown part); |d| {abs(f['d'][i]):.4f}, L {f['L'][i]:.4f}; that doesn't explain all of |d|")
    for nm, v in (("no change", (1, 1)), ("hand-made drain", (1.02, 1.06))):
        inside = all(abs(a / b - 1) <= x for a, b, x in zip(v, draws, f["L"]))
        print(f"no closure at all, {nm}: {'inside' if inside else 'outside'} the form's L" + (": a NONE SEEN means little" if inside else ""))
    b = [2.6 * x for x in e]
    near = []
    for i in (0, 1):
        a, q = c["form"]["rho"][i], c["pairs"]["rho"][i]
        m, gap = (a + q) / 2, (b[i] + c["form"]["n"][i] + c["pairs"]["n"][i]) * draws[i]
        near.append("none" if a == q or abs(draws[i] - m) <= gap else ("form" if (draws[i] > m) == (a > q) else "pairs"))
    print("nearer:", near[0] if near[0] == near[1] else "none")


def test():
    n = [0.01, 0.01]
    mk = lambda f, p, r=(1.05, 1.12), nf=n, np=n: {"form": {"rho": f, "n": nf}, "pairs": {"rho": p, "n": np}, "rho_ride": r}
    e = [0.01, 0.01]
    cases = [("form right, pairs lose", mk((1.02, 1.05), (1.07, 1.16)), (1.02, 1.05), "With carriers"),
             ("both right", mk((1.02, 1.05), (1.03, 1.06)), (1.02, 1.05), "Both fine"),
             ("both too high", mk((1.12, 1.18), (1.11, 1.17)), (1.02, 1.05), "Both fail, and the same way"),
             ("opposite", mk((0.93, 0.92), (1.09, 1.16)), (1.02, 1.05), "Both fail, on opposite"),
             ("form alone misses", mk((0.93, 0.92), (1.02, 1.05)), (1.02, 1.05), "The form misses where"),
             ("edge, not told apart", mk((1.02, 1.0889), (1.061, 1.10)), (1.02, 1.052), "pairs lies outside"),
             ("pairs not converged", mk((1.02, 1.05), (1.07, 1.16), np=[0.01, 0.03]), (1.02, 1.05), "Form not seen to miss; pairs"),
             ("ride too small to see (judge's a)", mk((1.02, 1.02), (1.061, 1.061), (1.002, 1.005)), (1.02, 1.02), "Can't tell"),
             ("n not a number at .8", mk((1.5, 1.05), (1.07, 1.16), nf=[float("nan"), 0.01]), (1.02, 1.05), "Can't tell"),
             ("pairs miss downwards", mk((1.02, 1.05), (0.95, 0.96)), (1.02, 1.05), "Pairs miss, not")]
    bad = 0
    for nm, c, dr, want in cases:
        row = exam(c, dr, e)[2]
        bad += not row.startswith(want)
        print("ok " if row.startswith(want) else "BAD", nm, "->", row)
    run = lambda x: {"V0": [0.4, 0.2], "V1": [0.4 * x[0], 0.2 * x[1]]}
    j = {c: {k: run((1.05 + s, 1.10 + s)) for k, s in (("R0", 0), ("R1", 0.001), ("R2", 0.003), ("R3", 0.001), ("R4", -0.002))} for c in ("form", "pairs")}
    q = closures(j | {"ride": [0.42, 0.224]})
    ok = abs(q["form"]["n"][1] - 0.005 / 1.1) < 1e-12 and abs(q["rho_ride"][1] - 1.12) < 1e-12 and abs(q["form"]["E0"][0] - 0.6) < 1e-12
    bad += not ok
    print("ok " if ok else "BAD", "rho, n, ride and energies made from the runs")
    print("\nthe whole print-out, made-up values:")
    show(cases[0][1], cases[0][2], e)
    sys.exit(bad > 0)


if __name__ == "__main__":
    if sys.argv[1] == "test":
        test()
    c, v = (json.load(open(x)) for x in sys.argv[1:3])
    assert hashed(v) == sys.argv[3], "the values aren't those of the pushed hash"
    c = closures(c)
    at = [40, 60]
    assert len(v["t"]) == 61 and all(len(v[f"E_1.50_10.00_V{V}"]) == 61 for V in (0, 1)), "not the steps this script reads"
    assert [round(v["t"][i], 4) for i in at] == [0.8, 1.2] and v["times"] == [0.8, 1.2]
    show(c, v["rho_V1"], v["e_V1"], [[v[f"E_1.50_10.00_V{V}"][i] for i in at] for V in (0, 1)])
