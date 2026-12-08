"""Receptivity from the nose: curvilinear shock-fitted HLNS (module B, hlns_curv) on the
Navier-Stokes blunt-cone mean flow (module A, nose_flow). Reports/Nose region design.md.

The HLNS domain starts at s0 on the sphere (stagnation-point symmetry conditions for the
axisymmetric mode; zero inflow for n_az > 0) and its top boundary follows the downstream
edge of the captured bow shock (NoseMeanFlow.shock 'down'); there the linearised
Rankine-Hugoniot conditions carry the free-stream wave through the shock. No forcing ramp
is used for n_az = 0: the free-stream wave meets the shock from the stagnation point on.

Usage:
  python validation/nose_hlns.py check            integration checks on the 66 mm mean flow
  python validation/nose_hlns.py dns              planar wave vs the Rn = 0.5 mm DNS (needs
                                                  validation/nose_flow_Rn0.5_long.npz)
  python validation/nose_hlns.py quasisteady      30 kHz response vs the quasi-steady limits
  python validation/nose_hlns.py oblique <Rn> [psi]  azimuthal modes of an oblique wave
Results are cached in validation/nose_hlns_<mode>.json.
"""
import os

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from multiprocessing import Pool  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[0] / "src"))
from hyptran import hlns_curv as hc  # noqa: E402
from hyptran import nose_flow as nf  # noqa: E402

F = 300e3
_MF = {}


def mean_flow(name):
    if name not in _MF:
        _MF[name] = nf.NoseMeanFlow.load(str(HERE / f"nose_flow_{name}.npz"))
    return _MF[name]


def shock_mid(mf):
    def f(s):
        n, dn = mf.shock(s, "mid")
        return float(n), float(dn)
    return f


def top_offset(mf, c=0.0, smooth_mm=None):
    """Distance from the shock centre down to the domain top: the downstream edge of the
    captured shock (NoseMeanFlow.shock 'down', where the pressure profile is flat), plus
    c further NS cells. The jump conditions use the shock-centre angle and position.

    smooth_mm: on the cone (s > 3 Rn), replace the offset by its running maximum over
    +-smooth_mm followed by a Gaussian smoothing of the same width. A wobbling detected
    edge can make the domain top locally steeper than the shock, which removes the
    outgoing characteristic; the envelope keeps the top in the flat post-shock region."""
    gd = mf.gd

    def raw(s):
        nm = float(mf.shock(s, "mid")[0])
        nd = float(mf.shock(s, "down")[0])
        if c == 0:
            return nm - nd
        e = gd.eta_of(np.array([s]), np.array([nd]))[0]
        h = 0.5 / gd.NJ
        dn = float(gd.n_of(np.array([s]), np.array([e + h]))[0] - gd.n_of(np.array([s]), np.array([e - h]))[0])
        return nm - nd + c * dn
    if not smooth_mm:
        return raw
    from scipy.ndimage import gaussian_filter1d, maximum_filter1d
    Rn = mf.geometry.Rn
    sg = np.arange(0.0, float(gd.s_c[-1]), 0.05)
    og = np.array([raw(x) for x in sg])
    w = int(round(smooth_mm / 0.05))
    oc = og.copy()
    oc[sg < 3 * Rn] = og[np.argmax(sg >= 3 * Rn)]               # envelope from cone values only
    env = gaussian_filter1d(maximum_filter1d(oc, 2 * w + 1, mode="nearest"), w, mode="nearest")
    blend = np.clip((sg - 3 * Rn) / 2.0, 0.0, 1.0)            # raw at the nose, envelope on the cone
    og = (1 - blend) * og + blend * np.maximum(og, env)
    return lambda s: float(np.interp(s, sg, og))


def stations(Rn, s0, s1, ds_max, ds_nose=None, ratio=1.03):
    ds0 = ds_nose if ds_nose is not None else Rn / 40
    return hc.stretched_s(s0, ds0, s1, ds_max, ratio)


def run(case):
    """case: dict(mf, Rn, psi, n_az, s0, s1, ds_max, N, c, ramp, inflow, cut, Yi, ds_nose)."""
    c = dict(psi=0.0, n_az=0, N=100, c=0.0, ramp=0.0, inflow="symmetry", cut=None, Yi=None,
             ds_nose=None, ds_max=0.25, f=F)
    c.update(case)
    t0 = time.time()
    mf = mean_flow(c["mf"])
    s = stations(c["Rn"], c["s0"], c["s1"], c["ds_max"], c["ds_nose"])
    solver = hc.HLNSCurv(mf, c["f"], s, N=c["N"], Yi=c["Yi"], n_az=c["n_az"], truncate=False,
                         shock_fn=shock_mid(mf), top_offset=top_offset(mf, c["c"], c.get("smooth_mm")),
                         store_single=True,
                         scheme="split", top_inviscid=True)
    inc = hc.plane_wave_incident(mf, c["f"], c["psi"], c["n_az"])
    env = None
    if c["cut"] is not None:
        xc = c["cut"]
        env = lambda x: 0.5 * (1 + np.cos(np.pi * min(1.0, max(0.0, (x - xc) / 10.0))))
    inflow = c["inflow"] if c["n_az"] == 0 else "dirichlet"
    sol = solver.solve(incident=inc, ramp=c["ramp"], envelope=env, inflow=inflow)
    e = mf.edge
    pw = np.abs(sol.p_wall) * e.rho * e.U**2
    pts = [p for p in (0.1, 0.3, 0.5, 1, 2, 5, 10, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200,
                       220, 240, 260, 280, 300) if s[0] <= p <= s[-1]]
    out = dict(case=c, n_stations=int(s.size), Yi=float(solver.Yi), time_s=time.time() - t0,
               p_wall={str(p): float(np.interp(p, sol.s, pw)) for p in pts},
               s=sol.s[::2].tolist(), pw=pw[::2].tolist(), Z=np.abs(sol.Z_full[::2]).tolist())
    print(f"done {c} in {out['time_s']:.0f} s", flush=True)
    return out


def table(res, keys):
    pts = sorted({float(k) for r in res for k in r["p_wall"]})
    print("   " + " ".join(f"{k:>10s}" for k in keys) + "  " + " ".join(f"{p:>7g}" for p in pts))
    for r in res:
        row = "   " + " ".join(f"{str(r['case'][k]):>10s}" for k in keys) + "  "
        row += " ".join(f"{r['p_wall'].get(str(int(p)) if p == int(p) else str(p), float('nan')):7.3g}"
                        for p in pts)
        print(row)


def cached(mode, cases, procs=2):
    path = HERE / f"nose_hlns_{mode}.json"
    old = json.loads(path.read_text()) if path.exists() else []
    have = {json.dumps(r["case"]["key"]) for r in old}
    todo = [c for c in cases if json.dumps(c["key"]) not in have]
    if todo:
        # save after every finished case, so a crash or restart loses at most the runs in flight
        with Pool(procs) as pool:
            for r in pool.imap_unordered(run, todo):
                old.append(r)
                path.write_text(json.dumps(old))
    by_key = {json.dumps(r["case"]["key"]): r for r in old}
    return [by_key[json.dumps(c["key"])] for c in cases]   # in the order of `cases`


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    procs = int(os.environ.get("NOSE_HLNS_PROCS", "2"))
    if mode == "check":
        base = dict(mf="Rn0.5", Rn=0.5, s0=0.02, s1=60.0)
        var = [dict(), dict(N=140), dict(s0=0.05), dict(c=3.0), dict(ds_max=0.15, ds_nose=0.008)]
        cases = []
        for v in var:
            c = dict(base, **v)
            c["key"] = ["check", v]
            cases.append(c)
        res = cached("check", cases, procs)
        print("Planar wave, Rn = 0.5 mm, |p_w| / |p_inc| (DNS near-tip level ~1.4)")
        table(res, ["N", "s0", "c", "ds_max"])
    elif mode == "dns":
        base = dict(mf="Rn0.5_long", Rn=0.5, s0=0.02, s1=240.0, ds_max=0.5)
        var = [dict(), dict(N=140), dict(c=3.0), dict(cut=150.0)]
        cases = [dict(base, **v, key=["dns", v]) for v in var]
        res = cached("dns", cases, procs)
        ds = json.loads((HERE.parents[0] / "data" / "schuabb2025_hwt8_dns.json").read_text())
        Ap = 0.0032
        dns = {int(round(r["conditions"]["x_m"] * 1e3)): r["value"] * 448.8 / Ap for r in ds["records"]
               if r["id"].startswith("fig3b/wall_pressure/f300/")}
        print("Planar wave from the nose, Rn = 0.5 mm, vs DNS Fig. 3b (|p_w| / |p_inc|)")
        table(res, ["N", "c", "cut"])
        mf = mean_flow("Rn0.5_long")
        print("   HLNS / DNS at the DNS stations (axial x_g; Fourier convention on both sides):")
        xs = sorted(x for x in dns if x <= 240)
        print("   " + " " * 22 + " ".join(f"{x:>6d}" for x in xs))
        for r in res:
            xg = mf.geometry.x_w(np.array(r["s"]))
            h = np.interp(xs, xg, r["pw"])
            print(f"   {str(r['case']['key'][1]):22s}" + " ".join(f"{a / dns[x]:6.2f}" for a, x in zip(h, xs)))
    elif mode == "quasisteady":
        # 30 kHz: the forced response must follow the steady flow's sensitivity to the
        # free-stream state of a slow wave (d ln M = -(1/(gamma M) + (gamma-1)/(2 gamma)) A)
        from hyptran.taylor_maccoll import cone_edge
        mf = mean_flow("Rn0.5_long")
        fs, gas = mf.freestream, mf.gas
        M, gm = fs["M1"], gas.gamma
        dlnM = -(1 / (gm * M) + (gm - 1) / (2 * gm))
        fc = lambda m: cone_edge(m, fs["p1"], fs["T1"], 7.0, gas).p / fs["p1"]
        k = (np.log(fc(M * 1.001)) - np.log(fc(M / 1.001))) / (2 * np.log(1.001))
        cone = (1 + k * dlnM) * fc(M)
        stag = (1 + 2 * dlnM) * nf.rayleigh_pitot(M, 1.0)
        cases = [dict(mf="Rn0.5_long", Rn=0.5, s0=0.02, s1=60.0, f=30e3, ds_max=0.5, N=N,
                      key=["qs", N]) for N in (60, 100)]
        res = cached("quasisteady", cases, procs)
        print(f"30 kHz planar wave, Rn = 0.5 mm: quasi-steady limits: stagnation point {stag:.2f}"
              f" (2 = d ln p02 / d ln M), cone {cone:.3f} (d ln p_c / d ln M = {k:.3f})")
        table(res, ["N"])
    elif mode == "oblique_check":
        # sensitivity of the dominant psi = 70 deg modes (Rn = 0.5): N, start, ds, top
        base = {n: dict(mf="Rn0.5_long", Rn=0.5, psi=70.0, n_az=n, s1=240.0, ds_max=0.5,
                        cut=140.0, ramp=0.0) for n in (1, 4, 8)}
        s0 = {1: 0.02, 4: 0.034, 8: 0.254}
        var = [dict(), dict(N=140), dict(early=True), dict(ds_max=0.25), dict(c=3.0)]
        cases = []
        for n, b in base.items():
            for v in var:
                c = dict(b, **{k: x for k, x in v.items() if k != "early"})
                c["s0"] = 0.02 if v.get("early") else s0[n]
                c["key"] = ["oblchk", n, v]
                cases.append(c)
        res = cached("oblique_check", cases, procs)
        old = {r["case"]["n_az"]: r["p_wall"] for r in
               json.loads((HERE / "nose_hlns_oblique_Rn0.5.json").read_text())
               if r["case"]["psi"] == 70.0}
        print("psi = 70 deg modes, Rn = 0.5 mm: |p_w| at 200 / 240 mm relative to the production run")
        for r in res:
            n, v = r["case"]["key"][1], r["case"]["key"][2]
            print(f"   n = {n}  {str(v):18s} " + "  ".join(
                f"{st} mm {r['p_wall'][st] / old[n][st]:.3f}" for st in ("200", "240")))
    elif mode == "oblique":
        # psi = 70 deg slow wave, azimuthal modes as hwt8_hlns_oblique_modes.py; mode n
        # starts where its forcing |J_n(K sin(psi) r)| first reaches 1e-5 (zero inflow;
        # the forcing below is negligible and the n / R terms near the axis are stiff)
        from scipy.special import jv
        Rn = float(sys.argv[2])
        psi = float(sys.argv[3]) if len(sys.argv) > 3 else 70.0
        fk = float(sys.argv[4]) if len(sys.argv) > 4 else 300.0        # kHz
        fhz = fk * 1e3
        # NOSE_HLNS_TUNNEL=larc20: LaRC 20-inch mean flow (nose_flow_solve.py ... tunnel=larc20),
        # domain to 300 mm, forcing cut before branch I of the dominant 325 kHz wave (191 mm)
        tunnel = os.environ.get("NOSE_HLNS_TUNNEL", "hwt8")
        lt = "" if tunnel == "hwt8" else f"_{tunnel}"
        S1, CUT = (240.0, 140.0) if tunnel == "hwt8" else (300.0, 180.0)
        ST = ("200", "220", "240") if tunnel == "hwt8" else ("260", "280", "300")
        name = f"Rn{Rn:g}{lt}_long"
        mf = mean_flow(name)
        K = hc.plane_wave_incident(mf, fhz, psi, 0).K * mf.l0          # 1/l0
        nmax = int(os.environ.get("NOSE_HLNS_NMAX", "40"))
        modes = [n for n in list(range(0, 31)) + list(range(32, 41, 2)) if n <= nmax]
        sg = np.linspace(0.0, S1, int(S1 * 1000) + 1)
        rr = mf.geometry.r_w(sg)

        def s_start(n):
            if n <= 1:
                return 0.02 if Rn >= 0.5 else 0.004
            j = np.flatnonzero(np.abs(jv(n, K * np.sin(np.radians(psi)) * rr)) >= 1e-5)[0]
            return max(float(sg[j]), 0.02 if Rn >= 0.5 else 0.004)
        ftag = lt + ("" if fk == 300.0 else f"_f{fk:g}")
        kf = ([] if fk == 300.0 else [fk]) + ([] if tunnel == "hwt8" else [tunnel])
        sm = {} if tunnel == "hwt8" else dict(smooth_mm=10.0)
        cases = [dict(mf=name, Rn=Rn, psi=psi, n_az=n, s0=s_start(n), s1=S1, ds_max=0.5,
                      cut=CUT, ramp=0.0, f=fhz, key=["obl", Rn, psi, n] + kf, **sm) for n in modes]
        planar = [dict(mf=name, Rn=Rn, psi=0.0, n_az=0, s0=s_start(0), s1=S1, ds_max=0.5,
                       cut=CUT, f=fhz, key=["obl", Rn, 0.0, 0] + kf, **sm)]
        res = cached(f"oblique_Rn{Rn:g}{ftag}", planar + cases, procs)
        table(res, ["psi", "n_az", "s0"])
        ref = res[0]["p_wall"]
        print(f"Azimuthal RMS relative to the planar wave (Rn = {Rn} mm, {fk:g} kHz, from the nose,"
              f" forcing cut at {CUT:g}-{CUT + 10:g} mm; modes n <= {max(modes)}; {tunnel}):")
        a = {r["case"]["n_az"]: r["p_wall"] for r in res[1:]}
        ns = sorted(a)
        for st in ST:
            # weights: 1 for listed modes, 2 for every second one (32..40 step 2)
            w = np.array([1.0 if n <= 30 else 2.0 for n in ns[1:]])
            amp = np.array([a[n][st] for n in ns[1:]])
            rms = np.sqrt(a[0][st] ** 2 + 2 * np.sum(w * amp**2))
            print(f"   {st} mm: planar {ref[st]:.3g}, psi = {psi:g}: RMS {rms:.3g}, ratio {rms / ref[st]:.4f}"
                  f" (n = 0 only {a[0][st] / ref[st]:.4f}; last mode / peak {amp[-1] / amp.max():.1e})")
