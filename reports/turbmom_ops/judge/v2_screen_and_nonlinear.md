JUDGE REPORT  mode=GATE difference check  item=S-V2-1  commit=576fbc1
VERDICT: FROZEN WITH LIMITS. **SCREEN: MAY RUN.**

**Findings 1 to 12**
- 1 to 6 and 8 to 12 are answered.
- 7 is answered on the page. It is **not** answered in the register: `b1d/versions.md:45` still says "linear rapid distortion as the cause ... killed", at this commit and on origin/main.
- New section 9 says the contraction entry states weaken N3. My run contradicts this (next report, 4).

**8, horizon: answered.** The committed control shows 0.990, 1.040, 1.538, 3.80, 4.43, with three settings within 0.2%. The cut-at-6 and cut-at-24 values match S-RDT's and mine.

**9: answered.** Range, sign and several roots of A are fixed. No constant p passes L1. L2 has S-RDT's decision back. L3 shows A = 0 beside it (0.62, 1.35). Each failure has a stated meaning.

**Does the script do what the plan says?** Yes, apart from points 1 and 2.
- I compared its integrator with my own vector integration, with S, A and Omega all non-zero, on three made-up gradients. All six stresses agree to about 1e-4.
- The committed self-tests never combine A with Omega; this check does.

**Remaining points**
1. **limits. Divergent scan points are not marked.** For A < 0, never-turning modes can grow faster than the lifetime decays. On a made-up case the function returned inf or nan. The scan ignores the horizon flag and prints nan as "-". An infinite value beside a finite one can create a false root ("undecided"); a nan can hide a bracket ("fails"). Any "no root" or "undecided" must be read against the horizons before it is reported.
2. **minor.** The 0.1% horizon test is relative to the normal stresses, not to "each stress". This is sensible for a stress that is near zero.
3. **limits. F and its data are defined differently.** F divides by theory at the same S k/eps; the data are ratios of the coefficient to N = 0. In the theory these differ by up to 8% (N = 4). An L2 result within 8% of a band edge is not distinguishable.
4. **limits. L3 at N = 0.5 separates 0.62 from 0.5 only.**

**MAY CLAIM:** support for, or failure of, this linear operator with this start and lifetime, given measured S k/eps and Omega k/eps.
**MAY NOT CLAIM:** a prediction, support for D, or which assumption broke.
**NOT CHECKED:** the screen itself (not run; no root computed); the control was not replayed in full.

---

JUDGE REPORT  mode=DERIVATION  item=V2 nonlinear part  commit=576fbc1
VERDICT: UNSOUND as written. The rotation factor is right; findings 3, 4 and 5 must be corrected.
`verify_logs`: both identity scripts OK.

1. **limits. Loss under rotation: re-derived.**
   - The weak form is right. The strong coefficient is exactly 3π/16 = 0.589. The table's 0.5821 at Omega/h0 = 20 is quadrature error (correct: 0.5888).
   - Beyond B1 to B3 it needs two unlisted choices: isotropic weighting, and one mean rate for all directions.
   - "No new constant" is fair only given these choices and h0. It covers pure rotation, not shear.

2. **limits. Isotropic return.** The contradiction is right only in the limit Omega/h → infinity. There the return itself also vanishes, so what fails is its distribution. It is not a reason by itself to drop A2 at moderate rotation.

3. **decides. The pipe (2b).** Withdrawing the old claim is right, and T7 and T8 are correct. The new reading is not:
   - "Less loss means less stress per unit energy, *because they oscillate*" is wrong. By the page's own formula it also holds with w0 = 0 whenever h < G.
   - It depends on the normalisation. Per <u_r u_r>, the screen's measure, the ratio is -Gh/(h^2 + 2aG + 4a^2), with a = 2 Omega A/G. Lower h raises it when h^2 > 2aG + 4a^2.
   - The apparent extra loss is 2a(G + 2a)/h, not 4w0^2/h = 4a(G + a)/h. That is up to twice too large.
   - The convergence statement holds for single modes. The triad average is not shown.

4. **decides. N3: the author's correction fails.** I reran the committed model, changing only the entry anisotropy to the measured values:

   | Rotation effect at exit | duct 1 | duct 2 |
   |---|---|---|
   | measured | 0.037 | 0.039 |
   | model, common start | 0.121 | 0.128 |
   | model, measured starts | 0.120 | 0.128 |

   - The model forgets its start, so N3 keeps its strength.
   - It is evidence against the model as a whole under rotation. It does not isolate A2 or A3; that part is right.
   - "Ratios see only h f" needs a rate equal in all directions. D's 3n.R.n/q^2 is not.
   - *My last report:* D's finding stands, but "its rotation-blind loss failed" should read "its nonlinear part (A2, A2b or A3) failed".

5. **decides. Y's rate: a definition with gaps, not a derivation.**
   - *Energy:* total conservation is possible, but local is not guaranteed. In 354 of 500 random states the energy removed was negative somewhere, which conflicts with g_b(x) ≥ 0 "set by the energy removed at x". No formula for g_b is given.
   - *Hidden choices:* where the octaves start, as well as their width; transfer to the next octave only. "3 in all" is a lower bound.
   - *"Its one-point form is candidate D"* is wrong: Y's loss has no 3n.R.n/q^2.
   - Convergence of s_b, rotation and kappa are all open.

**MAY CLAIM:** a published-type rotation factor under listed closures; T7 and T8 for one eddy family.
**MAY NOT CLAIM:** a net effect in the pipe; that N3 is weakened; that Y is derived.
**NOT CHECKED:** Mahalov & Zhou's print (their factor 4 does follow from the integral as the page describes it), other papers, Y's cost, novelty. No scores, vault or injection data opened. Worktrees removed.
