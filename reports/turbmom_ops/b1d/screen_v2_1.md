# Screen S-V2-1: result

**All three lines fail. Killed for the pipe, as this package only:** local homogeneous linear operator with the azimuthal shear, isotropic start, one rotation-blind lifetime of
0.38 k/eps, STATIONARY balance, LOCAL MEDIANS, zero <u_r u_theta>. Audit: **UPHELD WITH LIMITS** (`judge/v2_screen_result_audit.md`, coordinator's branch); its wording corrections are in.
[Plan and lines](screen_v2_1_plan.md), judged FROZEN WITH LIMITS at 576fbc1 (`judge/v2_screen_and_nonlinear.md`, coordinator's branch). Run once,
2026-12-22, script unchanged. Output, unedited: `screens/screen_v2_1_output.txt`. Screen-grade; a consistency test on data already seen.

| N | swirl exponent p: theory / simulated | F: theory / data (ratio; allowed 0.74 to 1.35) | u_theta u_z over u_r u_z (allowed up to 0.5) | the same at A = 0: F, last ratio |
|---|---|---|---|---|
| 0.25 | 2.47 / 2.02 | 0.720 / 0.86 (0.84) | 0.25 | 0.990, 0.29 |
| 0.5 | 2.68 / 2.02 | 0.479 / 0.71 (**0.67**) | **0.55** | 1.040, 0.62 |
| 1 | 3.41 / 1.87 | 0.182 / 0.51 (**0.36**) | **2.39** | 1.538, 1.35 |
| 2 | **no root** / 1.61 | - / 0.26 | - | 3.80, 2.20 |
| 4 | **no root** / 1.38 | - / 0.21 | - | 4.43, 2.39 |

| Line | Verdict |
|---|---|
| L1 swirl (N 0.5, 1, 2) | **fails** at all three |
| L2 stress (all N) | **fails**: holds at 0.25 only |
| L3 azimuthal stress (N 0.5, 1) | **fails** at both |

Where a root exists, the three numerical settings agree within 1%.

## Reading, as fixed in the plan
- **L1 fails, and is the strongest evidence:** at the simulated shear the theory's <u_r u_theta> is not zero at any N. "A is set by zero azimuthal stress in local linear theory" is wrong. The theory needs far more azimuthal shear than the simulations have, and the need grows with N
  while the simulated shear falls. F and the third ratio are then results for the wrong shear, so they say nothing in favour of the operator at N = 0.25 either.
- **L2 fails from too little stress** at N = 0.5 and 1, not too much, **at the solved shear**. That is not the simulations' shear, where this screen says nothing. With A = 0 it was too much.
- **L3 fails at the solved shear,** so this theory doesn't give section 3's account of why u_theta u_z is small. At the simulated shear it is untested. At N = 1 the added shear makes the ratio larger (2.39 against 1.35).
- The screen can't say which part broke: isotropic start or return, rotation-blind lifetime, the value 0.38, or local homogeneity. No factor is added.
- It counts against candidate D **without** its directional loss (A2b) and transport (A5): a steady state with uniform loss and isotropic return is this very calculation. It does not refute D as
  written, nor direction as a state variable. Y's open-space form with one size class is the same calculation with a free rate; Y in a pipe is untested.

## The judge's limits, applied
1. *Horizons* (`screens/screen_v2_1_horizons.py`, written after the run; changes nothing). For A/Omega from 0 up every average has a finite horizon at all five N. All divergent points
   lie at A below 0, which the simulations do not have. **So "no root" at N = 2 and 4 is a true statement for A/Omega 0 to 3.** For A below 0 at N = 0.5 to 2 the average mostly has no limit, so nothing is said there.
   *Beyond the frozen range (post hoc):* N = 2 has a root between 5.00 and 5.25, p above 6; N = 4 has none up to 6. Neither helps.
   *A flaw found in the frozen script:* where a stress exceeds about 1e154 its horizon test passes falsely. One point is affected (N = 2, A/Omega -0.25). No accepted root is near it.
2. The 0.1% horizon test is relative to the normal stresses.
3. F's definition differs from the data's by up to 8% in the theory, but that is at N = 4; at N = 0.5 it is about 1%, so the miss there is clear. L2 fails at N = 1, 2 and 4 in any case.
4. L3 at N = 0.5 (0.55) lies between the line and the A = 0 value, 10% above the line: a narrow miss. N = 1 is clear.

**Against what I expected:** L3 was thought more likely than not to hold; it fails. L2 was thought to fail first at N = 2 and 4; it fails from N = 0.5.

**For the register:** 15 | 12-22 | full linear operator with azimuthal shear, S-V2-1; lines judged first | rotating pipe, Re_tau0 1140 series, N 0.25 to 4 | swirl exponent, stress ratio,
u_theta u_z | killed: p 2.5 to 3.4 against 2.0 to 1.9, no root at N 2 and 4; F over data 0.84, 0.67, 0.36. And 5 | the converged A = 0 control on the same flow | F 0.99 to 4.43 against 0.86 to 0.21.
The register itself is left to the coordinator, whose branch already carries the corrected S-RDT line.
