"""cleanslate T8 (row A33, self-similarity of free-shear stress profiles), frozen in amendment 15. Screen-grade.
Blind to values: only the file structure (station list, point counts, column meanings) was looked at.

Data: data/mixing_layer_mehta1991/SHL02_C0{1..5}.dat (Mehta 1991, AGARD SHL02): similarity profiles against
zeta = (y - y0)/delta for r = U2/U1 = 0.5, 0.6, 0.7, 0.8, 0.9; stations x = 12-267 cm. Graded: r = 0.5, 0.6, 0.7 (the
README says the paper calls only these self-similar); r = 0.8, 0.9 reported, ungraded.
Stations used: x = 111, 144, 205, 236, 267 cm (the paper's linear-growth fit range 100-275 cm, from C06 / README).
Quantities: u'^2/Uo^2 (col 4), v'^2/Uo^2 (col 5), |u'v'|/Uo^2 (col 6).
Peak P = max over zeta of the 5-point running mean (points sorted by zeta). D = (max - min)/mean of P over the five
stations. Shape S = max over stations of rms over zeta in [-1, 1] (41 points, linear interpolation) of
(q_station - q_station-mean)/P_mean.
Pass (A33 holds for the stresses here): every graded D <= 0.10 and every graded S <= 0.10.
Fail: any graded D >= 0.25. Otherwise partial. Also reported: whether each peak is monotone in x.
Resolution: 3-point running mean instead of 5; any D or S changing by more than 0.02 absolute -> inconclusive.
"""
import os
import re
import numpy as np
import cs_data as cd

ST = [111, 144, 205, 236, 267]
Q = {"u2": 3, "v2": 4, "uv": 5}


def load(f):
    blocks, cur = {}, None
    for line in open(f):
        m = re.search(r"LEGEND = 'X = (\d+) cm'", line)
        if m:
            cur = int(m.group(1))
            blocks[cur] = []
            continue
        p = line.split()
        if cur is not None and len(p) == 9:
            try:
                blocks[cur].append([float(x) for x in p])
            except ValueError:
                pass
    return {k: np.array(sorted(v)) for k, v in blocks.items()}


def runmean(a, n):
    return np.convolve(a, np.ones(n) / n, mode="valid")


def stats(B, n):
    out = {}
    z = np.linspace(-1, 1, 41)
    for q, c in Q.items():
        peaks, prof = [], []
        for x in ST:
            b = B[x]
            val = np.abs(b[:, c]) if q == "uv" else b[:, c]
            peaks.append(runmean(val, n).max())
            prof.append(np.interp(z, b[:, 0], val))
        peaks = np.array(peaks)
        prof = np.array(prof)
        D = (peaks.max() - peaks.min()) / peaks.mean()
        S = float(np.max(np.sqrt(np.mean((prof - prof.mean(axis=0)) ** 2, axis=1))) / peaks.mean())
        mono = bool(np.all(np.diff(peaks) >= 0) or np.all(np.diff(peaks) <= 0))
        out[q] = (D, S, mono, peaks)
    return out


def main():
    print(cd.header())
    print("# T8: do the mixing-layer stress profiles collapse across stations x = 111-267 cm? (A33)")
    verdict_ok, verdict_fail, unres = True, False, []
    for i, r in enumerate((0.5, 0.6, 0.7, 0.8, 0.9), start=1):
        B = load(os.path.join(cd.D, "mixing_layer_mehta1991", f"SHL02_C0{i}.dat"))
        a, b = stats(B, 5), stats(B, 3)
        graded = r <= 0.7
        for q in Q:
            D, S, mono, peaks = a[q]
            Dt, St = b[q][0], b[q][1]
            print(f"r={r} {q}: D={D:.3f} S={S:.3f} monotone in x: {mono}; peaks " +
                  " ".join(f"{p:.5f}" for p in peaks) + f"; 3-pt D={Dt:.3f} S={St:.3f}" + ("" if graded else "  (ungraded)"))
            if graded:
                verdict_ok &= (D <= 0.10 and S <= 0.10)
                verdict_fail |= D >= 0.25
                if abs(Dt - D) > 0.02 or abs(St - S) > 0.02:
                    unres.append(f"r={r} {q}")
    if unres:
        v = "INCONCLUSIVE (resolution: " + ", ".join(unres) + ")"
    else:
        v = "PASS" if verdict_ok else ("FAIL" if verdict_fail else "PARTIAL")
    print(f"VERDICT T8 (screen-grade): {v}")


if __name__ == "__main__":
    main()
