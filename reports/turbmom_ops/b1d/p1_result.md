# P1, result: the IPRM meets plain shear and fails at zero absolute vorticity. P1 stops

**Screen-grade. Not evidence for a law.** 2026-12-23. **Judge on 0e0773fc: UPHELD WITH LIMITS** ([audit](../judge/v2_p1_audit.md)). The verdicts and the stop stand and reproduce in an independent code. **My section "Which assumption broke" and the lesson for a successor are NOT upheld.**
Corrections are dated; old text is kept and struck out. Nothing was rerun. "The judge's probe" is a calculation of the judge's after the result: screen-grade, not committed, not a proposal. Derivation, fit and lines: [p1_carrier.md](p1_carrier.md). Constants frozen at 111679f0, before the run. Output, unedited: `screens/p1_run.txt`; fit: `screens/p1_fit.txt`; scripts: `screens/p1_iprm.py`, `p1_run.py`.
R = 2 Omega/S; R = -1 is zero absolute vorticity.

## What may and may not be said (from the audit)
**May:**
- The published IPRM closures, with one set fitted on plain shear, meet plain shear and the two decaying rates. They fail the lines at R = -1, HOM14 (one of two starts) and HOM12. P1 stops.
- The published constants fail the same three lines.
- In HOM12 the model's effect of rotation is six to seven times the measured one, for every constant and start tried. *(The last part rests on the judge's uncommitted probes.)*
- At R = -1 the model makes too little shear stress; the dissipation equation is not the cause.

**May not:**
- that the form of C3 broke, or that a direction-carrying law needs scrambling under mean rotation;
- that the excess in HOM12 is the effect of rotation;
- that L2 points to C1 or C4, or that one rate can't mend both, as findings;
- that the failure doesn't come from our fit, for L7;
- that direction-carrying models fail, that the IPRM fails in the pipe, or that it is refuted for all constants;
- "blind", "derived" or "independent", for the test itself.

**Closed:** this constant set with these closures, as version 2's carrier. **Open:** other closures that carry direction, that class as a whole, the pipe, friction, survival at R = -1.

## Answer
1. **The stop rule fires: L2 fails.** At R = -1 energy grows 2.4 times by S t 14, inside the band, but it has already peaked and is falling. In the simulation it is still rising, at 4.4 times.
   *2026-12-23:* **the size is the robust result, the falling is thin.** k(14)/k(13) is 0.991. Over the constants the judge scanned, k(14)/k(0) stays between 2.2 and 2.9 against 4.40; whether it still rises depends on the set.
2. **L7 and L8 fail too.** Two of five lines pass: plain shear (L1) and the two decaying rotation rates (L3).
3. **The largest miss is the contraction with rotation: six to seven times the measured effect.** There the model's scrambling term is *exactly* off, so its constant can't be blamed or used.
   *2026-12-23:* a third to a half of that miss sits in the ducts that do **not** rotate (a and c), which the model puts far too low. The rest is in b and d, far too high.
4. **The published constants fail the same lines.** ~~The failure doesn't come from our fit.~~ *2026-12-23:* **not true of L7:** the judge found a set (rho 3.5, kap 25) that passes L1 and L7. It holds for L8, and for the size in L2, over the constants scanned.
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
  *2026-12-23:* it fails by the rule, but can't be told apart in substance: the miss is 0.0022, the two starts differ by 0.011, and the data state no uncertainty. **Both starts are better than the published stress model** (0.0661).
- **L8 is worse than linear theory** in ducts c and d. With rotation switched off the exit difference is -0.01 to -0.02~~, so the excess is the effect of rotation~~.
  *2026-12-23:* **withdrawn.** That control only shows that the ducts' inputs matter little. Exit uu/q², measured against the model's two starts (the judge's table):

  | Duct | measured | model | miss |
  |---|---|---|---|
  | a, no rotation | 0.167 | 0.098, 0.084 | 0.07 to 0.08 low |
  | c, no rotation | 0.203 | 0.089, 0.074 | 0.11 to 0.13 low |
  | b, rotating | 0.204 | 0.338, 0.337 | 0.13 high |
  | d, rotating | 0.242 | 0.349, 0.342 | 0.10 to 0.11 high |


## Which assumption broke
**Corrected 2026-12-23. The broken assumption is not identified.** What stands, and what the judge's probes say:
- **L8: the closures C1 to C4 fail together.** No constant (rho 0.5 to 20, kap 0 to 500), strength of C1, dissipation level or further start came near the limits; the smallest effect was +0.205. It is *not* shown to be the form of C3. C3 is also exactly zero in the contraction without rotation.
- **My lesson had the wrong sign.** The judge added scrambling by mean rotation: the effect of rotation *grew* at every strength (b - a from +0.253 to as much as +0.344).
- **L2: not the dissipation equation.** That is supported. *C1 or C4* is not: I had left out C2. With C2 off (rho = 0) k(14)/k(0) is 2.90 and still rising, and the line would pass. In the judge's scan the sets with rho up to about 1.5 pass L2 and fail plain shear.
- Most of the missing stress at R = -1 is already missing in linear theory (0.031 of 0.039). So the nonlinear part would have to *add* stress, not only lose less.

**My first reading, superseded by the points above and kept for the record:**

~~*First suspects were written down before the run* (p1_carrier.md, section 5).~~

| Line | What the run says | Points to |
|---|---|---|
| L2 | with eps/k **held at the measured value** the growth is no better: 2.58. So the dissipation equation (C5, C6) is not the cause. The energy loss is then right, and what is too small is the production, that is the shear stress | ~~**C1 or C4.** They can't be told apart here: the extra gradient removes the stress, and C4 sets its size through r d r~~ *not shown; C2 left out* |
| L8 | the scrambling rate needs r d to have an antisymmetric part. In a contraction turning about its own axis r and d share their axes, so **C3 is exactly zero there.** Checked: no change for kap 0, 14 or 500 (*2026-12-23: that check was run on made-up input and its output was not committed; the judge confirms it by symmetry*) | ~~**the form of C3.** Something must scramble what rotation turns, also when r and d are aligned. In this model nothing does~~ *withdrawn* |
| L7 | the start decides | not told |

~~**The common point (a reading):** the state follows the exact linear response to rotation too closely in the contraction, and loses the stress too fast at zero absolute vorticity. One rate can't mend both: the first asks for more scrambling under rotation, the second for less loss.~~
*2026-12-23:* **withdrawn.** In b and d linear theory gives 0.21 to 0.30 and the full model 0.34 to 0.35: the nonlinear part moves the state *away* from linear theory and further from the data.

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
  *What can be said:* ~~the exact rapid pressure with this state goes above 0.655, the ceiling for models linear in the stress.~~ *2026-12-23:* at N = 1 this homogeneous state has a rapid share of 0.86, above the ceiling of 0.655 derived for stress-linear models **at N = 1**. That ceiling must not be applied to other N. *What can't:* that the pipe would come out right.
- **HOM12, rms error:** a 0.041 to 0.054, b 0.082, c 0.070 to 0.074, d 0.050 to 0.055, against 0.015, 0.055, 0.039 and 0.052 for the stress model. **Ducts a and c don't rotate,** and there the IPRM is worse than the stress model by a factor of two to four.

## My odds against the outcome
L1 85% (pass), L2 55% (fail), L3 45% (pass), L7 45% (fail), L8 25% (fail), all 4%.

## What follows
- **P1 stops.** Nothing of it is joined to version 2.
- ~~**What was learned for any successor:** a direction-carrying law needs a scrambling of the velocities that acts under *mean* rotation even when the stress and the directions are aligned. The published form lacks it. *That is an observation from a failed line, not a proposal,* and a term for it would need its own derivation: our calibration list holds no rotating flow to set its size.~~ *2026-12-23:* **withdrawn: the judge tried it, and it makes L8 worse.**
- ~~The gain in the pipe's rapid share can't be cashed in: the only line that measures the model's response to rotation about the eddies' own axis is the one it misses most.~~ *2026-12-23:* withdrawn; it rested on the reading above. Nothing follows for the pipe either way.

## Not checked
- ~~An independent code.~~ *2026-12-23:* the judge's own code gives the same L1, L2, L3, L7 and L8.
- **Order of the registry:** the judge had asked for the constants registry to be committed *before the fit*. It was first committed with the fitted values (111679f0), and my page dropped that word. The constants were still committed before the run.
- Other starts for the ducts. Two were run; the true directions at the entry are unknown.
- Whether the measured contraction effect is lowered by something outside homogeneous theory, such as the walls of the duct.
- The run was interrupted once and pipe runs were moved to smaller direction sets before any value was looked at (p1_carrier.md, "Numerics").
