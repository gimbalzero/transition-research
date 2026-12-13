"""Build convdiv_lower.npz from the TMR converging-diverging channel DNS (Laval & Marquillie, Re 12600).

Inputs (not committed; gitignored data/sources/convdiv_laval/, see README for URLs and sha256):
  unz_conv-div-mean-dat/conv-div-mean.dat, unz_conv-div-budgets-dat/conv-div-budgets.dat
  (single-zone ordered BLOCK Tecplot ASCII, I=385 wall-normal points, J=2304 streamwise columns).
Subset: every 3rd streamwise column (j = 0, 3, ..., 2301; 768 columns) and the grid lines i = 0..192
(lower wall to the mid grid line, 193 points). Stored as float32 arrays of shape (768, 193) [x-index, wall-normal
index]. Budget terms are converted to the physical convention 0 = P + T + PS + PD + DV - EPS - C with nu = 1/12600:
DV = nu * viscous_diffusion, EPS = 2 nu * dissipation (the source file holds HALF of eps_ij without nu; see the
source README_budgets_conv_div.txt), C = convective_terms (U_k d<u_i u_j>/dx_k). Untrusted input is parsed as numbers
only. Run from the repository root: python -I data/convdiv_channel_laval_dns/make_subset.py
"""
import hashlib, re, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "sources" / "convdiv_laval"
NU = 1.0 / 12600.0
XSTRIDE, IMAX = 3, 193


def read_block(path):
    raw = path.read_bytes()
    head = raw[:200000].decode("latin-1")
    names = re.findall(r'"([^"]*)"', head[head.upper().index("VARIABLES"):head.index("ZONE")])
    I = int(re.search(r"\bI=\s*(\d+)", head).group(1)); J = int(re.search(r"\bJ=\s*(\d+)", head).group(1))
    m = re.search(r"DATAPACKING=BLOCK\s*\n(\s*DT=\([^)]*\)\s*\n)?", head)
    a = np.array(raw[m.end():].split(), dtype=float)
    assert a.size == len(names) * I * J, (a.size, len(names), I, J)
    return {n: a[k * I * J:(k + 1) * I * J].reshape(J, I) for k, n in enumerate(names)}, I, J


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    fm = SRC / "unz_conv-div-mean-dat" / "conv-div-mean.dat"
    fb = SRC / "unz_conv-div-budgets-dat" / "conv-div-budgets.dat"
    print("source sha256", fm.name, sha(fm)); print("source sha256", fb.name, sha(fb))
    m, I, J = read_block(fm); b, I2, J2 = read_block(fb)
    assert (I, J) == (I2, J2) == (385, 2304)
    assert np.array_equal(m["X"], b["X"]) and np.array_equal(m["Y"], b["Y"])
    assert np.ptp(m["X"], axis=1).max() == 0.0  # grid lines i are vertical: x constant along each column
    sl = (slice(0, J, XSTRIDE), slice(0, IMAX))
    out = {
        "x": m["X"], "y": m["Y"], "U": m["mean_u"], "V": m["mean_v"],
        "dUdx": m["dx_mean_u"], "dUdy": m["dy_mean_u"], "dVdx": m["dx_mean_v"], "dVdy": m["dy_mean_v"],
        "uu": m["reynolds_stress_uu"], "vv": m["reynolds_stress_vv"], "ww": m["reynolds_stress_ww"],
        "uv": m["reynolds_stress_uv"],
    }
    def term(kind, c):
        v = b[f"{kind}_{c}"]
        return {"production": v, "turbulent_transport": v, "pressure_strain": v, "pressure_diffusion": v,
                "viscous_diffusion": NU * v, "dissipation": 2.0 * NU * v, "convective_terms": v}[kind]
    short = {"production": "P", "turbulent_transport": "T", "pressure_strain": "PS", "pressure_diffusion": "PD",
             "viscous_diffusion": "DV", "dissipation": "EPS", "convective_terms": "C"}
    # full uv budget
    for kind, s in short.items():
        out[f"uv_{s}"] = term(kind, "uv")
    # k budget (half trace); PS_k is kept as a check (should be ~0, incompressible)
    for kind, s in short.items():
        out[f"k_{s}"] = 0.5 * (term(kind, "uu") + term(kind, "vv") + term(kind, "ww"))
    # normal-stress dissipation and redistribution (anisotropy work)
    for c in ("uu", "vv", "ww"):
        out[f"{c}_EPS"] = term("dissipation", c)
    for c in ("uu", "vv"):
        out[f"{c}_PS"] = term("pressure_strain", c)
    sub = {k: np.ascontiguousarray(v[sl]).astype(np.float32) for k, v in out.items()}
    np.savez_compressed(HERE / "convdiv_lower.npz", **sub)
    p = HERE / "convdiv_lower.npz"
    print(f"wrote {p.name}: {len(sub)} arrays of shape {sub['x'].shape}, {p.stat().st_size} bytes, sha256 {sha(p)}")
    print("arrays:", " ".join(sub))


if __name__ == "__main__":
    sys.exit(main())
