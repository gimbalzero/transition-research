"""Render reports/turbmom_ops/blame.json (failure-cause table) to blame.md.

  python tools/blame.py --write   # regenerate blame.md
  python tools/blame.py --check   # exit 1 if blame.md is stale or evidence paths are missing
  python tools/blame.py --open    # list hypothesis/unknown causes (planner input)
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "reports/turbmom_ops/blame.json")
OUT = os.path.join(ROOT, "reports/turbmom_ops/blame.md")
KINDS = ("measured", "hypothesis", "unknown")


def load():
    with open(SRC) as f:
        return json.load(f)


def problems(d):
    out = []
    for g in d["groups"]:
        for c in g["causes"]:
            if c["kind"] not in KINDS:
                out.append(f"{g['group']}: bad kind {c['kind']}")
            if c["kind"] == "measured" and not c["evidence"]:
                out.append(f"{g['group']}: 'measured' cause {c['assumption']} has no evidence")
            for e in c["evidence"]:
                p = e.split(" (")[0]
                if not os.path.exists(os.path.join(ROOT, p)):
                    out.append(f"{g['group']}: missing evidence {p}")
    return out


def render(d):
    L = ["# Failure-cause table (generated from blame.json; do not edit by hand)", "",
         d["note"], ""]
    n = {k: 0 for k in KINDS}
    for g in d["groups"]:
        for c in g["causes"]:
            n[c["kind"]] += 1
    L.append(f"Causes: {n['measured']} measured, {n['hypothesis']} hypothesis, {n['unknown']} unknown.")
    L.append("")
    for g in d["groups"]:
        L += [f"## {g['group']} ({g['family']})", "", f"Rows failed: {g['rows_failed']}", "",
              "| Assumption | Kind | Closure | Size | Evidence |", "|---|---|---|---|---|"]
        for c in g["causes"]:
            ev = "<br>".join(c["evidence"]) or "none"
            L.append(f"| {c['assumption']} | {c['kind']} | {c['closure']} | {c['size'] or '?'} | {ev} |")
        L.append("")
    return "\n".join(L)


def main(argv):
    d = load()
    if "--open" in argv:
        for g in d["groups"]:
            for c in g["causes"]:
                if c["kind"] != "measured":
                    print(f"[{c['kind']}] {g['group']} :: {c['assumption']} :: {c['size']}")
        return 0
    text = render(d)
    if "--write" in argv:
        with open(OUT, "w") as f:
            f.write(text)
        return 0
    bad = problems(d)
    cur = open(OUT).read() if os.path.exists(OUT) else ""
    if cur != text:
        bad.append("blame.md is stale: run python tools/blame.py --write")
    for b in bad:
        print(b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
