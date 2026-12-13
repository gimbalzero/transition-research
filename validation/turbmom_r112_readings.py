"""Result 112: readings S, N and V re-implemented from the frozen text of reports/turbmom_results/R109.md ("The
convention (frozen)", rules 2-3, and the display readings N and V), as R112.md judge GATE condition 6 requires.
turbmom_r109_rescore.main() is not called and its module globals are not touched.  Imported (no log).

    S (rule 2): a cell of the verdict JSON passes iff its label is CONVERGED, its refined value Vf is inside the band
      and the scorer's stop-test mark (*, read from the committed cell) is not set; NOT CONVERGED fails whatever its
      tags.  The label is read from the JSON; no tag is re-derived.
    N (display): as S, except that a cell whose only tag is NODE or WALL-y1 passes if both Vf and the alternative read
      (Rn, Rw) are inside the band and no * is set.
    V (display): every verdict cell scored on Vf alone (band, no *), whatever its label.
    Rule 3: a benchmark cell of the column not in the verdict JSON keeps its committed mark (row_marks definition: a pass
      is a ✓ without * or †); every such cell must be a committed fail, else STOP.  A family with no row in the log
      counts as failed (separated rows).
    Assertion (R109.md rule 2): on every CONVERGED cell, new_pass == (Vf in band and no * in the committed cell).
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import scorecard as SC  # noqa: E402

ALT_READ = {"NODE": "Rn", "WALL-y1": "Rw"}
BY_LABEL = {(f"{r.flow}, {r.case}", r.quantity): r for r in SC.ROWS}


def in_band(row, x):
    return x is not None and row.lo <= x <= row.hi


def assert_stop_mark(vcells):
    """[(key, message)] where a CONVERGED cell's new_pass differs from (Vf in band and no committed *)."""
    bad = []
    for key, c in vcells.items():
        if c["label"] == "CONVERGED":
            mine = in_band(SC.ROW[key], c["Vf"]) and "*" not in c["committed"]
            if bool(c["new_pass"]) != mine:
                bad.append((key, f"new_pass {c['new_pass']} but Vf in band and no committed * gives {mine}"))
    return bad


def score_column(col, vcells, marks, families):
    """Counts per family under committed, S, N, V for one column.  `vcells`: {row key: verdict cell} of the column;
    `marks`: {(family, row, quantity): committed pass} (row_marks).  Returns dict(counts, totals, changed, rule3,
    stops)."""
    fkeys = [f["key"] for f in families]
    nrows = {f["key"]: sum(f["rows"].values()) for f in families}
    cnt = {k: {f: 0 for f in fkeys} for k in ("committed", "S", "N", "V")}
    changed, rule3, stops = [], [], []
    for (fk, rlab, qty), cp in marks.items():
        row = BY_LABEL.get((rlab, qty))
        c = vcells.get(row.key) if row is not None else None
        if c is None:                                                        # rule 3
            rule3.append(dict(column=col, family=fk, row=rlab, quantity=qty, key=row.key if row else None,
                              committed_pass=cp))
            if cp:
                stops.append(f"rule 3: {col} '{rlab}' '{qty}' is not in the verdict JSON and is a committed pass")
            for k in cnt:
                cnt[k][fk] += cp
            continue
        star = "*" in c["committed"]
        s = c["label"] == "CONVERGED" and in_band(row, c["Vf"]) and not star
        n = s
        if c["label"] == "NOT CONVERGED" and len(c["tags"]) == 1 and c["tags"][0] in ALT_READ:
            n = in_band(row, c["Vf"]) and in_band(row, c.get(ALT_READ[c["tags"][0]])) and not star
        v = in_band(row, c["Vf"]) and not star
        for k, x in (("committed", cp), ("S", s), ("N", n), ("V", v)):
            cnt[k][fk] += x
        if len({cp, s, n, v}) > 1:
            changed.append(dict(column=col, family=fk, key=row.key, row=rlab, quantity=qty, label=c["label"],
                                tags=c["tags"], committed=c["committed"], Vf=c["Vf"], Rn=c.get("Rn"), Rw=c.get("Rw"),
                                band=[row.lo, row.hi], committed_pass=cp, S=s, N=n, V=v))
    seen = {f: sum(1 for (fk, _, _) in marks if fk == f) for f in fkeys}
    for f in fkeys:
        if seen[f] == 0:
            rule3.append(dict(column=col, family=f, row=f"all {nrows[f]} rows", quantity="not in the log", key=None,
                              committed_pass=False))
        elif seen[f] != nrows[f]:
            stops.append(f"{col}: {seen[f]} rows for family {f}, benchmark has {nrows[f]}")
    tot = {k: sum(cnt[k][f] / nrows[f] for f in fkeys) / len(fkeys) for k in cnt}
    return dict(counts=cnt, totals=tot, changed=changed, rule3=rule3, stops=stops, n=nrows)


def pct(x):
    return f"{round(100 * x, 1):.1f}%"
