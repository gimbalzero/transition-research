JUDGE REPORT  mode=GATE  item=S-V2-3  commit=a7012a2
VERDICT: MAY BE REVISED AS FOLLOWS. This version is closed: undecided, stop. No N > 0 before a new judged version.

I replayed the base control and the made-up test with one process. Both match; the script is unchanged since 12f8cac.

**1. Control: "undecided" is right,** by the plan's own rule. *Limits:* line (c) for wall distance moves from 1.53 to 1.39 between settings, so it is not converged to 2%.

**2. The options**
- **(a) Stop:** legitimate.
- **(b) Drop (c):** not legitimate. It removes a failed line, and independence of g(r) is unknown at N > 0.
- **(c) Solve g(r):** legitimate as a **new version**, with the old failure reported and M counted. g is then *calibrated on N = 0*. Fix before solving:
  - *Equation:* the script forces with sqrt(g)·S·sqrt(g), so stress is quadratic in sqrt(g), not linear in g. State radial range, target and tolerance.
  - *Regularisation:* rule and strength set from N = 0 only.
  - *Non-uniqueness:* several starts and regularisations; a line counts only if all acceptable g agree.
  - *No non-negative solution, for any shape:* stop, no fallback.
  - *Control:* (c) is now met by construction and (a), (b) are already seen. A new check on a quantity not used in the solve is needed.
  - *Held over N:* strength g(r). Strength over production is circular, because simulated production contains the stress being judged.
  - *Claim:* the shapes then differ mainly in eddy size, so agreement shows less.

**3. Solver**
- **G1:** adequate.
- **G2 (decides): does not survive.** In the made-up test u_r u_theta is 0.095 against 0.107 and 0.001 against 0.006; at the coarser scale its *sign* is wrong (-0.003 against +0.005). The error is 5 to 10% of u_r u_z, always the same way, so four agreeing settings don't reveal it.
- A ±0.15 exponent shift moves the torque by roughly 0.15 Omega/S (my weak-shear estimate): 0.03, 0.05, 0.09, 0.17, 0.34 at N = 0.25 to 4. Up to N = 1 that is within the error. G2 needs a stated error margin.
- **limits.** The code fails G1 if only a *shifted* swirl is unstable; the plan does not say this.

**4. Separation, and the table after S-RENEW**
- Running S-RENEW first is right.
- **limits.** "Geometry alone" is wrong. The difference also contains viscosity, eddy size, forcing shape and radial variation of T.
- *All met / L4 alone fails:* low priority, yes. But this shows A0 *need not* have broken, not that it did not.
- *Control inside the band:* **wrong.** S-V2-1 already shows this control's torque is not zero at the simulated shear, so G2 stays open. "The band" is also undefined.
- *L1 to L3 fail:* A0 is not "the assumption they share". They also share isotropic rebirth, a rotation-blind rate and stationarity.
- *No verdict:* right.

**NOT CHECKED:** the other three control settings; whether a g(r) exists; S-RENEW's script; any N > 0. Worktree removed.
