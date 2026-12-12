"""Result 105, stage 1: scheme selection on (G0, dx 0.005) for the r61 wall jet (reports/turbmom_results/R105.md).

P = plain cap 1000; Cb = cap 1000 with frozen site; Ca = cap 1000 under-relaxed (0.75/0.25); Cc = smooth-site control
(never a reference). The reference scheme is the first of P, Cb, Ca that is a converged run and is not flagged. If there
is none, stage 2 is not run (verdict 1, NO CONVERGED SCHEME). Writes turbmom_r105_s1.json. Log: stdout.
"""
import turbmom_r105_common as C

ORDER = ("P", "Cb", "Ca")

if __name__ == "__main__":
    specs = [dict(N=None, dx=0.005, scheme=s, label=f"{C.SCHEME_NAME[s]}, G0, dx 0.005") for s in ("P", "Cb", "Ca", "Cc")]
    res = [a for a, _ in C.pool(specs)]
    print("Result 105 stage 1: scheme selection, r61 wall jet, grid G0, dx 0.005, x_end 6e5 (scorecard FULL job)")
    print("cap 1000 = picard 1000, ptol 1e-9; step population: steps with x >= 1e5; converged run: >= 99% of the")
    print("population with r < 1e-8 and every other step r < 1e-5")
    for a in res:
        for line in C.report(a):
            print(line)
    by = {s: a for s, a in zip(("P", "Cb", "Ca", "Cc"), res)}
    ref = next((s for s in ORDER if by[s]["converged"] and not by[s]["flagged"]), None)
    print("candidates (first of P, Cb, Ca that is converged and not flagged):")
    for s in ORDER:
        print(f"  {s}: converged {'yes' if by[s]['converged'] else 'no'}, flagged {'yes' if by[s]['flagged'] else 'no'}")
    print(f"reference scheme: {ref if ref else 'NONE (stage 2 is not run; verdict 1)'}")
    C.save_json(C.ROOT / "validation" / "turbmom_r105_s1.json", dict(runs=by, reference=ref))
