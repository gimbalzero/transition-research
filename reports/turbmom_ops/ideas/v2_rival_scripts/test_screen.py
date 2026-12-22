"""Tests of screen_renewal.py on plane shear without rotation and on made-up gradients. No flow data are read.
Usage: python test_screen.py [1|2|3|4]"""
import sys
import numpy as np
from renewal import grid, life_along, mean_flow
from screen_renewal import NoVerdict, model, ratios, same, show

part = sys.argv[1]
P0, MADE = (4.0, 0.0, 0.0), (2.0, 0.7, 0.6)
if part == "1":
    for law, T in (("equal", 0.38), ("along", 0.24)):
        R, R2, age = model(P0, T, law)
        print(f"plane shear, {law}: converged at age {age:.0f}; largest change on doubling {abs(R2 - R).max() / np.trace(R):.1e} of the trace")
    print("agreement rule:", same([1, 1.019]), not same([1, 1.03]), same([0.001, 0.003], 0.15))
    print("wording:", show("L", [1, 1, 1, 1.0], 0, lambda x: x < 2), "|", show("L", [1, 1, 1, 1.1], 0, lambda x: x < 2))
if part == "2":
    for law in ("equal", "along"):
        for name, St in (("fast growth", (0.0, 4.0, -1.0)),):
            try:
                print(name, law, "age", model(St, 0.38 if law == "equal" else 3.0, law)[2])
            except NoVerdict as e:
                print(f"{name}, {law}: no verdict ({e})")
if part == "3":
    for law, T in (("equal", 0.38), ("along", 0.24)):
        v, age = ratios(P0, P0, T, law, 2)
        w, _ = ratios((0.0, 4.0, 0.0), (0.0, 4.0, 0.0), T, law, 1)
        print(f"{law}: no rotation against itself, pipe and channel axes: {v[0]} {w[0]}; |tz/rz| {max(v[1]):.1e} |rt/rz| {max(v[2]):.1e}")
        v, age = ratios(MADE, P0, T, law, 2)
        print(f"{law}: made-up gradient, age {age:.0f}: " + " | ".join(" ".join(f"{x:.4f}" for x in q) for q in v))
if part == "4":
    for dt in (0.04, 0.02, 0.01):
        R = life_along(1.0, *mean_flow(1.0, 0.0, 0.0), *grid([0, 0, 1], 16, 24), dt=dt)
        print(f"along, plane shear S T 1, step {dt}: -rz/k {-R[0, 2]:.4f} rr/k {R[0, 0]:.4f}")
