"""The map of how we work (reports/turbmom_ops/process/): numbered boxes in versions, newest = in force.

  python tools/process_map.py --check       # exit 1 if the page is stale, an old version was edited, or a version has no history
  python tools/process_map.py --write       # after adding maps/vN.mmd: refresh README.md and the list of closed versions
  python tools/process_map.py --diff 5 6    # what changed between two versions, boxes and arrows, in words
  python tools/process_map.py --paint 5 6   # the same as a coloured mermaid map (new, changed, same)

A box keeps its number for good; a retired number is never given to another box (not checked here: look at --diff).
"""
import hashlib
import re
import sys
from pathlib import Path

HOME = Path(__file__).resolve().parents[1] / "reports" / "turbmom_ops" / "process"
BOX = re.compile(r'^\s*N(\d+)[\[{]"\d+\. (.*?)"[\]}]\s*$', re.M)
MARK = "<!-- {} {}: written by tools/process_map.py, don't edit by hand -->"


def versions(home):
    return sorted((int(p.stem[1:]) for p in (home / "maps").glob("v*.mmd")))


def text(home, v):
    return (home / "maps" / f"v{v}.mmd").read_text(encoding="utf-8")


def boxes(src):
    return {int(n): re.sub(r"<br/>", " ", s) for n, s in BOX.findall(src)}


def diff(home, a, b):
    x, y = boxes(text(home, a)), boxes(text(home, b))
    return ([(n, y[n]) for n in sorted(y.keys() - x.keys())], [(n, x[n], y[n]) for n in sorted(x.keys() & y.keys()) if x[n] != y[n]],
            [(n, x[n]) for n in sorted(x.keys() - y.keys())])


def arrows(src):
    """(from, to) of every arrow, chains such as N1 --> N2 --> N3 taken apart"""
    out = set()
    for ln in src.splitlines():
        if re.search(r"-->|==>|-\.->", ln):
            ids = [int(n) for n in re.findall(r"\bN(\d+)\b", re.sub(r'\|"[^"]*"\|', " ", ln))]
            out |= set(zip(ids, ids[1:]))
    return out


def paint(home, a, b):
    """the newer map, coloured by what happened to each box"""
    new, changed, gone = diff(home, a, b)
    src = "\n".join(ln for ln in text(home, b).splitlines() if not re.match(r"\s*(classDef|class) ", ln)) + "\n"
    same = boxes(text(home, b)).keys() - {n for n, _ in new} - {n for n, _, _ in changed}
    if gone:
        src += '  subgraph REMOVED["REMOVED"]\n' + "".join(f'    N{n}["{n}. {s}"]\n' for n, s in gone) + "  end\n"
    for name, style, ids in (("new", "fill:#bfe8c5,stroke:#2e7d32,color:#0f2f12,stroke-width:3px", [n for n, _ in new]),
                             ("changed", "fill:#ffe0a3,stroke:#c77700,color:#3d2500,stroke-width:3px", [n for n, _, _ in changed]),
                             ("same", "fill:#f1f1f1,stroke:#9a9a9a,color:#444444", sorted(same)),
                             ("gone", "fill:#f6c7c3,stroke:#b3261e,color:#410e0b,stroke-dasharray:6 4", [n for n, _ in gone])):
        if ids:
            src += f"  classDef {name} {style}\n  class {','.join(f'N{n}' for n in ids)} {name}\n"
    return src


def blocks(home):
    vs = versions(home)
    v = vs[-1]
    out = {"map": f"**Version {v}, in force.**\n\n```mermaid\n{text(home, v).strip()}\n```"}
    if len(vs) > 1:
        out["change"] = (f"**Version {vs[-2]} to {v}.** Green: new. Orange: changed. Grey: as before. Red: removed.\n\n"
                         f"```mermaid\n{paint(home, vs[-2], v).strip()}\n```")
    return out


def page(home):
    t = (home / "README.md").read_text(encoding="utf-8")
    for name, body in blocks(home).items():
        a, b = MARK.format("begin", name), MARK.format("end", name)
        i, j = t.index(a) + len(a), t.index(b)
        t = t[:i] + "\n" + body + "\n" + t[j:]
    return t


def digest(home, v):
    return hashlib.sha256(text(home, v).encode()).hexdigest()


def closed(home):
    f = home / "maps" / "closed.txt"
    return {int(ln.split()[0]): ln.split()[1] for ln in f.read_text().splitlines() if ln.strip()} if f.exists() else {}


def problems(home):
    bad, vs, old = [], versions(home), closed(home)
    if vs != list(range(1, len(vs) + 1)):
        bad.append(f"versions aren't 1, 2, 3, ...: {vs}")
    hist = (home / "history.md").read_text(encoding="utf-8")
    for v in vs:
        if not re.search(rf"^## Version {v}\b", hist, re.M):
            bad.append(f"history.md has no '## Version {v}'")
        src = text(home, v)
        used = {int(n) for n in re.findall(r"\bN(\d+)\b", src)}
        if used - boxes(src).keys():
            bad.append(f"v{v}: arrows to boxes that aren't drawn: {sorted(used - boxes(src).keys())}")
        if v not in old:
            bad.append(f"v{v} isn't in closed.txt: run tools/process_map.py --write")
        elif old[v] != digest(home, v):
            bad.append(f"v{v} is closed but was edited. Restore it (git checkout -- <the file>), then put the change into a new version")
    if page(home) != (home / "README.md").read_text(encoding="utf-8"):
        bad.append("README.md doesn't show the newest map: run tools/process_map.py --write")
    return bad


def main(args):
    if args[:1] == ["--diff"]:
        new, changed, gone = diff(HOME, *map(int, args[1:3]))
        for n, s in new:
            print(f"new      {n}. {s}")
        for n, s, t in changed:
            print(f"changed  {n}. {s}\n      -> {t}")
        for n, s in gone:
            print(f"removed  {n}. {s}")
        x, y = (arrows(text(HOME, int(v))) for v in args[1:3])
        print("new arrows     " + ", ".join(f"{i}-{j}" for i, j in sorted(y - x)))
        print("removed arrows " + ", ".join(f"{i}-{j}" for i, j in sorted(x - y)))
    elif args[:1] == ["--paint"]:
        print(paint(HOME, *map(int, args[1:3])), end="")
    elif args == ["--write"]:
        old = closed(HOME)
        for v in versions(HOME):
            old.setdefault(v, digest(HOME, v))
        (HOME / "maps" / "closed.txt").write_text("".join(f"{v} {h}\n" for v, h in sorted(old.items())))
        (HOME / "README.md").write_text(page(HOME), encoding="utf-8")
    elif args == ["--check"]:
        bad = problems(HOME)
        if bad:
            raise SystemExit("\n".join(bad))
        print(f"process map: version {versions(HOME)[-1]} in force, history complete")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
