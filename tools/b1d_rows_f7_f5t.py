#!/usr/bin/env python3
"""B1D rows for F7 (free shear) and F5 transitional roughness (judged: judge/b1d_f7_f5t_gate.md).

Writes reports/turbmom_ops/b1d/rows_f7_f5t.json from committed data.  Nothing here runs a turbulence model.
Definitions, derivations and the evidence: reports/turbmom_ops/b1d/rows_f7_f5t.md.

    python -I tools/b1d_rows_f7_f5t.py            # writes the file, prints a summary
    python -I tools/b1d_rows_f7_f5t.py --check    # builds and compares with the committed file
"""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FS = DATA / "free_shear_spreading"
OUT = ROOT / "reports" / "turbmom_ops" / "b1d" / "rows_f7_f5t.json"
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

ERF_W = 1.8123876  # y(U*=0.9) - y(U*=0.1) in units of x/sigma, U* = (1 + erf(sigma y/x))/2


def table(path, ncol=2):
    """numeric rows of an AGARD / text file, split into blocks at every non-numeric line."""
    blocks, cur = [], []
    for line in path.read_text(errors="replace").splitlines():
        s = line.split()
        try:
            v = [float(x) for x in s]
        except ValueError:
            v = []
        if len(v) >= ncol:
            cur.append(v[:ncol])
        elif cur:
            blocks.append(np.array(cur))
            cur = []
    if cur:
        blocks.append(np.array(cur))
    return blocks


def width_theta(eta, u):
    """(w, theta) of a mixing-layer profile u = U* (0..1): w between U* = 0.1 and 0.9."""
    o = np.argsort(eta)
    x, u = eta[o], u[o]
    if u[0] > u[-1]:
        x, u = -x[::-1], u[::-1]

    def cross(v):
        k = np.where((u[:-1] - v) * (u[1:] - v) <= 0)[0][0]
        return x[k] + (v - u[k]) / (u[k + 1] - u[k]) * (x[k + 1] - x[k])

    return float(cross(0.9) - cross(0.1)), float(np.trapezoid(u * (1 - u), x))


def mehta_profile(name):
    """(w/delta) of a Mehta / Bell and Mehta similarity profile: mean over the last three stations."""
    f = DATA / name
    bl = [b for b in table(f) if len(b) >= 10 and b[:, 1].max() > 0.9 and b[:, 1].min() < 0.1]
    return float(np.mean([width_theta(b[:, 0], b[:, 1])[0] for b in bl[-3:]]))


def mehta_profile_c02(name):
    """same for the nine-column SHL02 files (zeta, U*, ...)."""
    bl = [b for b in table(DATA / name, 9) if len(b) >= 10]
    return float(np.mean([width_theta(b[:, 0], b[:, 1])[0] for b in bl[-3:]]))


def oster_theta_slope(first=0):
    a = table(DATA / "free_shear_r85/oster1982_shl03/c16.dat")[0]
    return float(np.polyfit(a[first:, 0], a[first:, 1], 1)[0])


def oster_w_theta():
    a = table(DATA / "free_shear_r85/oster1982_shl03/c29.dat")[0]
    w, th = width_theta(a[:, 0], a[:, 1])
    return w / th, th


def wm_spreading():
    """Weygandt and Mehta: S = (Ue/U0) d(b/2)/dx, least squares over the stations x/theta 464-1093."""
    a = table(DATA / "plane_wake_weygandt_mehta1989/stations_mean.dat", 3)[0]
    a = a[a[:, 0] >= 400]
    slope = np.polyfit(a[:, 0], np.sqrt(a[:, 2]) / 2.0, 1)[0]
    return float(np.mean(np.sqrt(a[:, 1])) * slope)


def wcm_spreading():
    rows = list(csv.DictReader((DATA / "plane_wake_wygnanski1986/table2.csv").read_text().splitlines()))
    return [(r["generator"], float(r["Delta0"]) / (2 * float(r["W0"]))) for r in rows if r["forced"] == "0"]


def sources():
    out = []
    for r in csv.DictReader((FS / "sources.csv").read_text().splitlines()):
        flow, kind, rows = r["flow"], r["kind"], []
        x = float(r["x"]) if r["x"] else None
        if kind == "S":
            rows = [(r["ref"], x)]
        elif kind == "S_WM":
            rows = [(r["ref"], wm_spreading())]
        elif kind == "S_W":
            rows = [(f"{r['ref']}:{g}", s) for g, s in wcm_spreading()]
        elif kind == "sigma0":
            rows = [(r["ref"], 0.5 * ERF_W / x)]
        elif kind == "sigma":
            rr = 0.61 if "0.61" in r["ref"] else 0.6
            rows = [(r["ref"], (1 + rr) / (2 * (1 - rr)) * ERF_W / x)]
        elif kind == "theta_fit":
            rows = [(r["ref"], 2.0 * oster_w_theta()[0] * oster_theta_slope())]
        elif kind == "delta_fit":
            if flow == "mixing_r09":
                f = table(DATA / "mixing_layer_mehta1991/SHL02_C06.dat")[-1]
                slope = (f[-1, 1] - f[0, 1]) / (f[-1, 0] - f[0, 0])
                rows = [(r["ref"], 9.5 * mehta_profile_c02("mixing_layer_mehta1991/SHL02_C05.dat") * float(slope))]
            else:
                if "untripped" in r["ref"]:
                    wd = mehta_profile("free_shear_agard/SHL01_C01.dat")
                elif "tripped" in r["ref"]:
                    wd = mehta_profile("free_shear_agard/SHL01_C03.dat")
                else:
                    wd = mehta_profile_c02("mixing_layer_mehta1991/SHL02_C02.dat")
                rows = [(r["ref"], 2.0 * wd * x)]
        for ref, s in rows:
            out.append(dict(flow=flow, group=r["group"], ref=ref, S=float(s), admitted=r["admitted"] == "1",
                            where=r["where"], reason=r["reason"]))
    return out


# flow: (label, primary ref, source file, scored, w_c as a fraction, notes)
F7 = [
    ("plane_jet", "plane jet", "GutmarkWygnanski1976", "data/free_shear_agard/SHL31_planejet.dat", True,
     dict(geometry="plane (m = 0)", kind="jet in still fluid")),
    ("round_jet", "round jet", "HusseinCappGeorge1994", "data/round_jet_hcg1994/profiles_lda.csv", True,
     dict(geometry="axisymmetric (m = 1)", kind="jet in still fluid")),
    ("plane_wake", "plane wake (small deficit)", "MoserRogersEwing1998_unforced", "data/plane_wake_moser1998/README.md", True,
     dict(geometry="plane (m = 0)", kind="small-deficit wake")),
    ("round_wake", "round wake (small deficit)", "JohanssonGeorgeGourlay2003_disk", "data/round_wake_johansson2003/README.md", False,
     dict(geometry="axisymmetric (m = 1)", kind="small-deficit wake")),
    ("mixing_r0", "plane mixing layer, U2/U1 = 0", "WygnanskiFiedler1970", "data/free_shear_spreading/sources.csv", True,
     dict(geometry="plane", kind="mixing layer", r=0.0)),
    ("mixing_r06", "plane mixing layer, U2/U1 = 0.6", "OsterWygnanski1982", "data/free_shear_r85/oster1982_shl03/c16.dat", True,
     dict(geometry="plane", kind="mixing layer", r=0.6)),
    ("mixing_r09", "plane mixing layer, U2/U1 = 0.9", "Mehta1991_r0.9", "data/mixing_layer_mehta1991/SHL02_C06.dat", False,
     dict(geometry="plane", kind="mixing layer", r=0.9)),
]

QUANT = {
    "plane_jet": "S = d y_1/2 / dx (y_1/2 where U = U_axis/2)",
    "round_jet": "S = d r_1/2 / dx (r_1/2 where U = U_axis/2)",
    "plane_wake": "S = (U_inf/u_s) d y_1/2 / dx, u_s the centre-line deficit, limit u_s/U_inf -> 0",
    "round_wake": "S = (U_inf/u_s) d r_1/2 / dx, u_s the centre-line deficit, limit u_s/U_inf -> 0",
    "mixing": "S = ((U1+U2)/(2(U1-U2))) dw/dx, w = distance between U* = 0.1 and 0.9, U* = (U-U2)/(U1-U2)",
}

def cum(y, x):
    return np.concatenate([[0.0], np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(x))])


ROUTE_WINDOW = (0.04, 0.12)   # eta = y/x over which the two jet routes are averaged (as first committed, 12e3334)


def routes():
    """SPEC section 5 rule c: ({flow: [(label, S implied by the source's own other numbers)]}, the same for readings that
    are printed but are no routes, because no source, database or README identifies the file)."""
    out, disclosed = {}, {}
    a = table(DATA / "free_shear_agard/SHL31_planejet.dat", 3)
    u, up, vp, uv = a[0], a[1], a[2], a[4]
    eta = uv[:, 0]
    f = np.interp(eta, u[:, 0], u[:, 2])
    half = f * cum(f, eta) / 2
    nn = np.interp(eta, up[:, 0], up[:, 2]) ** 2 - np.interp(eta, vp[:, 0], vp[:, 2]) ** 2
    k = (eta >= ROUTE_WINDOW[0] - 1e-9) & (eta <= ROUTE_WINDOW[1] + 1e-9)
    out["plane_jet"] = [("stresses and momentum equation with u2-v2", float(0.1 * np.mean(uv[k, 2] / (half + eta * nn)[k]))),
                        ("stresses and thin-layer momentum equation", float(0.1 * np.mean(uv[k, 2] / half[k])))]
    r = np.genfromtxt(DATA / "round_jet_hcg1994/profiles_lda.csv", delimiter=",", names=True)
    e, f, uv = r["eta"], r["U_Uc"], r["uv_Uc2"]
    big_f = cum(f * e, e)
    k = (e >= ROUTE_WINDOW[0] - 1e-9) & (e <= ROUTE_WINDOW[1] + 1e-9)
    out["round_jet"] = []
    for label, nn in (("stresses and momentum equation with u2-v2", r["uu_Uc2"] - r["vv_Uc2"]),
                      ("stresses and thin-layer momentum equation", 0 * f)):
        out["round_jet"].append((label, float(0.094 * np.mean(uv[k] / (f[k] * big_f[k] / e[k] + e[k] * nn[k])))))
    m = np.genfromtxt(DATA / "plane_wake_moser1998/fig4_mean_deficit.csv", delimiter=",", names=True, dtype=None, encoding=None)

    def xf(case):
        k = m["case"] == case
        return float(np.max(m["y_over_yhalf"][k] * m["deficit_over_Us"][k]))

    t = table(DATA / "plane_wake_weygandt_mehta1989/stations_turb.dat", 5)[0]
    out["plane_wake"] = [("Moser et al. unforced: peak -uv = 0.029 over max(xi f)", 0.029 / xf("unforced")),
                         ("Weygandt and Mehta: peak uv at x/theta 722-1064 over max(xi f)",
                          float(np.mean(t[-2:, 4])) / xf("weygandt_mehta"))]
    wf = table(DATA / "free_shear_r85/wygnanski_fiedler1970_shl00/c02.dat")[0]
    w, th = width_theta(wf[:, 0], wf[:, 1])
    c61 = table(DATA / "free_shear_r85/wygnanski_fiedler1970_shl00/c61.dat")[0]
    slope = float(np.polyfit(c61[:, 0], c61[:, 1], 1)[0])
    out["mixing_r0"] = [("Birch and Eggers: sigma = 9", 0.5 * ERF_W / 9)]
    disclosed["mixing_r0"] = [("unlabelled file c02, read as the mean profile", 0.5 * w),
                              ("unlabelled file c61, read as theta(x), times w/theta of c02", 0.5 * slope * w / th)]
    ratio, th = oster_w_theta()
    out["mixing_r06"] = [("Oster and Wygnanski: theta growth, all stations", 2 * ratio * oster_theta_slope(0)),
                         ("Oster and Wygnanski: theta growth from station 3", 2 * ratio * oster_theta_slope(2)),
                         ("Oster and Wygnanski: theta/x of the profile", 2 * ratio * th)]
    return out, disclosed


DECL = {"S-A": "sa.json", "k-omega-2006": "komega2006.json", "principle-c1": "principle-c1.json"}
DECL_ID = {"plane_jet": "S:plane_jet", "round_jet": "S:round_jet", "plane_wake": "S:plane_wake", "mixing_r0": "S:mix0",
           "mixing_r06": "S:mix0.6", "mixing_r09": "S:mix0.9"}
NOT_NAMED = "not named in source read (source cited)"
NOT_READ = "source not read"


def cal_f7(flow):
    """the judged data-set-level declarations in reports/turbmom_ops/constants/calibration/; SST has none (Menter 1994 not read)."""
    out = {}
    for col, f in DECL.items():
        d = json.loads((ROOT / "reports/turbmom_ops/constants/calibration" / f).read_text())
        if DECL_ID.get(flow) in d["calibration_row_ids"]:
            grade = {"S-A": "unverified: secondary source", "principle-c1": "declared",
                     "k-omega-2006": ("data set named in the source" if flow == "plane_wake" else
                                      "flow named in the source, data set not")}[col]
            out[col] = f"cal, {grade} (calibration/{f}, {DECL_ID[flow]})"
        elif col == "k-omega-2006":
            out[col] = NOT_NAMED
        elif col == "S-A":
            out[col] = NOT_READ
        else:
            out[col] = "not a calibration row (calibration/principle-c1.json)"
    out["SST"] = "not known: source not read; not to be read as unseen"
    return out


# design A2.6 and section 19 N2: k_s is an equivalent sand grain, defined by the fully rough asymptote of Nikuradse,
# and both two-equation roughness conditions (Wilcox's S_R) were chosen to match Nikuradse
def cal_f5():
    by_ks = "cal (design section 19 N2: k_s is tied to Nikuradse's asymptote, which the roughness condition was matched to)"
    return {"S-A": NOT_READ, "k-omega-2006": by_ks, "SST": by_ks, "principle-c1": "not a calibration row (no roughness data in the declaration)"}


# stated uncertainty of the sources (fraction of S, 95%); partial (sampling only) figures are recorded, not used
WI = {"round_jet": "partial, not used: HCG 1994 p.38 'sampling error for the mean of approximately 3 % at the outermost radial "
                   "location and 0.7% at the centreline'; p.53: momentum flux recovered to 3 % (LDA). Neither is an uncertainty of S."}


STRESS = {
    "plane_jet": "the thin-layer route gives 0.099 (stated 0.100); the full momentum balance gives 0.082 and sets w_c",
    "round_jet": "the full momentum balance gives 0.091 (stated 0.094); the thin-layer form, which the scored equations use, "
                 "gives 0.103 and sets w_c",
    "mixing_r0": "two unlabelled files of Wygnanski and Fiedler are no routes (judge/b1d_f7_f5t_gate.md, finding 1); counted, "
                 "they would give bands of 22.1% (c02) and 33.9% (c61)",
    "round_wake": "proposal and judge's ruling depart from design 4.1, which keeps a flagged round wake in the score",
}


def build_f7():
    src = sources()
    rc, disclosed = routes()
    rows = []
    for flow, label, primary, sfile, scored, inp in F7:
        adm = [s for s in src if s["flow"] == flow and s["admitted"]]
        vals = [s["S"] for s in adm]
        lo, hi = min(vals), max(vals)
        centre = 0.5 * (lo + hi)
        single = len({s["group"] for s in adm}) < 2
        half = 0.5 * (hi - lo) / centre
        w_ii = 0.0 if single else half
        rt = rc.get(flow, [])
        w_c = max([abs(v - centre) / centre for _, v in rt] + [half if single else 0.0])
        w = max(w_ii, w_c)
        pv = [s["S"] for s in src if s["flow"] == flow and s["ref"].startswith(primary)]
        quant = QUANT.get(flow, QUANT["mixing"])
        notes = [f"centre = mid-range and w_ii = half-range of {len(adm)} admitted values from {len({s['group'] for s in adm})} "
                 f"groups ({lo:.4f} to {hi:.4f})"]
        if flow == "round_wake":
            notes.append("one author group (disk experiment and temporal DNS), so no w_ii; the 2.5-fold difference between its own "
                         "two realisations sets w_c. REPORTED, NOT SCORED")
        if flow == "mixing_r09":
            notes.append("one source, whose author states that r = 0.8 and 0.9 carry the splitter-plate wake and are not "
                         "self-similar. REPORTED, NOT SCORED; no band")
            w = w_c = 0.0
        if flow in STRESS:
            notes.append(STRESS[flow])
        rows.append(dict(
            row_id=f"free_shear.S.{flow}", family="F7", flow=("mixing_layer" if flow.startswith("mixing") else flow), quantity="S", quantity_group=f"free_shear.{flow}",
            quantity_label=f"{label}: {quant}", value_centre=centre,
            row_source_value=(pv[0] if pv else None), value_unit="fraction of the centre",
            parameters={k: v for k, v in inp.items() if k == "r"},
            case_inputs=dict(inp, note="similarity problem with no molecular viscosity and no ambient turbulence: "
                                       "rows_f7_f5t.md sections 2 and 3; no number is read from the reference data"),
            source_file=sfile,
            primary_reference=dict(ref=primary, dataset=sfile, value=(pv[0] if pv else None)),
            other_references=dict(admitted=[dict(ref=s["ref"], group=s["group"], value=round(s["S"], 5), where=s["where"]) for s in adm],
                                  not_admitted=[dict(ref=s["ref"], value=round(s["S"], 5), reason=s["reason"])
                                                for s in src if s["flow"] == flow and not s["admitted"]]),
            wi_source=WI.get(flow, "none stated for S"), w_i=0.0, w_ii=w_ii, w_iii=None, w_c=w_c, w=(w or None),
            w_set=(None if not w else ("w_c" if w_c > w_ii + 1e-12 else "w_ii")),
            routes=[dict(route=a, S=v, from_centre=abs(v - centre) / centre) for a, v in rt],
            not_routes=[dict(reading=a, S=v, from_centre=abs(v - centre) / centre) for a, v in disclosed.get(flow, [])],
            cal=cal_f7(flow),
            flag_non_discriminating=bool(w > 0.25), scored=scored, digitisation_flag=None,
            seen=dict(seen=True, note="our code had scored this flow before the benchmark existed (scorecard free-shear rows)"),
            notes=notes))
    return rows


# -------------------------------------------------------------------------------------------- F5 transitional
def t_points(name):
    return [l.split() for l in (DATA / "rough_wall_transitional" / name).read_text().splitlines() if l.strip() and not l.startswith("#")]


KS_LOW, KS_HIGH = 5.0, 70.0
BARROS_FR = 10.0                                       # onset of fully rough behaviour the source states (10 to 15)
BARROS_KS = {"barros_p05": 53.0e-6, "barros_p10": 33.5e-6, "barros_p15": 21.0e-6}
HALF_H = 0.0125                                        # m, the Naval Academy channel: test section 25 mm


def f5_candidates():
    from b1d_rows import rough_dU                       # the definition of SPEC section 4, as the fully rough rows use it
    c, ex = [], []

    def add(**kw):
        ks = kw["ks_plus"]
        # k_s+ = (k_s/delta) Re_tau by definition; 1% covers the sources' rounding
        assert abs(kw["ks_over_delta"] * kw["Re_tau"] / ks - 1) < 0.01, (kw["id"], kw["ks_over_delta"], kw["Re_tau"], ks)
        if ks < KS_LOW:
            ex.append(dict(id=kw["id"], reason=f"k_s+ = {ks:.2f} < 5 (hydraulically smooth: no roughness to score)"))
        elif ks >= KS_HIGH:
            ex.append(dict(id=kw["id"], reason=f"k_s+ = {ks:.2f} >= 70 (fully rough range)"))
        elif kw.get("in_ks_fit"):
            ex.append(dict(id=kw["id"], reason=f"k_s+ = {ks:.2f} is in the range the source used to fix k_s (circular)"))
        else:
            c.append(kw)

    y = {}
    for l in (DATA / "rough_wall/yang2022_G24_profiles.dat").read_text().splitlines():
        if l.strip() and not l.startswith("#"):
            s = l.split()
            y[(float(s[0]), float(s[1]))] = (float(s[2]), float(s[3]))
    for (ret, kp), (ksp, printed) in sorted(y.items()):
        add(id=f"yang_g24.Retau{ret:g}.kplus{kp:g}", surface="g24", ks_plus=ksp, Re_tau=ret, value=rough_dU(ret, kp),
            definition="SPEC section 4: smooth minus rough U+ at the same Re_tau, mean over 0.2 <= (y-d)/H <= 0.3, d = 0.092 H",
            ks_over_delta=1.05 * 0.1, ks_source="k_s = 1.05 k, the authors' fit to their fully rough asymptote (same surface)",
            src="data/rough_wall/yang2022_G24_profiles.dat", ref="Yang2022", type="DNS",
            note=f"the authors print {printed:.3f}, a shift from ln(y+)/0.4 + 5.2 at one height")
    meta = {"grit": (0.87, "k_s = 0.87 S_z5x5 (Thakkar, Busse and Sandham 2018), matched to the fully rough law at their high k+", "Thakkar2018"),
            "graphite": (4.0 / 3.0, "k_s about (4/3) S_z5x5 (Busse, Thakkar and Sandham 2017), from their fully rough runs", "Busse2017"),
            "g24": None, "sinus018": (None, "k_s = 4.1 k from Chan et al. 2015 (fully rough pipe runs, a different study)", "MacDonald2016")}
    for r in t_points("dns_points.dat"):
        sid, ret, kp, ksp, du = r[0], float(r[1]), float(r[2]), float(r[3]), float(r[4])
        if sid == "g24":
            continue
        ks_k, ks_s, ref = meta[sid]                     # k_s/k; k/delta = k+/Re_tau (the source rescales the surface)
        ks_d = None if ks_k is None else ks_k * (kp / ret)
        if sid == "sinus018":
            ks_d = ksp / ret
            dfn = "mean of smooth minus rough U+ over 40 <= y+ <= the channel half height (minimal-channel source)"
        else:
            dfn = "smooth minus rough centre-line U+ at the same Re_tau (the source's definition; apply it to the model)"
        add(id=f"{sid}.Retau{ret:g}.kplus{kp:g}", surface=sid, ks_plus=ksp, Re_tau=ret, value=du, definition=dfn, ks_over_delta=ks_d,
            ks_source=ks_s, src="data/rough_wall_transitional/dns_points.dat", ref=ref, type="DNS", note="")
    n = {}
    for r in t_points("barros2018_digitized.dat"):
        sid, ksp, du = r[0], float(r[1]), float(r[2])
        n[sid] = n.get(sid, 0) + 1
        ks_d = BARROS_KS[sid] / HALF_H
        add(id=f"{sid}.pt{n[sid]:02d}", surface=sid, ks_plus=ksp, Re_tau=ksp / ks_d, value=du,
            definition="smooth minus rough bulk velocity U_b+ = sqrt(2/C_f) at the same Re_tau (Granville; the source's eq. 4)",
            ks_over_delta=ks_d, ks_source="k_s fixed by the authors on the fully rough data of the same surface (their table 1)",
            src="data/rough_wall_transitional/barros2018_digitized.dat", ref="Barros2018", type="experiment",
            note="digitised by us from figure 3 by marker colour (about +-0.15 in Delta U+, +-3% in k_s+)",
            in_ks_fit=ksp >= BARROS_FR)
    return c, ex


def step5(c, n=6):
    """design section 3 step 5, one parameter p = k_s+, log spaced targets."""
    p = [math.log(x["ks_plus"]) for x in c]
    if len(c) <= n:
        return list(range(len(c)))
    used = []
    for t in np.linspace(min(p), max(p), n):
        k = min((i for i in range(len(c)) if i not in used), key=lambda i: (round(abs(p[i] - t), 12), p[i]))
        used.append(k)
    return sorted(used, key=lambda i: p[i])


def build_f5():
    c, ex = f5_candidates()
    keep = step5(c)
    ex += [dict(id=c[i]["id"], reason="step 5: not the nearest unused candidate to any of the 6 targets")
           for i in range(len(c)) if i not in keep]
    rows = []
    for i in keep:
        x = c[i]
        barros = x["ref"] == "Barros2018"
        w_i = max(0.15, 0.038 * x["value"]) if barros else 0.0
        w = w_i if barros else 0.3
        limits = ["k_s from the same surface at higher k_s+: the row tests the shape of the transition only"]
        if barros:
            limits.append("the band (0.15) equals our own digitisation error (0.15)")
            limits.append("the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper")
        if x["surface"] == "graphite" and x["Re_tau"] < 100:
            limits.append("Re_tau 90: the row also tests the model's smooth channel near relaminarisation")
        if x["ks_over_delta"] >= 0.14:
            limits.append(f"k_s/delta = {x['ks_over_delta']:.2f}: outer-layer similarity doubtful")
        rows.append(dict(
            cal=cal_f5(), dU_definition=("bulk" if barros else "centre_line"), limits=limits,
            row_id=f"rough_channel.dU_trans.{x['id']}", family="F5", flow="rough_wall_transitional", quantity="dU+",
            quantity_group="rough_channel.dU_trans", quantity_label="Delta U+ (roughness function), transitionally rough channel",
            value_centre=x["value"], row_source_value=x["value"], value_unit="absolute (U+)",
            parameters=dict(surface=x["surface"], Re_tau=x["Re_tau"], k_s_plus=x["ks_plus"], k_s_over_delta=x["ks_over_delta"]),
            case_inputs=dict(Re_tau=x["Re_tau"], k_s_over_delta=x["ks_over_delta"], k_s_plus=x["ks_plus"],
                             k_s_source=x["ks_source"], measure=x["definition"],
                             note="channel with both walls rough at the model's zero plane; smooth and rough both solved by the model"),
            source_file=x["src"],
            primary_reference=dict(ref=x["ref"], type=x["type"], dataset=x["src"], value=x["value"]),
            other_references=dict(matched_independent=[]),
            wi_source=("Barros, Schultz and Flack 2018 section 2.1 (author manuscript p.5): 'The overall uncertainty in U + is "
                       "+-3.8% or +-0.15, whichever is greater', calculated at 95% confidence" if barros else
                       "none stated for Delta U+ (source read)" if x["ref"] == "Thakkar2018" else "not read or none stated"),
            w_i=w_i, w_ii=0.0, w_iii=(None if barros else 0.3), w_c=0.0, w=w, w_set=("w_i" if barros else "w_iii"),
            flag_non_discriminating=bool(w > 0.25 * x["value"]), scored=True,
            digitisation_flag=("our digitisation: about +-0.15" if barros else None),
            seen=dict(seen=True, note="our code used this file before the benchmark existed (transitional roughness study)"),
            notes=[n for n in [x["note"]] if n]))
    return rows, ex


def build():
    f7 = build_f7()
    f5, ex = build_f5()
    rows = f7 + f5
    return dict(version="B1D F7 and F5-transitional rows, 2026-12-21, as judged (judge/b1d_f7_f5t_gate.md; grit Re_tau 180 k_s/delta: judge/b1d_f5t_grit180_amendment_gate.md)",
                design="reports/turbmom_ops/b1d/SPEC.md sections 2 to 6; rows_f7_f5t.md",
                rows=rows, excluded=ex,
                counts=dict(rows=len(rows), scored=sum(r["scored"] for r in rows), by_family=dict(F7=len(f7), F5=len(f5)),
                            flagged=[r["row_id"] for r in rows if r["flag_non_discriminating"]]))


def close(a, b):
    if isinstance(a, float) or isinstance(b, float):
        return a is not None and b is not None and abs(a - b) <= 1e-9 * max(1.0, abs(a))
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(close(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(map(close, a, b))
    return a == b


def main():
    d = json.loads(json.dumps(build()))
    if "--check" in sys.argv:
        ok = close(d, json.loads(OUT.read_text()))
        print("rows_f7_f5t.json", "matches" if ok else "DIFFERS")
        sys.exit(0 if ok else 1)
    OUT.write_text(json.dumps(d, indent=1) + "\n")
    for r in d["rows"]:
        w = "-" if r["w"] is None else f"{r['w']:.4f}"
        print(f"{r['row_id']:44s} {r['value_centre']:.5g}  w {w}  {r['value_unit'][:8]} {'' if r['scored'] else 'REPORTED'}"
              f"{' FLAG' if r['flag_non_discriminating'] else ''}")


if __name__ == "__main__":
    main()
