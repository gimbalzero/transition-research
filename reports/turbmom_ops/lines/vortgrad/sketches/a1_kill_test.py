"""Audition vortgrad A1 (SCREEN-GRADE). nu_t = C_n q^(3/2-n) S^(2n) G^(-1/2-n): is C_n flow-independent?
Declared in ../STATE.md before running."""
import csv, pathlib, re
import numpy as np
from scipy.special import erf

ROOT = pathlib.Path(__file__).resolve().parents[5]
D = ROOT / "data"
NS = (0.0, 0.5, 1.5)


def num(path, comment=("%", "#", "*")):
    rows = []
    for l in open(path):
        s = l.strip()
        if not s or s[0] in comment:
            continue
        try:
            rows.append([float(v) for v in s.replace(",", " ").split()])
        except ValueError:
            pass
    n = max(len(r) for r in rows)
    return np.array([r for r in rows if len(r) == n])


def coef(y, U, uv, k, geom="planar", r=None):
    S = np.abs(np.gradient(U, y)); U1 = np.gradient(U, y); U2 = np.gradient(U1, y)
    if geom == "pipe":
        G = np.abs(U2 - U1 / r)
    elif geom == "round":
        G = np.abs(U2 + U1 / np.maximum(r, 1e-12))
    else:
        G = np.abs(U2)
    q = np.sqrt(np.maximum(k, 1e-30))
    nut = np.abs(uv) / np.maximum(S, 1e-30)
    out = {n: nut / (q ** (1.5 - n) * S ** (2 * n) * np.maximum(G, 1e-30) ** (-0.5 - n)) for n in NS}
    return out, S, G


def mask(uv, G, extra):
    m = (np.abs(uv) >= 0.3 * np.abs(uv).max()) & extra
    gmax = G[m].max()
    return m & (G >= 0.1 * gmax)


FLOWS = {}   # name -> (eta, C dict, mask)


def add(name, eta, C, m, kind):
    FLOWS[name] = (eta, C, m, kind)


# ---- channel
for nm, f in (("channel2000", "hoyas_jimenez_Re2000.prof"), ("channel4179", "lozano_jimenez_Re4200.prof")):
    a = num(D / "channel_dns" / f)
    eta, yp, U = a[:, 0], a[:, 1], a[:, 2]
    k = 0.5 * (a[:, 3] ** 2 + a[:, 4] ** 2 + a[:, 5] ** 2); uv = a[:, 10]
    C, S, G = coef(yp, U, uv, k)
    add(nm, eta, C, mask(uv, G, (yp >= 50) & (eta <= 1.0)), "wall")
# ---- pipe
pipes = {}
for Re in (2000, 6000, 12000):
    a = num(D / "pipe_dns" / f"Pipe_profiles_Retau{Re}.dat")
    yp, U = a[:, 0], a[:, 1]
    Rp = yp.max() if yp.max() > 0.9 * Re else Re
    k = 0.5 * (a[:, 3] + a[:, 4] + a[:, 5]); uv = a[:, 6]
    eta = yp / Rp
    C, S, G = coef(yp, U, uv, k, "pipe", r=np.maximum(Rp - yp, 1e-9))
    pipes[Re] = (eta, C, S, G, k, uv, yp)
    add(f"pipe{Re}", eta, C, mask(uv, G, (yp >= 50) & (eta <= 0.4)), "wall")
# ---- BLs
for nm, f, cols in (("ZPG Sillero Re_th 6000", D / "bl_zpg_sillero2013" / "profile_ReTheta_6000.csv", "s"),
                    ("APG Rkein Re_th 6002", D / "apg_bl_dns_rkein2023" / "profile_ReTheta_6002.csv", "a")):
    a = np.genfromtxt(f, delimiter=",", names=True)
    eta, yp, U, uv, k = a["y_over_d99"], a["y_plus"], a["U_plus"], a["uv_plus"], a["k_plus"]
    C, S, G = coef(yp, U, uv, k)
    add(nm, eta, C, mask(uv, G, (yp >= 50) & (eta >= 0.1) & (eta <= 0.7)), "wall")
# ---- round jet (HCG LDA fits); valid to eta ~0.2
a = np.genfromtxt(D / "round_jet_hcg1994" / "profiles_lda.csv", delimiter=",", names=True)
e = a["eta"]; sel = e <= 0.2
C, S, G = coef(e[sel], a["U_Uc"][sel], a["uv_Uc2"][sel], a["k_Uc2"][sel], "round", r=e[sel])
add("round jet HCG", e[sel] / 0.095, C, mask(a["uv_Uc2"][sel], G, e[sel] > 0.01), "free")
# ---- temporal plane jet vRH 2014: U from R79's fit, digitised uv and e^1/2
rows = [r for r in csv.DictReader(l for l in open(D / "plane_jet_temporal" / "vrh2014_fig4.csv") if not l.startswith("#"))]
pc = {p: np.array(sorted((float(r["x"]), float(r["value"])) for r in rows if r["panel"] == p)) for p in "ce"}
xg = np.linspace(0.05, 2.5, 491)
cfit = 0.146
U = np.exp(-(np.log(2) - cfit) * xg ** 2 - cfit * xg ** 4)
uv = np.interp(xg, *pc["c"].T); k = np.interp(xg, *pc["e"].T) ** 2
C, S, G = coef(xg, U, uv, k)
add("temporal plane jet vRH (digitised)", xg, C, mask(uv, G, xg > 0.1), "free")
# ---- plane wake MRE unforced, shape-assisted: Gaussian, uv = S xi f, S 0.060, k from digitised normal stresses
rows = [r for r in csv.DictReader(l for l in open(D / "plane_wake_moser1998" / "fig5_normal_stresses.csv") if not l.startswith("#"))]
comp = {c: np.array(sorted((2 * float(r["y_over_b"]), float(r["value"])) for r in rows if r["case"] == "unf" and r["component"] == c)) for c in ("u2", "v2", "w2")}
xi = np.linspace(0.02, 2.6, 517); f = np.exp(-np.log(2) * xi ** 2)
k = 0.5 * sum(np.interp(xi, *comp[c].T, right=0) for c in comp)
uv = 0.060 * xi * f
C, S, G = coef(xi, f, uv, k)
add("plane wake MRE unf (shape-assisted)", xi, C, mask(uv, G, k > 1e-4), "free")
# ---- mixing layer Rogers-Moser TBL, shape-assisted: erf in y/delta_omega, xi = y/delta_m, delta_omega/delta_m = 4.8
rows = [r for r in csv.DictReader(l for l in open(D / "mixing_layer_rogers_moser1994" / "fig14_normal_stresses.csv") if not l.startswith("#"))]
comp = {c: np.array(sorted((float(r["xi"]) / 4.8, float(r["value"])) for r in rows if r["case"] == "TBL" and r["component"] == c)) for c in ("u2", "v2", "w2")}
yw = np.linspace(-1.2, 1.2, 961); Um = 0.5 * erf(np.sqrt(np.pi) * yw)
k = 0.5 * sum(np.interp(yw, *comp[c].T, left=0, right=0) for c in comp)
X = 0.085 / 1.0226
dF = np.gradient(Um, yw)
I = np.array([np.trapezoid((yw * dF)[j:], yw[j:]) for j in range(len(yw))])
uv = X * I
C, S, G = coef(yw, Um, uv, k)
add("mixing layer RM TBL (shape-assisted)", yw, C, mask(uv, G, k > 1e-4), "free")

# ---------------- report
print("C_n over the masked points: median [min-max] (max/min)")
summ = {}
for name, (eta, C, m, kind) in FLOWS.items():
    line = "%-38s %4s n=" % (name, kind)
    summ[name] = {}
    for n in NS:
        v = C[n][m]
        summ[name][n] = (np.median(v), v.min(), v.max())
        line += " %.1f: %.3g [%.3g-%.3g] (%.2f) |" % (n, np.median(v), v.min(), v.max(), v.max() / v.min())
    print(line + "  pts %d" % m.sum())
print("\nKill rule: (a) wall spread max/min <= 1.5 in each wall flow; (b) each free median within x1.5 of the wall median")
best = None
for n in NS:
    wall = [k for k in FLOWS if FLOWS[k][3] == "wall"]
    free = [k for k in FLOWS if FLOWS[k][3] == "free"]
    a_ok = [summ[k][n][2] / summ[k][n][1] <= 1.5 for k in wall]
    wmed = np.median([summ[k][n][0] for k in wall])
    b_ratio = [summ[k][n][0] / wmed for k in free]
    b_ok = [1 / 1.5 <= r <= 1.5 for r in b_ratio]
    spread_wall = max(summ[k][n][2] / summ[k][n][1] for k in wall)
    print("n = %.1f: (a) %d/%d wall flows ok (worst spread %.2f); wall median %.3g; (b) free/wall %s -> %s" % (
        n, sum(a_ok), len(a_ok), spread_wall, wmed, " ".join("%.2f" % r for r in b_ratio),
        "SURVIVES" if all(a_ok) and all(b_ok) else "fails"))
    if best is None or spread_wall < best[1]:
        best = (n, spread_wall)

# ---------------- blind sub-test (declared: best n by (a), C frozen at the channel-2000 median)
n = best[0]
C0 = summ["channel2000"][n][0]
print("\nBLIND SUB-TEST: n = %.1f, C frozen at channel2000 median %.4f; model nu_t / DNS nu_t" % (n, C0))
for Re, (eta, C, S, G, k, uv, yp) in pipes.items():
    r = C0 / C[n]
    print("  pipe%-6d eta 0.5: %.3f   eta 0.7: %.3f" % (Re, np.interp(0.5, eta, r), np.interp(0.7, eta, r)))
a = num(D / "couette_dns" / "coue986.dat")
yh, yp, U, uv = a[:, 0], a[:, 1], a[:, 2], a[:, 6]
k = 0.5 * (a[:, 3] ** 2 + a[:, 4] ** 2 + a[:, 5] ** 2)
h = yp[-1] / yh[-1]
eta = yp / 986.0
Cc, S, G = coef(yp, U, uv, k)
r = C0 / Cc[n]
print("  couette986 eta 0.2/0.3/0.4/0.5/0.6:", " ".join("%.3f" % np.interp(e, eta, r) for e in (0.2, 0.3, 0.4, 0.5, 0.6)),
      " (eta = y+/986; y/h at the last row %.3f)" % yh[-1])
