#!/usr/bin/env python3
"""B1D bands (SPEC section 5) from the source papers and committed data.

`apply(rows)` is called by tools/b1d_rows.py and sets the band fields of rows.json, unrounded.  `main()` writes
reports/turbmom_ops/b1d/bands.json and bands.md from rows.json and prints a summary (validation/turbmom_b1d_bands.log).
Part b is the largest difference from the centre (judge/b1d_spec_draft4_gate.md, ruling 1); the half range is printed
beside it.  Part c is the row's own w_c.  No turbulence model is run.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
B1D = ROOT / "reports" / "turbmom_ops" / "b1d"
ROWS = []            # set by build()
TOL = 0.02  # "within 2% of the row's parameter"
EDITION = 2  # 2: the amendment of 2026-12-22 (SPEC section 12); 1: the first edition, kept in b1d/edition1/


# ---------------------------------------------------------------------------------------------------------
# What the primary sources say.  level: how the number was stated; factor: what the rule does to reach 95%.
def q(src, page, text):
    return dict(source=src, page=page, wording=text)


Q = {
    "HJ2006": q("Hoyas & Jimenez 2006, Phys. Fluids 18, 011702", "011702-1",
                "The rms differences between one-point statistics over the first and second halves of the run are of the "
                "order of 1%, and the asymmetry of the profiles is of the same order."),
    "HJ2008": q("Hoyas & Jimenez 2008, Phys. Fluids 20, 101511", "101511-3",
                "[budgets only] the statistical uncertainty ranges from 4%-5% for B11 and BK, to 1%-2% for the other "
                "three budgets. Nothing is stated for the mean velocity."),
    "LDJ2014": q("Lozano-Duran & Jimenez 2014, Phys. Fluids 26, 011702", "011702-3",
                 "one-standard-deviation error bar has been added to Fig. 1(b) [the indicator function] for case M4200 "
                 "at y+ = 1000. Nothing is stated for U or U_b."),
    "P2024a": q("Pirozzoli 2024, J. Fluid Mech. 989, A5 (arXiv:2407.14104)", "PDF p. 3",
                "the estimated standard deviation in the prediction of the streamwise velocity variance ... (y+ <= 400), "
                "is at most 0.6%."),
    "P2024b": q("Pirozzoli 2024, J. Fluid Mech. 989, A5 (arXiv:2407.14104)", "PDF p. 16, appendix A",
                "[finer radial grid, 30R and 45R pipes] The resulting change in the one-point statistics is well below 1%"),
    "P2021": q("Pirozzoli et al. 2021, J. Fluid Mech. 926, A28 (arXiv:2103.13383)", "PDF p. 5",
               "we can thus quantify the uncertainty due to numerical discretization and limited pipe length to be about "
               "0.3% for the friction coefficient ... [and] the expected sampling error in friction, centerline velocity "
               "and peak velocity variance is about 0.5% [DNS-F]"),
    "P2023": q("Pirozzoli 2023, J. Fluid Mech. 971, A15", "971 A15-5 (section 2)",
               "we find that the sampling and discretization errors are at most 0.3 % for the friction coefficient, 0.5 % "
               "for the mean velocity at the free surface, and 0.6 % for the peak velocity variances."),
    "McK2005": q("McKeon, Zagarola & Smits 2005, J. Fluid Mech. 538, 429 (same Superpipe friction data)", "434",
                 "compared with the experimental accuracy in lambda of +-1.1 %."),
    "HO2024": q("Hoyas & Oberlack 2024, J. Fluid Mech. 987, R9", "987 R9-4",
                "While the standard deviation of the data is below 0.4 % for U, it is considerably larger, up to 7 %, for "
                "the intensities. ... As the number of samples is 85000, the standard error is below 0.1 % in every "
                "statistic presented."),
    "P2014": q("Pirozzoli, Bernardini & Orlandi 2014, J. Fluid Mech. 758, 327", "329",
               "[variances only] the running average of the streamwise velocity variance ranges within a band of no more "
               "that 1% with respect to its final value. Nothing is stated for U or C_f."),
    "LM2018": q("Lee & Moser 2018, J. Fluid Mech. 842, 128 (arXiv:1706.09800)", "figure 10a, appendix A",
                "Standard deviations of estimated statistical quantities due to finite sample size. [mean velocity, case "
                "R500L at the centreline, read from the figure: about 0.045 u_tau, +-0.005; no number is in the text]"),
    "O2025": q("Orlandi, Soldati & Pirozzoli 2025, J. Fluid Mech. 1009, A29", "-",
               "No uncertainty of C_f is stated (text searched)."),
    "CPQS2017": q("Coleman et al. 2017, Flow Turbul. Combust. 99, 553", "section 3",
                  "No number is stated; 'The close agreement [of three codes] points to the accuracy and reliability of "
                  "the DNS data'."),
    "B2017": q("Brethouwer 2017, J. Fluid Mech. 828, 424 (arXiv:1612.00254)", "-",
               "No uncertainty is stated (text searched); burst periods are excluded from the statistics."),
    "X2024": q("Xiao et al. 2024, J. Fluid Mech. 996, A24 (arXiv:2407.18861)", "PDF p. 4, table of flow cases",
               "The standard uncertainty of the friction factor is estimated using a modified batch means method (Russo & "
               "Luchini 2017) [lambda x 1000 +- per cent, per case]"),
    "MP2016": q("Modesti & Pirozzoli 2016, Int. J. Heat Fluid Flow 59, 33 (authors' preprint)", "-",
                "No uncertainty of C_f is stated (text searched). C_f is not defined in the paper. Pr = 0.72 (section 2)."),
    "MP2019": q("Modesti & Pirozzoli 2019, Int. J. Heat Fluid Flow 76, 100 (arXiv:1810.03747)", "-",
                "No uncertainty of C_f is stated (text searched). Pr = 0.71."),
    "Sp1986": q("Spalart 1986, NASA TM-88220", "-", "No uncertainty of R_theta or H is stated (text searched)."),
    "Nik1933": q("Nikuradse 1933 (NACA TM 1292)", "-", "No uncertainty of lambda was found (OCR text searched only)."),
    "Y2022a": q("Yang et al. 2022, J. Fluid Mech. 941, A47 (arXiv:2106.08160)", "PDF pp. 1, 14",
                "both the roughness function (dU+) and the zero-plane displacement can be predicted with +-5% accuracy "
                "using DNS in properly sized minimal channels."),
    "Y2022b": q("Yang et al. 2022", "PDF p. 15",
                "[eight random surfaces, k+ about 50] the 99% uncertainty interval of all values is 0.31 [in dU+]"),
    "Y2022c": q("Yang et al. 2022", "PDF p. 30, appendix B",
                "[sampling, 95%] dU+ +- 0.07, 0.07, 0.05 and 0.03 for minimal channel M1 at Re_tau = 250 ... 1000"),
}
NOT_OBTAINED = {
    "KKH1993": "Kuroda, Kasagi & Hirata 1993 (conference proceedings); the ERCOFTAC case 046 page states no uncertainty",
    "Cor1993": "Corenflos et al. 1993 (proceedings and PhD thesis); the ERCOFTAC case 036 page states no uncertainty "
               "(u_tau on the fixed wall from the uv profile)",
    "Cheng2023": "Cheng et al. 2023, JFM 955 A4 (paywalled; metadata-only at CaltechAUTHORS)",
    "Por2026": "Porpora et al. 2026, AIAA J. (stats files only)",
    "SK1995": "Sumitani & Kasagi 1995, AIAA J. 33(12)",
}


# ---------------------------------------------------------------------------------------------------------
def a_entry(value=0.0, kind="none", quote=None, factor="", note=""):
    d = dict(value=value, kind=kind, factor=factor, note=note)
    if quote:
        d.update(Q[quote])
    return d


def primary(row):
    """(primary reading, {alternative name: reading}).  kind: full | partial | none | not obtained."""
    rid, ref, flow = row["row_id"], row["primary_reference"]["ref"], row["flow"]
    if ref in NOT_OBTAINED:
        return a_entry(kind="not obtained", note=NOT_OBTAINED[ref]), {}
    if ref == "HJ2006":
        if rid.endswith("Re2004"):
            return (a_entry(quote="HJ2006", note="a split-half difference over 'one-point statistics', not a statement on U_b"),
                    {"HJ2006_1pct_is_partial_on_Ub": a_entry(0.02, "partial", "HJ2006", "1% x 2")})
        return a_entry(quote="HJ2008"), {}
    if ref == "LDJ2014":
        return a_entry(quote="LDJ2014"), {}
    if ref == "P2024":
        # C_f 0.3% at fixed flow rate -> U_b+ = sqrt(2/C_f): half of it
        return (a_entry(quote="P2024b", note="a sensitivity bound on one-point statistics, not an uncertainty of U_b+"),
                {"P2024_bound_1pct_is_w_i": a_entry(0.01, "full", "P2024b", "bound as stated"),
                 "P2021_same_code_transferred": a_entry(0.0015, "full", "P2021", "C_f 0.3% -> U_b+ 0.15%")})
    if ref == "P2023":
        return (a_entry(0.003, "full", "P2023", "C_f 0.3% -> U_b+ 0.15%, x 2 (no level stated)"),
                {"P2023_bound_taken_as_95": a_entry(0.0015, "full", "P2023", "as stated")})
    if ref == "McK2004":
        return (a_entry(0.022, "full", "McK2005", "1.1% x 2 (+- with no level)"),
                {"McK_1p1_taken_as_95": a_entry(0.011, "full", "McK2005", "as stated")})
    if ref == "HO2024":
        return (a_entry(0.004, "partial", "HO2024", "standard error 0.1% x 2 on u_c+, C_f = 2/u_c+^2: x 2"),
                {"HO2024_std_of_data_0p4": a_entry(0.016, "partial", "HO2024", "0.4% x 2 on u_c+, then x 2 for C_f")})
    if ref == "LM2018":
        # sigma_U/U_c = 0.045/19.93; C_f = 2/u_c^2: x 2; standard deviation: x 2
        return (a_entry(4 * 0.045 / 19.93, "partial", "LM2018", "sigma(U_c)/U_c = 0.23% (read from a figure), x 2 for C_f, x 2"),
                {})
    if ref == "P2014":
        return a_entry(quote="P2014"), {}
    if ref == "X2024":
        n = row["parameters"]["N"]
        std = {0.25: 0.37, 0.5: 0.27, 1.0: 0.54, 2.0: 0.30, 4.0: 0.73}[n]
        return a_entry(2 * std / 100, "partial", "X2024", f"standard uncertainty {std}% x 2"), {}
    if ref == "Y2022":
        du = row["value_centre"]
        return (a_entry(0.10 * du, "full", "Y2022a", "5% of dU+ x 2 (+- with no level)"),
                {"Yang_5pct_taken_as_95": a_entry(0.05 * du, "full", "Y2022a", "as stated"),
                 "Yang_99pct_realisation_interval": a_entry(0.31, "partial", "Y2022b", "as stated (99%)"),
                 "Yang_sampling_only": a_entry(0.07, "partial", "Y2022c", "as stated (95%)")})
    return a_entry(quote={"O2025": "O2025", "CPQS2017": "CPQS2017", "B2017": "B2017", "MP2016": "MP2016",
                          "MP2019": "MP2019", "Sp1986": "Sp1986", "Nik1933": "Nik1933"}[ref]), {}


# ---------------------------------------------------------------------------------------------------------
# independent references (part b)
def table(path):
    lines = (DATA / path).read_text().splitlines()
    head = lines[0].split(",")
    return [dict(zip(head, ln.split(","))) for ln in lines[1:] if ln.strip()]


def numeric(path, ncol):
    out = []
    for ln in (DATA / path).read_text(errors="replace").splitlines():
        s = ln.split()
        if len(s) >= ncol:
            try:
                out.append([float(x) for x in s])
            except ValueError:
                pass
    return np.array(out)


def slope(x, y, x0):
    """d y / d ln x of the flow's own rows, from the two rows that bracket x0 (or the two nearest)."""
    order = np.argsort(x)
    x, y = np.asarray(x, float)[order], np.asarray(y, float)[order]
    i = int(np.clip(np.searchsorted(x, x0) - 1, 0, len(x) - 2))
    return float((y[i + 1] - y[i]) / math.log(x[i + 1] / x[i]))


def furuichi(c, re_d):
    """lambda from the authors' fit (data/pipe_exp_furuichi2015/README.md)."""
    lam = 0.02
    for _ in range(100):
        x = re_d * math.sqrt(lam)
        u = c["a_plus"] / x
        rhs = (math.log10(x) - 8 * math.sqrt(2) * u * (math.log10(u) + math.log10(4 * math.sqrt(2)))) / (
            2 * math.sqrt(2) * c["kappa"] * math.log10(math.e)) + c["C"]
        lam = 1 / rhs ** 2
    return lam


def independents(row):
    """List of dicts: source, dataset, param, raw, corrected, correction (text)."""
    flow, rid = row["flow"], row["row_id"]
    out = []

    def add(source, dataset, p_ref, p_row, raw, dydlnp, note=""):
        if abs(p_ref / p_row - 1) > TOL:
            return
        corr = raw + dydlnp * math.log(p_row / p_ref)
        out.append(dict(source=source, dataset=dataset, param=p_ref, row_param=p_row, raw=raw, corrected=corr,
                        correction=f"{corr - raw:+.6g} = slope {dydlnp:.4g} x ln({p_row:g}/{p_ref:g}){note}"))

    if flow == "channel":
        fam = [r for r in ROWS if r["flow"] == "channel"]
        x = [r["parameters"]["Re_tau_grid"] for r in fam]
        y = [r["value_centre"] for r in fam]
        p = row["parameters"]["Re_tau_grid"]
        for n in (180, 550, 1000, 2000, 4000):
            a = numeric(f"channel_dns_bpo2014/bpo_chann{n}.dat", 7)
            eta, yp, u = a[:, 0], a[:, 1], a[:, 2]
            ret = float(np.median(yp[eta > 0.2] / eta[eta > 0.2]))
            ub = float(np.trapezoid(np.r_[0.0, u, u[-1]], np.r_[0.0, eta, 1.0]))
            add("Bernardini, Pirozzoli & Orlandi 2014", f"data/channel_dns_bpo2014/bpo_chann{n}.dat", ret, p, ub,
                slope(x, y, p))
        for n in ("0180", "0550", "2000"):
            f = f"channel_dns_lm2015/LM_Channel_{n}_mean_prof.txt"
            a = np.array([[float(v) for v in ln.split()] for ln in (DATA / f).read_text().splitlines()
                          if ln.strip() and not ln.startswith("%")])
            eta, yp, u = a[:, 0], a[:, 1], a[:, 2]
            ret = float(np.median(yp[eta > 0.2] / eta[eta > 0.2]))
            add("Lee & Moser 2015", "data/" + f, ret, p, float(np.trapezoid(np.r_[u, u[-1]], np.r_[eta, 1.0])),
                slope(x, y, p))
    elif flow in ("pipe", "open_channel") and row["quantity"] == "Ub+":
        fam = [r for r in ROWS if r["flow"] == flow and r["quantity"] == "Ub+"]
        x = [r["parameters"]["Re_b"] for r in fam]
        y = [r["value_centre"] for r in fam]
        p = row["parameters"]["Re_b"]
        if flow == "pipe":
            for t in table("pipe_dns_yao2023/yao2023_table.csv"):
                add("Yao et al. 2023", "data/pipe_dns_yao2023/yao2023_table.csv", float(t["Re_b"]), p,
                    math.sqrt(8 / float(t["lambda"])), slope(x, y, p), " (Re_b)")
            for t in table("pipe_dns_wu_moin2008/wu_moin2008_abstract.csv"):
                add("Wu & Moin 2008 (abstract)", "data/pipe_dns_wu_moin2008/wu_moin2008_abstract.csv", float(t["Re_D"]), p,
                    float(t["Re_D"]) / (2 * float(t["R_plus"])), slope(x, y, p), " (Re_b)")
        else:
            for t in table("open_channel_dns_yao2022/yao2022_table1.csv"):
                add("Yao, Chen & Hussain 2022", "data/open_channel_dns_yao2022/yao2022_table1.csv", float(t["Re_b"]), p,
                    float(t["Re_b"]) / float(t["Re_tau"]), slope(x, y, p), " (Re_b)")
    elif row["quantity"] == "lambda" and row["primary_reference"]["ref"] == "McK2004":
        c = {k: float(v) for k, v in table("pipe_exp_furuichi2015/furuichi2015_fit.csv")[0].items()}
        p = row["parameters"]["Re_D"]
        if c["Re_D_min"] <= p <= c["Re_D_max"]:
            add("Furuichi et al. 2015 (authors' fit at this Re_D)", "data/pipe_exp_furuichi2015/furuichi2015_fit.csv", p, p,
                furuichi(c, p), 0.0)
    elif flow == "couette":
        fam = [r for r in ROWS if r["flow"] == "couette"]
        x = [r["case_inputs"]["Re_c"] for r in fam]
        y = [r["value_centre"] for r in fam]
        p = row["case_inputs"]["Re_c"]  # the row's input
        f = "couette_dns_lee_moser2018/LM_Couette_R0500_100PI_mean_prof.txt"
        a = np.array([[float(v) for v in ln.split()] for ln in (DATA / f).read_text().splitlines()
                      if ln.strip() and not ln.startswith("%")])
        eta, yp, u = a[:, 0], a[:, 1], a[:, 2]
        uc = float(np.polyval(np.polyfit(eta[-4:], u[-4:], 1), 1.0))
        add("Lee & Moser 2018 (100 pi box)", "data/" + f, float(yp[-1] / eta[-1]) * uc, p, 2 / uc ** 2, slope(x, y, p))
        if row["primary_reference"]["ref"] == "LM2018":
            # the centre of this row is Lee & Moser's own value; the row source file is the independent one
            own = row["parameters"]["Re_tau"] * row["parameters"]["u_c_plus"]
            add("Pirozzoli, Bernardini & Orlandi 2014", row["source_file"], own, p, row["row_source_value"], slope(x, y, p))
    elif flow == "annulus_axial":
        p, al = row["parameters"]["R_b"], row["parameters"]["alpha"]
        # Wang 2026: Re_f on the half gap, so R_b = 2 Re_f; C_f = 2 (Re_tau/Re_f)^2
        cases = []
        for ln in (DATA / "annulus_wang2026" / "wang2026_cases.dat").read_text().splitlines():
            s = ln.split()
            if s and not ln.startswith("#"):
                cases.append(dict(case=s[0], eta=float(s[1]), ref=float(s[3]), ti=float(s[4]), to=float(s[5])))
        low = next(c for c in cases if c["case"] == "3-6")
        high = next(c for c in cases if c["case"] == "7")
        key = "ti" if ".Cf_i." in rid else "to"
        cf = lambda c: 2 * (c[key] / c["ref"]) ** 2
        n = math.log(cf(high) / cf(low)) / math.log(high["ref"] / low["ref"])  # the flow's own trend, eta = 0.1
        for c in cases:
            if c["eta"] in (0.5, 1.0) and abs(c["eta"] / al - 1) <= TOL:
                add(f"Wang, Zhang & Zhao 2026, case {c['case']} (eta = {c['eta']:g})", "data/annulus_wang2026/wang2026_cases.dat",
                    2 * c["ref"], p, cf(c), n * cf(c), f" (C_f ~ R_b^{n:.3f}, their eta = 0.1 pair)")
    elif flow == "sink_flow":
        # same K, so no correction; the difference is taken against Spalart's own symbol in the same figure
        f = "sink_flow_spalart1986/digitized.csv"
        for t in table(f):
            if t["series"] == "JonesLaunder1972" and t["quantity"] == row["quantity"] and float(t["K"]) == row["parameters"]["K"]:
                c, rel = row["value_centre"], float(t["rel"])
                out.append(dict(source="Jones & Launder 1972 (read off figures 1 and 2 of Spalart 1986)", dataset="data/" + f,
                                param=float(t["K"]), row_param=float(t["K"]), raw=float(t["value"]), corrected=c * (1 + rel),
                                correction=f"centre x (1 {rel:+.4f}), cross against dot in the figure", from_figure=True))
    return out


def part_b(row, ind):
    """The largest |corrected independent value - centre|."""
    if not ind:
        return None
    m = max(abs(i["corrected"] - row["value_centre"]) for i in ind)
    return m if row["value_unit"].startswith("absolute") else m / abs(row["value_centre"])


def part_b_half(row, ind):
    """Half the range, centre included: printed, not used."""
    if not ind:
        return None
    v = [row["value_centre"]] + [i["corrected"] for i in ind]
    half = (max(v) - min(v)) / 2
    return half if row["value_unit"].startswith("absolute") else half / abs(row["value_centre"])


# ---------------------------------------------------------------------------------------------------------
def band(a, wb, wc, floor, keep_floor=False):
    """SPEC section 5.  Returns (band, which part set it).  keep_floor: part b was read off a printed figure, so it may
    widen a band but not take it below the floor."""
    cand = []
    if a["kind"] == "full":
        cand.append((a["value"], "a"))
    if a["kind"] == "partial":
        cand.append((a["value"], "a_partial"))
    if wb is not None:
        cand.append((wb, "b"))
    if wc > 0:
        cand.append((wc, "c"))
    if keep_floor or a["kind"] == "partial" or not (a["kind"] == "full" or wb is not None):
        cand.append((floor, "floor"))
    # ties: the floor, then c, keep the label
    order = dict(floor=4, c=3, a=2, a_partial=1, b=0)
    w, part = max(cand, key=lambda t: (round(t[0], 10), order[t[1]]))
    return float(w), part


def build(rows):
    global ROWS
    ROWS = rows
    out = []
    for row in ROWS:
        a, alts = primary(row)
        ind = independents(row)
        wb = part_b(row, ind)
        wc = float(row["w_c"])
        floor = float(row["w_iii"])
        w, part = band(a, wb, wc, floor, any(i.get("from_figure") for i in ind))
        second = None
        if EDITION == 2 and row["family"] != "F4":
            second = general_band(row)
            w, part, wb, wc = second["w"], second["part"], second["wb"], second["wc"]
        absolute = row["value_unit"].startswith("absolute")
        rel = w / abs(row["value_centre"]) if absolute else w
        flags = []
        if rel > 0.25:
            flags.append("band wider than 25% of the centre")
        if rel < 0.002:
            flags.append("band narrower than 0.2% (solver check is 0.1%)")
        if a["kind"] == "not obtained":
            flags.append("primary paper not obtained")
        if a["kind"] == "partial":
            flags.append("source states a partial (sampling-only) uncertainty")
        alt = {}
        for k, v in alts.items():
            aw, ap = band(v, wb, wc, floor)
            alt[k] = dict(w_i=v["value"], kind=v["kind"], factor=v["factor"], band=aw, set_by=ap)
        ref, rid_ = row["primary_reference"]["ref"], row["row_id"]
        if ref == "CPQS2017" and row["parameters"]["Re"] in (3000.0, 6000.0):
            # other codes of the same paper: P is imposed and fixes Re_tau by the force balance
            codes = [ln.split() for ln in (DATA / "couette_poiseuille" / "coleman2017_table1.dat").read_text().splitlines()
                     if ln.strip() and not ln.startswith("#")]
            re_ = row["parameters"]["Re"]
            vals = []
            for c in codes:
                if float(c[0]) == re_ and abs(float(c[1]) / row["parameters"]["P_table1"] - 1) <= TOL:
                    vals.append((math.sqrt(1 + float(c[2])), c[3]))
            r = [v for v, _ in vals]
            wb_alt = max(r) - min(r)
            aw, ap = band(a, wb_alt, wc, floor)
            alt["CPQS_codes_A_B_C_count_as_independent"] = dict(w_ii=wb_alt, band=aw, set_by=ap)
        if row["flow"] == "annulus_axial" and row["parameters"]["alpha"] == 0.5:
            alt["annulus_alpha0.5_Wang_case2_at_nominal_Rb_5000"] = dict(
                note="Wang case 2 is at R_b 4900, 2.2% below this row's 5010: excluded by 0.2 points; see the .md")
        if rid_ == "superpipe.lambda.4af":
            c = {k: float(v) for k, v in table("pipe_exp_furuichi2015/furuichi2015_fit.csv")[0].items()}
            v = abs(furuichi(c, row["parameters"]["Re_D"]) / row["value_centre"] - 1)
            aw, ap = band(a, v, wc, floor)
            alt["Furuichi_fit_used_below_its_stated_range"] = dict(w_ii=v, band=aw, set_by=ap)
        if rid_ == "pipe.Ub.Re3027":
            # Ahn et al. 2015: Re_D 133000, Re_tau 3008 as quoted by a web search; neither paper nor abstract was read
            v = abs(133000 / (2 * 3008) / row["value_centre"] - 1)
            aw, ap = band(a, v, wc, floor)
            alt["Ahn2015_from_a_search_summary_not_read"] = dict(w_ii=v, band=aw, set_by=ap)
        entry = dict(row_id=row["row_id"], flow=row["flow"], quantity=row["quantity"], centre=row["value_centre"],
                     unit="absolute" if absolute else "fraction of the centre", w_i=a["value"], w_i_level=a["kind"],
                     w_i_source=a.get("source", ""), w_i_page=a.get("page", ""), w_i_wording=a.get("wording", ""),
                     w_i_conversion=a["factor"], w_i_note=a["note"], w_ii=wb, w_ii_half_range=part_b_half(row, ind),
                     w_ii_sources=ind, w_c=wc, floor=floor,
                     band=w, set_by=part, flags=flags, alternative_readings=alt)
        if second is not None:
            # the readings a source allows were worked out on the first edition's parts
            entry.update(set_aside=second["set_aside"],
                         interpolated=[dict(source=n, difference=d, error=u, counts=c)
                                       for c, group in ((True, second["counted"]), (False, second["rejected"]))
                                       for n, d, u in group])
        out.append(entry)
    return out


SET_ASIDE_REASON = ("set aside (SPEC section 3): the source gives equal wall stresses at Re_q 4800 where that relation "
                    "needs 4950, and contradicts the Couette rows by 24 to 26 percent; both walls together")


def apply(rows):
    """Set the band fields of the rows of rows.json (called by tools/b1d_rows.py)."""
    for row, e in zip(rows, build(rows)):
        if e.get("set_aside"):
            row.update(scored=False, reported_reason=SET_ASIDE_REASON)
        if EDITION == 2 and row["row_id"] in STRESS_C:
            row["w_c"] = e["w_c"]
        said = f"{e['w_i_source']}, {e['w_i_page']}: \"{e['w_i_wording']}\"" if e["w_i_source"] else ""
        row.update(wi_source=e["w_i_level"], w_i=e["w_i"], w_ii=e["w_ii"] or 0.0, w=e["band"],
                   w_set=dict(a="w_i", a_partial="w_i_partial", b="w_ii", c="w_c", floor="w_iii")[e["set_by"]],
                   w_i_note="; ".join(t for t in (said, e["w_i_conversion"], e["w_i_note"]) if t),
                   flag_non_discriminating=any("wider" in f for f in e["flags"]), band_flags=e["flags"])


def pct(x, absolute=False):
    if x is None:
        return "-"
    return f"{x:.3f}" if absolute else f"{100 * x:.3g}%"


def write_md(E):
    L = ["# B1D bands (SPEC section 5)" + (", edition 2" if EDITION == 2 else ""), "",
         "Generated by `tools/b1d_bands.py` from `rows.json`, which holds the same bands unrounded; do not edit by hand. The "
         "reading notes are in [bands_notes.md](bands_notes.md), the ruling in `../judge/b1d_spec_draft4_gate.md`.", "",
         "Columns: a = the primary source (kind: full, partial = sampling only, none, not obtained), b = largest "
         "difference between the centre and an independent source, c = the source against itself (where it can set the band). Bands are fractions of the centre, "
         "except dU+ (absolute).", ""]
    flows = []
    for e in E:
        if e["flow"] not in flows:
            flows.append(e["flow"])
    for f in flows:
        L += [f"## {f}", "", "| row | a (kind) | b | half range (not used) | c | floor | band | set by | other readings (band) |",
              "|---|---|---|---|---|---|---|---|---|"]
        for e in [x for x in E if x["flow"] == f]:
            ab = e["unit"] == "absolute"
            a = f"{pct(e['w_i'], ab)} ({e['w_i_level']})" if e["w_i_level"] in ("full", "partial") else e["w_i_level"]
            alt = "; ".join(f"{k} {pct(v['band'], ab)}" for k, v in e["alternative_readings"].items() if "band" in v)
            L.append(f"| {e['row_id']} | {a} | {pct(e['w_ii'], ab)} | {pct(e['w_ii_half_range'], ab)} | {pct(e['w_c'], ab) if e['w_c'] else '-'} | "
                     f"{pct(e['floor'], ab)} | **{pct(e['band'], ab)}** | {e['set_by']} | "
                     f"{alt or '-'} |")
        L.append("")
    L += ["## Independent values used (part b) and their corrections", "",
          "| row | source | parameter (row) | value | correction | corrected | row centre |", "|---|---|---|---|---|---|---|"]
    for e in E:
        for i in e["w_ii_sources"]:
            L.append(f"| {e['row_id']} | {i['source']} | {i['param']:.6g} ({i['row_param']:.6g}) | {i['raw']:.6g} | "
                     f"{i['correction']} | {i['corrected']:.6g} | {e['centre']:.6g} |")
    if EDITION == 2:
        L += ["", "## Interpolated references (part b)", "",
              "| row | source | difference | interpolation error | counts |", "|---|---|---|---|---|"]
        for e in E:
            ab = e["unit"] == "absolute"
            for i in e.get("interpolated", []):
                L.append(f"| {e['row_id']} | {i['source']} | {pct(i['difference'], ab)} | {pct(i['error'], ab)} | "
                         f"{'yes' if i['counts'] else 'no'} |")
        L += ["", "Set aside, reported and not scored: " + ", ".join(e["row_id"] for e in E if e.get("set_aside")) + "."]
    L += ["", "## Source wording", "", "| key | source | page | wording |", "|---|---|---|---|"]
    for k, v in Q.items():
        L.append(f"| {k} | {v['source']} | {v['page']} | {v['wording']} |")
    L += ["", "## Primary papers not obtained", ""] + [f"- {v}" for v in NOT_OBTAINED.values()]
    (B1D / "bands.md").write_text("\n".join(L) + "\n")


# ---------------------------------------------------------------------------------------------------------
# Edition 2 (SPEC section 5 part b as amended; judge/b1d_target_amendment_gate_final.md and b1d_limits_rulings.md):
# an independent source of the same flow whose cases span the row in every input (inside the convex hull of its cases)
# is also carried to the row by interpolation.  An interpolated reference does not take a limit below the floor.  "An
# interpolated difference counts only if the interpolation's error is smaller than the limit it would replace.  The error
# is the largest of its printed uncertainty and, where the row source spans the same points, the error of the same
# interpolation on the row source's own values.  It is tested in the variable the interpolation uses (ln Re for flows
# with one input); for the annulus radius ratio, in the ratio and in its logarithm."
SET_ASIDE = ("cp_corenflos.Retau_fixed.couette_type.typcou4", "cp_corenflos.Retau_moving.couette_type.typcou4")
STRESS_C = {"cp_corenflos.Retau_fixed.poiseuille_type": ("typpoi5", "fixed"),        # part c route of the draft
            "cp_corenflos.Retau_fixed.intermediate_type": ("typint5", "fixed"),
            "cp_corenflos.Retau_moving.poiseuille_type": ("typpoi5", "moving")}


def interp1(p, ps, vs):
    """Linear in ln p between the bracketing cases; uncertainty = distance to a quadratic through three neighbours
    (to linear in p where the source has two cases).  None outside the cases: no extrapolation."""
    o = np.argsort(ps)
    ps, vs = np.asarray(ps, float)[o], np.asarray(vs, float)[o]
    ps, first = np.unique(ps, return_index=True)
    vs = vs[first]
    if len(ps) < 2 or not ps[0] * (1 - 1e-9) <= p <= ps[-1] * (1 + 1e-9):
        return None
    x, lx = math.log(p), np.log(ps)
    v = float(np.interp(x, lx, vs))
    if len(ps) == 2:
        return v, abs(float(np.interp(p, ps, vs)) - v)
    i = int(np.clip(np.argmin(np.abs(lx - x)), 1, len(ps) - 2))
    return v, abs(float(np.polyval(np.polyfit(lx[i - 1:i + 2], vs[i - 1:i + 2], 2), x)) - v)


def interp2(pt, pts, vs, weights=False):
    """Barycentric over the Delaunay triangles of the source's cases; None outside their convex hull."""
    from scipy.spatial import Delaunay
    pts = np.asarray(pts, float)
    lo, span = pts.min(0), np.ptp(pts, axis=0)
    q, z = (pts - lo) / span, (np.asarray(pt, float) - lo) / span
    tri = Delaunay(q)
    i = int(tri.find_simplex(z))
    if i < 0:
        return None
    t = tri.transform[i]
    b = t[:2] @ (z - t[2])
    w = np.r_[b, 1 - b.sum()]
    if weights:
        return w, tri.simplices[i]
    return float(w @ np.asarray(vs, float)[tri.simplices[i]])


def own_error(p, ref_ps, own, row_value):
    """The same interpolation on the row source's own values: its values at the source's two bracketing cases,
    interpolated back to the row in ln Re.  None where the row source does not span those cases."""
    ref_ps = np.unique(np.asarray(ref_ps, float))
    i = int(np.clip(np.searchsorted(ref_ps, p) - 1, 0, len(ref_ps) - 2))
    pair = ref_ps[i:i + 2]
    o = sorted(own)
    op, ov = np.array([a for a, _ in o], float), np.array([b for _, b in o], float)
    if len(op) < 2 or pair[0] < op[0] * (1 - 1e-9) or pair[1] > op[-1] * (1 + 1e-9):
        return None
    at_pair = np.interp(np.log(pair), np.log(op), ov)                    # ln Re: the variable interp1 uses
    return abs(float(np.interp(math.log(p), np.log(pair), at_pair)) - row_value)


def mean_profile(f, skip="%"):
    return np.array([[float(v) for v in ln.split()] for ln in (DATA / f).read_text().splitlines()
                     if ln.strip() and not ln.startswith(skip)])


def channel_sources():
    bpo, lm = [], []
    for n in (180, 550, 1000, 2000, 4000):
        a = numeric(f"channel_dns_bpo2014/bpo_chann{n}.dat", 7)
        eta, yp, u = a[:, 0], a[:, 1], a[:, 2]
        bpo.append((float(np.median(yp[eta > 0.2] / eta[eta > 0.2])),
                    float(np.trapezoid(np.r_[0.0, u, u[-1]], np.r_[0.0, eta, 1.0]))))
    for f in ([f"channel_dns_lm2015/LM_Channel_{n}_mean_prof.txt" for n in ("0180", "0550", "2000")]
              + [f"wall_budget_dns/channel_lee_moser/LM_Channel_{n}_mean_prof.dat" for n in ("1000", "5200")]):
        a = mean_profile(f)
        eta, yp, u = a[:, 0], a[:, 1], a[:, 2]
        lm.append((float(np.median(yp[eta > 0.2] / eta[eta > 0.2])),
                   float(np.trapezoid(np.r_[u, u[-1]], np.r_[eta, 1.0]))))
    return {"Bernardini, Pirozzoli & Orlandi 2014": bpo, "Lee & Moser 2015": lm}


def pipe_sources():
    """{name: [(Re_b, U_b+)]}"""
    yao = [(float(t["Re_b"]), math.sqrt(8 / float(t["lambda"]))) for t in table("pipe_dns_yao2023/yao2023_table.csv")]
    sp = sorted({(float(t["Re_D"]), math.sqrt(8 / float(t["lambda"]))) for t in table("superpipe_mckeon2004/friction.csv")})
    dns = [(r["parameters"]["Re_b"], r["value_centre"]) for r in ROWS if r["flow"] == "pipe" and r["quantity"] == "Ub+"]
    khoury = []
    for n in (180, 360, 550, 1000):
        a = numeric(f"wall_budget_dns/pipe_el_khoury/pipe_{n}.dat", 7)
        y_r, yp, shear = a[:, 0], a[:, 1], -a[:, 6]                  # y+ from the wall, dU+/dy+
        u = np.r_[0.0, np.cumsum(0.5 * (shear[1:] + shear[:-1]) * np.diff(yp))]
        ret = float(np.median(yp[y_r > 0.2] / y_r[y_r > 0.2]))
        ub = 2.0 * float(np.trapezoid(u * (1.0 - y_r), y_r))
        khoury.append((2.0 * ret * ub, ub))
    return {"El Khoury et al. 2013": khoury, "Yao et al. 2023": yao, "McKeon et al. 2004 Superpipe": sp, "Pirozzoli 2024": dns}


def general_refs(row):
    """[(source, value at the row in the row's quantity, interpolation uncertainty, error on the row source's own
    values or None)]"""
    flow, rid, q_ = row["flow"], row["row_id"], row["quantity"]
    ref = row["primary_reference"]["ref"]
    out = []

    def one(name, p, cases, own, to_row=lambda v: v, own_p=None):
        """own: the row source's (parameter, value in the interpolated variable); own_p: the row's own value there."""
        got = interp1(p, [c[0] for c in cases], [c[1] for c in cases])
        if got:
            v, u = got
            err = None if own is None else own_error(p, [c[0] for c in cases], own, own_p)
            out.append((name, to_row(v), abs(to_row(v + u) - to_row(v)),
                        None if err is None else abs(to_row(own_p + err) - to_row(own_p))))

    if flow == "channel":
        own = [(r["parameters"]["Re_tau_grid"], r["value_centre"]) for r in ROWS if r["flow"] == "channel"
               and r["primary_reference"]["ref"] == ref]
        for name, cases in channel_sources().items():
            one(name, row["parameters"]["Re_tau_grid"], cases, own, own_p=row["value_centre"])
    elif flow == "pipe" and q_ == "Ub+" or ref == "McK2004":
        lam = q_ == "lambda"
        p = row["parameters"]["Re_D" if lam else "Re_b"]
        to_row = (lambda u: 8 / u ** 2) if lam else (lambda u: u)
        own = "McKeon et al. 2004 Superpipe" if lam else "Pirozzoli 2024"
        sources = pipe_sources()
        mine = math.sqrt(8 / row["value_centre"]) if lam else row["value_centre"]
        for name, cases in sources.items():
            if name != own:
                one(name, p, cases, sources[own], to_row, mine)
        c = {k: float(v) for k, v in table("pipe_exp_furuichi2015/furuichi2015_fit.csv")[0].items()}
        if c["Re_D_min"] <= p <= c["Re_D_max"]:
            v = furuichi(c, p)
            out.append(("Furuichi et al. 2015 fit", v if lam else math.sqrt(8 / v), 0.0, None))
    elif flow == "open_channel":
        cases = [(float(t["Re_b"]), float(t["Re_b"]) / float(t["Re_tau"]))
                 for t in table("open_channel_dns_yao2022/yao2022_table1.csv")]
        own = [(r["parameters"]["Re_b"], r["value_centre"]) for r in ROWS if r["flow"] == "open_channel"]
        one("Yao, Chen & Hussain 2022", row["parameters"]["Re_b"], cases, own, own_p=row["value_centre"])
    elif flow == "couette":
        groups = {}
        for r in ROWS:
            if r["flow"] == "couette":
                g = r["primary_reference"]["ref"]
                groups.setdefault("P2014" if g == "LM2018" else g, []).append(
                    (r["case_inputs"]["Re_c"] if g != "LM2018" else r["parameters"]["Re_tau"] * r["parameters"]["u_c_plus"],
                     math.sqrt(2 / (r["value_centre"] if g != "LM2018" else r["row_source_value"]))))
        own = "P2014" if ref == "P2014" else ref
        for name, cases in groups.items():
            if name != own:
                one(dict(P2014="Pirozzoli et al. 2014", HO2024="Hoyas & Oberlack 2024").get(name, name),
                    row["case_inputs"]["Re_c"], cases, groups.get(own), lambda u: 2 / u ** 2,
                    math.sqrt(2 / row["value_centre"]))
    elif flow == "annulus_axial":
        cases = [ln.split() for ln in (DATA / "annulus_wang2026" / "wang2026_cases.dat").read_text().splitlines()
                 if ln.strip() and not ln.startswith("#")]
        al, rb = row["parameters"]["alpha"], row["parameters"]["R_b"]
        k = 4 if ".Cf_i." in rid else 5
        vs = [2 * (float(c[k]) / float(c[3])) ** 2 for c in cases]
        v = interp2((al, math.log(rb)), [(float(c[1]), math.log(2 * float(c[3]))) for c in cases], vs)
        if v is not None:
            alt = interp2((math.log(al), math.log(rb)), [(math.log(float(c[1])), math.log(2 * float(c[3]))) for c in cases], vs)
            orl = numeric("annulus_dns/orlandi2025_axial.dat", 5)     # the row source: r_i, alpha, R_b, Cf_i, Cf_o
            ov = orl[:, 3 if ".Cf_i." in rid else 4]
            errs = []
            for f in (lambda x: x, np.log):
                got = interp2((float(f(al)), math.log(rb)),
                              [(float(f(float(c[1]))), math.log(2 * float(c[3]))) for c in cases], vs, weights=True)
                if got is None:
                    continue
                w, idx = got
                at = np.interp([float(f(float(cases[i][1]))) for i in idx], f(orl[:, 1]), ov)
                errs.append(abs(float(w @ at) - row["value_centre"]))
            out.append(("Wang, Zhang & Zhao 2026", v, float("nan") if alt is None else abs(alt - v),
                        max(errs, default=None)))
    elif ref == "Cheng2023":
        cp = {r["row_id"].split(".")[-1]: r for r in ROWS if r["primary_reference"]["ref"] == "CPQS2017"}
        tau = {k: r["parameters"]["tau_APG_over_tau_FPG"] for k, r in cp.items()}

        def zeroed(a, b):
            wa = -tau[b] / (tau[a] - tau[b])
            return wa * cp[a]["value_centre"] + (1 - wa) * cp[b]["value_centre"]

        cases = [(3000.0, cp["C3000a"]["value_centre"]), (6000.0, zeroed("C6000a", "C6000b")),
                 (12000.0, zeroed("C12000a", "C12000b"))]
        rec = row["parameters"]["Re"] * math.cos(math.radians(row["parameters"]["theta_c_deg"]))
        own = [(r["parameters"]["Re"] * math.cos(math.radians(r["parameters"]["theta_c_deg"])), math.log(r["value_centre"]))
               for r in ROWS if r["primary_reference"]["ref"] == "Cheng2023"]
        one("Coleman et al. 2017 at zero residual stress", rec, [(p, math.log(v)) for p, v in cases], own, math.exp,
            math.log(row["value_centre"]))
    elif ref == "CPQS2017":
        cases = []
        for ln in (DATA / "couette_poiseuille_cheng2023" / "cheng2023_table1.dat").read_text().splitlines():
            s = ln.split()
            if s and not ln.startswith("#") and s[1] == "DNS" and float(s[0]) >= 4000:   # turbulent DNS only
                cases.append((float(s[0]) * math.cos(math.radians(float(s[3]))), math.log(float(s[2]))))
        one("Cheng et al. 2023 (DNS cases)", row["parameters"]["Re"], cases, None, math.exp)
    elif ref == "Cor1993":
        kk = []
        for n, uf, um in (("cp1", 148.0, 79.0), ("cp2", 152.0, 49.0), ("cp3", 154.0, 17.7)):
            a = numeric(f"couette_poiseuille_kkh/kkh_{n}.dat", 7)
            y, u = a[:, 0], a[:, 1]
            uw = float(next(r for r in ROWS if r["row_id"] == f"cp_kkh.Retau_fixed.{n.upper()}")["case_inputs"]["Uw_delta_over_nu"])
            kk.append((math.log(2 * uw), math.log(float(np.sum(0.5 * (u[1:] + u[:-1]) * np.diff(y))) * uf),
                       uf if "_fixed." in rid else um))
        pt = (math.log(row["case_inputs"]["Re_w"]), math.log(row["case_inputs"]["Re_q"]))
        v = interp2(pt, [(a, b) for a, b, _ in kk], [c for *_, c in kk])
        if v is not None:
            out.append(("Kuroda, Kasagi & Hirata", v, float("nan"), None))
    return out


def stress_route(rid):
    """Corenflos (SPEC section 5 part c): nu dU/dy - <uv>, straight line over 0.1 <= y/h <= 0.9, extrapolated to the
    wall.  Returns u_tau by this route over the tabulated one, minus 1."""
    name, wall = STRESS_C[rid]
    h, nu = 0.0297, 1.5e-5
    cases = {ln.split()[0]: [float(v) for v in ln.split()[1:]] for ln in
             (DATA / "couette_poiseuille_corenflos" / "corenflos_cases.dat").read_text().splitlines()
             if ln.strip() and not ln.startswith("#")}
    case = dict(typpoi5="poiseuille_type", typint5="intermediate_type")[name]
    re_q, _, _, um, uf = cases[case]
    a = numeric(f"couette_poiseuille_corenflos/corenflos_{name}.dat", 9)
    a = a[np.argsort(a[:, 0])]
    y, u, uv = a[:, 0], a[:, 1], a[:, 7]
    have = np.isfinite(u)
    du = np.gradient(u[have], y[have])
    sel = np.isfinite(uv) & (y >= 0.1) & (y <= 0.9)
    stress = uv[sel] - nu * re_q * nu / h / (h * uf ** 2) * np.interp(y[sel], y[have], du)
    line = np.polyfit(y[sel], stress, 1)
    est = math.sqrt(abs(float(np.polyval(line, 1.0 if wall == "fixed" else 0.0)))) * uf
    return est / (uf if wall == "fixed" else um) - 1


def general_band(row):
    """The edition-2 limit of one wall-bounded row (never an F4 row): a dict of the parts."""
    rid = row["row_id"]
    absolute = row["value_unit"].startswith("absolute")
    a, _ = primary(row)
    old_ind = independents(row)
    scale = 1.0 if absolute else abs(row["value_centre"])
    old_b = part_b(row, old_ind)
    own_c = float(row.get("w_c_edition1", row["w_c"]))
    wc = abs(stress_route(rid)) if rid in STRESS_C else own_c
    floor = float(row["w_iii"])
    figure = any(i.get("from_figure") for i in old_ind)
    if rid in SET_ASIDE:
        w, part = band(a, old_b, own_c, floor, figure)
        return dict(set_aside=True, w=w, part=part, wb=old_b, wc=own_c, counted=[], rejected=[], stress=None,
                    spec_floor=None)
    # "the limit it would replace": the row's limit without any interpolated reference
    without, _ = band(a, old_b, wc, floor, figure)
    counted, rejected = [], []
    for n, v, u, own in general_refs(row):
        err = max([x / scale for x in (u, own) if x is not None and x == x], default=0.0)
        (counted if err < without else rejected).append((n, abs(v - row["value_centre"]) / scale, err))
    wb = max([d for _, d, _ in counted] + ([old_b] if old_b is not None else []), default=None)
    w, part = band(a, wb, wc, floor, figure or bool(counted))
    spec_floor, _ = band(a, wb, wc, floor, figure)
    return dict(set_aside=False, w=w, part=part, wb=wb, wc=wc, counted=counted, rejected=rejected,
                stress=wc if rid in STRESS_C else None, spec_floor=spec_floor)


def general_table(rows, out_path):
    """The table of the amendment, from the first edition's rows; every wall-bounded row but F4 (never listed)."""
    global ROWS
    ROWS = rows
    table_ = []
    for row in rows:
        if row["family"] == "F4":
            continue
        g = general_band(row)
        diffs, rejected = g["counted"], g["rejected"]
        top = max(diffs, key=lambda d: d[1], default=None)
        aside = g["set_aside"]
        table_.append(dict(row_id=row["row_id"], old=float(row["w"]), new=None if aside else g["w"],
                           set_by="set aside" if aside else g["part"],
                           below_floor_if_allowed=g["spec_floor"], stress_route=g["stress"],
                           interpolated=[dict(source=n, difference=d, error=u, counts=True) for n, d, u in diffs]
                           + [dict(source=n, difference=d, error=u, counts=False) for n, d, u in rejected],
                           largest=None if top is None else top[0],
                           absolute=row["value_unit"].startswith("absolute")))
    f = lambda x, ab: "-" if x is None else (f"{x:.3f}" if ab else f"{100 * x:.2f}%")
    L = ["# Limits under the general part b (edition 2), every wall-bounded row (F4 left out)", "",
         "Generated by `python tools/b1d_bands.py --general-b <this file>` from the first edition's rows; do not edit. "
         "In force as edition 2 of rows.json. Differences and limits are fractions of the centre, except dU+ "
         "(absolute). `span` = inside the convex hull of the source's cases; no extrapolation. An interpolated difference "
         "counts only if the interpolation's error is smaller than the limit it would replace. Interpolated references "
         "widen a limit but do not take it below the floor; the last column shows what SPEC's floor rule would give "
         "where that differs. Admitted sources: channel, Bernardini, Pirozzoli & Orlandi 2014 and Lee & Moser 2015; pipe, "
         "El Khoury et al. 2013, Yao et al. 2023, McKeon et al. 2004 (Superpipe), Pirozzoli 2024 and Furuichi et al. 2015 "
         "(fit); open channel, Yao, Chen & Hussain 2022; plane Couette, Pirozzoli et al. 2014, Hoyas & Oberlack 2024 and "
         "Lee & Moser 2018; annulus, Wang, Zhang & Zhao 2026; Couette-Poiseuille, Coleman et al. 2017, Cheng et al. 2023 "
         "(DNS from Re 4000) and Kuroda, Kasagi & Hirata; already within 2% and counted as before, Wu & Moin 2008 and "
         "Jones & Launder 1972. Free-shear and transitional rows are built by another tool, which already takes every "
         "admitted realisation; they are not listed.", "",
         "| row | limit now | interpolated sources: difference (interpolation error) | part c (stress) | new limit | set by | "
         "if it could go below the floor |", "|---|---|---|---|---|---|---|"]
    for e in table_:
        ab = e["absolute"]
        src = "; ".join(f"{i['source']} {f(i['difference'], ab)} (error {f(i['error'], ab)}"
                        f"{'' if i['counts'] else ', DOES NOT COUNT'})" for i in e["interpolated"]) or "-"
        low = e["below_floor_if_allowed"]
        L.append(f"| {e['row_id']} | {f(e['old'], ab)} | {src} | {f(e['stress_route'], ab)} | "
                 f"{'not scored' if e['new'] is None else '**' + f(e['new'], ab) + '**'} | {e['set_by']} | "
                 f"{f(low, ab) if low is not None and e['new'] is not None and abs(low - e['new']) > 1e-9 else '-'} |")
    scored = [e for e in table_ if e["new"] is not None]
    ch = [e for e in scored if abs(e["new"] - e["old"]) > 5e-5]
    L += ["", f"Rows listed {len(table_)}, scored {len(scored)}; widened {sum(e['new'] > e['old'] for e in ch)}, "
          f"narrowed {sum(e['new'] < e['old'] for e in ch)}."]
    count = {}
    for e in scored:
        count[e["set_by"]] = count.get(e["set_by"], 0) + 1
    L.append("Set by: " + ", ".join(f"{k} {count[k]}" for k in sorted(count)) + " (F4's two rows, floor, not included).")
    out_path = Path(out_path)
    out_path.write_text("\n".join(L) + "\n")
    out_path.with_suffix(".json").write_text(json.dumps(table_, indent=1) + "\n")
    print("\n".join(L[-2:]))


def main():
    rows = json.loads((B1D / "rows.json").read_text())["rows"]
    E = build(rows)
    assert all(abs(e["band"] - r["w"]) <= 1e-9 * r["w"] for e, r in zip(E, rows)), "rows.json holds other bands"
    (B1D / "bands.json").write_text(json.dumps(dict(
        rule="reports/turbmom_ops/b1d/SPEC.md section 5", generated_by="tools/b1d_bands.py",
        status="judged: judge/b1d_spec_draft4_gate.md" if EDITION == 1 else
        "edition 2: judge/b1d_target_amendment_gate_final.md, judge/b1d_limits_rulings.md", quotes=Q, not_obtained=NOT_OBTAINED, rows=E), indent=1) + "\n")
    write_md(E)
    print(f"rows {len(E)}")
    count = {}
    for e in E:
        count[e["set_by"]] = count.get(e["set_by"], 0) + 1
    print("set by: " + ", ".join(f"{k} {count[k]}" for k in sorted(count)))
    print(f"rows with an independent source: {sum(e['w_ii'] is not None for e in E)}")
    print("bands wider than the floor: %d; narrower: %d" % (sum(e["band"] > e["floor"] + 1e-12 for e in E),
                                                            sum(e["band"] < e["floor"] - 1e-12 for e in E)))
    for e in E:
        ab = e["unit"] == "absolute"
        alts = " ".join(f"{k}={v['band']:.6g}" for k, v in e["alternative_readings"].items() if "band" in v)
        print(f"{e['row_id']:58s} a={e['w_i']:.6g}({e['w_i_level']}) b={'-' if e['w_ii'] is None else format(e['w_ii'], '.6g')} "
              f"half={'-' if e['w_ii_half_range'] is None else format(e['w_ii_half_range'], '.6g')} "
              f"c={e['w_c']:.6g} band={e['band']:.6g}{' abs' if ab else ''} {e['set_by']} {alts}")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--general-b":
        general_table(json.loads((B1D / "edition1" / "rows.json").read_text())["rows"], sys.argv[2])
    else:
        main()
