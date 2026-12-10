"""Result 95 target: ZPG boundary-layer C_f(Re_theta) and H(Re_theta), Re_theta 4000-50000 (see README.md).
Step 1 (needs the gitignored download): python3 -I make_targets.py <dir with Osterlund SW*.txt>  -> osterlund_cases.csv
Step 2 (always): python3 -I make_targets.py  -> targets.csv (from osterlund_cases.csv and ../bl_hrtf_vallikivi2015)."""
import csv
import glob
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
KAPPA, C = 0.384, 4.127                  # Nagib, Chauhan & Monkewitz (2007), table 1, Coles-Fernholz 2 (modified)
KAPPA_O, C_O = 0.384, 4.08               # Osterlund (1999) eq. (3.50), KTH oil film only
STATIONS = [4000, 8000, 15000, 27000, 50000]
CF_BAND = 1.5                            # % stated oil-film accuracy (Nagib et al.); alternate reading 3%
H_BAND = 2.0                             # % R95 criterion


def cf_ncm(rt):
    return 2.0 * (np.log(rt) / KAPPA + C) ** -2


def cf_ost(rt):
    return 2.0 * (np.log(rt) / KAPPA_O + C_O) ** -2


def read_osterlund(src):
    rows = []
    for f in sorted(glob.glob(str(Path(src) / "SW*.txt"))):
        d = {}
        for line in open(f, errors="replace"):
            p = line.strip().split("\t")
            if len(p) == 2 and p[0].endswith(":"):
                try:
                    d[p[0][:-1]] = float(p[1])
                except ValueError:
                    pass
        rows.append(dict(name=Path(f).stem, X=d["X"], U_e=d["Ue"], Re_theta=d["Retheta"], cf=d["cf"],
                         H=d["delta*"] / d["theta"]))
    rows.sort(key=lambda r: r["Re_theta"])
    with open(HERE / "osterlund_cases.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["name", "X_m", "U_e_m_s", "Re_theta", "cf", "H"])
        for r in rows:
            w.writerow([r["name"], f"{r['X']:.1f}", f"{r['U_e']:.4f}", f"{r['Re_theta']:.1f}", f"{r['cf']:.6g}", f"{r['H']:.5f}"])


def fit_c(rt, H):
    """One-constant fit H = 1/(1 - c sqrt(C_f/2)) with C_f from the primary relation (least squares in 1 - 1/H)."""
    s = np.sqrt(cf_ncm(rt) / 2.0)
    return float(np.sum((1.0 - 1.0 / H) * s) / np.sum(s * s))


def load():
    o = list(csv.DictReader(open(HERE / "osterlund_cases.csv")))
    O = np.array([[float(r["Re_theta"]), float(r["cf"]), float(r["H"])] for r in o])
    h = [r for r in csv.DictReader(open(HERE.parent / "bl_hrtf_vallikivi2015" / "properties.csv"))]
    Hh = np.array([[float(r["Re_Theta"]), float(r["Cf"]), float(r["H"])] for r in h if float(r["Re_Theta"]) < 60000])
    return O, Hh, h


def targets():
    O, Hh, h = load()
    cO, cH = fit_c(O[:, 0], O[:, 2]), fit_c(Hh[:, 0], Hh[:, 2])
    c = 0.5 * (cO + cH)
    Hf = lambda rt, cc: 1.0 / (1.0 - cc * np.sqrt(cf_ncm(rt) / 2.0))
    out = []
    for rt in STATIONS:
        hr = {}
        for probe in ("NSTAP", "Pitot"):
            P = np.array([[float(r["Re_Theta"]), float(r["Cf"])] for r in h if r["probe"] == probe])
            hr[probe] = float(np.exp(np.interp(np.log(rt), np.log(P[:, 0]), np.log(P[:, 1])))) if P[0, 0] <= rt else float("nan")
        out.append(dict(Re_theta=rt, cf=cf_ncm(rt), cf_osterlund=cf_ost(rt), cf_hrtf_nstap=hr["NSTAP"],
                        cf_hrtf_pitot=hr["Pitot"], H=Hf(rt, c), H_osterlund_fit=Hf(rt, cO), H_hrtf_fit=Hf(rt, cH)))
    return out, dict(c=c, c_osterlund=cO, c_hrtf=cH)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        read_osterlund(sys.argv[1])
    out, cc = targets()
    with open(HERE / "targets.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        keys = list(out[0])
        w.writerow(keys)
        for r in out:
            w.writerow([f"{r[k]:.6g}" for k in keys])
    print(f"H fit constant c: Osterlund {cc['c_osterlund']:.4f}, HRTF (Re_theta < 60000) {cc['c_hrtf']:.4f}, target (mean) {cc['c']:.4f}")
    for r in out:
        sp_cf = [100 * (r[k] / r["cf"] - 1) for k in ("cf_osterlund", "cf_hrtf_nstap", "cf_hrtf_pitot")]
        sp_H = [100 * (r[k] / r["H"] - 1) for k in ("H_osterlund_fit", "H_hrtf_fit")]
        print(f"Re_theta {r['Re_theta']:6d}  C_f {r['cf']:.6f}  (Osterlund fit {sp_cf[0]:+.2f}%, HRTF NSTAP {sp_cf[1]:+.2f}%, "
              f"Pitot {sp_cf[2]:+.2f}%)  H {r['H']:.4f}  (KTH fit {sp_H[0]:+.2f}%, HRTF fit {sp_H[1]:+.2f}%)")
