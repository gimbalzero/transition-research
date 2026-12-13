# Line C report: replay of the LOOP12 pass and a blind battery on six other homogeneous flows (2026-12-13)

Screen-grade throughout. Nothing here is a law, a result or scoreboard evidence. Details: `NOTES_C.md`.

## What was tested
The LOOP12 model (exact linear inviscid mode dynamics for any uniform mean gradient; modes replaced at the rate
`3 sigma0 n.R.n/q^2` and re-injected isotropically; viscosity assumed not to change stress ratios), with no constant
changed, on six AGARD AR-345 homogeneous flows it had never seen. Only the absolute rate `sigma0` needs a rule:
- Rule E (primary for flows that start from grid or isotropic turbulence): `sigma0 = 2.540 x 2 eps/q^2`, `eps` and
  `q^2` measured inputs; 2.540 fixed once so that E equals S in long-time straight shear (borrowed 0.0886).
- Rule S: `sigma0 = 0.45 S` (LOOP12 as it stands). Rules C/L for HOM26: rate carried from the entry shear / local.
Freezes LOOPC2 to LOOPC7 (dcd430d) and the scripts (2731dfb) were pushed before any solver ran; the prediction
tables (3903f4b) were pushed before any measured stress was read; scoring (545e132) ran unchanged, no bug found.
Self-checks K4a-c pass. Every case was run on two grids (17x34 and 24x48 directions, half step).

## Verdicts (K1 = mean error of each stress ratio over the scored stations, limit 15%)
| Flow | Rate | Verdict | Numbers |
|---|---|---|---|
| HOM05 transverse plane strain (LOOPC2) | E | FAIL | `vw` 26%; `u^2` 12, `v^2` 4, `w^2` 14% |
| HOM20 transverse shear (LOOPC3) | E | FAIL | `u^2` 15.6%; others 11, 14, 13% |
| HOM20 | S | FAIL | `w^2` 22, `vw` 24%; anisotropy change 2.2x too large |
| HOM14 rotation + plane strain (LOOPC4) | E | FAIL | `u^2` 17, `w^2` 21%; `v^2` 8, `vw` 10% |
| HOM12a/c axisymmetric contraction (LOOPC5) | E | PASS | 11% / 8% (fixed-state reference 89% / 77%) |
| HOM12b/d contraction + rotation (LOOPC5) | E | FAIL | 30% / 20%; rotation effect 3x too large |
| HOM24 DNS shear from isotropy, low shear number (LOOPC6) | E / S | FAIL / FAIL | `-uv` 28% / 25% |
| HOM25 DNS shear from isotropy, high shear number (LOOPC6) | E / S | FAIL / FAIL | E: `-uv` 4% but `ww` 57%; S: all four fail |
| HOM26a developed shear + contraction 1.4 (LOOPC7) | C / L | PASS / PASS | C: 4, 7, 3, 14%; L: 6, 11, 3, 10% |
| HOM26b developed shear + contraction 2.6 (LOOPC7) | C / L | FAIL / FAIL | `u2^2` 38%, `u3^2` 51% (`u1^2` 8, `-u1u2` 4% under C) |

4 of 17 scored rows pass; as frozen, no flow passes as a whole (LOOPC5 passes without rotation, LOOPC7 passes case a).
Convergence (K3, 2%) holds everywhere except HOM24 S (2.01%), HOM25 E (4.2%), HOM25 S (2.01%): the direction grid
does not resolve the first units of shear time from isotropy; a numerical failure of the frozen method.

## Where it passes, where it fails, and the assumption that broke
- Passes where the mean distortion dominates and no rotation is present (contractions HOM12a/c), and where the
  turbulence enters already formed by shear and the strain is mild (HOM26a), with both C and L rates.
- Grid turbulence under plane strain or shear (HOM05, HOM20, HOM14): Rule E is too fast. The model loses the inflow
  anisotropy within about 0.1 s and the shear stress grows too slowly; the fixed-state reference beats the model on
  `u^2` and `w^2`. Rule S is too slow in HOM20. Broken: the eddy-tied rate with a constant fixed on developed shear
  does not carry to grid turbulence (expected in writing in LOOPC2 section 0 before the data were opened).
- Rotation (HOM12b/d): the model's rotation effect is three times the measured one. Broken: treating mean rotation
  only through the exact linear operator, with a replacement that ignores rotation; also the entry state I1.
- DNS shear from isotropy: low-Re HOM24 settles at `-uv/q^2` 0.165, the model at 0.127 (its experimental
  straight-shear state). Broken: universality of the long-time shear state. High shear number HOM25: the energy
  stays in `uu` (streaks); broken: isotropic re-injection. Rule S is far worse than E there.
- HOM26b: the measured entry state has `u2^2 > u3^2`, unlike case a and developed shear; either the entry-state
  assumption fails or the published components are inconsistent (the sheet warns). Not separable here. The local
  rate gets the sign of the shear-stress change wrong; the carried rate does not, as in LOOP12.

## LOOPC1: replay and independent implementation of the LOOP12 pass
- Part B (Monte Carlo particles, written from the equations): **DISCREPANCY** as frozen (spin-up 0.517, 0.156,
  0.327, 0.127 against 0.511, 0.182, 0.306, 0.127; large seed scatter). Diagnosis: no resampling, so energy
  concentrates in a few particles (effective sample 28 of 100 000 at total shear 40; 7 110 at total shear 10, where
  the ratios agree with the committed solver). A flaw of the independent method, not evidence against LOOP12; the
  independent confirmation is not achieved. The two bend responses agree (+0.033, -0.064 against +0.033, -0.069).
- Part A (clean-checkout replay by a subagent, `replay_report.md`): **PASS**. Table byte-identical (11 050 entries,
  largest difference 0.0); both logs identical; LOOP12 verdict and errors (3.0, 10.1, 3.0, 13.7%) reproduce.

## Limits
Screen-grade; homogeneous flows only; inputs `eps`, `q^2` and mean-flow histories measured; the HOM05 `eps` branch
rule used `vw` internally (disclosed); HOM26 uses `h` from the HOM21 sheet and a centreline strain; two of the six
flows are low-Reynolds DNS. No constant was changed after a file was opened.

## What I would do next
1. Freeze LOOPC1b: the same particle method with resampling in proportion to energy, and rerun criterion B.
2. Name the one assumption most often broken (the rate for turbulence not formed by shear) and derive, on paper,
   what sets the replacement rate in grid turbulence before any new constant is tried; test it blind on HOM04/06/07.
3. Rerun the HOM24/25 cases on a finer direction grid to settle K3 (numerics only; verdicts stand as frozen).
