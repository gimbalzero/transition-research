"""Result 119 summary: textbook-baseline counts on R118's rows and the frozen "beats the baseline" verdict of
principle-c1 against it (lines.md, the test ladder; R119 §5, frozen at 8df5bbc).  Reads the five R119 JSON companions
and R118's (c1 values and statuses as committed and verified; not re-run).
    python validation/turbmom_r119_summary.py > validation/turbmom_r119_summary.log
"""
import json
from collections import OrderedDict

import numpy as np

from turbmom_r119_common import ROOT

PARTS = ("zpg", "pipe", "apg", "cp", "wake")
ORDER = ("sillero", "eitelamor", "hrtf", "nagib", "superpipe", "rkein", "cheng", "cpqs", "round_wake")


def load(stem):
    return json.loads((ROOT / "validation" / f"{stem}.json").read_text())


def z(row, band):
    """The ladder's zval on the fine-level value: beyond the band edge in band half-widths; no value = inf.
    Relative bands +-b: z = max(0, |err| - b)/b.  Round wake: absolute band [lo, hi] on S (err holds S)."""
    if row["status"] not in ("PASS", "FAIL(band)") or not np.isfinite(row["err"]):
        return float("inf")
    if band[0] == "abs":
        lo, hi = band[1], band[2]; w = 0.5 * (hi - lo); v = row["err"]
        return max(0.0, (v - hi) / w, (lo - v) / w)
    b = band[1]
    return max(0.0, (abs(row["err"]) / 100.0 - b) / b)


def main():
    tb = [r for p in PARTS for r in load(f"turbmom_r119_{p}")]
    r118 = [r for p in PARTS for r in load(f"turbmom_r118_{p}")]
    band = {(r["set"], r["station"]): (("abs", r["lo"], r["hi"]) if "lo" in r else ("rel", r["band"])) for r in tb}
    print("R119 summary: textbook mixing-length baseline on R118's never-seen rows (in-house interim; not the solver of record;")
    print("no 2-D or 3-D runs). Frozen at R119 8df5bbc. No ARTEFACT override applies to any row.\n")
    print("1. Textbook column, headline rows (no Cal rows for this column) and interpolation rows, per data set")
    print("| Data set | Hd passed | Int passed | Hd statuses |")
    print("|---|---|---|---|")
    tot = [0, 0]; ints = [0, 0]; sets_ok = 0; nsets = 0
    for s in ORDER:
        H = [r for r in tb if r["set"] == s and r["cls"] == "Hd"]
        I = [r for r in tb if r["set"] == s and r["cls"] == "Int"]
        st = OrderedDict()
        for r in H:
            st[r["status"]] = st.get(r["status"], 0) + 1
        nh = sum(r["ok"] for r in H); ni = sum(r["ok"] for r in I)
        tot[0] += nh; tot[1] += len(H); ints[0] += ni; ints[1] += len(I)
        nsets += 1; sets_ok += int(nh == len(H))
        print(f"| {s} | {nh}/{len(H)} | {f'{ni}/{len(I)}' if I else '-'} | " + ", ".join(f"{k} {v}" for k, v in st.items()) + " |")
    print(f"| **all** | **{tot[0]}/{tot[1]}** | {ints[0]}/{ints[1]} | data sets with every headline row passed: {sets_ok}/{nsets} |")

    print("\n2. Frozen comparison (lines.md 'beats the baseline'): rows = the 57 headline never-seen rows of principle-c1 in R118")
    print("   (CPQS excluded: calibration for c1). c1 BEATS the baseline iff (a) it passes strictly more of these rows and")
    print("   (b) its median |z| over the rows where both have a value <= the baseline's median |z| over the same rows.")
    c1 = {(r["set"], r["station"]): r for r in r118 if r["col"] == "c1" and r["cls"] == "Hd"}
    tbd = {(r["set"], r["station"]): r for r in tb}
    keys = list(c1)
    assert all(k in tbd for k in keys), "row mismatch"
    print(f"   rows: {len(keys)}")
    print("   set        station          | c1 err   c1 status            z    | tb err   tb status            z")
    zc, zt = {}, {}
    for k in keys:
        a, b = c1[k], tbd[k]
        zc[k], zt[k] = z(a, band[k]), z(b, band[k])
        print(f"   {k[0]:10s} {k[1]:16s} | {a['err']:+8.2f} {a['status']:20s} {zc[k]:6.2f} | {b['err']:+8.2f} {b['status']:20s} {zt[k]:6.2f}")
    pc = sum(c1[k]["ok"] for k in keys); pt = sum(tbd[k]["ok"] for k in keys)
    both = [k for k in keys if np.isfinite(zc[k]) and np.isfinite(zt[k])]
    mc = float(np.median([zc[k] for k in both])) if both else float("nan")
    mt = float(np.median([zt[k] for k in both])) if both else float("nan")
    ca = pc > pt; cb = bool(both) and mc <= mt
    print(f"   (a) rows passed: c1 {pc}/{len(keys)} vs textbook {pt}/{len(keys)}: {'yes' if ca else 'no'}")
    print(f"   (b) median |z| on the {len(both)} rows both have a value: c1 {mc:.3g} vs textbook {mt:.3g}: {'yes' if cb else 'no'}")
    print(f"   VERDICT: principle-c1 {'BEATS' if (ca and cb) else 'does NOT beat'} the textbook baseline on these rows.")

    print("\n3. Readings, not part of the verdict")
    print("   Per data set on the comparison rows (passed c1 / textbook):")
    for s in ORDER:
        ks = [k for k in keys if k[0] == s]
        if ks:
            print(f"     {s:10s} {sum(c1[k]['ok'] for k in ks)}/{len(ks)} vs {sum(tbd[k]['ok'] for k in ks)}/{len(ks)}")
    print("   Textbook CPQS (headline for the textbook, calibration for c1): "
          + ", ".join(f"{r['station']} {r['err']:+.2f}% {r['status']}" for r in tb if r["set"] == "cpqs"))
    for col, nm in (("kw", "k-w 2006"), ("sa", "S-A")):
        H = [r for r in r118 if r["col"] == col and r["cls"] == "Hd" and r["calib"] == "ns"]
        print(f"   R118 {nm} (scale only; its rows differ): headline never-seen {sum(r['ok'] for r in H)}/{len(H)}")


if __name__ == "__main__":
    main()
