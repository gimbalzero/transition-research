"""The ledger of everything we tried (reports/turbmom_ops/tried/): search it, rebuild its page, check that it is complete.

    python tools/tried.py memory shear          lines that hold all these words, newest first (--all: every field; --cause "this form only")
    python tools/tried.py --write               rebuild the pages from ideas.jsonl and facts.jsonl
    python tools/tried.py --check               is every lab book entry, derivation and result in the ledger, is each line whole, is the page fresh?
    python tools/tried.py --branches            branches of origin that moved since they were last read for the ledger (fetch first)
    python tools/tried.py --unread              pages of this checkout that no line points to (plans and tools too: look, most need no line)
    python tools/tried.py --swept               note the branches' present heads as read
"""
import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / "reports/turbmom_ops/tried"
OUTCOMES = ["held", "held in part", "failed", "no decision", "not tested", "set aside", "no idea"]
CAUSES = {"claim contradicted": "the physical claim itself disagrees with exact math, experiment or a full simulation",
          "this form only": "the equation written for it failed; the claim behind it was not touched",
          "added assumption": "an extra step or shortcut broke, not the idea",
          "test too weak": "too small, too coarse, flawed, or stopped early",
          "cost or priority": "given up for money, time or a better road",
          "not understood": "it failed and nobody has shown why",
          "passed over": "never tested: others were chosen, and nothing is recorded against it",
          "blocked": "never tested: a named problem stopped it first; 'still open' says what would unblock it",
          "overtaken": "never tested: a related idea's test, or a later result, was taken as the answer; the line is named",
          "not recorded": "never tested, and somebody who looked found no reason written down",
          "none": "it held"}
UNTESTED = ["passed over", "blocked", "overtaken", "not recorded"]
FIELDS = ["id", "date", "who", "version", "topic", "idea", "tested", "outcome", "cause", "why", "happened", "taught", "open", "reopen", "judged", "proof", "reason_checked", "sources"]
READ = ["in full", "in part", "not yet"]          # how much of the source behind the line somebody else has read
JUDGED = ["yes", "with limits", "not upheld", "no"]


def load(name, here=HERE):
    return [json.loads(line) for line in (here / name).read_text().splitlines() if line.strip()]


def wanted(root=ROOT):
    """the keys the ledger must cover: lab book entries, derivations, results, and folders of push/ begun after the ledger was filled (older ones: older_folders.txt)"""
    book = (root / "reports/turbmom_ops/theory_book/lab_book.md").read_text()
    keys = {"lab_book.md#" + h.strip() for h in re.findall(r"^## (.+)$", book, re.M)}
    keys |= set(re.findall(r"^#{1,3} .*?\b(D\d+)\b", (root / "reports/turbmom_derivations.md").read_text(), re.M))
    ops = root / "reports/turbmom_ops"
    old = (ops / "tried/older_folders.txt").read_text().split()
    keys |= {f"reports/turbmom_ops/push/{p.name}/" for p in (ops / "push").iterdir() if p.is_dir() and p.name not in old and any(p.rglob("*.md"))}
    return keys | {p.stem for p in (root / "reports/turbmom_results").glob("R*.md") if re.fullmatch(r"R\d+", p.stem)}


def faults(rows, keys):
    """what is wrong with the lines, in words"""
    bad, seen = [], set()
    for n, r in enumerate(rows, 1):
        at = f"line {n} ({r.get('id', 'no id')})"
        lack = [f for f in FIELDS if f not in r]
        if lack:
            bad.append(f"{at} lacks {', '.join(lack)}")
            continue
        if r["id"] in seen:
            bad.append(f"{at}: this id is used twice")
        seen.add(r["id"])
        for field, allowed in (("outcome", OUTCOMES), ("cause", list(CAUSES)), ("judged", JUDGED), ("reason_checked", READ)):
            if r[field] not in allowed:
                bad.append(f"{at}: {field} is {r[field]!r}, not one of: {', '.join(allowed)}")
        if r["outcome"] == "no idea":
            continue
        for field in ("idea", "tested", "open"):
            if not r[field].strip():
                bad.append(f"{at}: '{field}' is empty")
        if r["outcome"] == "failed" and (r["cause"] == "none" or not r["why"].strip()):
            bad.append(f"{at}: failed, but the line does not say why")
        if (r["outcome"] == "not tested") != (r["cause"] in UNTESTED):
            bad.append(f"{at}: never tested needs one of these causes, and only never tested may have them: {', '.join(UNTESTED)}")
        if r["cause"] in ("blocked", "overtaken") and not r["why"].strip():
            bad.append(f"{at}: {r['cause']}, but the line does not say by what")
        if r["cause"] == "claim contradicted" and not (r["why"].startswith("shown") and r["proof"].strip()):
            bad.append(f"{at}: 'claim contradicted' closes an idea: it needs a reason that was shown, and 'proof' naming where")
        shut = [s for s in r["sources"] if re.search(r"/controls/|/key[.]md|CLOSED|sealed|vault", s)]
        if shut:
            bad.append(f"{at}: points to a closed page or an answer key: {', '.join(shut)}")
    have = {s for r in rows for s in r.get("sources", [])}
    return bad + [f"not in the ledger: {k}" for k in sorted(keys - have) if not (k.endswith("/") and any(k in s for s in have))]


def state(r):
    """closed only where the idea itself is contradicted, with the proof named; everything else may be looked at again"""
    if r["cause"] == "claim contradicted":
        return "CLOSED"
    return "standing" if r["outcome"] == "held" else "open to a second look"


def cell(text):
    return " ".join(str(text).split()).replace("|", "\\|")


def name(topic):
    return re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-") + ".md"


def pie(title, parts):
    return ["```mermaid", f"pie showData title {title}"] + [f'    "{k}" : {v}' for k, v in parts if v] + ["```", ""]


def pages(rows, facts):
    """{file name: text}: the front page and one page for each topic"""
    note = "<!-- Generated by tools/tried.py --write from ideas.jsonl and facts.jsonl. Don't edit by hand. -->"
    ideas = [r for r in rows if r["outcome"] != "no idea"]
    n = Counter(r["outcome"] for r in ideas)
    why = Counter(r["cause"] for r in ideas if r["outcome"] == "failed")
    idle = Counter(r["cause"] for r in ideas if r["outcome"] == "not tested")
    topics = sorted({r["topic"] for r in ideas})
    out = [note, "# Everything we tried, and what we know", "",
           "The public record of this project's attempts, open to every session and agent. **No scores and no sealed data here.** Search it: `python tools/tried.py memory shear`.", "",
           "**Failed doesn't mean dead.** A line says exactly what was tested. **CLOSED** means the idea itself is contradicted by exact math, experiment or a full simulation, with the proof named:",
           "don't run it again as worded unless you can say what is wrong with the proof (a closed \"it can't be done\" opens that road). **Everything else is open to a second look**, and *still open* says what nobody has tried. Reasons marked *guess* were",
           "never shown; *second reader* says whether somebody who didn't write the line opened the source behind it. Before you take an idea up again, or drop one because of this page, read its sources.",
           "Bringing this up to date is the last job of every session, agent and subagent: add or update the line in `ideas.jsonl`, then `python tools/tried.py --write`.", ""]
    out += pie(f"{len(ideas)} ideas", [(o, n[o]) for o in OUTCOMES]) + pie("Why the failed ones failed", [(c, why[c]) for c in CAUSES]) + pie("Why the others were never tested", [(c, idle[c]) for c in UNTESTED])
    out += [f"Closed for good: {sum(state(r) == 'CLOSED' for r in ideas)}. A second reader has read the source behind the line in full for {sum(r['reason_checked'] == 'in full' for r in ideas)}, in part for {sum(r['reason_checked'] == 'in part' for r in ideas)}.", "", "| Cause | What it means |", "|---|---|"]
    out += [f"| {c} | {CAUSES[c]} |" for c in CAUSES]
    out += ["", "## The ideas, by topic", "", "| Topic | Ideas | Held | Held in part | Failed | No decision | Set aside | Never tested | Closed for good |", "|---|---|---|---|---|---|---|---|---|"]
    files = {}
    for topic in topics:
        part = sorted((r for r in ideas if r["topic"] == topic), key=lambda r: (r["date"], r["id"]))
        k = Counter(r["outcome"] for r in part)
        out.append(f"| [{topic}](topics/{name(topic)}) | {len(part)} | " + " | ".join(str(k[o]) for o in ("held", "held in part", "failed", "no decision", "set aside", "not tested")) +
                   f" | {sum(state(r) == 'CLOSED' for r in part)} |")
        text = [note, f"# {topic}", "", "[Back to the front page](../README.md), which says how to read this. Sources of a line: `python tools/tried.py --all T0001`.", "",
                "| # | Date, who | Idea | What was tested | Outcome | Why | What we saw and learnt | Still open | Judged; second reader |", "|---|---|---|---|---|---|---|---|---|"]
        for r in part:
            left = f"**{state(r)}.** " + (f"Proof: {cell(r['proof'])}. " if r["proof"] else "") + cell(r["open"]) + (f" **Worth another try with:** {cell(r['reopen'])}" if r["reopen"] else "")
            cause = "" if r["cause"] == "none" else f"*{r['cause']}.* {cell(r['why'])}"
            text.append(f"| {r['id']} | {r['date'][5:]}, {cell(r['who'])} ({cell(r['version'])}) | {cell(r['idea'])} | {cell(r['tested'])} | **{r['outcome']}** | {cause} | "
                        f"{cell(r['happened'])} {cell(r['taught'])} | {left} | {r['judged']}; {r['reason_checked']} |")
        files[f"topics/{name(topic)}"] = "\n".join(text) + "\n"
    out += ["", "## What is true, as far as we can stand on it", "", "| Fact | Rests on | Limits | Source |", "|---|---|---|---|"]
    out += [f"| {cell(f['fact'])} | {cell(f['basis'])} | {cell(f['limits'])} | {cell(f['source'])} |" for f in sorted(facts, key=lambda f: f["basis"])]
    return {"README.md": "\n".join(out) + "\n"} | files


def on_disk():
    return {str(p.relative_to(HERE)): p.read_text() for p in [*HERE.glob("README.md"), *HERE.glob("topics/*.md")]}


def write():
    want = pages(load("ideas.jsonl"), load("facts.jsonl"))
    (HERE / "topics").mkdir(exist_ok=True)
    for f in set(on_disk()) - set(want):
        (HERE / f).unlink()
    for f, text in want.items():
        (HERE / f).write_text(text)


def problems():
    rows = load("ideas.jsonl")
    bad = faults(rows, wanted())
    if not bad and on_disk() != pages(rows, load("facts.jsonl")):
        bad = ["the pages of reports/turbmom_ops/tried/ are stale: python tools/tried.py --write"]
    return bad


def heads():
    said = subprocess.run(["git", "for-each-ref", "refs/remotes/origin", "--format=%(refname:lstrip=3) %(objectname)"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return {b: c for b, c in (line.split() for line in said.splitlines()) if b != "HEAD"}


def search(words, everything, cause):
    hits = [r for r in load("ideas.jsonl") if r["outcome"] != "no idea" and (not cause or r["cause"] == cause)
            and all(w.lower() in json.dumps(r, ensure_ascii=False).lower() for w in words)]
    for r in sorted(hits, key=lambda r: r["date"], reverse=True):
        print(f"[{r['id']}] {r['date']} {r['who']} ({r['version']}): {r['idea']}\n    tested: {r['tested']}\n    {r['outcome']}; {state(r)}" +
              (f"; {r['cause']}; {r['why']}" if r["cause"] != "none" else "") + f"\n    open: {r['open']}")
        if everything:
            print(f"    seen: {r['happened']}\n    learnt: {r['taught']}\n    another try with: {r['reopen']}\n    judged: {r['judged']}\n    proof: {r['proof']}\n    second reader: {r['reason_checked']}\n    sources: {'; '.join(r['sources'])}")
    print(f"{len(hits)} lines")


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("words", nargs="*")
    for name in ("all", "write", "check", "branches", "swept", "unread"):
        p.add_argument(f"--{name}", action="store_true")
    p.add_argument("--cause", choices=list(CAUSES))
    a = p.parse_args(argv)
    if a.write:
        write()
    elif a.check:
        bad = problems()
        print("\n".join(bad) or "the ledger is whole")
        return 1 if bad else 0
    elif a.swept:
        (HERE / "swept.json").write_text(json.dumps(heads(), indent=0, sort_keys=True) + "\n")
    elif a.unread:
        have = {re.sub(r"^claude/[^:]+:|#.*", "", s) for r in load("ideas.jsonl") for s in r["sources"]} | set((HERE / "no_idea.txt").read_text().splitlines())
        said = subprocess.run(["git", "ls-files", "-z", "reports/turbmom_ops"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\0")
        aside = re.compile(r"/(judge|referee|replays|b1d|process|tried|vault|cfl3d|solver_audit|prior_art_reports|parked_2d_3d|v8)/|CLOSED|sealed")
        print("\n".join(f for f in said if f.endswith(".md") and f not in have and not aside.search(f)) or "every page is in the ledger")
    elif a.branches:
        old = json.loads((HERE / "swept.json").read_text())
        moved = [b for b, c in sorted(heads().items()) if old.get(b) != c]
        print("\n".join(moved) or "no branch moved")
    elif a.words or a.cause:
        search(a.words, a.all, a.cause)
    else:
        p.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
