# The particle-following theory in the box: a known answer for our program

Paper test, screen-grade, 2026-12-24. **This page is pushed before the program is written or run.** The result goes below the line, the demands stay as they are.

**Why.** The [next step](v2_after_box_test.md) is Okamura's theory of 2018, which we can't read yet. Its older relative, Kaneda's Lagrangian theory (LRA), is fully written down here and has no
fitted number. The program that solves it is most of the program Okamura's theory needs, and its answer is published. So this is first a test of the program, then a like-for-like
comparison with the fifth form: same box, same stirring, same viscosity.

**Not a candidate.** LRA is Kaneda's, not ours, and its published -S (0.66, from a summary, original not read) already misses our mark. A miss is expected and is no news.

**Equations** (steady; Gotoh & Kaneda 2023, eqs 30-40, three dimensions; the coefficient 8/15 includes the corrected factor 2)
- dG(k,t)/dt = -[nu k^2 + mu(k,t)] G, G(k,0) = 1; mu(k,t) = int dp k p J(p/k) E(p) int_0^t G(p,s) ds; J(x) = (x/2) int_-1^1 (1-m^2)^2/(1+x^2-2xm) dm.
- Energy balance as for the fifth form, with theta(k,p,q) = int_0^inf G(k,t) G(p,t) G(q,t) dt.

The memory is a full function of time for every size, not one rate. Nothing is put in but viscosity, stirring rate and stirring size.

**Demands, fixed now**
1. Known power law: E = 1.72 k^(-5/3) carries flux 1 within 3% where viscosity is negligible (as check 0 of the fifth form).
2. Balance: transfer sums to zero within 1% of the stirring; dissipation equals stirring within 1%; two grids and two time grids agree within 2% in S.
3. Published answer: -S within 3% of 0.66. If 1 and 2 hold and 3 fails, the program or the quoted number is wrong; nothing is concluded about the theory until that is settled.
4. The mark of the fifth form, unchanged: -S between 0.48 and 0.63 at R_lambda 240 to 300.

**Said beforehand**
- Not blind. Expected: 1 to 3 hold, 4 fails by about 5%.
- If so, following the fluid mends the middle range (Ko 1.72 against 2.03) and hardly the smallest swirls (0.66 against 0.68). Then following the fluid alone isn't enough, and what
  Okamura does differently (0.49) is the thing to understand.
- Nothing here says anything about momentum, shear, rotation or walls.

---
## Result

The judge of the [seventh form](v2_equation_7.md) got 0.6095 with an own solver and found no error in the viscous range; the gap to 0.66 stays unexplained. Screen-grade. Script and log: `validation/turbmom_v2_lra_box.py`; check: `validation/turbmom_v2_lra_box_check.py`.

| Demand | Result |
|---|---|
| 1. Known power law | holds: flux 0.995 |
| 2. Balance, grids, time steps | holds: 0.2% or better |
| 3. Published -S = 0.66 within 3% | **0.609: FAILS**, 8% below |
| 4. The fifth form's mark | **FAILS as written**: the value 0.609 is inside 0.48 to 0.63, but R_lambda came out at 234, below the 240 asked. The stirring was not moved afterwards |

**By demand 3, nothing is concluded about the theory yet.** What is known:
- The program solves the equations written above. Memory and transfer, recomputed by plain sums in code written apart, agree within 0.3% where viscosity rules (0.8% next to the stirring).
- -S doesn't move with R_lambda: 0.609 to 0.610 at 234, 611 and 1560 (tried by hand, not in the log).
- So either the published theory differs from these equations where viscosity acts, or the published number is off. The middle range can't tell: there both agree (Ko 1.72).
- Two guesses, made after the answer was known, don't explain 0.66: the old misprint (half the damping) gives 0.689, one rate per size instead of the full memory 0.482.
- The abstract of Kida & Goto (1997, JFM 345, 307) does give -0.66 for steady turbulence. The papers themselves are not open to us. Okamura's paper compares with the same theory and
  may write its viscous part out.

**What was expected and didn't happen.** We expected 0.66, hardly better than the fifth form's 0.68. As written the equations give 0.61. That is 7 to 17% above the simulations' own table
(0.569 and 0.519), against 20 to 31% for the fifth form. If it survives demand 3, following the fluid mends part of both misses.

**On the way.** The start from the fifth form's state was too slow and was replaced; the steady state is the same. The first brute-force transfer sum was too coarse and was redone.
