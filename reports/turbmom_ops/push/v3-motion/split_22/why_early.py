"""After stage 1's early check failed: is the reading wrong, or the expectation?  Diagnosis, no word.   python why_early.py WORK S1V0 S2V0
1. truth() against the flux worked out directly from the field, trial seed 99001, small box.   2. form and pairs, their own runs, over the draws' flux through k = 4, early times: must go to 1 as t -> 0."""
import os
import subprocess
import sys

import flowD
import numpy as np
import split as sp

work = sys.argv[1]
f = flowD.Flow(96, 1 / 3, False)
u = f.start(99001, 0)
E, D = [], {}
for i in range(46):
    E.append(f.rings((np.abs(u) ** 2).sum(0) / 2))
    if i in (5, 10, 40):
        tr = f.rings((np.conj(u) * f.rhs(u, 0.0)).real.sum(0)) + 2 * flowD.NU * E[-1] * np.arange(f.nr) / 9
        k2 = np.arange(f.nr) / 9
        w = np.where(k2 < 16 - 1e-6, 1, np.where(abs(k2 - 16) < 1e-6, 0.5, 0))
        D[i] = -(tr * w).sum()
    a = f.rhs(u, 0.0)
    y = u + 0.02 / 6 * a
    for g, c in ((0.01, 0.02 / 3), (0.01, 0.02 / 3), (0.02, 0.02 / 6)):
        a = f.rhs(u + g * a, 0.0)
        y += c * a
    u = y
z = dict(E=np.array(E), q=1 / 3, dt=0.02)
print("1. truth() over the field's own flux, less 1, per cent, t = .1 .2 .8:", " ".join(f"{100 * (sp.truth(z, i * 0.02, 4.0) / D[i] - 1):+.2f}" for i in D))
runs = [dict(np.load(x)) for x in sys.argv[2:4]]
subprocess.run([sys.executable, "exam_start.py", "0.05", "280", "s0.txt"], cwd=work, check=True, capture_output=True)
print("2. flux through k = 4 over the draws', less 1, per cent (two seeds)")
for t in (0.06, 0.1, 0.14, 0.2, 0.3, 0.4, 0.6, 0.8, 1.2):
    T = [sp.truth(r, t, 4.0) for r in runs]
    o = []
    for who in ("form", "pairs"):
        subprocess.run(["./round_dump", who, "0.03", "0.05", "280", "0.02", str(t), "s0.txt", "1.5:10"], cwd=work, env=dict(os.environ, DUMP="w.bin"), check=True, capture_output=True)
        x = sp.flux(np.fromfile(os.path.join(work, "w.bin")).reshape(280, -1, 3)[:, 0, 2], 4.0)
        o.append(f"{who} {100 * (x / T[0] - 1):+6.1f} {100 * (x / T[1] - 1):+6.1f}")
    print(f"   t {t:4.2f}  " + "   ".join(o))
