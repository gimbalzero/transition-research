"""Audit the inference from D50's committed axis-factor inputs."""
import contextlib
import io
from pathlib import Path
import runpy

import numpy as np
import sympy as sp

with contextlib.redirect_stdout(io.StringIO()):
    original = runpy.run_path(str(Path(__file__).with_name("turbmom_d50_axis_factor.py")))
rows = original["rows"]


def factor(energy_col, complete_only=False, replacement=None):
    values = {"S": [], "T": []}
    for name, kind, growth, axis, peak, _ in rows:
        if complete_only and not np.isfinite(peak):
            continue
        if replacement and name in replacement:
            growth = replacement[name]
        energy = axis if energy_col == "axis" else peak
        values[kind].append(growth / np.sqrt(energy))
    return np.median(values["S"]) / np.median(values["T"])


axis_all = factor("axis")
axis_complete = factor("axis", complete_only=True)
peak_complete = factor("peak", complete_only=True)
assert np.isclose(factor("peak", complete_only=True), original["FB"])
print(f"Original F: axis all cases {axis_all:.4f}; peak common four {peak_complete:.4f}")
print(f"Matched four-case comparison: axis {axis_complete:.4f}; peak {peak_complete:.4f}")
print(f"Effect of excluding Er at fixed axis energy: {axis_complete-axis_all:+.4f}")
print(f"Effect of switching axis to peak energy on the same cases: {peak_complete-axis_complete:+.4f}")

for alternate in (0.0937, 0.1873):
    override = {"vRH 2014": alternate}
    print(f"vRH alternate growth {alternate:.4f}: "
          f"F axis all {factor('axis', replacement=override):.4f}; "
          f"axis common {factor('axis', True, override):.4f}; "
          f"peak common {factor('peak', True, override):.4f}")

print("Conditional common-Lambda curvature ratio required: "
      f"{axis_all/2:.4f} (all axis), {axis_complete/2:.4f} (matched axis)")
print("A single curvature ratio implies the following length ratios in E1:")
for ratio in (0.330, 0.683, 0.730, 0.709, 0.848):
    print(f"curvature ratio {ratio:.3f}: {axis_all/(2*ratio):.4f}")

xi, rate, curvature, length, energy, reynolds, multiplier = sp.symbols(
    "xi S kappa Lambda k0 Re_b c", positive=True
)
# k0 stands for variance normalized by centreline excess squared.
gradient_magnitude = curvature * xi
total = (length * sp.sqrt(energy) + 1 / reynolds) * gradient_magnitude
leading = rate / multiplier * xi
solution = sp.solve(sp.Eq(total, leading), rate)[0]
expected = multiplier * curvature * (length * sp.sqrt(energy) + 1/reynolds)
assert sp.simplify(solution - expected) == 0
print("Finite-molecular-stress axis identity residual: 0 (c=1 temporal, c=2 spatial/round)")
