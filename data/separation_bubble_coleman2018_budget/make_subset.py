"""Build caseC_field.npz from the Coleman, Rumsey & Spalart (2018) separation-bubble DNS, Case C (NASA TMR).

Inputs (not committed; gitignored data/sources/coleman_casec/, see README for URLs and sha256):
  unz_qofxy-casec-xavg-dat/Qofxy_CaseC_xavg.dat   mean field and stresses (I=205 y points, J=6499 x points)
  unz_btkeofxy-casec-tmr-dat/btkeofxy_CaseC_TMR.dat   TKE budget on the same grid
Subset: x in [-6, 4] (units of Y), every 3rd x point of the source (source spacing 0.00339 Y), all 205 y points.
float32 arrays of shape (n_x, 205). Variable names: see README. eps is stored POSITIVE (source column is -eps_k);
uv is stored as <u'v'> (source column is -<u'v'>). Untrusted input is parsed as numbers only.
Run from the repository root: python -I data/separation_bubble_coleman2018_budget/make_subset.py
"""
import hashlib, re, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "sources" / "coleman_casec"
X0, X1, XSTRIDE = -6.0, 4.0, 3


def read_block(path):
    raw = path.read_bytes()
    head = raw[:200000].decode("latin-1")
    names = re.findall(r'"([^"]*)"', head[head.upper().index("VARIABLES"):head.index("ZONE")])
    I = int(re.search(r"\bI=\s*(\d+)", head).group(1)); J = int(re.search(r"\bJ=\s*(\d+)", head).group(1))
    m = re.search(r"DATAPACKING=BLOCK\s*\n(\s*DT=\([^)]*\)\s*\n)?", head)
    a = np.array(raw[m.end():].split(), dtype=float)
    assert a.size == len(names) * I * J, (a.size, len(names), I, J)
    return names, a.reshape(len(names), J, I)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    fq = SRC / "unz_qofxy-casec-xavg-dat" / "Qofxy_CaseC_xavg.dat"
    fb = SRC / "unz_btkeofxy-casec-tmr-dat" / "btkeofxy_CaseC_TMR.dat"
    print("source sha256", fq.name, sha(fq)); print("source sha256", fb.name, sha(fb))
    nq, q = read_block(fq); nb, b = read_block(fb)
    print("source variables (mean):", nq); print("source variables (budget):", nb)
    assert q.shape[1:] == b.shape[1:] == (6499, 205)
    assert np.array_equal(q[0], b[0]) and np.array_equal(q[1], b[1]) and np.ptp(q[0], axis=1).max() == 0
    x = q[0][:, 0]
    js = np.where((x >= X0) & (x <= X1))[0][::XSTRIDE]
    Q = dict(zip(["x", "y", "U", "V", "Psi", "Omega_z", "P", "omega2", "uu", "vv", "ww", "minus_uv"], q))
    B = dict(zip(["x", "y", "k", "DkDt", "P_k", "minus_eps", "T_k", "D_k", "Pi_k"], b))
    out = {k: Q[k] for k in ["x", "y", "U", "V", "Psi", "Omega_z", "P", "omega2", "uu", "vv", "ww"]}
    out["uv"] = -Q["minus_uv"]
    out.update({"k": B["k"], "DkDt": B["DkDt"], "P_k": B["P_k"], "eps": -B["minus_eps"], "T_k": B["T_k"],
                "D_k": B["D_k"], "Pi_k": B["Pi_k"]})
    sub = {k: np.ascontiguousarray(v[js]).astype(np.float32) for k, v in out.items()}
    p = HERE / "caseC_field.npz"
    np.savez_compressed(p, **sub)
    print(f"x {x[js[0]]:.4f}..{x[js[-1]]:.4f}, {js.size} columns (source j {js[0]}..{js[-1]} step {XSTRIDE})")
    print(f"wrote {p.name}: {len(sub)} arrays of shape {sub['x'].shape}, {p.stat().st_size} bytes, sha256 {sha(p)}")
    print("arrays:", " ".join(sub))


if __name__ == "__main__":
    sys.exit(main())
