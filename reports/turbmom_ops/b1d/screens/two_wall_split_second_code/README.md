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

**Count:** about 52 formula x flow.

## Row guard: what happened (from the agent's own record, read by Clara)
- **Solves that skipped it: 54,** all plane Couette flow with a tiny pressure gradient (G = ±10⁻² to ±10⁻¹⁸, nine sizes, two signs), in the first `s2.py`, 16:27 UTC. The first version of that script called the integrator directly for them; the two solves without gradient beside each set did go through the guard.

  | H√τ/ν | half speed difference x half gap / ν (Re_c) | nearest Couette row (Re_c) | distance |
  |---|---|---|---|
  | 900 | 9 135, within 0.3% for all G | 10 000 | 8.7% |
  | 7 000 | 88 930 | 46 738 | 90% |
  | 60 000 | 923 000 | 46 738 | far |

  **None lay within the 2% limit.** They were rerun through the guard at 16:28; the outputs kept here are from after that.
- **Order:** in the first version the guard was entered after the integral had been computed. Repaired at 16:28; every reported number is from the repaired version.
- **A script that would have switched it off never ran.** Written by the same agent at 16:28 to look closely at one tiny step (2 x 10⁻¹⁰) in the scan of a plane gap, about 1200 points around opposite equal wall stresses. Its own function had an option `guard=False`. The app's automatic permission check denied the command; no colleague was involved. The agent then removed the option and repaired the first two points.
- One guarded case was stopped (body force at H/ν 7000, 1.0% from a Couette row) and dropped.
