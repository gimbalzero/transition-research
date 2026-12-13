"""c_inputs: read from the AGARD files ONLY what the frozen model needs as input (LOOPC2 to LOOPC7 freezes): station
positions, mean-flow columns, q^2 and eps. No stress component is exported or printed. Writes c_inputs.json.
Line C sandbox, screen-grade."""
import json
import os
import re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "..", "data", "agard_ar345_homogeneous")
NUM = r"[-+]?(\d+\.?\d*|\.\d+)([eEdD][-+]?\d+)?"


def table(path, ncol):
    rows = []
    for ln in open(path, errors="replace"):
        t = ln.split()
        if len(t) == ncol and all(re.fullmatch(NUM, x) for x in t):
            rows.append([float(x.replace("D", "E").replace("d", "e")) for x in t])
    return np.array(rows)


def cumtime(x, U):
    return np.concatenate([[0.0], np.cumsum(0.5 * (1 / U[1:] + 1 / U[:-1]) * np.diff(x))])


out = {}
# ONERA transverse flows: x, Dt or x/L, U, u2, v2, w2, vw, eps, Lu, Lv, Lw
for case, D in (("HOM05", 15.8), ("HOM20", None), ("HOM14", None)):
    d = table(os.path.join(DATA, case, case.lower() + "a.dat"), 11)
    x, U, q2, eps = d[:, 0], d[:, 2], d[:, 3] + d[:, 4] + d[:, 5], d[:, 7].copy()
    note = "eps as in the file"
    if case == "HOM05":
        dq = np.gradient(q2, x)
        f1 = -D * d[:, 6] - 0.5 * U * dq
        f2 = -2 * D * d[:, 6] - 0.5 * U * dq
        r1, r2 = np.sqrt(np.mean((eps - f1) ** 2)), np.sqrt(np.mean((eps - f2) ** 2))
        if r1 < r2:
            eps = eps - D * d[:, 6]
            note = "file eps matches the form with -D vw; input is eps_file - D vw (frozen rule)"
        else:
            note = "file eps matches the form with -2 D vw; input is eps_file"
        print(f"HOM05 eps branch: {note}")
    out[case] = {"x": x.tolist(), "t": cumtime(x, U).tolist(), "U": U.tolist(), "q2": q2.tolist(), "eps": eps.tolist(), "note": note}
    print(f"{case}: {len(x)} stations, U {U.min():.2f} to {U.max():.2f}, 2 eps/q2 {np.min(2*eps/q2):.1f} to {np.max(2*eps/q2):.1f} /s")

# HOM12: x, D, Omega, U, u2, v2, q2, eps
for c in "abcd":
    d = table(os.path.join(DATA, "HOM12", f"hom12{c}.dat"), 8)
    x, U = d[:, 0], d[:, 3]
    out["HOM12" + c] = {"x": x.tolist(), "t": cumtime(x, U).tolist(), "D": d[:, 1].tolist(), "Omega": d[:, 2].tolist(),
                        "U": U.tolist(), "q2": d[:, 6].tolist(), "eps": d[:, 7].tolist()}
    print(f"HOM12{c}: {len(x)} stations, D {d[:,1].min():.1f} to {d[:,1].max():.1f}, Omega {d[:,2].min():.1f} to {d[:,2].max():.1f}, "
          f"2 eps/q2 {np.min(2*d[:,7]/d[:,6]):.1f} to {np.max(2*d[:,7]/d[:,6]):.1f} /s")

# HOM24: St, K, eps, b11, b22, b12, SK/eps, Relambda
d = table(os.path.join(DATA, "HOM24", "velocity.dat"), 8)
out["HOM24"] = {"St": d[:, 0].tolist(), "SK_eps": d[:, 6].tolist(), "Re_lambda": d[:, 7].tolist()}
print(f"HOM24: {len(d)} rows, St {d[0,0]:.1f} to {d[-1,0]:.1f}, SK/eps {d[:,6].min():.2f} to {d[:,6].max():.2f} (first {d[0,6]:.2f}, last {d[-1,6]:.2f})")

# HOM25: blocks
txt = open(os.path.join(DATA, "HOM25", "moonlee.dat"), errors="replace").read().split("FIELD ID")[1:]
St, q2s, eps2, cs = [], [], [], []


def block(lines, key, nrows=1):
    i = next(j for j, ln in enumerate(lines) if ln.strip().split(":")[0].strip() == key)
    return np.array([[float(x) for x in lines[i + 1 + r].split()] for r in range(nrows)])


for b in txt:
    L = b.splitlines()
    if not any(ln.strip() == "Ui,j" for ln in L):      # the legend also contains the words FIELD ID
        continue
    S = np.abs(block(L, "Ui,j", 3)).max()           # the file stores dU/dy = S in the transposed slot
    R, dR, P, Dm = (block(L, k)[0] for k in ("Rij", "dRij/dt", "Pij", "Dij"))
    tr = lambda v: v[0] + v[3] + v[5]
    c = (tr(P) - tr(dR)) / tr(Dm)                     # dq2/dt = P_ii - c D_ii
    St.append(float(block(L, "TOTAL SHEAR")[0, 0])); q2s.append(tr(R)); eps2.append(c * tr(Dm)); cs.append(c)
    Sval = S
out["HOM25"] = {"St": St, "S": float(Sval), "q2": q2s, "two_eps": eps2}
print(f"HOM25: {len(St)} fields, St {St}, S = {Sval:.4g}, budget factor c in dq2/dt = P_ii - c D_ii per field: " + " ".join(f"{c:+.3f}" for c in cs))
print("HOM25: S q2/eps per field: " + " ".join(f"{Sval*q/(e/2):.1f}" for q, e in zip(q2s, eps2)))

# HOM26: x1/h, Uc/Uco, S/So, stresses
for c in "ab":
    d = table(os.path.join(DATA, "HOM26", f"hom26{c}.dat"), 7)
    out["HOM26" + c] = {"x": d[:, 0].tolist(), "U": d[:, 1].tolist(), "S": d[:, 2].tolist()}
    print(f"HOM26{c}: x1/h " + " ".join(f"{v:.2f}" for v in d[:, 0]) + " | Uc/Uco " + " ".join(f"{v:.2f}" for v in d[:, 1]) + " | S/So " + " ".join(f"{v:.2f}" for v in d[:, 2]))
json.dump(out, open(os.path.join(HERE, "c_inputs.json"), "w"), indent=0)
