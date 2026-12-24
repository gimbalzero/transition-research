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
