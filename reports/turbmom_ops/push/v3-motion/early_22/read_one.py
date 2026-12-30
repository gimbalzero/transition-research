"""Reads make_one.sh's files and gives the words of ../one_path.md.   python read_one.py WORK PIECES_PROGRAM"""
import glob
import os
import subprocess
import sys

import numpy as np

W, prog = sys.argv[1:3]
L = lambda g: np.concatenate([np.load(f)["o"] for f in sorted(glob.glob(os.path.join(W, g)))])
o, b72, b96 = L("O*.npz"), L("B*.npz"), L("C*.npz")          # B: waves to 12; C: to 16, its starts are the first 40 of each piece of B
same = np.concatenate([np.load(f)["o"][:40] for f in sorted(glob.glob(os.path.join(W, "B*.npz")))])
q = 0.5
G = [np.load(f) for f in sorted(glob.glob(os.path.join(W, "G*.npz")))]
num, n = sum(g["o"] for g in G), sum(int(g["n"]) for g in G)
k = np.sqrt(np.arange(num.shape[1])) * q
rate = num[1] / np.maximum(num[0], 1e-300)
sd = np.sqrt(np.maximum(sum(g["sq"] for g in G) / n - (sum(g["si"] for g in G) / n) ** 2, 0) / n)
K = np.arange(1, 241) * 0.05
ok = (num[0] > 1e-12) & (k > 0) & (k < 7.5)
co = np.polyfit(k[ok] ** 2, rate[ok] / k[ok] ** 2, 6, w=k[ok] ** 2 / sd[ok])            # rate / k^2, smooth in k^2
c1 = K**2 * np.polyval(co, np.minimum(K, 7.2) ** 2)
np.savetxt(os.path.join(W, "c1.txt"), c1)
run = lambda *a: np.array([x.split() for x in subprocess.run([prog, "0.05", "240", *a], capture_output=True, text=True, check=True).stdout.splitlines()], float)
P0, P1 = run(), run(os.path.join(W, "c1.txt"))


def flux(z, i, k0):
    return -(4 * np.pi * z[:, 0] ** 2 * 0.05 * z[:, i] * np.where(z[:, 0] < k0 - 1e-9, 1, np.where(abs(z[:, 0] - k0) < 1e-9, 0.5, 0))).sum()


print(f"{len(o)} draws; diagonal rates {n} draws.  All over a.")
print("diagonal rate on one path, smooth curve | pairs' P | form's H:", "  ".join(f"k {x}: {c1[round(x / 0.05) - 1]:.2f} | {P0[round(x / 0.05) - 1, 9]:.2f} | {P0[round(x / 0.05) - 1, 8]:.2f}" for x in (1.5, 2.5, 4.0, 6.0)))
LY = {2.5: (-2.73, -2.89), 4.0: (-1.17, -4.48)}
B = {2.5: -3.78, 4.0: -8.14}
for k0 in (2.5, 4.0):
    w = lambda m: np.where((np.arange(m) * q * q) < k0 * k0 - 1e-6, 1, np.where(abs(np.arange(m) * q * q - k0 * k0) < 1e-6, 0.5, 0))
    r = lambda z: (-4 * z[:, 2] @ w(z.shape[2])).mean() / (-2 * z[:, 1] @ w(z.shape[2])).mean()
    A = (-2 * b72[:, 1] @ w(b72.shape[2])).mean()
    v = -4 * o @ w(o.shape[2]) / A
    m, e = v.mean(0), v.std(0, ddof=1) / len(v) ** 0.5
    s, es = v.sum(1).mean(), v.sum(1).std(ddof=1) / len(v) ** 0.5
    b8, cut = r(b72), r(same) / r(b96) - 1
    good = abs(s - b8) <= 3 * es and abs(cut) <= 0.02
    print(f"k0 {k0}: loop' {m[0]:+.2f} +- {e[0]:.2f}  lines' {m[1]:+.2f} +- {e[1]:.2f}  closed' {m[2]:+.2f} +- {e[2]:.2f}  sum {s:+.2f} +- {es:.2f}  b, waves to 12: {b8:+.2f}; against waves to 16, same starts: {100 * cut:+.1f}%")
    x, y, b = abs(m[0]), 2 * e[0], abs(B[k0])
    word = "none, sum check missed" if not good else "ONE PATH HOLDS NEARLY ALL OF IT IN THE LINES" if x + y <= 0.15 * b else "ONE PATH IS NO BETTER THAN THREE" if x - y >= 0.8 * abs(LY[k0][1]) else "IN BETWEEN"
    print(f"   beside: L at places {LY[k0][0]}, L + Y on three paths {LY[k0][1]}, b {B[k0]} | WORD: {word}")
    a, E, k_, pa, D = (flux(P1, i, k0) for i in (1, 2, 5, 6, 7))
    print(f"   beside, only diagonal averages: lines_d {(E + k_ + pa + D) / a:+.2f} = E {E / a:+.2f} L_k {k_ / a:+.2f} L_partners {pa / a:+.2f} D {D / a:+.2f}; left out of b: {B[k0] - (E + k_ + pa + D) / a:+.2f}")
