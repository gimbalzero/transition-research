"""Provisional held-out prediction of LaRC 20-Inch Mach 6 cone transition onset (Step 3).

Same model as validation/hwt8_onset_prediction.py, applied without change to another
tunnel. Nothing is fitted to the LaRC onset data (data/larc20_mach6_cone.json).

Inputs and assumptions:
  * free stream: M = 5.94 and U = 949 m/s (Hildebrand et al. nozzle DNS), T0 = 484.3 K
    (Leidy et al. 2021), so T_inf = 60.1 K; Tw = 300 K; air (Sutherland); sharp 7-deg cone.
  * noise: slow acoustic plane waves with wavefronts at 32 deg to the axis (Hildebrand),
    i.e. wavevector at psi = 58 deg; p'rms / p_inf from the Hildebrand cases,
    interpolated in Re.
  * spectrum shape: the measured 20-inch pitot spectrum PSD(p'02/p02) at 8.27e6/m (Chou et
    al. 2018, as plotted in Duan et al. 2019 Fig. 2; digitised), fixed in Hz and assumed to
    have the shape of the static-pressure spectrum; its level is set by the Hildebrand
    p'rms over 0.3-180 kHz. The borrowed HWT-8 Fig. 28 shape and frequency scalings of 0.7
    and 1.4 are printed as sensitivities.
  * receptivity: HLNS 3-D (azimuthal modes 0-40) at the dominant frequency, planar for
    comparison; growth: linear PSE from branch I; similarity in Re as for HWT-8.
  * onset: linear amplitude reaches the HWT-8 DNS peak amplitude scaled by edge pressure,
    A = 0.39 p2 = 0.334 p_e. Alternative: the LaRC sharp-cone peak second-mode amplitude
    of 11% (Rufer & Berridge 2011), printed as a sensitivity.
  * onset definitions differ: HWT-8 uses the peak of p'w; Leidy and Rufer use the first
    heating rise. Leidy's cone has Rn = 152 um; Rufer's is sharp.

Usage: python validation/larc20_onset_prediction.py [--rerun | --fill]  (about 40 min on 4 cores)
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
from hyptran import data, hlns, pse  # noqa: E402
from hyptran.boundary_layer import similarity_profile  # noqa: E402
from hyptran.gas import PerfectGas  # noqa: E402
from hyptran.taylor_maccoll import cone_edge  # noqa: E402

sys.path.insert(0, str(HERE))
from hwt8_onset_prediction import Table, onset, premultiplied  # noqa: E402

CACHE = HERE / "larc20_onset_prediction.json"
M1, U1, T0, TW, HALF = 5.94, 949.0, 484.3, 300.0, 7.0
T1 = T0 / (1 + 0.2 * M1**2)
RE0 = 11.5
F0_KHZ = list(range(150, 476, 25))
X_MAX = 0.60
PSI = 58.0
NS = list(range(0, 31)) + list(range(32, 41, 2))
STATION = 0.0508           # Leidy thermocouple spacing (Rufer: 0.025 m)


GAS = PerfectGas(R=287.05, gamma=1.4, Pr=0.71, law="sutherland_air")   # air tunnel


def freestream(re=RE0):
    gas = GAS
    mu = float(gas.mu(T1))
    rho = re * 1e6 * mu / U1
    return gas, rho * gas.R * T1


def setup(re=RE0):
    gas, p1 = freestream(re)
    edge = cone_edge(M1, p1, T1, HALF, gas)
    prof = similarity_profile(edge.M, edge.T, TW, gas)
    return gas, p1, edge, pse.ConeMeanFlow(prof, edge, HALF, 1e-3)


def pse_row(f_khz):
    from hyptran.nfactor import find_second_mode, station
    kw, l0 = dict(N=100, ymax_factor=5.0), 1e-3
    gas, p1, edge, mf = setup()
    f = f_khz * 1e3
    try:
        # seed at the most unstable station of a scan (the first unstable one can sit so
        # close to a neutral point that the branch-I search finds it damped)
        best = None
        for x_try in np.geomspace(0.05, X_MAX, 16):
            a_try = find_second_mode(mf.profile, edge, f, x_try, N=100, ymax_factor=15.0)
            if a_try is not None and a_try.imag < 0 and (best is None or a_try.imag < best[1].imag):
                best = (x_try, a_try)
        if best is None:
            raise RuntimeError("no unstable station")
        xs0, a_L = best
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
    except Exception as exc:
        return dict(f_khz=f_khz, error=repr(exc))


def hlns_run(args):
    psi, n, f_hz, x_cut, x_end = args
    gas, p1, edge, mf = setup()
    dx = 0.25
    x = hlns.stretched_x(5.0, x_cut + 10, dx, x_end, 1.0)
    s = hlns.HLNS(mf, f_hz, 5, x_end, dx, edge.shock_angle_deg, N=100, x=x, store_single=True,
                  n_az=n)
    fo = hlns.plane_wave_mode_forcing(psi, f_hz, mf, M1, p1, T1, edge.shock_angle_deg, [n],
                                      s.alpha_ref)[n]
    f0 = fo.field

    def cut(xx, yy):
        w = 0.5 * (1 + np.cos(np.pi * min(1.0, max(0.0, (xx - x_cut) / 10.0))))
        return {k: v * w for k, v in f0(xx, yy).items()}
    fo.field = cut
    sol = s.solve(forcing=fo)
    pw = np.abs(sol.q[:, 0, -1]) * edge.rho * edge.U**2
    return dict(psi=psi, n=n, p_end=float(pw[-1]), x_end=float(sol.x[-1]),
                p_mid=float(np.interp(x_end - 20, sol.x, pw)))


def prms(re):
    nz = data.load("larc20_nozzle_noise_dns")
    pts = sorted([r for r in nz["records"] if r["id"].startswith("prms/")],
                 key=lambda r: r["conditions"]["unit_reynolds_number_1e6_per_m"])
    res = [r["conditions"]["unit_reynolds_number_1e6_per_m"] for r in pts]
    return float(np.interp(re, res, [r["value"] for r in pts]))


SPEC_FILE = HERE / "larc20_spectrum_digitized.json"
SPEC_BAND = (300.0, 180e3)   # Hz: band of the Hildebrand nozzle DNS that sets p'rms


def pitot_spectrum_shape():
    """Measured 20-inch pitot spectrum PSD(p'02/p02) at Re = 8.27e6/m (Chou et al. 2018 via
    Duan et al. 2019 Fig. 2; digitised, validation/larc20_spectrum_digitized.json), normalised
    to unit integral over SPEC_BAND. Returns (f_Hz, PSD_normalised) or None."""
    if not SPEC_FILE.exists():
        return None
    pts = np.array([p[:2] for p in json.loads(SPEC_FILE.read_text())["points"]])
    f, v = pts[:, 0], pts[:, 1]
    fb = np.geomspace(*SPEC_BAND, 400)
    return f, v / np.trapezoid(np.exp(np.interp(np.log(fb), np.log(f), np.log(v))), fb)


_SHAPE = pitot_spectrum_shape()


def spectrum(f, spec):
    """Incident p'^2 spectral density shape per unit variance (1/Hz)."""
    if spec == "pitot" and _SHAPE is not None:
        fm, v = _SHAPE
        return np.exp(np.interp(np.log(f), np.log(fm), np.log(v)))
    return premultiplied(f) / f


def amplitude(tab, C, re, x, fscale=1.0, spec="pitot"):
    s = re / RE0
    f = np.linspace(tab.f[0] * s, tab.f[-1] * s, 400)
    N = np.array([tab.N0(fi / s, x * s) for fi in f])
    S = prms(re) ** 2 * spectrum(f / fscale, spec) / fscale
    return C * np.sqrt(np.trapezoid(S * np.exp(2 * N), f))


def nose_receptivity(tab, station="300"):
    """(C_psi58, C_planar, x) from the HLNS started at the stagnation point of the Leidy
    cone (Rn = 0.152 mm; validation/nose_hlns.py oblique 0.152 58 325 with
    NOSE_HLNS_TUNNEL=larc20), on the PSE branch-I reference at 325 kHz; None if not run."""
    f = HERE / "nose_hlns_oblique_Rn0.152_larc20_f325.json"
    if not f.exists():
        return None
    res = json.loads(f.read_text())
    pl = [r for r in res if r["case"]["psi"] == 0.0]
    p = {r["case"]["n_az"]: r["p_wall"][station] for r in res if r["case"]["psi"] == PSI}
    if not pl or len(p) <= 30:
        return None
    from hwt8_onset_prediction import _rms
    xs = float(station) * 1e-3          # surface distance, as the HWT-8 nose coefficient
    N = float(tab.N0(325e3, xs))
    return _rms(p) / np.exp(N), pl[0]["p_wall"][station] / np.exp(N), xs


def main():
    cache = json.loads(CACHE.read_text()) if CACHE.exists() and "--rerun" not in sys.argv else {}
    if "pse" not in cache:
        with Pool(int(os.environ.get("LARC_PROCS", "4"))) as pool:
            cache["pse"] = pool.map(pse_row, F0_KHZ, chunksize=1)
        CACHE.write_text(json.dumps(cache))
    elif "--fill" in sys.argv:          # recompute only the rows that failed
        bad = [r["f_khz"] for r in cache["pse"] if "error" in r]
        with Pool(int(os.environ.get("LARC_PROCS", "4"))) as pool:
            new = dict(zip(bad, pool.map(pse_row, bad, chunksize=1)))
        cache["pse"] = [new.get(r["f_khz"], r) for r in cache["pse"]]
        cache.pop("hlns", None)
        CACHE.write_text(json.dumps(cache))
    tab = Table([r for r in cache["pse"] if "error" not in r])
    for r in cache["pse"]:
        if "error" in r:
            print(f"   (PSE {r['f_khz']} kHz skipped: {r['error'][:70]})")

    # dominant frequency near the expected onset region: largest N at 0.34 m
    x_probe = 0.34
    i = int(np.argmax([np.interp(x_probe, tab.x, row) for row in tab.N]))
    f_ref = float(tab.f[i])
    xI = [r["xI"] for r in cache["pse"] if r.get("f_khz") == f_ref / 1e3][0]
    x_cut, x_end = xI * 1e3, xI * 1e3 + 100.0
    if "hlns" not in cache:
        jobs = [(0.0, 0, f_ref, x_cut, x_end)] + [(PSI, n, f_ref, x_cut, x_end) for n in NS]
        with Pool(int(os.environ.get("LARC_PROCS", "4"))) as pool:
            cache["hlns"] = pool.map(hlns_run, jobs, chunksize=1)
        cache["f_ref"] = f_ref
        CACHE.write_text(json.dumps(cache))
    h = cache["hlns"]
    planar = [r for r in h if r["psi"] == 0][0]
    obl = {r["n"]: r for r in h if r["psi"] == PSI}
    ns = np.array(sorted(obl))
    w = np.gradient(ns.astype(float))
    w[0] = 0
    a = np.array([obl[n]["p_end"] for n in ns])
    rms = float(np.sqrt(a[0] ** 2 + 2 * np.sum(w * a**2)))
    x_e = planar["x_end"] / 1e3
    Nref = float(tab.N0(f_ref, x_e))
    C, Cpl = rms / np.exp(Nref), planar["p_end"] / np.exp(Nref)
    print(f"Sharp-tip HLNS: C(psi = {PSI:.0f}) = {C:.3f}, C(planar) = {Cpl:.2f}")
    nose = nose_receptivity(tab)
    if nose is not None and "--receptivity=sharp" not in sys.argv:
        C, Cpl, x_e = nose
        print(f"Using HLNS from the nose (Rn = 0.152 mm, Leidy): C(psi = {PSI:.0f}) = {C:.3f}, "
              f"C(planar) = {Cpl:.2f} (at {x_e * 1e3:.0f} mm)")
        cache["receptivity_source"] = "nose0.152"
    else:
        cache["receptivity_source"] = "sharp"
    gas, p1, edge, mf = setup()
    print(f"Free stream: M = {M1}, T = {T1:.1f} K, p = {p1:.1f} Pa at Re = {RE0}e6/m; "
          f"cone edge M = {edge.M:.2f}, p_e = {edge.p:.0f} Pa, shock {edge.shock_angle_deg:.2f} deg")
    print(f"Receptivity at {f_ref / 1e3:.0f} kHz (x_I = {xI * 1e3:.0f} mm, measured at {x_e * 1e3:.0f} mm, "
          f"N = {Nref:.2f}): C(psi = {PSI:.0f}, 3-D) = {C:.3f}; C(planar) = {Cpl:.2f}; ratio {C / Cpl:.3f}"
          f" (last mode / peak {a[-1] / a.max():.1e})")

    hw = data.load("schuabb2025_hwt8_dns")
    v = {r["id"]: r for r in hw["records"]}
    pe_hwt8 = cone_edge(8.08, 448.80, 43.90, 7.0, PerfectGas()).p   # HWT-8: nitrogen
    crit_pe = v["fig14/A_max/raw"]["value"] / 100 * v["table1/p2"]["value"] / pe_hwt8
    rufer_pe = 0.11
    print(f"Onset criterion: A = {crit_pe:.3f} p_e (HWT-8 DNS); alternative {rufer_pe:.2f} p_e (Rufer peak)")

    lc = data.load("larc20_mach6_cone")
    xs = np.linspace(0.06, X_MAX, 300)
    print("\n  source   Re    measured (m)      model   HWT8-shape  planar   f x0.7   f x1.4   A=11%p_e"
          "   variance factor needed at the measured onset")
    out = []
    for r in lc["records"]:
        if "/onset/" not in r["id"]:
            continue
        re = r["conditions"]["unit_reynolds_number_1e6_per_m"]
        lo, hi = r.get("range") or (r["value"], r["value"])
        _, p1r, edger, _ = setup(re)
        ac = crit_pe * edger.p / p1r          # criterion in p_inf units
        xs = np.linspace(0.06, min(X_MAX, X_MAX * RE0 / re), 300)   # within the N table
        ar = rufer_pe * edger.p / p1r
        pred = dict(model=onset(lambda x: amplitude(tab, C, re, x), ac, xs),
                    hwt8shape=onset(lambda x: amplitude(tab, C, re, x, spec="hwt8"), ac, xs),
                    planar=onset(lambda x: amplitude(tab, Cpl, re, x), ac, xs),
                    f07=onset(lambda x: amplitude(tab, C, re, x, 0.7), ac, xs),
                    f14=onset(lambda x: amplitude(tab, C, re, x, 1.4), ac, xs),
                    a11=onset(lambda x: amplitude(tab, C, re, x), ar, xs))
        mids = [q for q in (lo, hi) if q]
        x_mid = float(np.mean(mids)) / 1e3
        need = (ac / amplitude(tab, C, re, x_mid)) ** 2 if x_mid <= xs[-1] else np.nan
        pred["variance_factor_needed"] = need
        meas = (f"{lo / 1e3 if lo else 0:.3f}-{hi / 1e3:.3f}" if hi else f">{lo / 1e3:.3f}")
        if lo is None:
            meas = f"<{hi / 1e3:.3f}"
        src = r["id"].split("/")[0]
        print(f"  {src:6s} {re:5.1f}   {meas:13s}   " + "   ".join(
            f"{pred[k]:.3f}" if np.isfinite(pred[k]) else f">{xs[-1]:.2f}"
            for k in pred if k != "variance_factor_needed") + f"      {need:8.1f}")
        out.append(dict(source=src, Re=re, range=[lo, hi], **pred))
    cache["predictions"] = out
    cache["C"], cache["C_planar"] = C, Cpl
    CACHE.write_text(json.dumps(cache))


if __name__ == "__main__":
    main()
