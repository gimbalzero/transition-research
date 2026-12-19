"""Result 105, stage 2 on (G0, dx 0.005): A (cap-40 baseline and reference-scheme run), B1, B2 and the restart
bit-identity control (reports/turbmom_results/R105.md). The reference scheme is read from turbmom_r105_s1.json.

B1: the reference scheme restarted from the cap-40 state at the restart point (first step at or past x = 3e5), to
x_end; B2: cap 40 restarted from the reference-scheme state. Their state, flag and step population use only their own
records and steps after the restart (flag: M[i+1] - M[i] < 1e-3 M[i] for all consecutive post-restart records).
Control: a restart with unchanged settings reproduces the uninterrupted run bit for bit (both schemes).
Writes turbmom_r105_s2_g0.json (with the reference run's lambda_E records, the input of run D). Log: stdout.
"""
import sys

import turbmom_r105_common as C

if __name__ == "__main__":
    ref = C.load_json("turbmom_r105_s1.json")["reference"]
    print("Result 105 stage 2, grid G0, dx 0.005")
    if ref is None:
        print("no reference scheme (stage 1): stage 2 is not run")
        sys.exit(0)
    print(f"reference scheme (stage 1): {ref}")
    base = dict(N=None, dx=0.005, keep=True)
    (a40, e40), (aref, eref) = C.pool([dict(base, scheme="cap40", label="A baseline cap 40, G0, dx 0.005"),
                                       dict(base, scheme=ref, label=f"A reference {ref}, G0, dx 0.005")])
    print(f"restart point: cap 40 at x = {e40['state']['x']:.2f}, reference at x = {eref['state']['x']:.2f}")
    specs = [dict(base, scheme=ref, state_in=e40["state"], label=f"B1 reference {ref} from the cap-40 state"),
             dict(base, scheme="cap40", state_in=eref["state"], label=f"B2 cap 40 from the reference-scheme state"),
             dict(base, scheme="cap40", state_in=e40["state"], label="control: cap 40 restarted from its own state"),
             dict(base, scheme=ref, state_in=eref["state"], label=f"control: {ref} restarted from its own state")]
    out = C.pool(specs)
    (b1, _), (b2, _), (c40, ec40), (cref, ecref) = out
    for a in (a40, aref, b1, b2):
        for line in C.report(a, records=False):
            print(line)
    n40 = len(e40["state"]["hist"]); nref = len(eref["state"]["hist"])
    bi40 = C.same_bits(e40, ec40, post_only_from=n40)
    biref = C.same_bits(eref, ecref, post_only_from=nref)
    print(f"restart control, cap 40: restart reproduces the uninterrupted run bit for bit: {'yes' if bi40 else 'NO'}")
    print(f"restart control, {ref}: restart reproduces the uninterrupted run bit for bit: {'yes' if biref else 'NO'}")
    C.save_json(C.ROOT / "validation" / "turbmom_r105_s2_g0.json",
                dict(reference=ref, A40=a40, Aref=aref, B1=b1, B2=b2, restart_bits=dict(cap40=bi40, ref=biref),
                     restart_x=dict(cap40=e40["state"]["x"], ref=eref["state"]["x"]),
                     lamE_ref=dict(x=[b["x"] for b in eref["hist"]], lamE=[b["lamE"] for b in eref["hist"]])))
