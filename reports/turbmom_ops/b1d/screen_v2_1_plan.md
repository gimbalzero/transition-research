# Screen S-V2-1: plan, lines and controls

Rewritten 2026-12-22 after the judge's ruling on 7bed445 (findings 8 and 9), **before any run with the azimuthal shear**. It replaces the first plan
in `ideas/v2_foundation.md` section 6 and the additions made at e467932. Screen-grade. A consistency test, not a blind prediction: all data below had been seen.

**Question.** Does the exact linear operator of the pipe's full local mean flow, with S-RDT's simple lifetime, give the simulated stress ratio, swirl and u_theta u_z?

## What is computed
- Homogeneous linear theory with S = dU_z/dr, A = r d(V/r)/dr, Omega = V/r. Isotropic start, exponential lifetime 0.38 k/eps at every N (S-RDT's, not changed).
- *Inputs, measured:* S k/eps and Omega k/eps at N = 0.25, 0.5, 1, 2, 4 (series Re_tau0 1140, medians over r/R 0.3 to 0.7), as in S-RDT.
- *A is an output:* the root of <u_r u_theta> = 0. The momentum balance gives <u_r u_theta> = nu A, taken as zero.
  - Search: A/Omega from -1 to 3 in steps of 0.25, then bisection.
  - A root counts only if <u_r u_theta> goes from positive to negative as A rises. Only there does the turbulence drive A back to it.
  - All such roots are reported. A line holds only if it holds for **every** one of them.
- *Outputs:* p = 1 + A/Omega; F = (u_r u_z/u_r u_r) over its value at the same S k/eps with Omega = A = 0; |u_theta u_z/u_r u_z|.

## Numerics
- The lifetime average runs on until the last third of the horizon changes each stress by less than 0.1%.
- Three settings: base; finer (directions doubled each way, half the step); twice the horizon.
- A line holds at an N only if it holds at all three and they agree within 2%. It fails there only if it fails at all three, or if there is no root. Otherwise undecided.

## Lines

| Line | Holds if | Note |
|---|---|---|
| L1 swirl | p within 0.15 of the simulation at each of N = 0.5, 1 and 2 (2.02, 1.87, 1.61) | no constant p can pass: N = 0.5 needs at least 1.87, N = 2 at most 1.76 |
| L2 stress | F over data within 0.74 to 1.35 at **all five** N (data 0.86, 0.71, 0.51, 0.26, 0.21) | S-RDT's band and S-RDT's decision: any N outside means it fails |
| L3 azimuthal stress | at most 0.5 at N = 0.5 and 1 (simulated 0.07 to 0.35, Ashton) | the A = 0 value is printed beside it: 0.62 and 1.35. It separates the two cases, narrowly at N = 0.5 |

## What each outcome means

| Outcome | Reading |
|---|---|
| L1, L2 and L3 hold | **supports** section 3 for the pipe. S k/eps and Omega k/eps are inputs, and D's own nonlinear part is not in the screen, so it does not support D as a whole |
| L2 fails | **killed for the pipe:** the full linear operator with this start and lifetime. May be broken: isotropic start or return (A2), rotation-blind lifetime (A3), the value 0.38, local homogeneity (A0). The screen can't say which. No factor is added |
| L1 fails | the reading "A is set by zero azimuthal stress in local linear theory" is wrong. L2 is then a result for the wrong shear and supports nothing, even if it holds |
| L3 fails | the reading of why u_theta u_z is small (section 3) is wrong. L2 stands by itself |
| any line undecided | reported as undecided. Not a pass |

**If L2 fails from too much stress, the published weakening of the loss under rotation is not a rescue** (fixed before the run). It makes every eddy live longer. That adds
stress from the amplified eddies and takes stress per unit energy from the long-lived, oscillating ones (`ideas/v2_nonlinear_part.md`, section 2b). The net sign is not known, so it may not be
cited as the cure. It could only return as a derivation of its own, judged before any comparison.

**Expected, written before the run:** L3 more likely than not to hold. L1 about one in three. L2 about one in four, failing first at N = 2 and 4. All three about one in eight.

**Count for M:** 15 (three quantities, five N). The A = 0 control adds S-RDT's flow again with converged numbers: 5.

## Controls (run; `screens/screen_v2_1_control.txt`)
- *Code:* at A = 0 it returns S-RDT's printed F with the average cut at 6 lifetimes, and the judge's values with the cut at 24, at all five N. PASS.
- *Converged A = 0 values, the reference to be used from now on:* F = **0.990, 1.040, 1.538, 3.80, 4.43** at N = 0.25 to 4. The horizon needed is 27 to 137 lifetimes.
  All three settings agree within 0.2%. S-RDT's printed values were cut short; its failure is worse than printed.
- *Self-tests of the A terms on made-up gradients:* two shears against one turned shear; A alone against S alone; rotation alone leaves isotropic turbulence isotropic. All hold.
- *Mode equation:* derived and checked by machine (E8 in `validation/turbmom_v2_foundation_identities.py`).
