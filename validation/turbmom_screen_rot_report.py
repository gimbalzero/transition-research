"""Tables of screen S-ROT runs 2 and 1, printed from the solved values (turbmom_screen_rot.py calls it)."""
import json
import re

import numpy as np

import turbmom_screen_rot as s

RO_DNS = (0.9, 1.2, 1.5)
RO_R = (0.15, 0.45, 0.65)


def dns_u(reb, ro, wall):
    t = s.channel_table()[reb]
    row = t[t[:, 0] == ro][0]
    return float(row[2 if wall == "u" else 3]) / reb


def lookup(done, **job):
    return done.get(s.key(job), {})


def starts(done, variant, flow, p):
    """(value or None, text of the status) of one case from its two starts."""
    a, b = (lookup(done, kind="ladder", variant=variant, flow=flow, p=p, factor=f) for f in (1, 10))
    if a.get("converged") and b.get("converged"):
        if s.moved(a["value"], b["value"]) <= 1e-3:
            return a["value"], "ok %d" % max(a["n"], b["n"])
        return None, "TWO STATES %s | %s" % (a["value"], b["value"])
    why = [r.get("capped") or r.get("error") or ("converged" if r.get("converged") else "no grid pair")
           for r in (a, b)]
    return None, "unconverged (start 1: %s; start 10: %s)" % tuple(why)


def second_diff(done, variant, flow, p, value):
    r = lookup(done, kind="second", variant=variant, flow=flow, p=p)
    b = r.get("800")
    if b is None or value is None:
        return None
    return max(abs(value[k] / b[k] - 1) for k in b)


def pct(x):
    return "-" if x is None else "%+.1f" % (100 * x)


def run2(done):
    print("=" * 110)
    print("RUN 2. Channel Re_b 20000. u = u_tau/U_b. E = (u(Ro)/u(0))model / (u(Ro)/u(0))DNS - 1 [%]; raw = u/u_DNS - 1")
    print("second = largest relative difference from the second code on 800 cells; kw = largest k/(omega nu)")
    print("%-10s %-5s %9s %9s %8s %8s %8s %8s %8s %8s  %s" % ("variant", "Ro", "u_unst", "u_stab", "E_unst", "E_stab",
                                                            "raw_u", "raw_s", "second", "kw", "status"))
    table = {}
    for v in s.VARIANTS:
        base, _ = starts(done, v, "rotating_channel", dict(Re_b=20000, Ro=0.0))
        for ro in s.CH_RO:
            p = dict(Re_b=20000, Ro=ro)
            val, status = starts(done, v, "rotating_channel", p)
            row = dict(E_u=None, E_s=None, raw_u=None, raw_s=None)
            if val:
                for w in ("u", "s"):
                    row["raw_" + w] = val[w] / dns_u(20000, ro, w) - 1
                    if base and ro:
                        row["E_" + w] = (val[w] / base[w]) / (dns_u(20000, ro, w) / dns_u(20000, 0, w)) - 1
            table[v, ro] = row
            d = second_diff(done, v, "rotating_channel", p, val)
            print("%-10s %-5g %9s %9s %8s %8s %8s %8s %8s %8s  %s"
                  % (v, ro, "-" if not val else "%.6f" % val["u"], "-" if not val else "%.6f" % val["s"],
                     pct(row["E_u"]), pct(row["E_s"]), pct(row["raw_u"]), pct(row["raw_s"]),
                     "-" if d is None else "%.1e" % d, "-" if not val else "%.3g" % val["kw"], status))
    pipe = s.pipe_dns()
    print("\nPipe Re_b 44001. N = 0 is a benchmark row and is not solved: the reading relative to N = 0 is NOT RUN.")
    print("raw = lambda/lambda_DNS - 1 [%] is beside the plan, not the predicted reading.")
    print("%-10s %-4s %10s %8s %8s %8s  %s" % ("variant", "N", "lambda", "raw", "second", "kw", "status"))
    for v in s.VARIANTS:
        for n in s.PIPE_N:
            p = dict(Re_b=s.PIPE_REB, N=n)
            val, status = starts(done, v, "rotating_pipe", p)
            d = second_diff(done, v, "rotating_pipe", p, val)
            print("%-10s %-4g %10s %8s %8s %8s  %s"
                  % (v, n, "-" if not val else "%.6f" % val["lam"],
                     pct(None if not val else val["lam"] / pipe[n]["lam_dns"] - 1),
                     "-" if d is None else "%.1e" % d, "-" if not val else "%.3g" % val["kw"], status))
    predictions(table)


def predictions(table):
    """The plan's section 5: each rival's column of the design's table is met or not as a whole. Ro 0.9, unstable."""
    E = {v: table[v, 0.9]["E_u"] for v in s.VARIANTS}
    print("\nPredictions (unstable wall, Ro 0.9, E in points). published E = %s (design: -35 +- 5)" % pct(E["published"]))
    if any(x is None for x in E.values()):
        print("  not all variants have a value: " + ", ".join(k for k, x in E.items() if x is None))
        return
    e = {k: 100 * x for k, x in E.items()}
    d = {k: e[k] - e["published"] for k in e}
    print("  shifts from published: " + "  ".join("%s %+.1f" % (k, d[k]) for k in s.VARIANTS if k != "published"))
    small = lambda k: abs(d[k]) <= 5                                            # noqa: E731
    shifts = lambda k: abs(d[k]) > 5                                            # noqa: E731
    most = lambda k: d["P-SSG"] != 0 and d[k] / d["P-SSG"] > 0.5                # noqa: E731
    cols = {
        "H": [("P-SSG -35 or lower", e["P-SSG"] <= -35), ("P-LRR above -30", e["P-LRR"] > -30),
              ("RAP-SSG as P-SSG", abs(d["RAP-SSG"] - d["P-SSG"]) <= 5), ("SLOW-SSG no change", small("SLOW-SSG")),
              ("SCALE within 5", small("SCALE-eps"))],
        "B": [("P-SSG -5 to +25", -5 <= e["P-SSG"] <= 25), ("P-LRR -45 to -35", -45 <= e["P-LRR"] <= -35),
              ("RAP-SSG most of P-SSG shift", most("RAP-SSG")), ("SLOW-SSG small", small("SLOW-SSG")),
              ("SCALE within 5", small("SCALE-eps"))],
        "S": [("P-SSG shifts", shifts("P-SSG")), ("P-LRR shifts", shifts("P-LRR")), ("RAP-SSG small", small("RAP-SSG")),
              ("SLOW-SSG most of the shift", most("SLOW-SSG")), ("SCALE within 5", small("SCALE-eps"))],
        "W": [("P-SSG small", small("P-SSG")), ("P-LRR small", small("P-LRR")), ("RAP-SSG small", small("RAP-SSG")),
              ("SLOW-SSG small", small("SLOW-SSG")), ("SCALE above 15", abs(d["SCALE-eps"]) > 15)],
    }
    for name, tests in cols.items():
        print("  %s: %-7s %s" % (name, "MET" if all(t for _, t in tests) else "not met",
                               "; ".join("%s %s" % (n, "yes" if t else "no") for n, t in tests)))


def curve(done, reb, direction, n, wall):
    pts = lookup(done, kind="sweep", reb=reb, direction=direction, n=n).get("points", {})
    xy = sorted((float(k), v[wall]) for k, v in pts.items() if v)
    return np.array(xy)


def crossings(xy, target):
    out = []
    for (x0, y0), (x1, y1) in zip(xy[:-1], xy[1:]):
        if y1 < y0 and y1 <= target <= y0:                  # falling branch only
            out.append(x0 + (x1 - x0) * (y0 - target) / (y0 - y1))
    return out


def kappa(xy, reb, ro, wall, referenced):
    target = dns_u(reb, ro, wall)
    if referenced:
        base = xy[xy[:, 0] == 0]
        if not len(base):
            return None, "-"
        target = target / dns_u(reb, 0, wall) * base[0, 1]
    c = crossings(xy, target)
    if not c:
        return None, "above %.2f" % xy[-1, 0] if xy[:, 1].min() > target else "no falling crossing"
    k = min(c) / ro
    return k, "%.3f" % k + (" (%d crossings)" % len(c) if len(c) > 1 else "")


def run1(done):
    print("\n" + "=" * 110)
    print("RUN 1. Published column. kappa = Ro_model/Ro_DNS where the model's wall u_tau/U_b equals Table I's (up sweep, "
          "800 cells)")
    for reb in s.SWEEP_REB:
        print("\nRe_b %d   solved points per sweep: " % reb + ", ".join(
            "%s %d %d/%d" % (d, n, len(curve(done, reb, d, n, "u")), len(s.SWEEP_RO) - (reb == 10000))
            for d in ("up", "down") for n in (400, 800)))
        print("  %-6s %9s %9s %9s %9s   (model u, s; up and down, 800 cells)" % ("Ro", "u_up", "s_up", "u_dn", "s_dn"))
        maps = {(d, w): dict(curve(done, reb, d, 800, w).tolist()) for d in ("up", "down") for w in ("u", "s")}
        g4 = {(d, w): dict(curve(done, reb, d, 400, w).tolist()) for d in ("up", "down") for w in ("u", "s")}
        for ro in s.SWEEP_RO:
            vals = [maps[d, w].get(ro) for d in ("up", "down") for w in ("u", "s")]
            print("  %-6g " % ro + " ".join("%9s" % ("-" if x is None else "%.6f" % x) for x in vals))
        dud, dg = [], []
        for w in ("u", "s"):
            for ro in maps["up", w]:
                if ro in maps["down", w]:
                    dud.append((abs(maps["up", w][ro] / maps["down", w][ro] - 1), ro, w))
            for d in ("up", "down"):
                dg += [(abs(g4[d, w][ro] / maps[d, w][ro] - 1), ro, w) for ro in maps[d, w] if ro in g4[d, w]]
        print("  largest up/down difference %.2e (Ro %g, %s); largest 400/800 difference %.2e (Ro %g, %s)"
              % (max(dud) + max(dg)))
        print("  up/down differ by more than 0.1%% at Ro: %s" % (sorted({ro for x, ro, _ in dud if x > 1e-3}) or "none"))
        for ro in (s.SWEEP_RO[1] if reb == 10000 else 0.0, 1.5):
            val, status = starts(done, "published", "rotating_channel", dict(Re_b=reb, Ro=ro))
            print("  two starts at Ro %g: %s %s; up sweep u %s" % (ro, status, "" if not val else
                  "u %.6f s %.6f" % (val["u"], val["s"]), "%.6f" % maps["up", "u"].get(ro, float("nan"))))
        for ref in (False, True):
            if ref and reb == 10000:
                continue
            print("  kappa%s" % (" with both sides over their own Ro = 0" if ref else " (raw, as written)"))
            print("    %-8s %-24s %-24s %9s" % ("Ro_DNS", "unstable", "stable", "u - s"))
            for ro in RO_R + RO_DNS:
                t = s.channel_table()[reb]
                if ro not in t[:, 0]:
                    continue
                a, ta = kappa(curve(done, reb, "up", 800, "u"), reb, ro, "u", ref)
                b, tb = kappa(curve(done, reb, "up", 800, "s"), reb, ro, "s", ref)
                print("    %-8g %-24s %-24s %9s" % (ro, ta, tb, "-" if a is None or b is None else "%+.3f" % (a - b)))


def ebrsm(done):
    print("\n" + "=" * 110)
    print("EB-RSM baseline (unchanged), channel Re_b 20000. Ro 0.45, 0.9 from the committed screen S-RSM log, 0, 1.2 solved.")
    log = (s.ROOT / "validation" / "turbmom_b1d_rsm_screen_rotch.log").read_text()
    vals = {}
    for ro in (0.45, 0.9):
        for wall in ("unstable", "stable"):
            x = re.search(r"^Ro %g +%s +(\S+) +\S+ +\S+ +(\S+)" % (ro, wall), log, re.M)
            vals.setdefault(ro, {})[wall[0]] = (float(np.sqrt(float(x.group(1)))), x.group(2))
    for ro in (0.0, 1.2):
        r = lookup(done, kind="ebrsm", ro=ro)
        for w in ("u", "s"):
            vals.setdefault(ro, {})[w] = (None if not r.get("value") else r["value"][w], r.get("status") or r.get("error")
                                          or r.get("capped"))
    base = vals[0.0]
    print("%-5s %9s %9s %8s %8s %8s %8s  %s" % ("Ro", "u_unst", "u_stab", "E_unst", "E_stab", "raw_u", "raw_s", "status"))
    for ro in s.CH_RO:
        out, E, raw = [], [], []
        for w in ("u", "s"):
            x = vals[ro][w][0]
            out.append("-" if x is None else "%.6f" % x)
            raw.append(None if x is None else x / dns_u(20000, ro, w) - 1)
            E.append(None if x is None or ro == 0 or base[w][0] is None else
                     (x / base[w][0]) / (dns_u(20000, ro, w) / dns_u(20000, 0, w)) - 1)
        print("%-5g %9s %9s %8s %8s %8s %8s  %s" % (ro, out[0], out[1], pct(E[0]), pct(E[1]), pct(raw[0]), pct(raw[1]),
                                                   vals[ro]["u"][1]))
    pipe = (s.ROOT / "validation" / "turbmom_b1d_rsm_screen_pipe.log").read_text()
    print("pipe: committed screen S-RSM, lambda relative to N = 0, error with the file's own N = 0: " + "; ".join(
        " ".join(x.split()) for x in re.findall(r"^  (N [\d.]+ +error +\S+)", pipe, re.M)[1:3]))


def report():
    done = s.results()
    run2(done)
    run1(done)
    ebrsm(done)
    bad = {k: v for k, v in done.items() if v.get("error") or v.get("capped")}
    print("\njobs %d; with an error or the 20 min cap: %d" % (len(done), len(bad)))
    for k, v in sorted(bad.items()):
        print("  %s  %s" % (json.loads(k), v.get("error") or v.get("capped")))
