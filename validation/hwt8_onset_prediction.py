"""Held-out prediction of HWT-8 transition onset vs unit Reynolds number (Step 3).

Nothing here is fitted to the six measured onset points (data/hwt8_onset.json). Inputs:
  * receptivity: HLNS at 300 kHz from the stagnation point of the blunt cone on the
    Navier-Stokes mean flow (validation/nose_hlns.py; Rn = 0.05 mm, the model, when
    available, else Rn = 0.5 mm; --receptivity=sharp|nose0.5|nose0.05 selects). Tunnel
    noise is modelled as slow acoustic plane waves at the observed preferred orientation
    psi = 70 deg, summed over azimuthal modes. The planar wave (psi = 0) is a comparison
    baseline.
  * growth: linear PSE (full model), N measured from the local branch I.
  * incident noise: the Fig. 28 nozzle spectrum shape (fixed in Hz) at
    p'rms = 0.04 p_inf,1 (the Schuabb et al. 2025 cone DNS level, Sec. 3.2), assumed
    independent of Re.
  * onset criterion: the linear amplitude reaches the DNS peak wall-pressure amplitude,
    A_max = 39% p2 (Fig. 14, raw), i.e. 0.878 p_inf,1. This comes from the DNS at
    Re = 12.2e6/m, not from the measurements.

Similarity: at fixed stagnation temperature the cone mean flow, PSE and HLNS problems
depend on Re only through x Re and f / Re. So N(f, x; Re) = N0(f Re0/Re, x Re/Re0) with
N0 the table at Re0 = 12.2e6/m, and the receptivity coefficient (a ratio of wall to
incident amplitude at the same scaled frequency) is Re independent.

Amplitude: A(x)^2 = C^2 int S(f) exp(2 N(f, x)) df, with S the incident variance density
and C = |p_w(240 mm)| / |p_inc| / exp(N0(300 kHz, 240 mm)) from the HLNS.

Baselines:
  * e^N with a fixed N: the PSE envelope value at the DNS onset (x = 0.275 m, Re0);
  * the same amplitude model with planar receptivity;
  * the Pate correlation as replotted by Schuabb et al. (Fig. 15).
Scores are errors in thermocouple-station units of 0.038 m (the Fig. 15 bars).

Usage: python validation/hwt8_onset_prediction.py [--rerun-pse] [--receptivity=...]
"""
import os

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

import json  # noqa: E402
import sys  # noqa: E402
from multiprocessing import Pool  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[0] / "src"))
from hyptran import data  # noqa: E402

CACHE = HERE / "hwt8_onset_prediction.json"
RE0 = 12.2
F0_KHZ = list(range(200, 551, 25))
X_MAX = 0.50
STATION = 0.038


def pse_table_row(f_khz):
    from hyptran import pse
    from hyptran.boundary_layer import similarity_profile
    from hyptran.gas import PerfectGas
    from hyptran.nfactor import find_second_mode, station
    from hyptran.taylor_maccoll import cone_edge
    kw, l0 = dict(N=100, ymax_factor=5.0), 1e-3
    gas = PerfectGas()
    edge = cone_edge(8.08, 448.80, 43.90, 7.0, gas)
    prof = similarity_profile(edge.M, edge.T, 298.0, gas)
    mf = pse.ConeMeanFlow(prof, edge, 7.0, l0)
    f = f_khz * 1e3
    xs0 = min(0.2 * (300.0 / f_khz) ** 2, 0.45)       # near the growth peak
    try:
        a_L = find_second_mode(prof, edge, f, xs0, N=100, ymax_factor=15.0)
        L, _ = station(edge, xs0)
        lst = pse.Config(nonparallel=False, curvature=False)
        xI, _, _ = pse.branch_one(mf, f, xs0 / l0, a_L * l0 / L, lst, **kw)
        loc = pse.Config(nonparallel=False, curvature=True)
        _, xd, ad = pse.branch_one(mf, f, xs0 / l0, a_L * l0 / L, loc, **kw)
        x0 = 0.75 * xI
        a0 = pse.local_track(mf, f, np.geomspace(xd, x0, 8)[1:], ad, loc, **kw)[-1]
        xs = np.arange(x0 * l0, X_MAX + 1e-9, 0.002) / l0
        r = pse.march(mf, f, xs, a0, pse.Config(), **kw)
        N = r.nfactor("p", x_from=xI)
        return dict(f_khz=f_khz, xI=float(xI * l0), x=(xs * l0).tolist(),
                    N=np.nan_to_num(N, nan=0.0).tolist())
    except Exception as exc:                            # no unstable seed in range
        return dict(f_khz=f_khz, error=repr(exc))


def premultiplied(f_hz):
    ds = data.load("hwt8_nozzle_noise_dns")
    pts = sorted(data.select(ds, "premultiplied_pressure_spectrum_over_variance"),
                 key=lambda p: p["conditions"]["f_Hz"])
    fr = np.array([p["conditions"]["f_Hz"] for p in pts])
    v = np.array([p["value"] for p in pts])
    return np.interp(np.log(f_hz), np.log(fr), v, left=0.0, right=0.0)


class Table:
    def __init__(self, rows):
        rows = [r for r in rows if "error" not in r]
        self.f = np.array([r["f_khz"] for r in rows]) * 1e3
        self.x = np.linspace(0.0, X_MAX, 501)
        self.N = np.array([np.interp(self.x, r["x"], r["N"], left=0.0, right=r["N"][-1])
                           for r in rows])
        self.N = np.maximum(self.N, 0.0)

    def N0(self, f, x):
        """N at Re0 for frequency f (Hz) and station x (m), bilinear; zero outside."""
        Nx = np.array([np.interp(x, self.x, row) for row in self.N])
        return np.interp(f, self.f, Nx, left=0.0, right=0.0)


def amplitude(tab, C, re, x, prms=0.04, spec_exp=0.0):
    """Linear wall amplitude (units p_inf,1) at station x for unit Reynolds number re.
    spec_exp: the incident spectrum's frequencies scale as Re**spec_exp (0: fixed in Hz;
    0.2: with a turbulent nozzle boundary-layer thickness ~ Re**-0.2)."""
    s = re / RE0
    f = np.linspace(tab.f[0] * s, tab.f[-1] * s, 400)
    N = np.array([tab.N0(fi / s, x * s) for fi in f])
    S = prms**2 * premultiplied(f * s**-spec_exp) / f
    return C * np.sqrt(np.trapezoid(S * np.exp(2 * N), f))


def onset(fun, a_crit, xs):
    a = np.array([fun(x) for x in xs])
    i = np.argmax(a >= a_crit)
    if a[i] < a_crit:
        return np.nan
    return float(np.interp(np.log(a_crit), np.log(a[i - 1:i + 1]), xs[i - 1:i + 1]))


SOURCE = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--receptivity=")), "")


def _rms(p):
    """Azimuthal RMS sqrt(|p_0|^2 + 2 sum_{n>0} w_n |p_n|^2), w_n the spacing of the
    sampled modes (2 for the every-second-mode tail)."""
    ns = np.array(sorted(p))
    w = np.gradient(ns.astype(float))
    w[0] = 0
    a = np.array([p[n] for n in ns])
    return float(np.sqrt(a[0] ** 2 + 2 * np.sum(w * a**2)))


def receptivity_sources():
    """{name: (RMS |p_w| of the psi = 70 deg wave, planar |p_w|)} at 240 mm per unit
    incident amplitude. 'sharp': sharp-tip HLNS (unconverged oblique start-up);
    'nose<Rn>': HLNS from the stagnation point on the NS blunt-cone mean flow
    (validation/nose_hlns.py oblique <Rn>)."""
    out = {}
    rec = HERE / "hwt8_hlns_receptivity.json"
    obl = HERE / "hwt8_hlns_oblique_modes.json"
    if rec.exists() and obl.exists():
        pl = {r["psi"]: r for r in json.loads(rec.read_text())["sweep"]}[0]["p_wall"]["240"]
        p70 = {r["n"]: r["p_wall"]["240"] for r in json.loads(obl.read_text()) if r["psi"] == 70}
        out["sharp"] = (_rms(p70), pl)
    for rn in ("0.5", "0.05"):
        f = HERE / f"nose_hlns_oblique_Rn{rn}.json"
        if not f.exists():
            continue
        res = json.loads(f.read_text())
        pl = [r for r in res if r["case"]["psi"] == 0.0]
        p70 = {r["case"]["n_az"]: r["p_wall"]["240"] for r in res if r["case"]["psi"] == 70.0}
        if pl and len(p70) > 30:
            out[f"nose{rn}"] = (_rms(p70), pl[0]["p_wall"]["240"])
    # direction spread (Rn = 0.05 mm): Gaussian in psi about 70 deg, sigma in deg, over the
    # computed angles; the 3-D RMS is the weighted RMS of the per-angle azimuthal RMS
    R = direction_ratios()
    if "nose0.05" in out and len(R) >= 3:
        psi = np.array(sorted(R))
        g = np.linspace(psi[0], psi[-1], 2001)
        R2 = np.interp(g, psi, [R[p] ** 2 for p in psi])
        planar = out["nose0.05"][1]
        for sig in (4, 8):
            w = np.exp(-0.5 * ((g - 70.0) / sig) ** 2)
            out[f"nose0.05_spread{sig}"] = (planar * np.sqrt(np.sum(w * R2) / np.sum(w)), planar)
    return out


def direction_ratios():
    """{psi: azimuthal RMS / planar at 240 mm} for Rn = 0.05 mm, 300 kHz."""
    R = {}
    for f in [HERE / "nose_hlns_oblique_Rn0.05.json"] + sorted(HERE.glob("nose_hlns_oblique_Rn0.05_psi*.json")):
        res = json.loads(f.read_text())
        pl = [r for r in res if r["case"]["psi"] == 0.0]
        by = {}
        for r in res:
            if r["case"]["psi"] != 0.0 and len(r["case"]["key"]) == 4:
                by.setdefault(r["case"]["psi"], {})[r["case"]["n_az"]] = r["p_wall"]["240"]
        for psi, p in by.items():
            if pl and len(p) > 30:
                R[psi] = _rms(p) / pl[0]["p_wall"]["240"]
    return R


def main():
    if "--rerun-pse" in sys.argv or not CACHE.exists():
        with Pool(4) as pool:
            rows = pool.map(pse_table_row, F0_KHZ, chunksize=1)
        CACHE.write_text(json.dumps({"Re0_1e6": RE0, "rows": rows}))
    rows = json.loads(CACHE.read_text())["rows"]
    for r in rows:
        if "error" in r:
            print(f"   (PSE {r['f_khz']} kHz skipped: {r['error'][:60]})")
    tab = Table(rows)

    N240 = float(tab.N0(300e3, 0.240))
    print("Receptivity (HLNS, 300 kHz, 240 mm; N from branch I by PSE):")
    print(f"   N_PSE(300 kHz, 240 mm) = {N240:.2f}")
    recs = receptivity_sources()
    for k, (rms70, planar240) in recs.items():
        print(f"   {k:10s}: C(psi = 70 deg, 3-D) = {rms70 / np.exp(N240):.3f};  C(planar) = "
              f"{planar240 / np.exp(N240):.2f};  ratio {rms70 / planar240:.3f}")
    src = SOURCE if SOURCE in recs else ("nose0.05" if "nose0.05" in recs else "nose0.5")
    rms70, planar240 = recs[src]
    C70, Cpl = rms70 / np.exp(N240), planar240 / np.exp(N240)
    print(f"   used: {src}")

    ds = data.load("schuabb2025_hwt8_dns")
    v = {r["id"]: r for r in ds["records"]}
    p1, p2 = v["table1/p1"]["value"], v["table1/p2"]["value"]
    a_crit = v["fig14/A_max/raw"]["value"] / 100 * p2 / p1
    x_dns = v["dns/x_tr"]["value"]
    print(f"Onset criterion: A = A_max(DNS) = {a_crit:.3f} p_inf,1")

    xs = np.linspace(0.08, X_MAX / 1.0, 300)
    def env(re, x):
        """Envelope over frequency of N at station x (the envelope only needs scaled x)."""
        return float(max(np.interp(x * re / RE0, tab.x, row) for row in tab.N))
    n_crit = env(RE0, x_dns)
    print(f"Baseline e^N: envelope N at the DNS onset ({x_dns} m, Re0) = {n_crit:.2f}")

    x_self = onset(lambda x: amplitude(tab, C70, RE0, x), a_crit, xs)
    print(f"\nSelf-check at the DNS condition (Re = {RE0}e6/m): model onset {x_self:.3f} m, "
          f"DNS {x_dns} m")

    on = data.load("hwt8_onset")
    print("\n  Re(1e6/m)  measured   model(70deg)  planar   e^N(N={:.1f})   Pate     [errors in stations of {} m]"
          .format(n_crit, STATION))
    err = {"model": [], "planar": [], "eN": [], "pate": []}
    out = []
    for r in on["records"]:
        if not r["id"].startswith("fig15/experiment/"):
            continue
        re = r["conditions"]["unit_reynolds_number_1e6_per_m"]
        xm = r["value"]
        pate = [q for q in on["records"] if q["id"] == f"fig15/pate/Re{r['id'].split('Re')[1]}"][0]["value"]
        xmod = onset(lambda x: amplitude(tab, C70, re, x), a_crit, xs)
        xpl = onset(lambda x: amplitude(tab, Cpl, re, x), a_crit, xs)
        NE = np.array([env(re, x) for x in xs])
        i = np.argmax(NE >= n_crit)
        xen = float(np.interp(n_crit, NE[i - 1:i + 1], xs[i - 1:i + 1])) if NE[i] >= n_crit else np.nan
        for k, val in (("model", xmod), ("planar", xpl), ("eN", xen), ("pate", pate)):
            err[k].append((val - xm) / STATION)
        out.append(dict(Re=re, measured=xm, model=xmod, planar=xpl, eN=xen, pate=pate))
        print(f"  {re:6.1f}     {xm:.3f}     {xmod:.3f} ({err['model'][-1]:+.1f})  {xpl:.3f} ({err['planar'][-1]:+.1f})"
              f"  {xen:.3f} ({err['eN'][-1]:+.1f})  {pate:.3f} ({err['pate'][-1]:+.1f})")
    print("\n  RMS error (stations): " + ", ".join(
        f"{k} {np.sqrt(np.nanmean(np.array(e) ** 2)):.2f}" for k, e in err.items())
        + ";  mean (bias): " + ", ".join(f"{k} {np.nanmean(e):+.2f}" for k, e in err.items()))

    print("\nVariant: incident spectrum frequencies scaled as Re^0.2 (nozzle boundary-layer thickness)")
    e2 = []
    for o in out:
        x2 = onset(lambda x: amplitude(tab, C70, o["Re"], x, spec_exp=0.2), a_crit, xs)
        e2.append((x2 - o["measured"]) / STATION)
        o["model_spec_re0.2"] = x2
        print(f"  {o['Re']:6.1f}     {o['measured']:.3f}     {x2:.3f} ({e2[-1]:+.1f})")
    print(f"  RMS error {np.sqrt(np.mean(np.array(e2) ** 2)):.2f} stations, bias {np.mean(e2):+.2f}")
    (HERE / "hwt8_onset_prediction_results.json").write_text(json.dumps(
        dict(receptivity_source=src, C_psi70=C70, C_planar=Cpl, A_crit_p1=a_crit, N_crit=n_crit, self_check=x_self,
             points=out), indent=1))

    print("\nSensitivity of the model onset (Re = 12.6e6/m):")
    re = 12.6
    for lab, C, pr in (("C x 2", 2 * C70, 0.04), ("C / 2", C70 / 2, 0.04),
                       ("p'rms 3%", C70, 0.03), ("p'rms 5%", C70, 0.05)):
        x = onset(lambda x: amplitude(tab, C, re, x, pr), a_crit, xs)
        print(f"   {lab:9s}: {x:.3f} m")


if __name__ == "__main__":
    main()
