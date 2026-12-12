"""Sketch S13 (SCREEN-GRADE): between-class factor F = (S/sqrt k)_spatial / (S/sqrt k)_temporal, axis (A) and peak (B)."""
import csv, pathlib
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[5]; D = ROOT / "data"
rd = lambda p: [r for r in csv.DictReader(l for l in open(p) if not l.startswith("#"))]
# GW76 table
blocks, cur, name = {}, [], None
for l in open(D / "free_shear_agard" / "SHL31_planejet.dat"):
    if l.startswith("# eta"):
        if name: blocks[name] = np.array(cur)
        name, cur = l.split()[-1], []
    elif not l.startswith("#") and l.strip():
        cur.append([float(v) for v in l.split()])
blocks[name] = np.array(cur)
x = np.linspace(0, 2.2, 221); g = lambda k: np.interp(x, blocks[k][:, 1], blocks[k][:, 2])
kGW = 0.5 * (g("u'")**2 + g("v'")**2 + g("w'")**2)
st = rd(D / "plane_jet_spatial_stanley2002" / "fig12_13_dns.csv")
sv = lambda q: np.array([float(r["value"]) for r in st if r["quantity"] == q])
kST = 0.5 * (sv("uu")**2 + sv("vv")**2 + sv("ww")**2); kSTc = 0.5 * (sv("uu")**2 + (sv("vv") / 1.2)**2 + sv("ww")**2)
rv = rd(D / "plane_jet_temporal" / "vrh2014_fig4.csv"); ev = np.array([float(r["value"]) for r in rv if r["panel"] == "e"])
rc = rd(D / "plane_jet_temporal" / "cimarelli2021_fig4.csv"); U0 = float(rc[0]["U"])
kC = np.array([0.5 * (float(r["u_rms"])**2 + float(r["v_rms"])**2 + float(r["w_rms"])**2) for r in rc]) / U0**2
er = rd(D / "plane_jet_temporal_er2023" / "fig4a.csv"); kEr = np.mean([float(r["K0_over_u0sq"]) for r in er if float(r["t_over_Tref"]) <= 80])
mre = rd(D / "plane_wake_moser1998" / "fig5_normal_stresses.csv")
def mrek(case):
    comp = {c: sorted((float(r["y_over_b"]), float(r["value"])) for r in mre if r["case"] == case and r["component"] == c) for c in ("u2", "v2", "w2")}
    yy = np.linspace(0, 1.2, 121)
    k = 0.5 * sum(np.interp(yy, *np.array(comp[c]).T) for c in comp)
    return k[0], k.max()
src = {  # name: (class, S, k_axis, k_peak or None)
    "GW76 (S 0.100)": ("spatial", 0.100, kGW[0], kGW.max()),
    "Stanley DNS (S 0.105 band mid; v' as published)": ("spatial", 0.105, kST[0], kST.max()),
    "Stanley DNS (v' -20%)": ("spatial", 0.105, kSTc[0], kSTc.max()),
    "vRH 2014": ("temporal jet", 0.0715, ev[0]**2, (ev**2).max()),
    "Cimarelli 2021": ("temporal jet", 0.0711, kC[0], kC.max()),
    "Er 2023 (centreplane only)": ("temporal jet", 0.059, kEr, None),
    "MRE unforced": ("temporal wake", 0.060, *mrek("unf")),
    "MRE weakly forced": ("temporal wake", 0.105, *mrek("wf")),
}
print("%-48s %-14s %6s %7s %7s  A:S/sqrt(k_ax)  B:S/sqrt(k_pk)" % ("source", "class", "S", "k_ax", "k_pk"))
A, B = {}, {}
for n, (c, S, ka, kp) in src.items():
    A.setdefault(c, []).append(S / ka**0.5)
    if kp is not None: B.setdefault(c, []).append(S / kp**0.5)
    print("%-48s %-14s %6.4f %7.4f %7s  %.3f          %s" % (n, c, S, ka, "%.4f" % kp if kp else "  -  ", S / ka**0.5, "%.3f" % (S / kp**0.5) if kp else "-"))
print("\nbetween-class factor F = median(spatial) / median(temporal)")
for lab, d in (("A axis", A), ("B peak", B)):
    sp = np.median(d["spatial"])
    for tl, keys in (("jets", ["temporal jet"]), ("jets+wakes", ["temporal jet", "temporal wake"])):
        t = np.median(sum((d[k] for k in keys), []))
        print("  %-7s temporal=%-11s F = %.2f" % (lab, tl, sp / t))
# mixing length per sqrt(k) at xi = 1 from the identities with one Gaussian shape (nu/(Us yh) = tau/|f'|)
xi = 1.0; f = np.exp(-np.log(2) * xi**2); fp = 2 * np.log(2) * xi * f
xs = np.linspace(0, 1, 2001); F_ = np.trapezoid(np.exp(-np.log(2) * xs**2), xs)
print("\nmixing length per sqrt(k) at xi = 1 (Gaussian f): l_k = nu_t/(sqrt(k_ax) y_half)")
for n, (c, S, ka, kp) in src.items():
    nu = (S * xi * f if c != "spatial" else 0.5 * S * f * F_) / fp
    print("  %-48s %.3f" % (n, nu / ka**0.5))
