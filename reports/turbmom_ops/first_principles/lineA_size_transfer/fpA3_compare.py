"""fpA3_compare: score the blind prediction table (committed at d335850) against the AGARD HOM21 / HOM22 files, by the
procedure frozen in LOOPA3_FREEZE.md. Sandbox line A, screen-grade. Exits non-zero on FAIL."""
import json
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
D = os.path.join(ROOT, "data", "homogeneous_shear_agard_hom21_hom22")
UC = 12.4                                                        # m/s, HOM21 data sheet


def table(path):
    rows = []
    for ln in open(path, errors="replace"):
        try:
            v = [float(x) for x in ln.split()]
        except ValueError:
            continue
        if len(v) >= 2:
            rows.append(v)
    n = min(len(r) for r in rows)
    return np.array([r[:n] for r in rows])


def scale(r, R):
    """Frozen procedure: trapezoid from zero to the first zero crossing or the last point; exponential tail if the
    last value is above 0.1."""
    if r[0] > 0:
        r, R = np.concatenate([[0.0], r]), np.concatenate([[1.0], R])
    neg = np.nonzero(R <= 0)[0]
    if len(neg):
        i = neg[0]
        r0 = r[i - 1] + (r[i] - r[i - 1]) * R[i - 1] / (R[i - 1] - R[i])
        r, R = np.concatenate([r[:i], [r0]]), np.concatenate([R[:i], [0.0]])
    L = float(np.sum(0.5 * (R[1:] + R[:-1]) * np.diff(r)))
    if R[-1] > 0.1:
        ell = -1.0 / np.polyfit(r[-3:], np.log(R[-3:]), 1)[0]
        L += R[-1] * ell
    return L


pred = json.load(open(os.path.join(HERE, "fpA3_prediction.json")))
last3 = lambda a: float(np.mean(a[-3:]))
A = table(os.path.join(ROOT, "data", "homogeneous_shear_tavoularis_corrsin1981", "HOM21A.DAT"))
L11 = last3(table(os.path.join(D, "HOM21D.DAT"))[:, 1]) * 1e-3
eps = last3(table(os.path.join(D, "HOM21F.DAT"))[:, 1])
u1 = np.sqrt(last3(A[:, 1]) * 1e-4) * UC
BA, BB = table(os.path.join(D, "HOM21BA.DAT")), table(os.path.join(D, "HOM21BB.DAT"))
CA, CB, CC = (table(os.path.join(D, f"HOM21C{c}.DAT")) for c in "ABC")
Lb1, Lb2, Lb3 = scale(BA[:, 0], BA[:, 1]), scale(BB[:, 0], BB[:, 1]), scale(BB[:, 0], BB[:, 2])
Lc1, Lc2, Lc3 = scale(CA[:, 0], CA[:, 1]), scale(CB[:, 0], CB[:, 1]), scale(CC[:, 0], CC[:, 1])
print(f"HOM21, last three stations: L11,1 = {L11 * 1e3:.1f} mm, eps = {eps:.2f} m2/s3, u1' = {u1:.3f} m/s; S L11,1/u1' = {46.8 * L11 / u1:.2f} "
      f"(model {pred['SL']['value']:.2f}, not scored)")
print(f"integral scales from the correlations [mm]: u1 along x1 {Lb1:.1f} (fig. 8) and {Lc1:.1f} (fig. 9), along x2 {Lb2:.1f}, along x3 {Lb3:.1f}; "
      f"u2 along x1 {Lc2:.1f}, u3 along x1 {Lc3:.1f}")
g, gL = [], []
for c in "ABC":
    T = table(os.path.join(D, f"HOM22KT{c}.DAT"))
    half = T[:, 0] >= 0.5 * (T[0, 0] + T[-1, 0])
    g.append(np.polyfit(T[half, 0], np.log(T[half, 1]), 1)[0]); gL.append(np.polyfit(T[half, 0], np.log(T[half, 6]), 1)[0])
    print(f"HOM22 file KT{c}: {half.sum()} points in the second half of St {T[0, 0]:.1f} to {T[-1, 0]:.1f}; d ln q2/d(St) = {g[-1]:+.4f}, d ln L11,1/d(St) = {gL[-1]:+.4f}")
meas = dict(A1=L11 * eps / u1**3, A2=Lb2 / Lb1, A3=Lb3 / Lb1, A4=Lc2 / Lc1, A5=Lc3 / Lc1, B1=float(np.mean(g)), B2=float(np.mean(gL)))
ok, hits = True, 0
for k in ("A1", "A2", "A3", "A4", "A5", "B1", "B2"):
    p = pred[k]
    err = p["value"] / meas[k] - 1
    good = p["predicted"] and abs(err) <= 0.25
    hits += good; ok &= good
    print(f"{k} {p['name']:>18s}: predicted {p['value']:.4f}{'' if p['predicted'] else ' (declared NOT PREDICTED)'}, measured {meas[k]:.4f} ({err:+.0%}): {'PASS' if good else 'FAIL'}")
print(f"scored quantities within 25%: {hits} of 7")
print("reported, not scored: Rogers & Moin DNS (HOM23), last three times of each run; model", ", ".join(f"{pred[k]['name']} {pred[k]['value']:.3f}" for k in ("A2", "A3", "R1", "R2")))
for run in "uwx":
    T = table(os.path.join(ROOT, "data", "homogeneous_shear_rogers_moin1987", f"hom23{run}L.dat"))
    T = T[T[:, 0] > 0][-3:]
    print(f"   run C128{run.upper()}: L11,2/L11,1 {np.mean(T[:, 2] / T[:, 1]):.3f}, L11,3/L11,1 {np.mean(T[:, 3] / T[:, 1]):.3f}, "
          f"L22,2/L11,1 {np.mean(T[:, 4] / T[:, 1]):.3f}, L33,3/L11,1 {np.mean(T[:, 5] / T[:, 1]):.3f}")
print("VERDICT: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
