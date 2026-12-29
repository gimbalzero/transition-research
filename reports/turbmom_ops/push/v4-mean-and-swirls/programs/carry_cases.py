"""Made-up runs with a known answer for each word of carry_read.py. All quantities swing together, as in real runs.  python carry_cases.py"""
import os, sys, subprocess, tempfile, numpy as np
h = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(3); d = tempfile.mkdtemp()
def make(name, G, p, on, swing=.15):                         # G loss rate; p, on: rates of the two dropped terms; viscosity takes the rest
    n = 2000; z = np.convolve(rng.standard_normal(n + 60), np.ones(60)/60**.5, "valid")[:n]; z2 = np.convolve(rng.standard_normal(n + 60), np.ones(60)/60**.5, "valid")[:n]
    S = .85*(1 + swing*z); k = np.zeros((n, 12, 3)); f = S*(1 + swing*z2)
    k[:, 0, 0] = G*f; k[:, 10, 1] = -p*f; k[:, 9, 1] = -on*f; k[:, 11, 2] = -(G - p - on)*S*(1 + swing*z)
    np.savez(os.path.join(d, name), kx=k, kh=k, row=np.c_[np.arange(1, n+1.), S, S, S])
for w, G, p, on in (("PRESSURE", .4, .15, .02), ("CARRIED ACROSS Y", .4, .02, .15), ("INDIRECT", .4, .01, .02), ("INDIRECT", .4, 0, 0), ("NO GAP OF .05", .2, .1, 0), ("NO GAP SHOWN", .272, .02, 0), ("MIXED", .4, .08, .07), ("MIXED", .4, .35, -.2)):
    for i in "123": make("f"+i, G, p, on, .04 if w == "MIXED" else .15); make("b"+i, .25, 0, 0, .04 if w == "MIXED" else .15)
    o = subprocess.run([sys.executable, h + "/carry_read.py", f"{d}/f1,{d}/f2", f"{d}/b1,{d}/b2", f"{d}/f3", f"{d}/b3"], capture_output=True, text=True).stdout.strip().split("\n")
    sh = "  ".join(x.split(":")[1].strip() if ":" in x else x for x in o[5:8]); print("ok " if o[-1] == "WORD: " + w else "BAD", w, "|", o[-1], "| p %.2f on %.2f of gap %.2f |" % (p, on, G-.25), sh)
make("f3", .4, .02, .15); make("f1", .4, .15, .02); make("f2", .4, .15, .02); make("b1", .25, 0, 0); make("b2", .25, 0, 0)      # finer net disagrees
o = subprocess.run([sys.executable, h + "/carry_read.py", f"{d}/f1,{d}/f2", f"{d}/b1,{d}/b2", f"{d}/f3", f"{d}/b3"], capture_output=True, text=True).stdout.strip().split("\n"); print("ok " if "UNCONVERGED (would be: PRESSURE): the finer net gives CARRIED ACROSS Y" in o[-1] else "BAD", o[-1])
