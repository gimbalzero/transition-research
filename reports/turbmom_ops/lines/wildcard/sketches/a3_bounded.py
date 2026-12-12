"""Audition 3, second pass (screen-grade): for each a, tune the base constant C0 so that S_plane = 0.105,
then report S_round, S_wake and the rows. Uniform N0, F = 1/(1 + a e_hat), e_hat = e/sqrt(1 + e^2) (axis-bounded)."""
import numpy as np
_src = open("a3_extra_strain.py").read().split("C0 = 1.0   #")[0]
_old = "            e = 2 * S * np.abs(b * f - xi * p) / p\n"
assert _old in _src
exec(_src.replace(_old, _old + "            e = e / np.sqrt(1 + e * e)   # axis-bounded e_hat\n"))

N0 = lambda x, f: np.ones_like(x); Ff = lambda z: 1 / (1 + z)
def run(kind, a, C):
    global C0
    C0 = C
    return solve(kind, N0, Ff, a)[0]
print(" a     C0      S_plane S_round S_wake  wake/plane round/plane   bands: plane .100-.110 round .086-.102 wake .060-.105")
for a in (0, 2, 4, 6, 8, 12, 16):
    lc0, lc1 = np.log(0.034 * (1 + 0.3 * a)), np.log(0.034 * (1 + 0.3 * a)) + 0.1
    g = lambda lc: np.log(run("jet", a, np.exp(lc)) / 0.105)
    g0, g1 = g(lc0), g(lc1); ok = True
    for _ in range(12):
        if abs(g1) < 2e-4: break
        if g1 == g0 or abs(g1 - g0) < 1e-9: ok = False; break
        lc0, lc1, g0 = lc1, lc1 - g1 * (lc1 - lc0) / (g1 - g0), g1
        lc1 = min(lc1, lc0 + 1.5); g1 = g(lc1)
    C = np.exp(lc1); Sj = run("jet", a, C); Sr = run("round", a, C); Sw = run("wake", a, C)
    inb = (0.100 <= Sj <= 0.110) and (0.086 <= Sr <= 0.102) and (0.060 <= Sw <= 0.105) and 0.55 <= Sw/Sj <= 1.05 and 0.82 <= Sr/Sj <= 1.0
    print(f"{a:3.0f}  {C:.4f}  {Sj:.4f}  {Sr:.4f}  {Sw:.4f}   {Sw/Sj:.3f}      {Sr/Sj:.3f}     {'ALL FIVE IN BAND' if inb else ''}{'' if ok else ' (C0 search stalled)'}", flush=True)
