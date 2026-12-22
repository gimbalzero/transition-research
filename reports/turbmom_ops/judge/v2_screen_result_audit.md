JUDGE REPORT  mode=AUDIT  item=S-V2-1  commit=cc6130a
VERDICT: UPHELD WITH LIMITS
All three lines fail as frozen; some readings go further than the lines allow.

**1. Same test, reproduction, limits**
- Script and plan are unchanged since 576fbc1. My one-process rerun of the frozen `run()` matches the output line for line.
- My own integrator at the N = 1 root gives <u_r u_theta> about 0, F 0.182 and |tz/rz| 2.40.
- *No root at N = 2 and 4:* sound for A/Omega 0 to 3. I spot-checked six points at each N; all horizons are finite (12 to 137).
- *L2 at N = 0.5 (minor):* the page is too cautious. The 8% definition gap belongs to N = 4; at N = 0.5 it is about 1%. L2 fails at N = 1, 2 and 4 anyway.

**2. What is ruled out**
- "Killed for the pipe" is **earned** for this package only: local homogeneous linear operator, isotropic start, one rotation-blind lifetime of 0.38 k/eps, stationary balance, <u_r u_theta> = 0.
- The strongest evidence is L1. At the simulated shear, the theory's <u_r u_theta> is not zero at any N.
- *Not ruled out:* linear dynamics in general, another lifetime or start, non-local effects, direction as a state variable.
- **limits.** The page says results at the wrong shear say nothing *for* the operator. By the same logic they say nothing against it at the *right* shear. So "section 3's account ... is wrong" (L3) and "too little stress" (L2) hold only at the solved shear. The plan's own L3 wording has this fault.
- **limits.** The headline omits "stationary" and "local medians".

**3. A post hoc diagnostic at the simulations' own A**
- Legitimate if marked post hoc, outputs listed beforehand, nothing adjusted, and counted in M.
- *Could show:* which stress ratios are off at the true shear, their sign, size and trend with N, and how far <u_r u_theta> is from zero.
- *Could not show:* "the missing nonlinear part". The mismatch mixes start, lifetime value, transport and non-locality. It is a difference in stress, not a rate, so it is not a unique requirement.
- u_theta u_z data exist only at N = 0.5 and 1 and at other Reynolds numbers, so its N-dependence can't be stated.
- It becomes fitting once a function or constant is chosen to close the gap. These pipe data then count as calibration.

**4. Candidates D and Y**
- **limits.** The page understates this. A steady state with uniform loss h and isotropic return is exactly this calculation, with h = 1/(0.38 k/eps) = 2.6 eps/k. So the result **counts against** D without its directional loss (A2b) and transport (A5). It does not refute D as written.
- Y's open-space form with one size class is the same calculation with a free rate. Y in a pipe is not tested.
- **limits.** The foundation page is now out of date: "decided by the screen" (line 181), "None has been run" (190), and the 60% bet on the azimuthal shear (204).

**MAY CLAIM:** this package fails in the pipe, on data already seen.
**MAY NOT CLAIM:** which assumption broke, or that linear theory fails.
**NOT CHECKED:** the full horizon table, the points beyond A/Omega = 3, the coordinator's register. Worktree removed.
