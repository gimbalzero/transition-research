"""K7: capped numbers of k7.log at endlessly small steps, from the last two runs of one net with s and 2 s steps between ages (first order: twice the finer minus the coarser), and by how much that moves the finer one"""
import re

runs = []
for l in open(__file__.replace("k7_limit.py", "k7.log")):
    if l.startswith("net:"):
        runs.append((l.split(" steps ")[0], int(re.search(r"steps (\d+)", l)[1]), {}))
    elif " cap on" in l and runs:
        head, rest = l.split(":", 1)
        v = [complex(x) for x in re.findall(r"[)>] (\S+?)(?= |$)", rest.split("trace")[0].split("[")[0])]
        m = re.search(r"trace R (\S+)  taken so far (\S+)", l)
        runs[-1][2][head] = v + ([float(m[1]), float(m[2])] if m else [])
for (na, a, A), (nb, b, B) in zip(runs[:-1], runs[1:]):
    if na == nb and b == 2 * a:
        print(f"{na}: {a} and {b} steps")
        for k in B:
            if k in A:
                lim = [2 * y - x for x, y in zip(A[k], B[k])]
                f = lambda z: f"{z.real:.5g}" + (f"{z.imag:+.5g}j" if abs(z.imag) > 1e-9 else "")
                print(f"  {k}: " + " ".join(f(complex(z)) for z in lim) + f"   (moves by at most {max(abs(x-y)/max(abs(x),1e-4) for x, y in zip(lim, B[k])):.1e})")
print("order in G R G^H: (f1,f1) (f2,f2) (f3,f3) (f5,f5) (f1,f3) (f2,f3), trace over trace R, taken so far; in Y + Y^H: f1 f2 f3 f5")
