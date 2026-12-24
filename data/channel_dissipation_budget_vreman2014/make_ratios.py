"""Ratios of the dissipation-rate budget of Vreman & Kuerten (2014), Re_tau 590.  Run: python -I make_ratios.py DIR, DIR holding the four local source files.
Writes ratios.csv beside this script and prints the checks.  The source files aren't committed (README)."""
import hashlib
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

SHA = {"budget_dissrate": "02b62d63b999877eda453e85b06c8b7bb959c1ee85de206b776d749e5b30fd6d", "budget_tke": "4d1140f85980a5dae8bdf4880300e4c46a7a5347d20f69f0bceabaa947ae98f5",
       "basic_mean": "72585d434395257b47e66f0728f305bc27fb9f1de2f91167f217cc612c685cea", "basic_rms": "42ff99e81d97aa2e6a8bd10456792248cafaab820a7010c2b35f85cf85316cc0"}
AT = [5, 10, 15, 20, 30, 40, 50, 60, 70, 80, 90, 100, 125, 150, 200, 300, 400]
RE = 590.0


def read(folder, name):
    p = Path(folder) / f"Chan590_S1_{name}.txt"
    if hashlib.sha256(p.read_bytes()).hexdigest() != SHA[name]:
        raise SystemExit(f"{p.name}: not the file this was made from")
    return np.loadtxt(p, comments="%")


def main(folder):
    b, t, m, r = (read(folder, n) for n in ("budget_dissrate", "budget_tke", "basic_mean", "basic_rms"))
    assert b.shape == (192, 11) and t.shape == (192, 8) and np.allclose(b[:, 0], t[:, 0])
    y, A = b[:, 0], -t[:, 3] * RE                                  # A = dissipation/nu
    k = (r[:, 1:4] ** 2).sum(axis=1) / 2
    loss = -b[:, 6]                                                # 2 nu B
    terms = dict(M1=b[:, 1], M2=b[:, 2], M3=b[:, 3], G=b[:, 4], Tt=b[:, 7], Tp=b[:, 8], Tv=b[:, 9])
    use = (y > 5) & (y < 400)
    print("checks, y+ 5 to 400")
    print(f"  budget sum over 2 nu B, largest: {(abs(sum(terms.values()) - loss) / loss)[use].max():.4f}")
    print(f"  printed total against the sum of the columns, over 2 nu B: {(abs(b[:, 10] - (sum(terms.values()) - loss)) / loss)[use].max():.1e}")
    lap = CubicSpline(y / RE, A)(y / RE, 2) / RE
    print(f"  viscous transport against nu A'' from the k budget's dissipation, over 2 nu B: {(abs(lap - terms['Tv']) / loss)[use].max():.4f}")
    a2 = (r[:, 5:14] ** 2).sum(axis=1)
    print(f"  A from the nine rms gradients against the k budget's dissipation/nu: {(abs(a2 / A - 1))[use].max():.4f}")
    S = m[:, 6]
    print(f"  k budget sum over dissipation: {(abs(t[:, 1] + t[:, 3:7].sum(axis=1)) / -t[:, 3])[use].max():.4f}")
    h = y / RE
    cols = {f"{n}/loss": v / loss for n, v in terms.items()} | {"residual/loss": (sum(terms.values()) - loss) / loss,
            "P/eps": -t[:, 1] / t[:, 3], "loss*k/(A*eps)": loss * k / (A * -t[:, 3]), "Tv*y2/(nu*A)": terms["Tv"] * h**2 * RE / A, "M3*y2/(nu*A)": terms["M3"] * h**2 * RE / A,
            "k*S/eps": k * S / -t[:, 3]}
    lines = ["y_plus," + ",".join(cols)]
    for x in AT:
        lines.append(f"{x}," + ",".join(f"{float(CubicSpline(y, v)(x)):.4f}" for v in cols.values()))
    (Path(__file__).parent / "ratios.csv").write_text("\n".join(lines) + "\n")
    print("\n".join(line.replace(",", "  ") for line in lines))


main(sys.argv[1])
