"""Statistically stationary homogeneous shear turbulence (Sekimoto, Dong & Jimenez 2016): dimensionless ratios per run.

Reads data/sources/hst_sekimoto2016/stats_HST.txt (not committed: the database states no licence; README for the URL and
checksum) and writes runs.csv; paper_tables.csv is a transcription of the paper's Tables II and III, typed in below.
No model, calibration flow or other flow is used or compared here.
    python data/homogeneous_shear_stationary/make_data.py
"""
import csv
import hashlib
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "sources" / "hst_sekimoto2016" / "stats_HST.txt"
SHA256 = "34fe587321d1bd68dabb2ad0b8c7aab742becdb272567524910b7e0529142f8f"
COLUMNS = ("icase nx ny nz inu alp gam ly S cfl ts rez rel utau dxe dye dze q diss eta u v w ox oy oz uv sstar pd cuv "
           "le").split()
FLAG = 0.01                                             # relative disagreement inside the file that is marked

# Table II, p. 15: run, Rez, Nx, Ny, Nz, ST_stat, Re_lambda, S* = S q^2/eps, omega'/S, L_eps/Lz, xi, zeta
TABLE2 = [("L32", 2000, 190, 192, 94, 1706, 47, 6.82, 5.36, 0.41, 0.092, 0.104),
          ("L34", 2000, 190, 384, 94, 1581, 48, 6.97, 5.30, 0.42, 0.095, 0.105),
          ("L38", 2000, 190, 768, 62, 3177, 48, 7.02, 5.34, 0.43, 0.097, 0.106),
          ("L44", 2000, 190, 384, 94, 1570, 48, 7.10, 5.28, 0.43, 0.093, 0.100),
          ("M32", 12500, 766, 512, 254, 1029, 105, 7.53, 10.9, 0.38, 0.101, 0.108),
          ("M34", 12500, 766, 1536, 382, 1953, 111, 7.70, 11.2, 0.41, 0.105, 0.111),
          ("H32", 48000, 2046, 2048, 1022, 334, 243, 7.57, 24.8, 0.45, 0.096, 0.102)]
# Table III, p. 25 (cubic box Axz = Ayz = 1; run2 and run10 are Pumir 1996 as quoted there):
# run, Rez, ST_stat, Re_lambda, S*, B2 = (3 b_ij b_ij / 2)^(1/2), -b12, P/eps, omega'/S
TABLE3 = [("L11", 2600, 802, 52.9, 6.4, 0.452, 0.154, 0.990, 6.38), ("run2", 2632, 210, 51.6, 6.6, 0.446, 0.152, 1.004, 6.05),
          ("M11", 8224, 831, 91.0, 6.9, 0.454, 0.142, 0.989, 10.1), ("run10", 8225, 106, 83.4, 7.1, 0.430, 0.141, 1.000, 9.10)]


def box_class(axz, ayz):
    """the paper's Table I; its long limit "Axz <~ 5" is read as 5 here, and boundaries count as written."""
    if ayz < 0.999:
        return "flat"
    if axz <= 2.001:
        return "short"
    if axz >= 2 * ayz - 0.001:
        return "long"
    return "acceptable" if axz <= 5.01 else "tall_and_long"


def read():
    if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != SHA256:
        raise SystemExit("stats_HST.txt is not the file this was made from (the database may have changed)")
    out = []
    for line in SOURCE.read_text(encoding="latin-1").splitlines():
        if line.strip() and line.lstrip()[0].isdigit():
            values = [float(x) for x in line.split()]
            assert len(values) == len(COLUMNS)
            out.append(dict(zip(COLUMNS, values)))
    return out


def derive(r):
    q = r["u"] ** 2 + r["v"] ** 2 + r["w"] ** 2                       # q^2 = <u_i u_i> = 2k
    b = {"b11": r["u"] ** 2 / q - 1 / 3, "b22": r["v"] ** 2 / q - 1 / 3, "b33": r["w"] ** 2 / q - 1 / 3,
         "b12": -r["uv"] / q}                                        # <uv> < 0 for U = S y; the file lists -uv
    sk = r["S"] * q / 2 / r["diss"]                                   # S k / eps, k = q^2 / 2, ratio of the means
    pe = r["uv"] * r["S"] / r["diss"]
    axz, ayz = r["gam"] / r["alp"], r["ly"] * r["gam"] / (2 * math.pi)
    checks = {"q_column": r["q"] / q - 1, "S*_column": r["sstar"] * r["diss"] / (r["S"] * r["q"]) - 1,
              "P/eps_column": r["pd"] / pe - 1, "Cuv_column": r["cuv"] * r["u"] * r["v"] / r["uv"] - 1,
              "Re_lambda_column": r["rel"] / (r["q"] * math.sqrt(5 * r["inu"] / (3 * r["diss"]))) - 1}
    return dict(axz=axz, ayz=ayz, sk=sk, pe=pe, b=b, checks=checks)


def invariants(b):
    """(xi, zeta) of the paper: 6 zeta^2 = b_ij b_ji, 6 xi^3 = b_ij b_jk b_ki."""
    b11, b22, b33, b12 = (b[k] for k in ("b11", "b22", "b33", "b12"))
    two = b11 ** 2 + b22 ** 2 + b33 ** 2 + 2 * b12 ** 2
    three = b11 ** 3 + b22 ** 3 + b33 ** 3 + 3 * b12 ** 2 * (b11 + b22)
    return math.copysign(abs(three / 6) ** (1 / 3), three), math.sqrt(two / 6)


def table2_match(r, d):
    for name, rez, *_ in TABLE2:
        if abs(d["axz"] - int(name[1])) < 0.05 and abs(d["ayz"] - int(name[2])) < 0.05 and abs(r["rez"] / rez - 1) < 0.02:
            return name
    return ""


def main():
    rows = read()
    head = ("icase Axz Ayz box_class Rez Re_lambda ST_stat dx_over_eta dy_over_eta dz_over_eta Sq2_over_eps_column "
            "Sk_over_eps P_over_eps b11 b22 b33 b12 table2_run file_disagrees_in").split()
    derived = [derive(r) for r in rows]
    with open(HERE / "runs.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        for r, d in zip(rows, derived):
            bad = ";".join(k for k, v in d["checks"].items() if abs(v) > FLAG)
            w.writerow([int(r["icase"]), f"{d['axz']:.3f}", f"{d['ayz']:.3f}", box_class(d["axz"], d["ayz"]),
                        f"{r['rez']:.0f}", f"{r['rel']:.2f}", f"{r['ts']:.0f}", f"{r['dxe']:.2f}", f"{r['dye']:.2f}",
                        f"{r['dze']:.2f}", f"{r['sstar']:.3f}", f"{d['sk']:.3f}", f"{d['pe']:.4f}"]
                       + [f"{d['b'][k]:.4f}" for k in ("b11", "b22", "b33", "b12")] + [table2_match(r, d), bad])
    with open(HERE / "paper_tables.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow("table run Rez ST_stat Re_lambda Sq2_over_eps omega_over_S Leps_over_Lz xi zeta B2 minus_b12 P_over_eps".split())
        for name, rez, _nx, _ny, _nz, ts, rel, s, om, le, xi, ze in TABLE2:
            w.writerow(["II", name, rez, ts, rel, s, om, le, xi, ze, "", "", ""])
        for name, rez, ts, rel, s, b2, b12, pe, om in TABLE3:
            w.writerow(["III", name, rez, ts, rel, s, om, "", "", "", b2, b12, pe])

    # ---- checks, printed without any value of b -------------------------------------------------------------------
    print(f"runs: {len(rows)}; by box class: " + ", ".join(
        f"{c} {sum(box_class(d['axz'], d['ayz']) == c for d in derived)}" for c in
        ("acceptable", "short", "flat", "long", "tall_and_long")))
    print(f"trace b = 0: largest |trace| {max(abs(d['b']['b11'] + d['b']['b22'] + d['b']['b33']) for d in derived):.1e} "
          "(by construction: the diagonal is divided by the sum of the three squares)")
    print(f"P/eps = 2 |b12| S k/eps from the means: largest relative difference "
          f"{max(abs(2 * abs(d['b']['b12']) * d['sk'] / d['pe'] - 1) for d in derived):.1e} (an identity)")
    listed = [abs(abs(d["b"]["b12"]) * r["sstar"] / r["pd"] - 1) for r, d in zip(rows, derived)]
    print(f"the same with the file's own S* and P/eps columns: median {sorted(listed)[len(listed) // 2]:.1e}, over 1 % in "
          f"{sum(x > FLAG for x in listed)} runs, largest {max(listed):.1e}")
    for k in derived[0]["checks"]:
        over = [int(r["icase"]) for r, d in zip(rows, derived) if abs(d["checks"][k]) > FLAG]
        print(f"{k} against the file's other columns: over 1 % in {len(over)} runs {over}")
    print("Table III, P/eps = |b12| S*: relative differences "
          + ", ".join(f"{n} {abs(b12 * s / pe - 1):.1e}" for n, _r, _t, _l, s, _b, b12, pe, _o in TABLE3)
          + " (S* is printed to two digits)")
    print("Table II against the database runs of the same box and Rez (relative difference; xi, zeta from the file's b):")
    for name, rez, _nx, _ny, _nz, ts, rel, s, om, le, xi, ze in TABLE2:
        m = [(r, d) for r, d in zip(rows, derived) if table2_match(r, d) == name]
        if not m:
            print(f"  {name}: no run of this box and Rez in the file")
        for r, d in m:
            x, z = invariants(d["b"])
            print(f"  {name} = icase {int(r['icase'])}: Re_lambda {abs(r['rel'] / rel - 1):.1e}, S* "
                  f"{abs(r['sstar'] / s - 1):.1e}, zeta {abs(z / ze - 1):.1e}, xi {abs(x / xi - 1):.1e}; "
                  f"ST_stat {r['ts']:.0f} in the file, {ts} in the paper")


if __name__ == "__main__":
    main()
