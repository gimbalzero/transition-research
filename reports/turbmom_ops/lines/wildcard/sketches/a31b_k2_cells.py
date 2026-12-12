"""a31b (post-hoc, reported only; asked by the coordinator after the a31 freeze): r distribution and geometries of the K2
cells (reliable cells with r < 0.2), re-using the frozen a31 code path by exec up to its rule section (a31 not edited)."""
import io, contextlib
src = open("a31_class_angle.py").read(); src = src[: src.index("CL = (")]
import os
G = {"__file__": os.path.abspath("a31_class_angle.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src, "a31_class_angle.py", "exec"), G)
import numpy as np
K = [x for x in G["rows"] if x["r"] < 0.2]
print(f"K2 cells: {len(K)}; r values (sorted): " + " ".join(f"{x['r']:.3f}" for x in sorted(K, key=lambda x: x['r'])))
print("geometries: " + ", ".join(f"{g} {sum(x['geo'] == g for x in K)}" for g in sorted(set(x['geo'] for x in K))) + "; regions: " + ", ".join(f"{g} {sum(x['reg'] == g for x in K)}" for g in ("shear", "recirc")))
print("|Delta| (deg) per cell: " + " ".join(f"{np.degrees(abs(x['d'])):.1f}" for x in sorted(K, key=lambda x: x['r'])))
print(f"geometries per cluster (recirc reliable cells): " + ", ".join(f"{c}: {len(set(x['geo'] for x in G['rows'] if x['cl'] == c and x['reg'] == 'recirc'))}" for c in ("a0.5", "a0.75-1.0", "a1.25-1.5")))
for nm, t2 in (("F2 (WJ, P=eps)", G["CV"].wj(0.2)[1]), ("QCR c_cr1=0.3", G["CV"].qcr(0.2)), ("F1-type linear law fitted to the channel (tan2Delta = 1.33 r)", 1.33 * 0.2)):
    print(f"bound at r = 0.2: {nm}: tan2Delta {t2:.3f} -> |Delta| {np.degrees(np.arctan(t2) / 2):.1f} deg")
