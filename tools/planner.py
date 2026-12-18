"""Rank candidate turbmom work items by expected progress-bar gain per hour.

    python tools/planner.py            # print the ranked plan
    python tools/planner.py --write    # rewrite reports/turbmom_ops/planner.md
    python tools/planner.py --check    # exit 1 if planner.md is stale or planner_items.json is invalid

Items live in reports/turbmom_ops/planner_items.json (hand-maintained). The bar is tools/progress.py:

    progress = (1/F) * sum_f passed_f / n_f       (best single verified rule)

so a benchmark row in family f weighs 1/(F n_f). For each open or running item i and each family f:

    direct_i[f] = share of family f the item's `blocks` could turn to passing (named row groups count only their
                  rows the best rule fails now, where the log says which; or a stated `fraction` for a family whose
                  rows are not frozen yet)
    g_i[f]      = p_i * min(headroom_f, max(direct_i[f], sum over open dependents j of g_j[f]))
    gain_i      = sum_f g_i[f] / F                       (expected bar gain, as a fraction of the bar)

Every item inherits the gain of the items that depend on it, discounted by its own p (capability and data items,
assumption tests that a law needs). Dependents are summed per family and capped at the family headroom: right for
items aimed at different rows (the separated-flow cases), an overstatement for competing items aimed at the same
rows. headroom_f = 1 - current family score. The queue ranks items
whose dependencies are all done by gain / cost_hours. Items waiting on an unfinished dependency are listed
separately. The approximation is that an item's rows are added to the current best rule's passes. A new rule that
breaks other rows would gain less. p and cost are hand estimates, so the ranking is a prompt for judgement, not a
result. Standard library only.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import progress  # noqa: E402

ITEMS = ROOT / "reports/turbmom_ops/planner_items.json"
OUT = ROOT / "reports/turbmom_ops/planner.md"
KINDS = ("law", "assumption-test", "capability", "data", "benchmark")
STATUSES = ("open", "running", "done", "dropped")
LIVE = ("open", "running")


class PlanError(Exception):
    pass


# ------------------------------------------------------------------------------------------------------- bar state
def family_state(spec=None, best=None):
    """{key: dict(name, n, passed, groups={group: (count, passed or None)})} for the best non-reference rule."""
    audited = False
    if spec is None and best is None:    # R113: the current reading, once in force, is the bar (family counts only)
        spec = json.loads(progress.SPEC.read_text())
        c = progress.current(spec, progress.VERIFY.read_text())
        if c is not None:
            refs = set(spec.get("current_references", ()))
            name, v = max(((k, v) for k, v in c["scores"].items() if k not in refs), key=lambda kv: kv[1]["new_total"])
            state = {f["key"]: dict(name=f["name"], n=sum(f["rows"].values()), passed=v["new"][f["key"]],
                                    groups={g: (cap, None) for g, cap in f["rows"].items()}) for f in spec["families"]}
            return dict(spec=spec, best=name, best_total=v["new_total"], fam=state, audited=False,
                        current=c.get("label") or spec["current_label"],
                        current_version=c.get("version") or spec["version"])
        spec = None
    if spec is None or best is None:
        spec, res = progress.compute()
        a = progress.audited(spec, progress.VERIFY.read_text())
        if a is not None:                # R109: the planner follows the audited reading once it is in force
            res, audited = progress.audited_view(spec, res, a), True
        best = max((r for r in res if not r["rule"].get("reference")), key=lambda r: r["total"])
    per_group = None
    if best["rule"].get("format") != "rows":  # grouped table: per-group passes are known
        per_group = progress.read_table(best["rule"]["log"], best["rule"]["column"])
    state = {}
    for f, p, n in best["fam"]:
        groups = {}
        for g, cap in f["rows"].items():
            got = None
            if per_group is not None:
                v, star = per_group.get(g, (0, False))
                got = 0 if (star and cap == 1) else min(v, cap)
            groups[g] = (cap, got)
        state[f["key"]] = dict(name=f["name"], n=n, passed=p, groups=groups)
    return dict(spec=spec, best=best["rule"]["label"], best_total=best["total"], fam=state, audited=audited)


# --------------------------------------------------------------------------------------------------------- validate
def validate(items, fam, root=ROOT):
    errs = []
    ids = [it.get("id") for it in items]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        errs.append(f"duplicate ids {sorted(dup)}")
    known = set(ids)
    req = ("id", "title", "kind", "families", "blocks", "p_success", "p_basis", "cost_hours", "depends_on", "status",
           "evidence")
    for it in items:
        w = it.get("id", "?")
        miss = [k for k in req if k not in it]
        if miss:
            errs.append(f"{w}: missing {miss}")
            continue
        if it["kind"] not in KINDS:
            errs.append(f"{w}: kind {it['kind']!r} not in {KINDS}")
        if it["status"] not in STATUSES:
            errs.append(f"{w}: status {it['status']!r} not in {STATUSES}")
        p = it["p_success"]
        if not isinstance(p, (int, float)) or not 0 <= p <= 1:
            errs.append(f"{w}: p_success must be in [0, 1]")
        if not it["p_basis"].strip():
            errs.append(f"{w}: p_basis must give a one-line basis")
        c = it["cost_hours"]
        if not isinstance(c, (int, float)) or c <= 0:
            errs.append(f"{w}: cost_hours must be > 0")
        for f in it["families"]:
            if f not in fam:
                errs.append(f"{w}: unknown family {f!r}")
        for d in it["depends_on"]:
            if d not in known:
                errs.append(f"{w}: depends on unknown id {d!r}")
            if d == w:
                errs.append(f"{w}: depends on itself")
        for b in it["blocks"]:
            k = b.get("family")
            if k not in fam:
                errs.append(f"{w}: blocks unknown family {k!r}")
                continue
            if ("rows" in b) == ("fraction" in b):
                errs.append(f"{w}: a block needs exactly one of 'rows' or 'fraction'")
            elif "rows" in b:
                if not fam[k]["n"]:
                    errs.append(f"{w}: family {k} has no benchmark rows yet; use 'fraction'")
                for g in b["rows"]:
                    if g not in fam[k]["groups"]:
                        errs.append(f"{w}: {k} has no row group {g!r}")
            elif not 0 < b["fraction"] <= 1:
                errs.append(f"{w}: fraction must be in (0, 1]")
        for e in it["evidence"]:
            if not (root / e).exists():
                errs.append(f"{w}: evidence path {e} does not exist")
    if not errs:  # cycle check
        dep = {it["id"]: it["depends_on"] for it in items}
        state = {}

        def visit(i, stack):
            if state.get(i) == 1:
                raise PlanError(f"dependency cycle: {' -> '.join(stack + [i])}")
            if state.get(i) == 2:
                return
            state[i] = 1
            for d in dep[i]:
                visit(d, stack + [i])
            state[i] = 2

        for i in dep:
            visit(i, [])
    if errs:
        raise PlanError("planner_items.json is invalid:\n  " + "\n  ".join(errs))


# ------------------------------------------------------------------------------------------------------------ gains
def headroom(fs):
    return (fs["n"] - fs["passed"]) / fs["n"] if fs["n"] else 1.0


def direct_share(item, fam):
    out = {}
    for b in item["blocks"]:
        fs = fam[b["family"]]
        if "fraction" in b:
            s = b["fraction"]
        else:
            s = sum(cap - (got or 0) for cap, got in (fs["groups"][g] for g in b["rows"])) / fs["n"]
        out[b["family"]] = out.get(b["family"], 0.0) + s
    return out


def gains(items, fam):
    """{id: dict(vec={family: g}, gain, source)} for live items (open or running)."""
    by_id = {it["id"]: it for it in items}
    dependents = {i: [] for i in by_id}
    for it in items:
        if it["status"] in LIVE:
            for d in it["depends_on"]:
                dependents[d].append(it["id"])
    F = len(fam)
    memo = {}

    def g(i):
        if i in memo:
            return memo[i]
        it = by_id[i]
        d = direct_share(it, fam)
        vec, src = {}, {}
        for f, fs in fam.items():
            inherited = {j: g(j)["vec"].get(f, 0.0) for j in dependents[i]}
            inherited = {j: v for j, v in inherited.items() if v > 0}
            total = sum(inherited.values())
            if d.get(f, 0.0) >= total:
                best, who = d.get(f, 0.0), "direct"
            else:
                best, who = total, ", ".join(sorted(inherited, key=lambda j: (-inherited[j], j)))
            v = it["p_success"] * min(headroom(fs), best)
            if v > 0:
                vec[f], src[f] = v, who
        memo[i] = dict(vec=vec, gain=sum(vec.values()) / F, source=src)
        return memo[i]

    return {i: g(i) for i, it in by_id.items() if it["status"] in LIVE}


def plan(items, fam):
    by_id = {it["id"]: it for it in items}
    gs = gains(items, fam)
    rows = []
    for it in items:
        if it["status"] not in LIVE:
            continue
        deps = [by_id[d] for d in it["depends_on"]]
        waiting = [d["id"] for d in deps if d["status"] != "done"]
        dead = [d["id"] for d in deps if d["status"] == "dropped"]
        r = dict(item=it, **gs[it["id"]], waiting=waiting, dead=dead)
        r["rate"] = r["gain"] / it["cost_hours"]
        rows.append(r)
    key = lambda r: (-round(r["rate"], 12), -round(r["gain"], 12), r["item"]["cost_hours"], r["item"]["id"])
    ready = sorted((r for r in rows if not r["waiting"] and r["item"]["status"] == "open"), key=key)
    running = sorted((r for r in rows if r["item"]["status"] == "running"), key=key)
    blocked = sorted((r for r in rows if r["waiting"] and r["item"]["status"] == "open"), key=key)
    return ready, running, blocked


# ----------------------------------------------------------------------------------------------------------- render
def why(r, fam):
    it = r["item"]
    if not r["vec"]:
        head = "no bar rows reachable (0 gain)"
    else:
        f = max(r["vec"], key=lambda k: (r["vec"][k], k))
        s = r["source"][f]
        head = (f"opens rows in '{fam[f]['name']}' directly" if s == "direct" else f"needed by {s}")
        if len(r["vec"]) > 1:
            head += f" (+{len(r['vec']) - 1} more famil{'y' if len(r['vec']) == 2 else 'ies'})"
    tail = f"; waits on {', '.join(r['waiting'])}" if r["waiting"] else ""
    if r["dead"]:
        tail += f"; DEPENDS ON DROPPED {', '.join(r['dead'])}"
    return f"{head}; p {it['p_success']:.2f}: {it['p_basis']}{tail}"


def table(rows, fam, ranked):
    L = ["| " + ("# | " if ranked else "") + "Item | Kind | Gain (pts) | Cost (h) | Pts/h | Why |",
         "|" + ("---|" if ranked else "") + "---|---|---|---|---|---|"]
    for k, r in enumerate(rows, 1):
        it = r["item"]
        L.append("| " + (f"{k} | " if ranked else "") + f"`{it['id']}`: {it['title']} | {it['kind']} | "
                 f"{100 * r['gain']:.2f} | {it['cost_hours']:g} | {100 * r['rate']:.3f} | {why(r, fam)} |")
    return L


def render(items=None, st=None):
    st = st or family_state()
    if items is None:
        items = json.loads(ITEMS.read_text())["items"]
    fam = st["fam"]
    validate(items, fam)
    ready, running, blocked = plan(items, fam)
    done = sorted(it["id"] for it in items if it["status"] == "done")
    dropped = sorted(it["id"] for it in items if it["status"] == "dropped")
    F = len(fam)
    L = ["# Research planner (generated)",
         "",
         "<!-- Generated by tools/planner.py from planner_items.json and the verified progress bar. Do not edit by "
         "hand: update reports/turbmom_ops/planner_items.json and run `python tools/planner.py --write`. -->",
         "",
         f"Bar now: **{100 * st['best_total']:.1f}%** (benchmark v{st.get('current_version', st['spec']['version']) if st.get('current') else st['spec'].get('version_audited_reading', st['spec']['version']) if st.get('audited') else st['spec'].get('version_without_audited_reading', st['spec']['version'])}"
         f"{', reading of ' + st['current'] if st.get('current') else ', audited reading of Result 109' if st.get('audited') else ''}, best single rule: "
         f"{st['best']}). Headroom per family, in bar points (one family = {100 / F:.0f} points):",
         ""]
    for k, fs in fam.items():
        tail = f"{fs['passed']}/{fs['n']} rows" if fs["n"] else "no benchmark rows yet"
        L.append(f"- {fs['name']}: {tail}, headroom {100 * headroom(fs) / F:.1f} points")
    L += ["",
          "Gain = expected bar points (p_success × the weight of the rows the item, or the items it unblocks, could "
          "turn to passing, against the current best rule). Pts/h = gain / cost. p and cost are hand estimates "
          "(basis in each row), not results. Method: docstring of `tools/planner.py`.",
          "",
          "## Launch queue (dependencies done; launch from the top unless the owner directs otherwise)",
          ""]
    L += table(ready, fam, True) if ready else ["Nothing is ready."]
    L += ["", "## Running", ""]
    L += table(running, fam, False) if running else ["Nothing is running."]
    L += ["", "## Waiting on a dependency", ""]
    L += table(blocked, fam, False) if blocked else ["Nothing is waiting."]
    L += ["", f"Done: {', '.join(done) or 'none'}. Dropped: {', '.join(dropped) or 'none'}.", ""]
    return "\n".join(L)


def main(argv):
    try:
        text = render()
    except PlanError as e:
        print(f"planner: {e}")
        return 1
    if "--write" in argv:
        OUT.write_text(text)
        print(f"planner written: {OUT.relative_to(ROOT)}")
        return 0
    if "--check" in argv:
        if not OUT.exists() or OUT.read_text() != text:
            print("planner.md is stale: run `python tools/planner.py --write`")
            return 1
        print("planner.md is current")
        return 0
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
