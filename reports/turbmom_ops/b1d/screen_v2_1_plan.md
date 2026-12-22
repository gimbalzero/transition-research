# Screen S-V2-1: script, controls, and additions to the plan

The plan and its lines are in [v2_foundation.md](../ideas/v2_foundation.md), section 6. They are not changed here. Script: `screens/screen_v2_1.py`.
**Not run with the pipe's azimuthal shear.** `--run` waits for the judge's ruling. Only the controls below have been run
(`screens/screen_v2_1_control.txt`).

## Controls (run 2026-12-22)
- **A = 0 returns S-RDT's printed values:** all 20 numbers (four quantities, five N) agree to the printed digits. PASS.
- **The terms in A** were tested on made-up gradients only: the mode equation against its matrix form; two shears against one
  turned shear; A alone against S alone. All hold.
- **Direction grid doubled and step halved, at A = 0:** F moves by at most 0.03%.

## Found while testing: S-RDT's own numbers are not converged in averaging time
S-RDT stops the lifetime average at 6 lifetimes. Going on to 12, at A = 0, changes F by +2.1, +6.6, +30, +62 and +54% at N = 0.25, 0.5, 1, 2, 4.
With A = 0 the amplified modes grow as fast as the lifetime weight falls, or faster. So S-RDT's F at N = 0.5 and above depends on where the
average is cut. Its verdict (too much stress) would only get stronger, but its numbers are not values of the model.

## Additions, fixed before any run with A
1. Each output is computed at three settings: base, finer (grid doubled, step halved), longer (12 lifetimes).
2. A line **holds** at an N only if it holds at all three and the three agree within 2%.
3. It is **outside** only if it is outside at all three. Anything else is **undecided** and counts as neither.
4. A/Omega is searched from -1 to 3 in steps of 0.25. The root taken is the smallest one at which <u_r u_theta> falls as A rises, since
   only there does the turbulence drive A back to it. All roots are printed. No such root counts as "no root" in the kill line.
5. F's reference is the same S k/eps with Omega = A = 0, as in S-RDT.
