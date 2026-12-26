"""python check_run.py twin   : response along moving particles against two true runs with +-h of the nudge
python check_run.py resume D : a chain stopped after window 0 and resumed gives window 1 bit for bit (N 48, short)"""
import subprocess, sys
import numpy as np
from box import Box
from run import Path
if sys.argv[1] == "twin":
    b = Box(48, 0.03, np.float64); r = np.random.default_rng(5); sp = lambda k: k**4 / (1 + (k / 2)**2)**(17 / 6) * np.exp(-0.1 * k)
    u = b.random(r, sp); u *= np.sqrt(1.5 / b.energy(u)); d = b.random(r, sp); d *= np.sqrt(1.5 / b.energy(d)); dt, n = 0.01, 40
    def go(u, tang):
        p = Path(b); 
        for i in range(n + 1):
            if i % 2 == 0: p.advance(u, tang[0] if tang else 0 * u, 0 if i == n else 2 * dt)
            if i < n: u, tang = b.step(u, tang, dt, None)
        return p.vel
    h = 1e-4; D = go(u, [d])[1]; fd = (go(u + h * d, [])[0] - go(u - h * d, [])[0]) / (2 * h)
    e = np.sqrt(((D - fd)**2).mean() / (fd**2).mean()); print("particle response against twins, relative error %.1e, limit 2e-2: %s" % (e, "pass" if e < 2e-2 else "FAIL"))
else:
    D = sys.argv[2]; a = lambda n, o: subprocess.check_call([sys.executable, "run.py", "48", "0.03", "7", str(n), "0.08", "0.01", "4", D + "/" + o, "0.3"])
    a(1, "x"); a(2, "x"); a(2, "y"); x, y = (np.load(D + "/%s/w_7_0001.npz" % o) for o in "xy")
    print("resume bit for bit:", "pass" if all(np.array_equal(x[k], y[k]) for k in x.files) else "FAIL")
