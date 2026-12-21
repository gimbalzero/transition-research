"""B1D stage three, step 1: laminar exact checks of the SU2 build and of the B1D grid and driving conventions.

The build is SU2 8.5.0 from source with patches 0001, 0002 and 0003 (tools/su2_build_source.sh, CPU_ARCH=haswell).
Patch 0003 (disclosed deviation D1, reports/turbmom_ops/b1d/STATE.md) lets a body force and the axisymmetric terms act
together (vanilla 8.5.0 applies the body force twice and drops the axisymmetric terms) and adds the axisymmetric
convection-diffusion terms to KW2006. Every case is a streamwise-periodic slab of 4 cells (the B1D grids, design 19 N1).
Criterion: U_b within 0.1% of the exact laminar value (incompressible cases); the two compressible cases are exact only
to O(M_b^2) (viscous heating) and are held to 0.5%. Run from the repository root: python -I validation/turbmom_b1d_su2_laminar.py
"""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import b1d_su2 as b  # noqa: E402

work = Path(tempfile.mkdtemp(prefix="b1d_laminar_"))
rows = b.laminar_checks(work)
print("case | U_b (SU2) | U_b (exact) | error (%) | criterion (%) | pass")
ok = True
for name, v, ex, err in rows:
    crit = 0.5 if name.startswith("compressible") else 0.1
    good = abs(err) <= crit
    ok &= good
    print(f"{name} | {v:.6f} | {ex:.6f} | {err:+.4f} | {crit} | {'yes' if good else 'NO'}")
print()
print("ALL CHECKS PASS" if ok else "CHECK FAILED")
sys.exit(0 if ok else 1)
