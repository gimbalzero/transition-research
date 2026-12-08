"""Extract Nikuradse's rough-pipe friction measurements (NACA TM 1292, tables 2-7) from the
OCR text layer of the NTRS scan, keeping only rows whose OCR is internally consistent.

    pdftotext -layout 19930093938.pdf nik.txt
    python -I data/rough_wall/extract_nikuradse_tm1292.py nik.txt > data/rough_wall/nikuradse_friction.dat

Each table row lists (among others) log Re, log(100 lambda), 1/sqrt(lambda) - 2 log(r/k) and
log(v* k/nu). The last two follow from the first two and r/k, so a row is kept only when
  (a) log(v*k/nu) recomputed from log Re, log(100 lambda), r/k matches the printed value within 0.015,
  or (b) 1/sqrt(lambda) - 2 log(r/k) recomputed matches the printed value within 0.02
       and the printed log(v*k/nu) is within 0.05.
Rows that fail both are OCR-damaged and dropped (count reported on stderr).
"""
import re
import sys

# line ranges of tables 2-7 in the pdftotext -layout output, and r/k of each table
SEGMENTS = [(1449, 1534, 507.0), (1534, 1595, 252.0), (1595, 1722, 126.0),
            (1722, 1843, 60.0), (1843, 1946, 30.6), (1946, 2030, 15.0)]


def floats(line):
    s = line.replace("·", ".").replace(",", ".").replace("on", "01").replace("l.", "1.")
    s = re.sub(r"(\d) ?\. ?(\d)", r"\1.\2", s)
    s = re.sub(r"(?<![\d.])\. ?(\d)", r".\1", s)
    out = []
    for t in re.findall(r"-?\d*\.\d+|\d+", s):
        try:
            out.append(float(t))
        except ValueError:
            pass
    return out


def main(path):
    import math
    lines = open(path, errors="replace").read().split("\n")
    kept, dropped = [], 0
    for a, b, rk in SEGMENTS:
        for ln in lines[a - 1:b - 1]:
            v = floats(ln)
            if len(v) < 6:
                continue
            ok = None
            for i in range(len(v) - 3):
                lre, l100, c1, lkp = v[i:i + 4]
                if not (3.5 < lre < 6.2 and 0.15 < l100 < 1.0):
                    continue
                lam = 10 ** l100 / 100
                lk_calc = lre + 0.5 * math.log10(lam / 8) - math.log10(2 * rk)
                c1_calc = 1 / math.sqrt(lam) - 2 * math.log10(rk)
                if abs(lk_calc - lkp) < 0.015 or (abs(c1_calc - c1) < 0.02 and abs(lk_calc - lkp) < 0.05):
                    uU = v[i + 5] if len(v) > i + 5 and 0.6 < v[i + 5] < 0.95 else float('nan')
                    ok = (lre, l100, lkp, uU)
                    break
            if ok:
                kept.append((rk,) + ok)
            elif any(3.5 < x < 6.2 for x in v):
                dropped += 1
    print("# Nikuradse (1933) rough-pipe friction, NACA TM 1292 (1950) tables 2-7, OCR rows that pass the")
    print("# internal consistency check (see extract_nikuradse_tm1292.py). lambda = 8 tau_w/(rho u_b^2), Re = u_b d/nu.")
    print("# columns: r/k   log10(Re)   log10(100 lambda)   log10(k_s+) as printed (k_s+ = v* k/nu)   u_b/U_max (nan if unreadable)")
    for r in sorted(kept):
        print(f"{r[0]:6.1f} {r[1]:7.3f} {r[2]:7.4f} {r[3]:7.3f} {r[4]:6.3f}")
    print(f"kept {len(kept)}, dropped {dropped}", file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1])
