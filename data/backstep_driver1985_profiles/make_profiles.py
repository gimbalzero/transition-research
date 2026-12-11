"""Convert the original Driver & Seegmiller (1985) backward-facing-step tables into CSV files.

Inputs (verbatim copies in raw/, see README.md for provenance):
  raw/bakstp1.dat  LDV profiles, Tables C.5 (roof angle 0 deg) and C.6 (6 deg), 22 stations each
  raw/bakstp2.dat  auxiliary data: Table 1 reattachment, Table 2 C_p, Table 3 C_f, Table 4 Pitot profiles
  raw/tmr_profiles.exp.dat  the TMR extract (5 stations, alpha = 0), used only as a cross-check
Outputs (in this directory):
  profiles_alpha0.csv, profiles_alpha6.csv   one row per LDV point, stresses in units of U_ref^2
  stations.csv                                station list with Ue/Uref and tunnel run number
  cf_table3.csv, cp_table2.csv, reattachment_table1.csv, pitot_table4.csv
Run from anywhere: python -I data/backstep_driver1985_profiles/make_profiles.py  (prints the checks; .log)
"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
NUM = re.compile(r"-?\d*\.\d+")


def lines(name):
    return (RAW / name).read_text().replace("\r", "").splitlines()


# ---------------------------------------------------------------- LDV profiles (bakstp1.dat)
def parse_ldv():
    out, stations = {0: [], 6: []}, []
    alpha = station = x = ue = run = None
    for ln in lines("bakstp1.dat"):
        m = re.search(r"TABLE C\. ([56]).*Station=\s*(\d+)", ln)
        if m:
            alpha = 0 if m.group(1) == "5" else 6
            station = int(m.group(2))
            continue
        m = re.search(r"X/H=\s*(-?[\d.]+)\s+Tunnel Run#=\s*(\d+)\s+Ue/Uref=\s*([\d.]+)", ln)
        if m:
            x, run, ue = float(m.group(1)), int(m.group(2)), float(m.group(3))
            if (alpha, station) not in [(s[0], s[1]) for s in stations]:
                stations.append((alpha, station, x, ue, run))
            continue
        m = re.match(r"^\s+(\d+)\s+(\d+\.\d+)\s", ln)
        if m and alpha is not None and "." in ln:
            lr = int(m.group(1))
            vals = [float(v) for v in NUM.findall(ln[m.end(1):])]
            if len(vals) != 10:
                raise ValueError(f"bad row: {ln!r}")
            y, u, v, uu, vv, uv, uuu, uvv, vuu, vvv = vals
            out[alpha].append(dict(station=station, x_H=x, Ue_Uref=ue, LR=lr, y_H=y, U=u, V=v,
                                   uu=uu / 1e3, vv=vv / 1e3, uv=uv / 1e3,
                                   uuu=uuu / 1e4, uvv=uvv / 1e4, vuu=vuu / 1e4, vvv=vvv / 1e4))
    return out, stations


def write_csv(name, rows, fields, header):
    with open(HERE / name, "w", newline="") as f:
        for h in header:
            f.write(f"# {h}\n")
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{r[k]:.6g}" if isinstance(r[k], float) else r[k]) for k in fields})


ldv, stations = parse_ldv()
F = ["station", "x_H", "Ue_Uref", "LR", "y_H", "U", "V", "uu", "vv", "uv", "uuu", "uvv", "vuu", "vvv"]
for a in (0, 6):
    write_csv(f"profiles_alpha{a}.csv", ldv[a], F, [
        f"Driver & Seegmiller (1985) LDV profiles, roof angle {a} deg (Table C.{5 if a == 0 else 6} of raw/bakstp1.dat)",
        "y_H: distance from the step-side (lower) wall downstream of the step over H = 12.7 mm; the upstream wall is at y_H = 1;"
        " the opposite (top) wall is near y_H = 9",
        "U, V over U_ref (centre-channel velocity near x/H = -4); uu, vv, uv over U_ref^2; triple moments over U_ref^3",
        "uv is the kinematic covariance u'v' (negative in the shear layer); Ue_Uref is the local free-stream velocity"])
write_csv("stations.csv", [dict(alpha=s[0], station=s[1], x_H=s[2], Ue_Uref=s[3], run=s[4]) for s in stations],
          ["alpha", "station", "x_H", "Ue_Uref", "run"], ["LDV stations of raw/bakstp1.dat"])

print("LDV profiles (raw/bakstp1.dat):")
for a in (0, 6):
    xs = sorted({r["x_H"] for r in ldv[a]})
    print(f"  alpha {a}: {len(xs)} stations, {len(ldv[a])} points; x/H = {', '.join(f'{x:g}' for x in xs)}")

# cross-check against the TMR extract (alpha = 0)
tmr, zone = [], None
for ln in lines("tmr_profiles.exp.dat"):
    m = re.search(r'x/H=(-?[\d.]+)', ln)
    if m:
        zone = float(m.group(1))
        continue
    p = ln.split()
    if zone is not None and len(p) == 11 and not ln.startswith(("#", "variables")):
        tmr.append((zone, float(p[1]), [float(v) for v in p[2:7]]))
idx = {(r["x_H"], r["y_H"]): r for r in ldv[0]}
nmatch = nbad = 0
for x, y, (u, v, uu, vv, uv) in tmr:
    r = idx.get((x, y))
    if r is None:
        nbad += 1
        continue
    ok = all(abs(a_ - b_) < 1e-9 for a_, b_ in [(u, r["U"]), (v, r["V"]), (uu / 1e3, r["uu"]),
                                                 (vv / 1e3, r["vv"]), (uv / 1e3, r["uv"])])
    nmatch += ok
    nbad += not ok
print(f"  cross-check with TMR profiles.exp.dat: {nmatch} of {len(tmr)} points identical, {nbad} differ or missing")

# ---------------------------------------------------------------- auxiliary tables (bakstp2.dat)
aux = lines("bakstp2.dat")
aux = aux[next(i for i, l in enumerate(aux) if l.startswith("*****")) + 1:]  # skip the contents list


def block(start_pat, stop_pat):
    i0 = next(i for i, l in enumerate(aux) if re.search(start_pat, l))
    rows = []
    for l in aux[i0 + 1:]:
        if re.search(stop_pat, l):
            break
        rows.append(l)
    return rows


# Table 1 reattachment
t1 = []
for l in block(r"^Table 1\.\s+REATTACHMENT", r"^Table 2\."):
    p = l.replace("+-", " ").split()
    if len(p) == 3:
        try:
            t1.append(dict(roof_angle_deg=float(p[0]), xr_H=float(p[1]), dxr_H=float(p[2])))
        except ValueError:
            pass
write_csv("reattachment_table1.csv", t1, ["roof_angle_deg", "xr_H", "dxr_H"],
          ["Table 1 of raw/bakstp2.dat: reattachment length from oil-flow interferometry (zero C_f)"])

# Table 2 Cp (two sub-tables: step-side wall, opposing wall); columns a=-2,0,6,10 deg; blanks are missing
t2, wall = [], None
i0 = next(i for i, l in enumerate(aux) if l.startswith("Table 2."))
i1 = next(i for i, l in enumerate(aux) if l.startswith("Table 3."))
for l in aux[i0:i1]:
    if "Stepside" in l:
        wall = "step_side"
    elif "Opposing" in l:
        wall = "opposite"
    if wall is None or not re.match(r"^\s*-?\d+\.\d\s", l):
        continue
    x = float(l[:6])
    for k, (c0, c1) in enumerate([(6, 15), (15, 24), (24, 33), (33, 42)]):
        s = l[c0:c1].strip()
        if s:
            t2.append(dict(wall=wall, roof_angle_deg=[-2, 0, 6, 10][k], x_H=x, Cp=float(s)))
write_csv("cp_table2.csv", t2, ["wall", "roof_angle_deg", "x_H", "Cp"],
          ["Table 2 of raw/bakstp2.dat: wall C_p referenced to conditions near x/H = -4 (unshifted)",
           "uncertainty +-0.009 (95%), ERCOFTAC C.30 description"])

# Table 3 Cf with relative uncertainty
t3, a = [], None
for l in aux[i1:]:
    if l.startswith("Table 4"):
        break
    m = re.match(r"^Alpha = (\d+)", l)
    if m:
        a = int(m.group(1))
        continue
    p = l.split()
    if a is not None and len(p) == 3:
        try:
            x, cf, rel = map(float, p)
        except ValueError:
            continue
        t3.append(dict(roof_angle_deg=a, x_H=x, Cf=cf, dCf_over_Cf=rel))
write_csv("cf_table3.csv", t3, ["roof_angle_deg", "x_H", "Cf", "dCf_over_Cf"],
          ["Table 3 of raw/bakstp2.dat: step-side wall C_f, laser oil-flow interferometry, referenced near x/H = -4",
           "x_H = 0 row (Cf = 0, uncertainty 0) is the step corner as listed in the source"])

# Table 4 Pitot profiles: 4a..4d; five column pairs (step-side z=0, -2H, +2H; opposite wall z=0, -2H)
cols = ["step_z0", "step_zm2", "step_zp2", "opp_z0", "opp_zm2"]
t4, integ, tab = [], [], None
for l in aux:
    m = re.match(r"^Table\s*4\.?\s*([abcd])", l)
    if m:
        tab = m.group(1)
        continue
    m = re.search(r"WALL DEFLECTION =\s*([\d.E+-]+)\s+X/H=\s*(-?[\d.]+)", l)
    if m and tab:
        alpha_t, x_t = float(m.group(1)), float(m.group(2))
        continue
    p = l.split()
    if tab and len(p) == 11 and p[0].isdigit():
        j = int(p[0])
        for k, c in enumerate(cols):
            y_, u_ = float(p[1 + 2 * k]), float(p[2 + 2 * k])
            if j == 40:
                integ.append(dict(table=tab, roof_angle_deg=alpha_t, x_H=x_t, profile=c, theta_mm=y_, Ue_ms=u_))
            elif y_ > 0:
                t4.append(dict(table=tab, roof_angle_deg=alpha_t, x_H=x_t, profile=c, J=j, y_mm=y_, U_Ue=u_))
write_csv("pitot_table4.csv", t4, ["table", "roof_angle_deg", "x_H", "profile", "J", "y_mm", "U_Ue"],
          ["Table 4 of raw/bakstp2.dat: Pitot profiles, y_mm from the local wall; step_* on the step-side wall",
           "(upstream wall at x/H = -4), opp_* on the opposite wall; z0 centreline, zm2/zp2 at z/H = -2/+2",
           "rows with y = 0 in the source (padding) are dropped; J = 40 rows (theta, Ue) are in pitot_theta_ue.csv"])
write_csv("pitot_theta_ue.csv", integ, ["table", "roof_angle_deg", "x_H", "profile", "theta_mm", "Ue_ms"],
          ["Table 4 of raw/bakstp2.dat, row J = 40: momentum thickness O(mm) and edge velocity Ue (m/s)"])

print(f"Table 1: {len(t1)} roof angles; alpha 0: x_r/H = "
      + ", ".join(f"{r['xr_H']} +- {r['dxr_H']}" for r in t1 if r["roof_angle_deg"] == 0))
print(f"Table 2: {len(t2)} C_p values")
print(f"Table 3: {sum(r['roof_angle_deg'] == 0 for r in t3)} C_f points (alpha 0), "
      f"{sum(r['roof_angle_deg'] == 6 for r in t3)} (alpha 6)")
print(f"Table 4: {len(t4)} Pitot points in {len({(r['table'], r['profile']) for r in t4})} profiles")
for r in integ:
    print(f"  Table 4{r['table']} alpha {r['roof_angle_deg']:g} x/H {r['x_H']:g} {r['profile']:8s}: "
          f"theta = {r['theta_mm']:.2f} mm, Ue = {r['Ue_ms']:.3f} m/s")
