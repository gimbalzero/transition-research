"""Builds the tables of the report from out/*.json -> out/tables.md"""
import json
from common import HERE, LINE_FLOWS

O = HERE / "out"
J = lambda n: json.loads((O / n).read_text())
cards = range(1, 9)


def cell(rec):
    s, lim = rec["state"], rec["limit_pct"]
    if s.startswith("dead, beyond"):
        return "**D** " + s.split("beyond ")[1].replace("-", "−").join(["beyond ", ""])
    e = rec["error_pct"]
    a, held, dead = abs(e), lim - 0.3, lim + 0.3
    num = f"{e:+.2f}".replace("-", "−")
    if s == "held":
        return f"H {num} ({held - a:.2f})"
    if s == "undecided":
        return f"U {num} ({a - held:.2f}/{dead - a:.2f})"
    return f"**D** {num} ({a - dead:.2f})"


def table(files, names):
    out = ["| line, condition | " + " | ".join(names) + " |", "|---" * (len(names) + 1) + "|"]
    for line, flow, nom, _ in LINE_FLOWS:
        out.append(f"| {line} {flow} {nom} | " + " | ".join(cell(J(f)["flows"][f"{flow} {nom}"]) for f in files) + " |")
    return "\n".join(out)


md = ["### A. W1, W2, W6 (friction error in %, margin in points)", "",
      table([f"lines_{c}.json" for c in cards], [f"card {c}" for c in cards]), "",
      "### A2. Cards 2 and 5 with the constant exactly as handed in (second reading)", "",
      table(["lines_2_handed.json", "lines_5_handed.json"], ["card 2, A 26.09", "card 5, A 29.106"]), ""]

w = J("w4.json")
shift = {"252": 0.00162, "359": 0.00149}       # data interpolated by a cubic spline in place of straight lines


def w4state(vals):
    a = [abs(v) for v in vals]
    if all(v < 0.017 for v in a):
        return f"H ({0.017 - max(a):.4f})"
    if all(v > 0.051 for v in a):
        return "**D**"
    if min(a) < 0.017:
        return "unconverged, not held"
    return f"U ({min(a) - 0.017:.4f}/{0.051 - max(a):.4f})"


md += ["### B. W4 (miss; margin to 0.017, or to 0.017/0.051)", "",
       "| card, plate | miss: data by straight lines | miss: data by cubic | card's script | data as dU/dy from U (straight lines) | state (margin) |", "|---|---|---|---|---|---|"]
for c in cards:
    for k in ("252", "359"):
        r = w["cards"][str(c)]["set"][k]
        lin, cub, scr = r["miss"], r["miss"] + shift[k], r["script_miss"]
        md.append(f"| {c}, {k} | {lin:+.4f} | {cub:+.4f} | {scr:+.4f} | {r['miss_derivative_data']:+.4f} | {w4state([lin, cub, scr])} |")
x = {c: J(f"extra_{c}.json") for c in cards}

md += ["", "### C. Step 3: pipe term switched off (off minus on)", "",
       "| card | pipe | ln S at y+5 | y+15 | y+40 | bulk velocity % |", "|---|---|---|---|---|---|"]
for c in cards:
    for n, r in x[c]["pipe_term"].items():
        d = r["dlnS_off_minus_on"]
        md.append(f"| {c} | {n} | {d['5']:+.4f} | {d['15']:+.4f} | {d['40']:+.4f} | {r['dUb_pct_off_minus_on']:+.3f} |")

md += ["", "### D. Step 7: mean ln(S/S at 5186), y+ 10-40", "", "| card | E1 | E2 | E3 |", "|---|---|---|---|"]
f = lambda v: f"{v:+.3f}" if isinstance(v, float) else "no root"
for c in cards:
    md.append(f"| {c} | " + " | ".join(f(x[c]["forced"][e]["law"]) for e in ("E1", "E2", "E3")) + " |")
md.append("| control | " + " | ".join(f(x[1]["forced"][e]["control"]) for e in ("E1", "E2", "E3")) + " |")

md += ["", "### E. Step 6: the author's number times 1.5 and divided by 1.5, constant set again (n = 4000, one code)", "",
       "Cells: H held, U undecided, D dead (+ friction too high, − too low), with the error in % where the solve was inside the bracket; NR = stopped by the guard.", ""]


def short(v):
    s = v["state"]
    if s.startswith("dead, beyond"):
        return "D" + ("+" if "+" in s else "−")
    if s.startswith("not run"):
        return "NR"
    if "root" in s:
        return "no root"
    return {"held": "H", "undecided": "U", "dead": "D"}[s] + f" {v['error_pct']:+.2f}"


keys = [f"{l} {fl} {n}" for l, fl, n, _ in LINE_FLOWS]
heads = [f"{c}: ×{m}" for c in cards for m in ("1.5", "1/1.5")]
md += ["Numbers moved: " + "; ".join(f"card {c}: {x[c]['moved']['number']}" for c in cards) + ".", "",
       "Constant after the move: " + "; ".join(
           f"card {c} " + " / ".join(("none" if v["constant"] is None else f"{v['constant']:.4g}") if not isinstance(v.get("constant"), str) else v["constant"]
                                     for k, v in x[c]["moved"].items() if k != "number") for c in cards) + ".", ""]
for group in ((1, 2, 3, 4), (5, 6, 7, 8)):
    md += ["| condition | " + " | ".join(f"{c}: ×1.5 | {c}: ÷1.5" for c in group) + " |", "|---" * 9 + "|"]
    for key in keys + ["W4 plate 252", "W4 plate 359"]:
        row = []
        for c in group:
            for m in ("x1.500", "x0.667"):
                v = x[c]["moved"][m].get(key)
                row.append("—" if v is None else (f"{v:+.3f}" if isinstance(v, float) else (short(v) if isinstance(v, dict) else "no root")))
        md.append(f"| {key} | " + " | ".join(row) + " |")
    md.append("")
(O / "tables.md").write_text("\n".join(md) + "\n")
