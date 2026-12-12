"""Result 105, stage 2, run A on (G(1801), dx 0.005): the cap-40 baseline and the reference-scheme run on the same grid and step
(reports/turbmom_results/R105.md). The reference scheme is read from turbmom_r105_s1.json.
Writes turbmom_r105_s2_g1801.json. Log: stdout.
"""
import sys

import turbmom_r105_common as C

if __name__ == "__main__":
    ref = C.load_json("turbmom_r105_s1.json")["reference"]
    print("Result 105 stage 2, run A, G(1801), dx 0.005")
    if ref is None:
        print("no reference scheme (stage 1): stage 2 is not run")
        sys.exit(0)
    print(f"reference scheme (stage 1): {ref}")
    base = dict(N=1801, dx=0.005)
    (a40, _), (aref, _) = C.pool([dict(base, scheme="cap40", label="A baseline cap 40, G(1801), dx 0.005"),
                                  dict(base, scheme=ref, label=f"A reference {ref}, G(1801), dx 0.005")])
    for a in (a40, aref):
        for line in C.report(a):
            print(line)
    C.save_json(C.ROOT / "validation" / "turbmom_r105_s2_g1801.json", dict(reference=ref, A40=a40, Aref=aref))
