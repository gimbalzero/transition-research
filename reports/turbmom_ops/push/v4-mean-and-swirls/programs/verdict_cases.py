"""Made-up rows for verdict.py: each must give the word beside it."""
import numpy as np, tempfile, subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(0)
def rows(T, A=2.85, E=2., share=.4, s=.4, trend=0., noise=.1):
    t = np.arange(1., T+1); a = A + noise*rng.standard_normal(len(t)); c = share*E*np.exp(-trend*t); tot = E + A*A/4
    return np.stack([t, a, tot - c, c, 0*t+8, 0*t, 0*t+s, 0*t+2], 1)
def case(want, cand={}, **over):
    d = tempfile.mkdtemp(); f = {"full_%d_.053333_%d" % (N, i): rows(1500, share=0, s=0)[:, :6] for N in (24, 32) for i in (1, 2)}
    f |= {"base_%d" % i: rows(1000, A=3.6) for i in (1, 2)} | {n: rows(1000, **cand) for n in ("c8_1", "c8_2", "c16_1", "c8_1_big", "c8_1_half", "c8_1_32")}
    for k, v in over.items(): f[k.replace("P", ".")] = rows(**({"T": 1500 if k[0] == "f" else 1000} | v))
    for k, v in f.items(): np.savez(d + "/" + k, rows=v)
    out = subprocess.run([sys.executable, here + "/verdict.py", d], capture_output=True, text=True); got = (out.stdout + out.stderr).strip().split("\n")[-1]
    print("ok  " if want in got else "BAD ", want, "|", got)
case("VERDICT: LIVES HERE"); case("weighs too little", dict(share=.012)); case("weighs too little", dict(share=.3, trend=.004)); case("THE FLOW ITSELF", dict(s=1e-4)); case("THE FLOW ITSELF", dict(share=1e-5))
case("THE FLOW ITSELF", dict(s=1e-4), c8_2=dict(share=1e-5)); case("FORM STOPPED", dict(A=3.7)); case("VERDICT: UNDECIDED", dict(A=3.15)); case("GO ON", c16_1=dict(A=3.3)); case("NO SINGLE END", c16_1=dict(A=3.08)); case("NO SINGLE END", c16_1=dict(s=1e-4))
case("GO ON", dict(s=.01)); case("UNCONVERGED", c8_1_32=dict(E=5.)); case("UNCONVERGED", c8_1_half=dict(s=1e-4)); case("UNCONVERGED", full_32_P053333_1=dict(A=3.5), full_32_P053333_2=dict(A=3.5))
case("UNCONVERGED", c8_1_half=dict(noise=4.)); case("NO VERDICT", c8_2=dict(T=450)); case("baseline can't", base_1=dict(A=2.85), base_2=dict(A=2.85))
