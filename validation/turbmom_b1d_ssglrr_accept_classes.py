"""SSG/LRR-omega acceptance test: the off-row set on the two processor classes (b1d/rsm_acceptance.md section 4).

Run:  python validation/turbmom_b1d_ssglrr_accept_classes.py
Reads turbmom_b1d_ssglrr_accept_set.log (AVX-512) and its .x86v3-haswell.log (emulated AVX2). Per stand-in and quantity:
the outcomes must be equal; returned values agree within SPEC's step-2 limit (printed in the set log), because the classes
may accept different pairs; the values on 3200 cells, start by start, agree within 2e-4.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
LINE = re.compile(r"^(.{55}) (\S+)\s+(value|no value \(unconverged or not unique\)|to the judge|laminar)\s+(\S+) \| from "
                  r".*? \| pair limit (\S+) \| on 3200 cells (\S+) (\S+)")


def read(name):
    out = {}
    for text in (HERE / name).read_text().splitlines():
        m = LINE.match(text)
        if m:
            out[m[1].strip(), m[2]] = (m[3], None if m[4] == "-" else float(m[4]), float(m[5]),
                                       [None if x == "-" else float(x) for x in (m[6], m[7])])
    return out


def main():
    a = read("turbmom_b1d_ssglrr_accept_set.log")
    b = read("turbmom_b1d_ssglrr_accept_set.x86v3-haswell.log")
    assert a and a.keys() == b.keys(), "the two logs do not hold the same quantities"
    bad, worst_value, worst_fine, missing = [], 0.0, 0.0, 0
    for key in sorted(a):
        (o1, v1, lim, f1), (o2, v2, _, f2) = a[key], b[key]
        if o1 != o2 or (v1 is None) != (v2 is None):
            bad.append("%s %s: outcome" % key)
            continue
        if v1 is not None:
            d = abs(v2 / v1 - 1)
            worst_value = max(worst_value, d / lim)
            if d > lim:
                bad.append("%s %s: returned values differ by %.1e, limit %.1e" % (key + (d, lim)))
        for start, (x, y) in enumerate(zip(f1, f2), 1):
            if x is None or y is None:
                missing += 1
                if (x is None) != (y is None):
                    bad.append("%s %s: start %d reaches 3200 cells on one class only" % (key + (start,)))
                continue
            d = abs(y / x - 1)
            worst_fine = max(worst_fine, d)
            if d > 2e-4:
                bad.append("%s %s: start %d on 3200 cells differs by %.1e" % (key + (start, d)))
    print("%d quantities; largest difference of a returned value over its limit %.2f; largest difference on 3200 cells "
          "%.1e; start values not on 3200 cells on either class: %d" % (len(a), worst_value, worst_fine, missing))
    for text in bad:
        print("  " + text)
    print("FAIL" if bad else "PASS")


if __name__ == "__main__":
    main()
