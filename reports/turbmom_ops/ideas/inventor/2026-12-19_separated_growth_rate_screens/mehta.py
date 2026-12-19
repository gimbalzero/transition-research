"""Mehta r=0.5 l_pk/delta and implied dl/dx per dU/Uc vs closure's own G. Usage: python -I mehta.py <repo>"""
import sys, re
from pathlib import Path
import numpy as np
txt = (Path(sys.argv[1]) / "data/mixing_layer_mehta1991/SHL02_C01.dat").read_text()
blocks = re.split(r"LEGEND = '([^']*)'", txt)
for lab, body in zip(blocks[1::2], blocks[2::2]):
    a = np.array([[float(v) for v in l.split()] for l in body.splitlines() if l.strip() and re.match(r"^\s*-?\d", l) and len(l.split()) == 9])
    if len(a) < 10: continue
    z, U, uv, ruv = a[:, 0], a[:, 1], a[:, 5], a[:, 8]
    o = np.argsort(z); z, U, uv, ruv = z[o], U[o], uv[o], ruv[o]
    s = np.gradient(U, z); i = int(np.argmax(np.abs(uv)))
    from scipy.ndimage import uniform_filter1d
    sm = uniform_filter1d(s, 5); l = np.sqrt(abs(uv[i])) / abs(sm[i])
    print(f"{lab}: l_pk/delta {l:.4f}  dl/dx per dU/Uc {l*0.04775:.5f}  ratio to own G 0.007767: {l*0.04775/0.007767:.2f}  R_uv at peak {ruv[i]:.2f}")
print("delta_om growth per dU/Uc (erf, sqrt(pi)*0.0955/2):", round(np.sqrt(np.pi) * 0.0955 / 2, 4), "own 0.0593 ->", round(np.sqrt(np.pi) * 0.0955 / 2 / 0.059284, 2))
