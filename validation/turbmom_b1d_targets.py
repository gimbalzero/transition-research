"""B1D targets checked against their own data.

Every centre in reports/turbmom_ops/b1d/rows.json is recomputed by a second route wherever the committed data allow one:
the velocity profile, the force balance, or another tabulated quantity of the same run. No turbulence model is solved.
Reason: the supersonic channel centres were read from a file header whose definition differs from the profile's
(judge/b1d_spec_draft2_gate.md, finding 1). A row whose two routes differ by more than its band half-width is flagged.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
DATA = ROOT / "data"
DOC = json.loads((ROOT / "reports/turbmom_ops/b1d/rows.json").read_text())
ROWS = DOC["rows"]
lines, flagged, none = [], [], []


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import b1d_bands  # noqa: E402

def emit(s):
    print(s, flush=True)
    lines.append(s)


def num(path):
    out = []
    for ln in Path(path).read_text(errors="replace").splitlines():
        try:
            v = [float(x) for x in ln.replace(",", " ").split()]
        except ValueError:
            continue
        if len(v) > 1:
            out.append(v)
    n = max(len(v) for v in out)
    return np.array([v for v in out if len(v) == n])


def closed(y, f, y0=0.0, f0=0.0, y1=1.0):
    """Profile with the wall value added and the last value carried to y1."""
    if y[0] > y0:
        y, f = np.r_[y0, y], np.r_[f0, f]
    if y[-1] < y1:
        y, f = np.r_[y, y1], np.r_[f, f[-1]]
    return y, f


def report(r, second, route, absolute=False):
    c, w = r["value_centre"], r["w"]
    d = second - c if absolute else second / c - 1.0
    bad = abs(d) > w * 1.005               # w_c rows sit on their own closure error, to the quadrature used
    if bad:
        flagged.append(r["row_id"])
    dtxt = f"{d:+.3f}" if absolute else f"{100 * d:+.2f}%"
    wtxt = f"{w:.2f}" if absolute else f"{100 * w:.1f}%"
    emit(f"  {r['row_id']:<48s} centre {c:<10.5g} second {second:<10.5g} diff {dtxt:>8s} band {wtxt:>5s} "
         f"{'FLAG' if bad else 'ok'}  [{route}]")


def by(prefix):
    return [r for r in ROWS if r["row_id"].startswith(prefix)]


def src(r):
    return ROOT / r["source_file"]


emit("== pipe, Superpipe, open channel: bulk velocity from the profile ==")
for r in by("pipe.Ub"):
    from turbmom import data as D
    p = D._pipe(src(r))
    y, u = closed(p.eta, p.U)
    report(r, 2 * np.trapezoid(u * (1 - y), y), "profile integral")
prof = {}
for ln in (DATA / "superpipe_mckeon2004/profiles.csv").read_text().splitlines()[1:]:
    s = ln.split(",")
    prof.setdefault(s[0], []).append([float(x) for x in s[1:]])
head = (DATA / "superpipe_mckeon2004/profiles.csv").read_text().splitlines()[0].split(",")
iy, iyp, iu = (head.index(h) - 1 for h in ("y_over_R", "y_plus", "U_plus"))
for r in by("superpipe"):
    a = np.array(prof[r["parameters"]["file"]])
    y, yp, u = a[:, iy], a[:, iyp], a[:, iu]
    # below the first probe point: a log-law fill from y+ = 30, a linear-to-log step below it (a sliver of the area)
    yy = np.geomspace(1e-6, y[0], 400)[:-1]
    ypf = yy * yp[0] / y[0]
    uf = np.minimum(ypf, u[0] + np.log(np.maximum(ypf, 1e-9) / yp[0]) / 0.41)
    yf = np.geomspace(y[0], min(y[-1], 1.0), 4000)
    u = PchipInterpolator(np.log(y), u)(np.log(yf))
    y, u = closed(np.r_[yy, yf[1:]], np.r_[np.maximum(uf, 0), u[1:]])
    ub = 2 * np.trapezoid(u * (1 - y), y)
    report(r, 8 / ub ** 2, "profile integral, log fill below the first point")
for r in by("open_channel"):
    from turbmom import data as D
    p = D._open_channel(src(r))
    y, u = closed(p.eta, p.U)
    report(r, np.trapezoid(u, y), "profile integral")

emit("\n== channel, Couette: the centre is itself a profile integral or limit; the wall slope must be 1 in wall units ==")
for r in by("channel.Ub") + by("couette.Cf"):
    from turbmom import data as D
    f = src(r)
    p = D._channel(f, "x", re_from_grid=True) if r["flow"] == "channel" else D._couette(f)
    k = np.flatnonzero((p.yp > 0) & (p.yp < 1.0))
    s = float(np.mean(p.U[k] / p.yp[k])) if len(k) else float("nan")
    emit(f"  {r['row_id']:<48s} U+/y+ below y+ = 1: {s:.4f}   last y/h {p.eta[-1]:.4f}")

emit("\n== Couette-Poiseuille: force balance, 2 P Re^2 = Re_tau,1^2 - s Re_tau,2^2 ==")
kk = {}
for r in by("cp_kkh"):
    kk.setdefault(r["row_id"].split(".")[-1], {})["m" if "moving" in r["row_id"] else "f"] = r
for n, d in kk.items():
    ci = d["f"]["case_inputs"]
    G = 2 * ci["minus_dP_dx_delta_over_rhoUw2"] * ci["Uw_delta_over_nu"] ** 2
    report(d["f"], np.sqrt(G - d["m"]["value_centre"] ** 2), "force balance with the other wall")
    report(d["m"], np.sqrt(G - d["f"]["value_centre"] ** 2), "force balance with the other wall")
    a = num(src(d["f"]))
    y, u = a[:, 0], a[:, 1]
    k = np.argsort(-y)[:3]
    c = np.polyfit(y[k] - y[k][0], u[k], 2)
    report(d["m"], d["f"]["value_centre"] * np.sqrt(abs(c[1]) / d["f"]["value_centre"]), "wall slope of the profile")
for r in by("cp_cpqs"):
    ci = r["case_inputs"]
    a = num(src(r))
    ratio = a[-1, 6] / a[0, 6]
    report(r, ci["Re_Uw_h_over_nu"] * np.sqrt(2 * ci["P"] / (1 - ratio)), "force balance, P from the paper")

emit("\n== rotating channel: the two walls against the tabulated mean ==")
rc = {}
for r in by("rotating_channel"):
    rc.setdefault((r["case_inputs"]["Re_b"], r["case_inputs"]["Ro"]), {})["u" if "unstable" in r["row_id"] else "s"] = r
for k, d in rc.items():
    m = d["u"]["parameters"]["Re_tau_mean"]
    report(d["u"], np.sqrt(2 * m ** 2 - d["s"]["value_centre"] ** 2), "tabulated mean and the other wall")
    report(d["s"], np.sqrt(2 * m ** 2 - d["u"]["value_centre"] ** 2), "tabulated mean and the other wall")

emit("\n== rotating pipe: lambda = 32 (Re_tau/Re_b)^2 ==")
for r in by("rotating_pipe"):
    p = r["parameters"]
    report(r, 32 * (p["Re_tau"] / p["Re_b"]) ** 2, "Re_tau and Re_b of the file")

emit("\n== curved channel: wall slope of the mean velocity ==")
for r in by("curved_channel"):
    a = num(src(r))
    y, u, reb = a[:, 1], a[:, 2], r["case_inputs"]["Re_b"]          # column 2 is where U is stored
    if "concave" in r["row_id"]:
        y, u = (1 - y)[::-1], u[::-1]
    y, u = np.r_[0, y[y > 1e-12]], np.r_[0, u[y > 1e-12]]
    report(r, 2 * (u[1] - u[0]) / (y[1] - y[0]) / reb, "first-cell slope")

emit("\n== injection and suction: wall slope and bulk velocity of the profile ==")
a = num(DATA / "channel_injection_suction/sumitani_kasagi_bs.dat")
um = np.trapezoid(a[:, 1], a[:, 0]) / (a[-1, 0] - a[0, 0])
for r in by("injection"):
    s = (a[1, 1] - a[0, 1]) / (a[1, 0] - a[0, 0]) if "blown" in r["row_id"] else (a[-2, 1] - a[-1, 1]) / (a[-1, 0] - a[-2, 0])
    report(r, 2 * s / um ** 2, "first-cell slope, profile bulk velocity")

emit("\n== supersonic channel and pipe: C_f = 2 tau_w/(rho_b u_b^2) and Re_b = 2 rho_b u_b h/mu_w from the profile ==")
emit("  (since 2026-12-21 the channel centres come from this same integral, so for them this is a reproduction, not a second")
emit("   route; the pipe centres are the source's printed values and are an independent check of the definition. The total-stress")
emit("   fit is a second route for all seven.)")
for r in by("compressible"):
    a, ch = num(src(r)), "channel" in r["row_id"]
    rho = a[:, 10] ** 2 if ch else a[:, 10]
    y, u = closed(a[:, 0], a[:, 3])
    _, rho = closed(a[:, 0], rho, f0=1.0)
    w = np.ones_like(y) if ch else 2 * (1 - y)
    rb = np.trapezoid(rho * w, y)
    m = np.trapezoid(rho * u * w, y)
    report(r, 2 * rb / m ** 2, "profile integral")
    ret = a[-1, 1] / a[-1, 0]
    # second route: the wall stress implied by the total stress, fitted by tau (1 - y/h) through quadrature on y/h
    yy, dudy = a[:, 0], np.gradient(a[:, 3], a[:, 1])
    turb = rho[-len(yy) - 1:-1] * a[:, 9] * (1.0 if ch else rb)      # the pipe file's stresses need the factor rho_b/rho_w
    t = a[:, 12] * dudy + turb
    tau = np.trapezoid(t * (1 - yy), yy) / np.trapezoid((1 - yy) ** 2, yy)
    report(r, r["value_centre"] * tau, "wall stress from the total stress of the profile")
    emit(f"      Re_b from the profile {2 * m * ret:.0f}, row input {r['case_inputs']['Re_b']:.0f}")

emit("\n== Couette-Poiseuille, Corenflos: the wall stress from the total stress of the source's own profile (edition 2) ==")
for r in by("cp_corenflos"):
    if r["row_id"] in b1d_bands.STRESS_C:
        report(r, r["value_centre"] * (1 + b1d_bands.stress_route(r["row_id"])), "stress balance, 0.1 <= y/h <= 0.9")

emit("\n== fully rough pipe: Nikuradse's own law 1/sqrt(lambda) = 2 log10(r/k) + 1.74 ==")
for r in by("rough_pipe"):
    report(r, (2 * np.log10(r["case_inputs"]["r_over_k"]) + 1.74) ** -2, "the paper's fitted law")

emit("\n== rough channel: shift against ln(y+)/0.4 + 5.2 by window in (y-d)/H (reading only; the centre is smooth minus rough DNS) ==")
a = num(DATA / "rough_wall/yang2022_G24_profiles.dat")
for r in by("rough_channel"):
    p = r["parameters"]
    b = a[(a[:, 0] == p["Re_tau"]) & (a[:, 1] == p["k_plus"])]
    yp, u = b[:, 4], b[:, 5]
    for lo, hi in ((0.1, 0.2), (0.15, 0.25), (0.2, 0.3)):
        k = (yp / p["Re_tau"] >= lo) & (yp / p["Re_tau"] <= hi)
        emit(f"  {r['row_id']} window {lo}-{hi}: {np.mean(np.log(yp[k]) / 0.4 + 5.2 - u[k]):.3f} ({k.sum()} points), centre {r['value_centre']:.3f}")

done = {ln.split()[0] for ln in lines if ln.startswith("  ") and ln.split()}
none = [r["row_id"] for r in ROWS if r["row_id"] not in done]
emit("\n== no second route in the committed data ==")
for g in sorted({re.sub(r"\.[^.]*$", "", n) if not n.startswith(("annulus", "sink")) else n.split(".")[0] for n in none}):
    emit(f"  {g}: {sum(n.startswith(g) for n in none)} rows")
emit(f"\nrows {len(ROWS)}; second route or slope check {len(ROWS) - len(none)}; none {len(none)}; flagged {len(flagged)}")
for f in flagged:
    emit(f"  FLAG {f}")
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
