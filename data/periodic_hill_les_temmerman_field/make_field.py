"""Build hill_les_field.npz: the full 196 x 128 cell-centred field of the Temmerman/Leschziner periodic-hill LES
(Re_h 10595; NASA TMR files hill_LES_avgresults.dat and hill_LES_budgets_all.dat), every variable, unmodified values
(float32, as the source was single precision). Arrays have shape (128, 196) [j wall-normal, i streamwise], as in the
source BLOCK order. Names: the source variable names, with characters other than letters, digits and '_' replaced by
'_' (mapping printed in the log). Input: gitignored data/sources/hill_les_tmr/ (see README). Untrusted input is
parsed as numbers only. Run from the repository root: python -I data/periodic_hill_les_temmerman_field/make_field.py
"""
import hashlib, re, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "sources" / "hill_les_tmr"


def read_block(path):
    raw = path.read_bytes()
    head = raw[:20000].decode("latin-1")
    vstart = head.lower().index("variables")
    names = re.findall(r'"([^"]*)"', head[vstart:head.index("ZONE")])
    I = int(re.search(r"\bI=\s*(\d+)", head).group(1)); J = int(re.search(r"\bJ=\s*(\d+)", head).group(1))
    m = re.search(r"DATAPACKING=BLOCK\s*\n(\s*DT=\([^)]*\)\s*\n)?", head)
    a = np.array(raw[m.end():].split(), dtype=float)
    assert a.size == len(names) * I * J, (a.size, len(names), I, J)
    return names, a.reshape(len(names), J, I), hashlib.sha256(raw).hexdigest()


def clean(n):
    n = n.replace("/Ub^2", "").replace("/Ub", "").replace(" (triplemom)", "").replace("/nu", "_over_nu")
    return re.sub(r"[^A-Za-z0-9_]", "_", n)


def main():
    out = {}
    nm, m, h1 = read_block(SRC / "unz_hill-les-avgresults-dat" / "hill_LES_avgresults.dat")
    nb, b, h2 = read_block(SRC / "unz_hill-les-budgets-all-dat" / "hill_LES_budgets_all.dat")
    print("source sha256 hill_LES_avgresults.dat", h1); print("source sha256 hill_LES_budgets_all.dat", h2)
    assert np.array_equal(m[0], b[0]) and np.array_equal(m[1], b[1])
    for n, v in zip(nm, m):
        out[clean(n)] = v; print(f"  {n!r} -> {clean(n)}")
    for n, v in zip(nb[2:], b[2:]):
        k = "budget_" + clean(n); assert k not in out; out[k] = v; print(f"  {n!r} -> {k}")
    sub = {k: v.astype(np.float32) for k, v in out.items()}
    p = HERE / "hill_les_field.npz"
    np.savez_compressed(p, **sub)
    print(f"wrote {p.name}: {len(sub)} arrays of shape {sub['x'].shape}, {p.stat().st_size} bytes, "
          f"sha256 {hashlib.sha256(p.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    sys.exit(main())
