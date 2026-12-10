"""Result 72: does a measured large-eddy (integral) length explain the cross-class L_nu/width of R71?

Rule (committed in R72.md, f62bcdc): nu_t = C sqrt(k) Lambda_u,x with one constant C (fixed on the plane jet);
pass if L_nu/Lambda_u,x is within 15% of the plane-jet value for the mixing layer AND the round wake (disk).
L_nu/width per flow from R71 (validation/turbmom_r71_length.log, mean half-width; ML delta_omega/2).

Lambda_u,x sources:
- plane jet: Cafiero & Obligado 2019 fig 2a (data/integral_scales_free_shear/cafiero_obligado2019_fig2a.csv),
  plateau = median over x/L_ref 20-50; delta assumed = mean half-width (stated in the rule).
- round wake disk: Johansson & George centreline spectrum (data/round_wake_johansson2003), Lambda = pi F(0)/(2 int F),
  F(0) = mean of the first n points (n = 3 and 6: the two estimates), r_1/2 = 1.375 delta*.
- mixing layer: Delville et al. AGARD SHL04 X-wire spectra (data/integral_scales_free_shear/delville_shl04/),
  Lambda = U T, T = S(0)/(4 int S df), S(0) from the lowest real bin (estimate 1) or the mean of the lowest 3 real
  bins (estimate 2); centre = max u'^2 and U = (U1+U2)/2; stations X = 200 and 800 mm; width delta_omega/2 from the
  X-wire mean profile.

    python3 validation/turbmom_r72_integral.py   -> .log alongside
"""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data" / "integral_scales_free_shear"
LOG = []
TOL = 0.15


def emit(s=""):
    print(s)
    LOG.append(s)


def trap(y, x):
    return float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(x)))


# ---- R71 L_nu/width (mean half-width; ML delta_omega/2), copied from turbmom_r71_length.log rows ----
def r71_lnu():
    txt = (ROOT / "validation" / "turbmom_r71_length.log").read_text().splitlines()
    out = {}
    for line in txt:
        for key, lab in (("plane jet", "plane jet"), ("round jet", "round jet"),
                         ("mixing layer (delta_w/2)", "mixing layer"), ("plane wake", "plane wake")):
            if line.startswith(key) and lab not in out:
                try:
                    out[lab] = float(line[len(key):].split()[0])
                except ValueError:
                    pass
    return out


def jet_cafiero():
    vals = {}
    with open(D / "cafiero_obligado2019_fig2a.csv") as f:
        for row in csv.reader(r for r in f if not r.startswith("#")):
            vals.setdefault(row[0], []).append((float(row[1]), float(row[2])))
    res = {}
    for k, v in vals.items():
        a = np.array(v)
        sel = a[(a[:, 0] >= 20) & (a[:, 0] <= 50), 1]
        res[k] = (float(np.median(sel)), float(sel.min()), float(sel.max()))
    return res


def round_wake_johansson():
    a = np.loadtxt(ROOT / "data" / "round_wake_johansson2003" / "spectrum_centreline.csv", delimiter=",", comments="#")
    k, F = a[:, 0], a[:, 1]
    # integral over the plotted range plus a -5/3 tail beyond the last point
    integ = trap(F, k) + F[-1] * k[-1] / (2.0 / 3.0)
    out = []
    for n in (3, 6):
        F0 = float(np.mean(F[:n]))
        out.append(np.pi * F0 / (2 * integ) / 1.375)  # Lambda / r_1/2
    return out, integ


def ml_delville(X):
    dd = D / "delville_shl04"
    m = np.loadtxt(dd / f"{X:04d}m.ml3", comments="#")
    a = np.loadtxt(dd / f"{X:04d}a.ml3", comments="#")
    y, U = m[:, 1], m[:, 2]
    U1, U2 = U.max(), U.min()
    dw = (U1 - U2) / np.max(np.abs(np.gradient(U, y)))
    i_uu = int(np.argmax(a[:, 2]))
    i_mid = int(np.argmin(np.abs(U - 0.5 * (U1 + U2))))
    res = {}
    pts = [("max u'^2", i_uu), ("U=(U1+U2)/2", i_mid)]
    for j in sorted({i_uu - 1, i_uu + 1, i_mid - 1, i_mid + 1} - {i_uu, i_mid}):
        pts.append((f"neighbour {j + 1}", j))
    for lab, i in pts:
        for comp in ("u", "v"):
            fn = dd / f"s{X:04d}ml{comp}.{i + 1:03d}"
            if not fn.exists():
                continue
            s = np.loadtxt(fn, comments="#")
            fr, S = s[:, 0], s[:, 2]
            fr, idx = np.unique(fr, return_index=True)
            S = S[idx]
            assert abs(s[0, 1] - y[i]) < 0.05, (fn, s[0, 1], y[i])
            real = fr > 50.0  # bins below 50 Hz are padded copies in the files
            fr_r, S_r = fr[real], S[real]
            integ = trap(S_r, fr_r) + S_r[0] * fr_r[0]  # flat extension to f = 0
            est = []
            for n in (1, 3):
                S0 = float(np.mean(S_r[:n]))
                T = S0 / (4 * integ)
                est.append(U[i] * T / (0.5 * dw * 1e-3))  # Lambda [m] / (delta_omega/2 [mm -> m])
            res[(lab, comp)] = (y[i], U[i], est)
    return dw, res


def main():
    emit("Result 72: L_nu/Lambda_u,x across classes (rule f62bcdc)")
    lnu = r71_lnu()
    emit(f"R71 L_nu/width (mean half-width): {lnu}")
    txt = (ROOT / "validation" / "turbmom_r71_length.log").read_text().splitlines()
    rw_lnu = tuple(float(next(l for l in txt if l.startswith(f"round wake disk k/u'2={kk}")).split()[4])
                   for kk in ("1.0", "1.25", "1.5"))
    emit(f"R71 round wake disk L_nu/r_1/2 (k/u'^2 1.0/1.25/1.5): {rw_lnu}")

    co = jet_cafiero()
    for k, (med, lo, hi) in co.items():
        emit(f"Cafiero & Obligado {k}: L/delta median(x/Lref 20-50) {med:.3f}  range {lo:.3f}-{hi:.3f}")
    rwj, integ = round_wake_johansson()
    emit(f"Johansson disk centreline: int F = {integ:.3f}; Lambda_u,x/r_1/2 (F0 over 3 / 6 points) = "
         f"{rwj[0]:.3f} / {rwj[1]:.3f}  change {abs(rwj[1]/rwj[0]-1)*100:.1f}%")

    mlv = {}
    for X in (200, 800):
        dw, res = ml_delville(X)
        emit(f"Delville ML X={X} mm: delta_omega = {dw:.2f} mm")
        for (lab, comp), (yy, uu, est) in res.items():
            ch = abs(est[1] / est[0] - 1) * 100
            emit(f"  {lab:14s} y={yy:7.2f} U={uu:6.2f}  Lambda_{comp},x/(dw/2) S0 1 bin / 3 bins = "
                 f"{est[0]:.3f} / {est[1]:.3f}  change {ch:.1f}%")
            mlv[(X, lab, comp)] = est

    # ---- decisive: L_nu/Lambda_u,x, constant on the plane jet ----
    emit("")
    emit("== decisive: L_nu/Lambda_u,x, constant C fixed on the plane jet ==")
    jet = lnu["plane jet"] / co["plane_jet"][0]
    emit(f"plane jet (cal.): L_nu/Lambda = {lnu['plane jet']:.3f}/{co['plane_jet'][0]:.3f} = {jet:.3f}")
    rows = {}
    for (X, lab, comp), ests in mlv.items():
        if comp != "u":
            continue
        for j, est in enumerate(ests):
            rows[f"ML X={X} {lab} S0 est {j+1}"] = lnu["mixing layer"] / est
    for j, lam in enumerate(rwj):
        for lnu_rw, kk in zip(rw_lnu, ("1.0", "1.25", "1.5")):
            rows[f"round wake disk k/u'^2 {kk} F0 est {j+1}"] = lnu_rw / lam
    ok_ml, ok_rw = True, True
    for name, r in rows.items():
        dev = r / jet - 1
        flag = abs(dev) <= TOL
        emit(f"  {name:42s} L_nu/Lambda = {r:.3f}  vs jet {dev*100:+6.1f}%  {'in' if flag else 'OUT'}")
        if name.startswith("ML"):
            ok_ml &= flag
        else:
            ok_rw &= flag
    emit(f"mixing layer within 15% (all estimates): {ok_ml};  round wake within 15% (all estimates): {ok_rw}")
    emit(f"DECISIVE (ML AND round wake): {'PASS' if ok_ml and ok_rw else 'FAIL'}")
    emit("Plane-wake part of the task's criterion: NOT TESTABLE (no open plane-wake integral-scale data).")

    # sensitivity to the unknown C&O delta: what jet Lambda/width would make the round wake (k/u'^2 1.25) pass?
    need = lnu["plane jet"] / (rw_lnu[1] / np.mean(rwj))
    emit(f"Sensitivity: the round wake (central) matches the jet only if the jet's Lambda_u,x/half-width = {need:.3f} "
         f"(C&O read {co['plane_jet'][0]:.3f}), i.e. C&O delta = {co['plane_jet'][0]/need:.2f} half-widths.")
    (Path(__file__).with_suffix(".log")).write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
