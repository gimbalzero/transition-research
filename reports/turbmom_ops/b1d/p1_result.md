# P1, result: the IPRM meets plain shear and fails at zero absolute vorticity. P1 stops

**Screen-grade. Not evidence for a law.** 2026-12-23, not judged yet. Derivation, fit and lines: [p1_carrier.md](p1_carrier.md). Constants frozen at 111679f0, before the run. Output, unedited: `screens/p1_run.txt`; fit: `screens/p1_fit.txt`; scripts: `screens/p1_iprm.py`, `p1_run.py`.
R = 2 Omega/S; R = -1 is zero absolute vorticity.

## Answer
1. **The stop rule fires: L2 fails.** At R = -1 energy grows 2.4 times by S t 14, inside the band, but it has already peaked and is falling. In the simulation it is still rising, at 4.4 times.
2. **L7 and L8 fail too.** Two of five lines pass: plain shear (L1) and the two decaying rotation rates (L3).
3. **The largest miss is the contraction with rotation: six to seven times the measured effect.** There the model's scrambling term is *exactly* off, so its constant can't be blamed or used.
4. **The published constants fail the same lines.** The failure doesn't come from our fit.
5. **As agreed: no extra constant, no term for rotation.** This refutes these closures with this set, not direction-carrying models as a class.

## The lines

| Line | Verdict | Fitted set | Measured | Published IPRM set | Linear theory | Published stress model |
|---|---|---|---|---|---|---|
| **L1** plain shear: b_11, b_22, b_33, b_12 | **pass** | 0.202, -0.149, -0.053, -0.157 | 0.205, -0.153, -0.052, -0.155 | 0.253, -0.176, -0.078, -0.158 | far off | 0.202, -0.147, -0.055, -0.158 |
| **L2** R = -1: k(14)/k(0), rising? | **FAIL** | 2.43, **falling** (2.45 at 13) | 4.40, rising | 2.51, falling | 7.08, rising | 5.97, rising |
| **L3** k(8)/k(0): R = +1/2; -3/2 | **pass** | 0.82; 0.51 | 0.60; 0.36 | 0.77; 0.51 | 0.99; 0.70 | 0.88; 0.73 |
| **L7** HOM14 rms, two starts (at most 0.0595) | **FAIL** | **0.0617**; 0.0506 | - | 0.0690; 0.0534 | 0.113; 0.081 | 0.0661 |
| **L8** contraction, effect of rotation: ducts b-a; d-c | **FAIL** | +0.24 to +0.25; +0.26 to +0.27 | +0.037; +0.039 | +0.24 to +0.25; +0.25 to +0.26 | +0.21 to +0.22; +0.15 to +0.16 | -0.012; +0.001 |

- **Numerics:** all lines have a verdict. Direction sets and steps change k by at most 0.2% on L2.
- **The fit:** rho 2.864, kap 14.03. Both are well determined (singular values 15.3 and 2.9). Objective 0.10, against 11.8 for the published set. Two starts agree; the third stopped at a bound with objective 107.
- **L1 says little:** the published stress model does as well.
- **L7 is a near miss with one start and a pass with the other.** The unknown directions at the duct's entry decide it.
- **L8 is worse than linear theory** in ducts c and d. With rotation switched off the exit difference is -0.01 to -0.02, so the excess is the effect of rotation.

## Which assumption broke
*First suspects were written down before the run* (p1_carrier.md, section 5).

| Line | What the run says | Points to |
|---|---|---|
| L2 | with eps/k **held at the measured value** the growth is no better: 2.58. So the dissipation equation (C5, C6) is not the cause. The energy loss is then right, and what is too small is the production, that is the shear stress | **C1 or C4.** They can't be told apart here: the extra gradient removes the stress, and C4 sets its size through r d r |
| L8 | the scrambling rate needs r d to have an antisymmetric part. In a contraction turning about its own axis r and d share their axes, so **C3 is exactly zero there.** Checked: no change for kap 0, 14 or 500 | **the form of C3.** Something must scramble what rotation turns, also when r and d are aligned. In this model nothing does |
| L7 | the start decides | not told |

**The common point (a reading):** the state follows the exact linear response to rotation too closely in the contraction, and loses the stress too fast at zero absolute vorticity. One rate can't mend both: the first asks for more scrambling under rotation, the second for less loss.

## Reported without a verdict
- **No survival at R = -1 in the long run:** ln k is +0.90 at S t 14, +0.6 at 30, +0.4 at 40 and about 0 at 60. This agrees with the authors' "weak decay".
- **R = 0 and -1/2:** k is 7.2 times at S t 12 (measured 10.3) and 8.5 times at S t 6 (10.6).
- **Pipe.** Transport is left out and its size in the pipe is not known. Fitted set, both Reynolds numbers alike:

| N | rapid share (with S u_r u_theta added) | total share | u_theta u_z over u_r u_z | u_r u_theta over u_r u_z |
|---|---|---|---|---|
| 0.25 | 0.70 (0.73) | 0.93 | 0.36 to 0.38 | 0.02 |
| 0.5 | 0.74 (0.83) | 0.87 | 0.35 | 0.10 |
| 1 | 0.86 (0.89) | 0.97 | 0.46 | 0.05 |
| 2 | 0.71 (0.76) | 0.81 | 0.3 to 0.7 | 0.24 |
| 4 | 0.97 (1.03) | 0.94 | 0.7 to 0.9 | 0.33 |

  Simulated u_theta u_z over u_r u_z: 0.07 to 0.35 at N = 0.5 and 1; 0.67 and 1.65 at N = 3. At N = 2 and 4 the state still drifts (up to 0.06) and the sets differ by up to 0.07: not settled.
  *What can be said:* the exact rapid pressure with this state goes above 0.655, the ceiling for models linear in the stress. *What can't:* that the pipe would come out right.
- **HOM12, rms error:** a 0.041 to 0.054, b 0.082, c 0.070 to 0.074, d 0.050 to 0.055, against 0.015, 0.055, 0.039 and 0.052 for the stress model. **Ducts a and c don't rotate,** and there the IPRM is worse than the stress model by a factor of two to four.

## My odds against the outcome
L1 85% (pass), L2 55% (fail), L3 45% (pass), L7 45% (fail), L8 25% (fail), all 4%.

## What follows
- **P1 stops.** Nothing of it is joined to version 2.
- **What was learned for any successor:** a direction-carrying law needs a scrambling of the velocities that acts under *mean* rotation even when the stress and the directions are aligned. The published form lacks it. *That is an observation from a failed line, not a proposal,* and a term for it would need its own derivation: our calibration list holds no rotating flow to set its size.
- The gain in the pipe's rapid share can't be cashed in: the only line that measures the model's response to rotation about the eddies' own axis is the one it misses most.

## Not checked
- An independent code. The closures were checked against the authors' table for plain shear only; under rotation only the exact part has an outside check.
- Other starts for the ducts. Two were run; the true directions at the entry are unknown.
- Whether the measured contraction effect is lowered by something outside homogeneous theory, such as the walls of the duct.
- The run was interrupted once and pipe runs were moved to smaller direction sets before any value was looked at (p1_carrier.md, "Numerics").
