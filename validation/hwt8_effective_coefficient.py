"""Recheck the HWT-8 receptivity coefficients (planar tone vs tunnel noise) on one reference.

Both coefficients are ratios of a wall-pressure amplitude, extrapolated back to the
reference point of the Schuabb et al. (2025) Fig. 4 N-factors (N = 0 near the leading
edge), to an incident pre-shock pressure amplitude. All amplitudes are RMS (or, for a
single tone, Fourier coefficients, which are RMS / sqrt(2) on both sides of the ratio) and
are normalised by p_inf,1.

Planar (Sec. 2.3 DNS, 300 kHz, Rn = 0.5 mm):
    C_planar = [|p_w|(x) / p_inf,1 / exp(N_4a(x))] / [A_p / p_inf,1]
from the paired Fig. 3(b) / Fig. 4(a) records, with A_p = 3.2e-3 Pa per tone.

Tunnel noise (Sec. 3 DNS, same nose radius):
    A0 = A_max / exp(N_4a(x_tr))   (the paper's Marineau et al. 2019 procedure)
    C_eff = A0 / p'_inc,
where p'_inc is the incident RMS in the band that the instability selects. At x_tr the
wall amplitude is A^2 = int C^2 S(f) exp(2N(f)) df, so the matching band is
    df_eff = int exp(2 (N(f, x_tr) - N_max)) df
around the dominant frequency f*. N(f, x_tr) comes from our linear PSE (full model),
which matches the Fig. 4(b) growth to within 0.17 (validation/schuabb_growth_compare.py).
The incident spectrum is the Fig. 28 nozzle marginal scaled to (p'rms)_inf,1 = 0.04 p_inf,1,
the cone DNS's own free-stream level (Sec. 3.2).

Usage: python validation/hwt8_effective_coefficient.py  [--rerun-pse]
The PSE sweep (about 5 min on 4 cores) is cached in hwt8_effective_coefficient.json.
"""
import os

for _k in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

import json  # noqa: E402
import sys  # noqa: E402
from multiprocessing import Pool  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[0] / "src"))
from hyptran import data  # noqa: E402

CACHE = HERE / "hwt8_effective_coefficient.json"
X_TR = 0.275
FREQS_KHZ = [225, 250, 275, 300, 325, 350, 375]


def pse_n_at(f_khz):
    """Linear PSE (full model) N(x_tr) - N(x_I) and x_I at one frequency."""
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
    xs0 = 0.25 if f_khz < 300 else 0.2
    a_L = find_second_mode(prof, edge, f, xs0, N=100, ymax_factor=15.0)
    L, _ = station(edge, xs0)
    lst = pse.Config(nonparallel=False, curvature=False)
    xI, _, _ = pse.branch_one(mf, f, xs0 / l0, a_L * l0 / L, lst, **kw)
    loc = pse.Config(nonparallel=False, curvature=True)
    _, xd, ad = pse.branch_one(mf, f, xs0 / l0, a_L * l0 / L, loc, **kw)
    x0 = 0.75 * xI
    a0 = pse.local_track(mf, f, np.geomspace(xd, x0, 8)[1:], ad, loc, **kw)[-1]
    xs = np.arange(x0 * l0, 0.30, 0.002) / l0
    r = pse.march(mf, f, xs, a0, pse.Config(), **kw)
    N = r.nfactor("p", x_from=xI)
    return f_khz, float(xI * l0), float(np.interp(X_TR / l0, xs, N))


def premultiplied(f_hz):
    ds = data.load("hwt8_nozzle_noise_dns")
    pts = sorted(data.select(ds, "premultiplied_pressure_spectrum_over_variance"),
                 key=lambda p: p["conditions"]["f_Hz"])
    fr = np.array([p["conditions"]["f_Hz"] for p in pts])
    v = np.array([p["value"] for p in pts])
    e = np.array([p["readoff_uncertainty"] for p in pts])
    return [float(np.interp(np.log(f_hz), np.log(fr), y)) for y in (v, np.maximum(v - e, 0), v + e)]


def main():
    if "--rerun-pse" in sys.argv or not CACHE.exists():
        with Pool(min(4, os.cpu_count() or 1)) as pool:
            sweep = pool.map(pse_n_at, FREQS_KHZ)
        CACHE.write_text(json.dumps({"x_tr_m": X_TR, "pse_dN_from_branch_I": sweep}, indent=1))
    sweep = json.loads(CACHE.read_text())["pse_dN_from_branch_I"]

    ds = data.load("schuabb2025_hwt8_dns")
    nz = data.load("hwt8_nozzle_noise_dns")
    v = {r["id"]: r for r in ds["records"]}
    p1, p2 = v["table1/p1"]["value"], v["table1/p2"]["value"]
    Ap = data.get(nz, "section_2_3/planar_pressure_fourier_coefficient")["value"]

    print("1. Planar tone, 300 kHz, Rn = 0.5 mm (Fig. 3b modulus / exp(N, Fig. 4a))")
    refs = []
    for r in ds["records"]:
        if r["id"].startswith("fig3b/wall_pressure/f300/"):
            x = r["conditions"]["x_m"]
            N = v[f"fig4a/n_factor/f300/x{x:.3f}"]["value"]
            refs.append(r["value"] / np.exp(N))
            print(f"   x = {x:.3f} m: |p_w|/p1 = {r['value']:.3e}, N = {N:.2f} -> at N=0: {refs[-1]:.3e}")
    a_ref = float(np.mean(refs))
    c_planar = a_ref / (Ap / p1)
    print(f"   mean {a_ref:.3e} (spread {np.ptp(refs) / a_ref:.0%}); incident A_p/p1 = {Ap / p1:.3e}")
    print(f"   C_planar = {c_planar:.2f}  (if Fig. 3b plots the physical peak instead of the Fourier "
          f"modulus: {c_planar / 2:.2f})")

    print("\n2. Tunnel-noise DNS: A0 on the same reference")
    amax = v["fig14/A_max/raw"]["value"] / 100
    n_tr = v["sec3.3/N_at_xtr/Rn0.5"]["value"]
    a0_calc = amax / np.exp(n_tr)
    a0_fig = v["fig14/A0/raw"]["value"] / 100
    print(f"   A_max = {amax:.0%} p2, N(x_tr) = {n_tr} -> A0 = {a0_calc:.3e} p2 (Fig. 14 reads {a0_fig:.3e})")
    a0_p1 = np.array([a0_calc, a0_fig]) * p2 / p1
    print(f"   in p1 units: {a0_p1[0]:.3e} - {a0_p1[1]:.3e}")

    print("\n3. Growth-selected band at x_tr (linear PSE, full model)")
    f = np.array([s[0] for s in sweep]) * 1e3
    dN = np.array([s[2] for s in sweep])
    for (fk, xI, n) in sweep:
        print(f"   {fk} kHz: x_I = {xI:.3f} m, N(x_tr) - N(x_I) = {n:.2f}")
    fi = np.linspace(f[0], f[-1], 601)
    Ni = np.interp(fi, f, dN)
    i = int(np.argmax(Ni))
    fstar = fi[i]
    w = np.exp(2 * (Ni - Ni[i]))
    df_eff = float(np.trapezoid(w, fi))
    edge_w = max(w[0], w[-1])
    print(f"   f* = {fstar / 1e3:.0f} kHz, df_eff = {df_eff / 1e3:.0f} kHz "
          f"(weight at the sweep ends {edge_w:.2f})")

    pm = premultiplied(fstar)
    prms = v["sec3.2/freestream_prms"]["value"]
    frac = np.array(pm) * df_eff / fstar           # variance fraction in df_eff
    p_inc = prms * np.sqrt(frac)
    print(f"   Fig. 28 ordinate at f*: {pm[0]:.4f} (read-off {pm[1]:.4f}-{pm[2]:.4f}); variance fraction "
          f"in df_eff {frac[0]:.2%} ({frac[1]:.2%}-{frac[2]:.2%})")
    print(f"   incident RMS in df_eff: {p_inc[0]:.2e} p1 ({p_inc[1]:.2e}-{p_inc[2]:.2e})")

    c_eff = np.outer(a0_p1, 1 / p_inc)
    lo, hi = float(c_eff.min()), float(c_eff.max())
    mid = float(np.mean(a0_p1) / p_inc[0])
    print(f"\n4. C_eff = {mid:.2f} (range {lo:.2f}-{hi:.2f} over A0 reading and spectrum read-off)")
    print(f"   C_eff / C_planar = {mid / c_planar:.3f} (range {lo / c_planar:.3f}-{hi / c_planar:.3f}; "
          f"x2 if Fig. 3b plots peaks)")

    band = 0.0079
    c_old = float(np.mean(a0_p1) / (prms * np.sqrt(band)))
    print(f"   For comparison, the 300-500 kHz band (0.79% of variance) gives C_eff = {c_old:.2f}")

    xI300 = [s[1] for s in sweep if s[0] == 300][0]
    fig4 = data.select(ds, "wall_pressure_n_factor", f_kHz=300, nose_radius_mm=0.5)
    print(f"\n5. Moving the reference to branch I (x_I = {xI300:.3f} m at 300 kHz) multiplies both "
          f"coefficients by exp(N_4a(x_I)) ~ exp(0.83) = {np.exp(0.83):.2f}; their ratio is unchanged."
          f" ({len(fig4)} Fig. 4a records at 300 kHz in the dataset.)")


if __name__ == "__main__":
    main()
