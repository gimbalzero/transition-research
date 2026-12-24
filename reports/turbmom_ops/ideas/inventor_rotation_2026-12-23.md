INVENTOR REPORT  blocker=rotation-curvature  commit=80ab532

**Answer: none is good enough to put before a judge.** I found no mechanism that reaches any of the 27 rows within its limit without rotating data or a new constant.

**Disclosure first.** I printed `data/curved_channel_dns/README.txt`. It holds a table of friction Reynolds numbers on both walls for all 25 cases, including the Re_b 87000 cases that are the 10 curved rows. So I am not blind to those targets. No candidate or number below used them.

## Two exact points that shape the blocker

1. **The calibration list can't see rotation.** In every calibration flow with shear (channel, pipe, boundary layer, homogeneous shear, round wake to thin-layer order), the mean strain and absolute vorticity have equal size. Isotropic decay has neither.
   - Any coefficient that depends on their ratio is therefore left completely free by those data.
   - Rotation rows, and especially a zero-absolute-vorticity core, lie exactly where the ratio is not 1.
   - In a tensor closure the value there comes from the chosen form, not from the data.
   - This is my own argument, not judged, and I did not check novelty.
2. **Coriolis does no work.** The kinetic-energy budget holds no rotation rate. A rule carrying only a length or k cannot respond unless a coefficient depends on rotation, which point 1 leaves free.

## Candidates

**C1. Linear eddy of fixed age (screened, killed)**
- *Mechanism:* mean shear and Coriolis act exactly, in linear theory, on an initially isotropic set of eddies. The eddies' age is fixed once from non-rotating shear (b12 = -0.156, giving S t = 1.66). Rotation then changes the shear stress with no new constant.
- *Field form:* the factor uv(R)/uv(0) on version 1's viscosity, with R = 2Ω/S. It is exactly 1 without rotation. It extends to 2-D and 3-D through the absolute mean-gradient tensor, but the age would then need a time scale.
- *Constants:* one (the age), measured on a calibration flow.
- *Ledger:* resembles D81 and the earlier linear-theory pipe screen (killed). Ledger 68 (local factor) applies.
- *Line, written before the numbers:* |b12 model - b12 data| ≤ 0.03 at all five rates. Predicted to fail at R = -1 or +0.5.
- *Result (screen-grade), simulated homogeneous rotating shear (Brethouwer 2005), data averaged over S t ≥ 4:*

| R | -1.5 | -1 | -0.5 | 0 | +0.5 |
|---|---|---|---|---|---|
| model | -0.011 | -0.125 | -0.186 | -0.156 | -0.061 |
| data | +0.031 | -0.082 | -0.301 | -0.136 | +0.010 |
| uv(R)/uv(0) | 0.06 | 0.78 | 1.23 | 1 | 0.35 |

- *Verdict:* killed at four of five rates. The direction of the response is right, the size is not.
- *Command:* `OMP_NUM_THREADS=1 python3 -I /tmp/claude-0/s/755704392552/scratchpad/inv_rot_IyPz/main.py`

**C2. Marginal floor on the destabilised side (not new)**
- *Mechanism:* the absolute vorticity may not change sign, so U' ≥ 2Ω (curved: dU/dr ≤ -U/r). It needs no constant and leaves non-rotating plane flow unchanged.
- *It is not exact.* It is an observed state, not a consequence of the equations. Our own run at zero absolute vorticity decayed (ledger 143, one run).
- *Already on record:* Result 28 gives the unstable wall -6 to +19% in Re_τ for Ro ≤ 0.9, and the stable wall +20 to +130%. Result 29 says it does not carry to curvature.
- *Verdict:* dead at limits of about 0.5 to 1.5%. No new screen.

**C3. Rotation length for the stabilised side**
- *Mechanism:* like buoyancy in a stratified layer, the Rayleigh frequency N limits how far an eddy with wall-normal speed v can travel: l = l0 [1 + (N l0/v)²]^(-1/2), with v = 1.1 u_τ from non-rotating channels.
- *Paper arithmetic:* in a log layer this gives l/l0 ≈ 1 - 0.41 Ri. The working slope on record for mild curvature is about 2.3 (Results 17, 20).
- *Verdict:* about 5 times too weak. It does nothing on destabilised sides, so it needs C2 or a second rule there, which would be a switch in effect unless both came from one expression.

**C4. Mix absolute vorticity instead of momentum (Taylor's idea)**
- *Mechanism:* set the gradient of the shear stress by the down-gradient flux of mean absolute vorticity.
- *Rotating plane channel:* 2Ω is uniform, so its gradient drops out and there is no response. That kills it for 12 rows.
- *Straight flows:* with a viscosity varying across the layer, it also changes the flow without rotation.

## Ranking and what to put before a judge
- **No ranking worth acting on, and nothing for the judge as a version.** If anything goes to the judge, make it point 1, as a statement about the calibration list rather than a mechanism.
- **Predicted by row family for all four:**

| Rows | Outcome at SPEC limits |
|---|---|
| rotating channel (12) | miss; C2 helps the unstable wall only, not enough |
| rotating pipe (5) | none of the four reaches it |
| curved channel (10) | miss |

- **Strongest argument against C1,** the only one with a clean derivation: the fixed-age eddy has no nonlinear redistribution, which is what sets the sustained state at R = -0.5.

## Would ANY rule need a rotating calibration flow?
- **In logic, no.** The Navier-Stokes equations fix the response. A closure whose constants all act without rotation still makes a prediction, as published stress models with exact Coriolis terms do.
- **In practice, something is missing.** The data on the list cannot test or set how the closure behaves away from equal strain and vorticity. One of these is needed:
  - an exact nonlinear result there, and I found none;
  - a canonical rotating solution computed by us. R4 counts that as "derived", but SPEC section 9 says no constant may be chosen on a flow outside the list, so it needs a coordinator ruling;
  - a rotating calibration flow, with those rows counted apart.
- **Even that would not be enough for the rows.** Homogeneous data give no near-wall response, transport or rolls.

## Seen, counted, not checked
- **Count for M:** 5 for C1 (one formula at five rates; SPEC section 3 lists this flow as reported, not scored). 1 for C3's arithmetic against the recorded slope. None for C2 or C4.
- **Calibration exception:** I compared a formula with `shear.csv` at all five rates. That file is the possible exception's calibration data, though an earlier screen had already used it.
- **Seen:** the curved README table above; row inputs only from `frozen_inputs.json`; error sizes and row-value remarks quoted in the rotation screen, its audit, `what_a_rule_needs.md` and earlier inventor reports.
- **Not opened:** score files, run pages, sealed data, injection/suction, `homogeneous_shear_stationary`, the Brethouwer rotating-channel table.
- **Read only in part:** the ledger (by search), the two refusal reports and the rapid-law reports (by search), Results 17 to 46 (first part of each).
- **Not read:** `prior_art.md`, `novelty.md`, `principle_failure_map.md`, `src/turbmom/`. I wrote no solver-level proposal, so the code was not needed for these verdicts.
- **Not checked:** C1's quadrature at late times (at S t = 2 two resolutions agree); C1 has no second code.
- No repository file changed; no row solved; one core.

## Papers
- G. Brethouwer, J. Fluid Mech. 542 (2005) 305: https://www.mech.kth.se/~geert/papers/jfm542.pdf (used through the repository's digitised values).
- Cited from memory, not read: Taylor's vorticity-transport theory; the buoyancy-length (Ozmidov) argument.

Scratch directory: `/tmp/claude-0/s/755704392552/scratchpad/inv_rot_IyPz/` (`lines.md`, `rdt.py`, `main.py`).


---
*Added by the coordinator, 2026-12-23:* point 1 went to a [judge](../judge/v2_identifiability_ratio.md). "Completely free" and "can't see rotation" are **unsound**; a narrower statement is sound with limits and stands in `b1d/what_a_rule_needs.md`.
