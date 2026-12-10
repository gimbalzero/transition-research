"""Convert the Princeton Superpipe Pitot files (McKeon et al. 2004) to friction.csv and profiles.csv.

Input: data/sources/superpipe_mckeon2004/<N><v>f.txt (downloaded from smits.princeton.edu/mckeon; gitignored).
Each file has a header (survey number, Re_D, Karman number R+ = Re_tau, friction factor, ...) and 57 rows
y/R, y+, U+, (U_CL - U)/u_tau, corrected with the McKeon & Smits (2002) static-pressure correction and the
Princeton Pitot corrections.  Run:  python3 -I data/superpipe_mckeon2004/make_superpipe.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "data" / "sources" / "superpipe_mckeon2004"
OUT = Path(__file__).resolve().parent
KEYS = [("survey", "Survey number"), ("Re_D", "Reynolds number"), ("Re_tau", "Karman number"),
        ("lambda", "Friction factor"), ("Ubar_ms", "Average velocity"), ("utau_ms", "Friction velocity"),
        ("p_Pa", "Pressure (Pa)"), ("D_m", "Diameter")]


def parse(f):
    t = f.read_text(errors="ignore").replace("\r", "\n")
    h = {}
    for k, lab in KEYS:
        m = re.search(re.escape(lab) + r"[^\t\n]*\t+\s*([-\d.E+]+)", t)
        h[k] = float(m.group(1))
    body = t[t.find("UCL+-U+"):]
    rows = re.findall(r"^\s*(\d+)\t+([-\d.E+]+)\t+([-\d.E+]+)\t+([-\d.E+]+)\t+([-\d.E+]+)", body, re.M)
    return h, [(int(r[0]),) + tuple(float(x) for x in r[1:]) for r in rows]


def main():
    files = sorted(SRC.glob("*f.txt"), key=lambda p: (int(re.match(r"\d+", p.name).group()), p.name))
    files = [f for f in files if f.stat().st_size > 0]
    fr, pr = [], []
    for f in files:
        h, rows = parse(f)
        tag = f.name[:-4]
        fr.append((tag, h))
        for r in rows:
            pr.append((tag, h["Re_D"], h["Re_tau"]) + r)
    with open(OUT / "friction.csv", "w") as o:
        o.write("file,survey,Re_D,Re_tau,lambda,Ubar_ms,utau_ms,p_Pa,D_m\n")
        for tag, h in fr:
            o.write(tag + "," + ",".join(f"{h[k]:.5g}" for k, _ in KEYS) + "\n")
    with open(OUT / "profiles.csv", "w") as o:
        o.write("file,Re_D,Re_tau,point,y_over_R,y_plus,U_plus,UCLplus_minus_Uplus\n")
        for r in pr:
            o.write(f"{r[0]},{r[1]:.5g},{r[2]:.5g},{r[3]},{r[4]:.5g},{r[5]:.5g},{r[6]:.5g},{r[7]:.5g}\n")
    print(len(fr), "files,", len(pr), "profile points")


if __name__ == "__main__":
    sys.exit(main())
