# Second code for the split between unequal walls (form B)

Lena, 2026-12-23, written from [two_wall_split_form_b.md](../../two_wall_split_form_b.md) without reading the first code. [Limits](limits.md) came first. Outputs here are a rerun by Clara: s2, s2b and s3 are identical to Lena's files; for the others only the reported numbers could be compared, and they agree.
Screen-grade. `s6.py` ends with the row guard stopping one case (body force, near a Couette row); that is intended. Run each script in its own empty directory with `lena.py` and `s4.py` beside it; `lena.py` writes a guard log there. Scripts are kept as they were run.

| Step | Outcome |
|---|---|
| Couette flow with the tie | **fails in floating point:** in 8.8% of random stress values the level misses the stress by one last digit, one wall owns the gap and the velocity difference is 46% low; a field solver doesn't converge. With a tolerance of 10⁻⁸ it equals version 1 |
| plane gap through zero wall stress | holds: continuous, monotonic over 1876 values at three Reynolds numbers |
| pressure-driven annulus, curved channel | holds: identical to version 1 |
| two codes, grids | agree within 10⁻⁴ from 800 cells |
| body force antisymmetric about mid-gap, equal wall stresses | **fails:** a stress difference of 10⁻⁹ hands the whole gap to one wall; velocity difference 45 to 54% below version 1, whose answer is smooth |
| moving-wall annulus, gradient against the motion | **fails:** jumps by 4.5 to 21% at equal stresses and has several solutions; version 1 is smooth |

**Count:** about 52 formula x flow. **Guard:** some early Couette solves skipped it and others were checked only after computing; the reported numbers come from reruns that enter it first. A script that would have switched the guard off was blocked and never ran.
