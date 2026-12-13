# Independent replay of LOOPB1 and LOOPB2 (subagent report, stored verbatim, 2026-12-13)

Independent replay of lineB_wall LOOPB1/LOOPB2. Repository not modified by me. Outputs are in /tmp/claude-0/s/097850997867/scratchpad/replay/ (*.out, *.err, *.rc). I used .venv/bin/python with OMP_NUM_THREADS=1 and PYTHONDONTWRITEBYTECODE=1. Note: while I worked, another session committed LOOPB3/LOOPB4 freezes and fpB3 (98d5768, 653dc7b) and left untracked fpB4_localised_foot.py/.log in the same directory. None of these touch the files reviewed here.

1. Replay: REPRODUCED. All three outputs are byte-identical to the committed logs (diff empty, stderr empty). Exit codes: fpB1 1, fpB2 1, fpB1b 0, as expected.

2. Freeze ordering: CONSISTENT.
- LOOPB1_FREEZE was committed in 5f4d22a (10:06:16) and the commit holds only that file. fpB1 .py/.log and fpB1b first appear in e216328 (10:14:58).
- LOOPB2_FREEZE was committed in d5202ae (10:15:31), alone. fpB2 .py/.log first appear in 130479e (10:19:20).
- Each freeze has exactly one commit across all branches, and `git diff <freeze> HEAD` on it is empty, so neither was edited afterwards. The ancestor chain is 5f4d22a < e216328 < d5202ae < 130479e.
- The claim "pushed before the script exists" cannot be checked from git.

3. Criteria coded against the freezes: CONSISTENT on every quoted number, with the small deviations listed below.
- Numbers match: s=0.45, I=1.187, K_o=1.72, s_unif=0.32, target 0.1035; the window 3*sqrt(Re_tau) < y+ < 0.15 Re_tau (column 1 is y+); 20% on the ratios, 30% on the slope ratio with both slopes negative, 40% on each slope; kappa band 0.30-0.50 inclusive; C3 at 2%; C4 grid scaled by 1.5 (28,56,1600 to 42,84,2400); fpB2 refinement by 1.5 (directions, steps, c points); c*=1.648 hard-coded; kappa formula as frozen.
- (a) C1 adds a clause the freeze does not state: production fields against the independent quadrature, below 1e-5. This clause is the only part of C1 that failed (2.6e-5). The freeze text does say "of the coded fields", which can be read this way.
- (b) C2 takes the birth state from the renewal fixed point (solve), which returns None at c=1e-3. The log therefore prints nan and C2 fails. The freeze asks only for the birth state, which does not need the renewal solution.
- (c) The kappa verdict is also gated on C1-C4. The freeze says only "scored separately".
- (d) The rule "largest-c bracket for c*" is not in the freeze. It had no effect: only one bracket exists, (1.4, 2.0).
- (e) BETA_MAX=80 (age cutoff) is not frozen, and C4 does not vary it.
- (f) In fpB2:
  - The "0" lower limit of the denominator Z and of the asymptotic slopes is taken at c=1e-3.
  - The self-check "rho(c*) reproduces LOOPB1 ratios" is compared with the recomputed home fixed point, not with the LOOPB1 numbers. By construction it is the same code path, so it is nearly tautological. The values agree with LOOPB1 anyway.
  - Convergence is checked on the two slopes, not on the slope ratio directly.
  - The 2c* sensitivity extends both the numerator and Z.

4. NOTES_B.md and REPORT.md against the logs: CONSISTENT on numbers, with these imprecisions and one understatement.
- Every tabulated number matches the logs.
- NOTES says "best worst-error ... at c >= 5, 25% on ww". From the log table: c=5 gives 24.1%, c=3 gives 24.5%, c=8 gives 25.3%. The minimum is at c=5, but c=3 is just as good, so "c >= 5" is loose.
- REPORT says the superposition is "wrong by a factor of five", and NOTES says the "foot five times too strong". That holds for the uu slope (x5.07). The ww slope is off by x11.2 (+1024%). Understated.
- NOTES says "uu/q2 hardly moves (0.51 to 0.53)". This holds only for c >= 0.7; at c=0.1-0.5, uu/q2 is 0.30-0.48.
- "Wall-free LOOP4 within 14% of channel 1000": the worst case is ww at +14.2%. Borderline rounding.
- NOTES says both self-check failures are "in how the checks were written, not in the fields". C2 is supported: fpB1b gives 0.5000/0.0000/0.5000. For C1, the link error is the integrator's discretisation error. It is real but converges as the step squared (fpB1b: 4.0e-5 to 1.6e-6). At the production BASE step of 0.05 it is 4.0e-5, above the frozen 1e-5. So "the fields are right" means "right to within O(dbeta^2)".
- Not checkable from the logs: "measured slopes had not been computed or seen" and "nothing was fitted or changed after the fact". Git shows no edits to the freezes.

5. trajectories and mode_fields against E1-E8: CONSISTENT; I found no discrepancy.
- I checked these by hand:
  - E3 inversion (continuity and eta recovered).
  - E4 Kelvin wavevector, vhat = k0^2/k^2, and the RDT right-hand side dM/dt = (2 k k_x/k^2 - e_x) v.
  - E5 image term g_v = -f exp(-c Kh).
  - E6 eta_h with the advective phase: rot = E * exp(-i om b) * J, with J = integral of f exp(i om t') and om = kx y.
  - E7 u_h = i ex f E + ez^2 rot and w_h = i ez f E - ex ez rot. These reduce to the lift-up special case u_h = vhat t exp(-Ky) at kx=0.
  - E8 A = M exp(i c ky) + g yhat^T, with P0 = (I - n n^T)/2 and r = Re(A P0 A^H).
  - The hazard basis n.R.n.
- mode_fields evaluates E4-E7 independently by quadrature, including the free eta_f.
- Accuracy note: J uses exact exponential weights with f(t) linear over each step, which is second order. This is the source of the C1 link residual.
- Coverage note: C1's finite-difference residuals test continuity, E1 and E2, but not the x-momentum equation.
