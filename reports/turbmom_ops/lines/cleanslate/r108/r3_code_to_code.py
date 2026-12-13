"""R108 R3: code-to-code. Xiao alph10-9-3036 (Re_H 5600) against Krank, Kronbichler & Wall (Re_H 5600), stations 03-06
(x/H 1, 2, 3, 4). Screen-grade. Writes r3_code_to_code.json.

Cells are defined on the Krank geometry (reference): at each station, 0.2 H cells from the Krank wall + 0.05 H to the
height of the Krank U maximum over the lower half of the domain; the region of a cell is the sign of the Krank U at its
centre. Xiao is evaluated at the same absolute y: each committed column is interpolated in y, and the two columns
bracketing the station are interpolated linearly in x.
Jumps (no x-derivative): J_R = [R12,y]_{y1}^{y2}, J_N = [N]_{y1}^{y2}, N = uu - vv; R12,y on each dataset's own grid.
E_cc,R = rms(J_R,X - J_R,K)/rms(J_R,K), likewise E_cc,N, per region; E_cc = max(E_cc,R, E_cc,N) (conservative; used for
the floor). E_noise of alph10-9-3036 (base, per region) is recomputed here with R2's code.
Sign check (stop rule of this script): the median of uv over the compared points must have the same sign in both
datasets; otherwise the script stops, writes {"stopped": true} and MAIN is labelled "consistency only" (R108 C5).
A region with fewer than 3 cells is not evaluated (R108 C5/C6).
Frozen predictions: valid floor E_cc <= 1.5 E_noise; rival C (consistent finite-sample or code differences) E_cc >=
2 E_noise; in between: partial.
"""
import json
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as CM  # noqa: E402

sys.path.insert(0, os.path.join(CM.DATA, "periodic_hills_parameterized_xiao2020"))
sys.path.insert(0, os.path.join(CM.DATA, "periodic_hill_krank2018"))
import read_phx  # noqa: E402
import read_krank  # noqa: E402

CASE = "alph10-9-3036"


def xiao_at(cols, x, y, field):
    xs = np.array([float(np.atleast_1d(c["x"])[0]) for c in cols])
    i = int(np.searchsorted(xs, x)) - 1
    i = max(0, min(i, len(xs) - 2))
    w = (x - xs[i]) / (xs[i + 1] - xs[i])

    def col(c):
        yy = np.asarray(c["y"])
        if field == "N":
            f = np.asarray(c["uu"]) - np.asarray(c["vv"])
        elif field == "Ry":
            f = np.gradient(np.asarray(c["uv"]), yy)
        else:
            f = np.asarray(c[field])
        return np.interp(y, yy, f, left=np.nan, right=np.nan)
    return (1 - w) * col(cols[i]) + w * col(cols[i + 1]), (xs[i], xs[i + 1])


def main():
    sys.path.insert(0, os.path.join(HERE, os.pardir, "sketches"))
    import cs_data as cd
    print(cd.header())
    print(f"# R108 R3: code-to-code, Xiao {CASE} against Krank Re_H 5600, x/H 1-4")
    cols = read_phx.case(CASE)["columns"]
    P = CM.prepare(cols, 1, 1)
    rows = CM.evaluate(P, CM.hill_cells(P, 1, 0.2), 1 / read_phx.RE, 1)
    En = {reg: (CM.region_stats(rows, reg) or {}).get("E", np.nan) for reg in ("shear", "recirc")}
    J = {"shear": {"RX": [], "RK": [], "NX": [], "NK": []}, "recirc": {"RX": [], "RK": [], "NX": [], "NK": []}}
    uvX, uvK = [], []
    for n in (3, 4, 5, 6):
        s = read_krank.station(5600, n)
        x, y, U = s["x_H"], s["y_H"], s["U"]
        Nk, Ryk = s["uu"] - s["vv"], np.gradient(s["uv"], y)
        low = (y >= y[0] + 0.05) & (y <= y[0] + 0.5 * (y[-1] - y[0]))
        yUm = y[np.where(low)[0][np.argmax(U[low])]]
        y1 = y[0] + 0.05
        while y1 + 0.2 <= yUm:
            y2 = y1 + 0.2
            reg = "recirc" if np.interp(0.5 * (y1 + y2), y, U) < 0 else "shear"
            ye = np.array([y1, y2])
            RX, br = xiao_at(cols, x, ye, "Ry")
            NX, _ = xiao_at(cols, x, ye, "N")
            RK, NK = np.interp(ye, y, Ryk), np.interp(ye, y, Nk)
            if np.all(np.isfinite(RX)) and np.all(np.isfinite(NX)):
                J[reg]["RX"].append(RX[1] - RX[0]); J[reg]["RK"].append(RK[1] - RK[0])
                J[reg]["NX"].append(NX[1] - NX[0]); J[reg]["NK"].append(NK[1] - NK[0])
                uvX.append(xiao_at(cols, x, np.array([0.5 * (y1 + y2)]), "uv")[0][0])
                uvK.append(np.interp(0.5 * (y1 + y2), y, s["uv"]))
            y1 = y2
        print(f"station {n}: x/H {x:.2f}; Xiao columns used x {br[0]:.3f}, {br[1]:.3f}; Krank U max at y {yUm:.3f}")
    if np.sign(np.median(uvX)) != np.sign(np.median(uvK)):
        print("STOP: uv sign conventions differ between the datasets; R3 not evaluated")
        with open(os.path.join(HERE, "r3_code_to_code.json"), "w") as fh:
            json.dump({"stopped": True, "reason": "uv sign conventions differ"}, fh, indent=1)
        return
    out = {}
    for reg, d in J.items():
        a = {k: np.array(v) for k, v in d.items()}
        if len(a["RK"]) < 3:
            out[reg] = dict(n=len(a["RK"]), E_cc=np.nan)
            print(f"{reg}: fewer than 3 cells ({len(a['RK'])}); not evaluated")
            continue
        rms = lambda z: float(np.sqrt(np.mean(z ** 2)))
        eR = rms(a["RX"] - a["RK"]) / rms(a["RK"])
        eN = rms(a["NX"] - a["NK"]) / rms(a["NK"])
        ecc = max(eR, eN)
        e0 = En[reg]
        if not np.isfinite(e0):
            v = "E_noise not available"
        elif ecc <= 1.5 * e0:
            v = "VALID FLOOR (E_cc <= 1.5 E_noise)"
        elif ecc >= 2 * e0:
            v = "RIVAL C (E_cc >= 2 E_noise): floor set by code-to-code"
        else:
            v = "PARTIAL"
        out[reg] = dict(n=len(a["RK"]), E_cc_R=eR, E_cc_N=eN, E_cc=ecc, E_noise_case=e0, verdict=v)
        print(f"{reg}: cells {len(a['RK'])}; E_cc,R {eR:.3f}; E_cc,N {eN:.3f}; E_cc {ecc:.3f}; E_noise({CASE}) {e0:.3f} -> {v}")
    with open(os.path.join(HERE, "r3_code_to_code.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=float)


if __name__ == "__main__":
    main()
