# LOOP12 freeze: blind test on sheared turbulence through an S-bend (curvature that reverses)

Owner sandbox, 2026-12-13. Screen-grade. Written and pushed before the stress file is opened.

## Why this test
LOOP11 read the curved-flow data as an initial-value problem with the scrambling rate kept at its straight-shear value:
5 of 6 cases within 25%, but that data had been seen and a numerical self-check missed. The same statement makes a
sharper prediction for a flow whose curvature changes sign part-way: Chebbi, Holloway & Tavoularis (1998), J. Fluid
Mech. 358, 223-244 (AGARD AR-345 case HOM28), uniformly sheared turbulence through two bends of opposite curvature and
then a straight section.

## What has been seen
- `HOM28A.DAT` (the curvature parameter against distance, an input) in full. Negative-entrance case: `S = 0` to
  `s/h = 0.85`; `-0.05` to `5.07`; `+0.06` to `9.30`; `0` to `12.32`.
- Of `HOM28B.DAT` (the stresses): the three header lines only (columns `s/h`, `u^2`, `v^2`, `w^2`, `-uv` over a fixed
  reference energy; "negative entrance"). No data row.
- The paper's abstract through a web search: curvature strain is about 5% of the shear; "the shear-stress anisotropy
  adjusts like a first-order system whose time constant scales with the inverse mean shear". No number from the paper.
  The paper itself has not been read.

## Model (nothing changed from LOOP11's scored form)
Coupling form: exact linear evolution of each mode in the curved (rotating-shear equivalent) frame; replacement at rate
`3 s (n.R.n)/q^2` with `s = 0.45`; isotropic re-injection; inviscid; population method of `fp15_curved_transient.py`
with 17 x 34 directions and step 0.05 (the converged setting of `fp15b_convergence.log`). Spin-up under straight shear
for total shear 40, then the measured curvature history, `omega = -Sc/(1 - Sc)`, shear time
`d(beta) = G (1 - Sc) d(s/h)`.

## Assumptions specific to this test (each could be wrong; each is named so a failure can be traced)
1. `G = h (dU/dn)/U = 1.6`, taken from the earlier experiment in the same tunnel (HOM27: total strain 1.6 per unit
   `s/h`). The 1998 paper's own value has not been seen. Runs with `G = 1.2` and `2.0` are printed, not scored.
2. Sign convention as in HOM27: negative `S` is destabilising. The mirrored history is printed, not scored.
3. The flow at `s/h = 0.85` is in the straight-shear state of the model.

## Comparison
At every row of `HOM28B.DAT` with `0.85 <= s/h <= 12.32`: `uu/q^2`, `vv/q^2`, `ww/q^2` and `-uv/q^2`, with `q^2` the
sum of the three measured normal stresses in that row (the reference energy cancels).

## Criterion (all must hold for PASS)
- Self-checks: spin-up state within 2% of (0.511, 0.182, 0.306, 0.127); halving the step changes every scored model
  value by less than 2%.
- Mean absolute relative error over the stations at most 15% for each of the four quantities.
- Dynamics: the measured change in `-uv/q^2` from the station nearest `s/h = 5.07` to the station nearest `s/h = 9.30`
  (the stabilising bend) is reproduced in sign and within a factor between 0.5 and 2; the same for the change from the
  station nearest `0.85` to the station nearest `5.07` (the destabilising bend). If a measured change is smaller than
  0.01 in absolute value, the model's change must also be smaller than 0.02 in absolute value.

Anything else is FAIL. The result is recorded in `NOTES.md` with the assumption that broke.
