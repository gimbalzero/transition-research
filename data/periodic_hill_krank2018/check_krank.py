"""Checks of the committed Krank et al. periodic-hill DNS files (run: python -I data/periodic_hill_krank2018/check_krank.py).
1. file integrity: sha512 of the two distributed zips as recorded (the zips themselves are not committed; see README);
2. k = (uu + vv + ww)/2 on every row; |W| (should be ~0, statistical averaging error);
3. flow rate: integral of U dy over each station equals u_b * (3.036 - 1) H = 2.036 (bulk velocity defined at the crest);
4. separation / reattachment from the zero crossings of the bottom-wall c_f against the files' header values (0.20, 4.51 at 10595)."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import read_krank as K
for re in (5600, 10595):
    print(f"Re_H {re}")
    print("  recorded zip sha512:", open(K.HERE / f"KKW_DNS_Periodic_Hill_Re{re}.sha512").read().split()[0][:24], "...")
    for n in range(1, 11):
        d = K.station(re, n)
        kerr = np.max(np.abs(d["k"] - 0.5 * (d["uu"] + d["vv"] + d["ww"])))
        Q = np.trapezoid(d["U"], d["y_H"])
        print(f"  station {n:2d} x/H {d['x_H']:4.2f}: y_wall {d['y_H'][0]:.4f}, n {len(d['y_H'])}, max|k - tr/2| {kerr:.1e}, "
              f"max|W| {np.max(np.abs(d['W'])):.1e}, int U dy {Q:.4f} (2.036), min uv {d['uv'].min():+.4f}")
    w = K.wall(re, "bottom"); s = np.sign(w["cf"]); z = w["x_H"][:-1][np.diff(s) != 0]
    print(f"  bottom-wall c_f sign changes at x/H: {np.round(z, 3).tolist()} (file headers: 5600 sep 0.17, reatt 5.04 +- 0.09; 10595 sep 0.20, reatt 4.51 +- 0.06)")
