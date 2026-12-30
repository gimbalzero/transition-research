"""CLOSED to Marit, Ermengild, Hallveig. Known closures (round.cpp, kaneda-shear b6af0e005) on the exam's start.
python closures.py ROUND WHO CASE dk dt narrow|broad      prints E of the band 1.5 to 6 (all three directions, 1.5 times round.cpp's) at t = 0, .5, 1"""
import os
import subprocess
import sys
import tempfile

import numpy as np

NU, KMAX, V = .03, 28.4, dict(L=1., M=1., S=3.)
BAND = dict(L=(.3, 1.), M=(2., 4.), S=(7., 12.))
NARROW = (.4, .9)            # carriers only: nearly the same mean k², fewer sizes


def start(dk, case, narrow):
    k = np.arange(1, round(KMAX / dk) + 1) * dk
    E = 0 * k
    for c in case:
        a, b = NARROW if narrow and c == "L" else BAND[c]
        h = np.where((k > a + 1e-9) & (k < b - 1e-9), np.sin(np.pi * (k - a) / (b - a)) ** 2, 0)
        E += h * 1.5 * V[c] ** 2 / (h.sum() * dk)
    return k, E


if __name__ == "__main__":
    prog, who, case, dk, dt, hump = sys.argv[1:7]
    k, E = start(float(dk), case, hump == "narrow")
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
        np.savetxt(f, np.c_[k, E], fmt="%.17g")
    out = subprocess.run([prog, who, str(NU), dk, str(len(k)), dt, "1", f.name, "1.5:6", "0", str(round(.5 / float(dt)))], capture_output=True, text=True, check=True).stdout
    os.unlink(f.name)
    print(who, case, dk, dt, hump, *(f"{1.5 * float(x.split()[4]):.6f}" for x in out.splitlines() if " band " in x), flush=True)
