JUDGE REPORT  mode=DERIVATION  item=push/claims-first/result.md section 3 (and the algebra of section 1)  commit=11902f58  (Hrafnhild, 30 December 2026)

VERDICT: UNSOUND as worded. The rescaling and the log slope stand, with limits. The thinner wall layer is assumed, the 2% rests on it, and the conclusion about the pair closure doesn't follow.
Marks: [H] by hand, [K] my sketch `sk.py` (percentages only), [R] committed record.

SECTION 1, ALGEBRA: RIGHT [H]. With s = S t_y, gain g on both, loss l: R1t = -s Rtt/l and R11 - Rtt = -2 s R1t/l, so 2 R1t^2 = Rtt (R11 - Rtt). It needs a uniform shear, a settled state, even stirring, k1 = 0. Minor: "64% of the stress" is the figure at S = 1 on one net, not for both shears quoted.

FINDINGS
1. [decides] "The wall layer is thinner by a" isn't forced (question 1). The sign change near 900 and the 2% hang on it.
2. [decides] The pair closure's recorded misses aren't of the one-factor kind; in the unstirred model flow they have the opposite sign (question 3).
3. [decides] "Worth measuring after all" doesn't follow. If the cancelling is real, it makes bulk speed a worse test of the exchange. The project's own plan says so already (`push/first-wall-test/plan.md` section 5: "low-speed friction forgives known faults, or they cancel"). The page doesn't cite it.
4. [limits] The page quotes its own runs as support. At Re_tau 120 its formula gives -1.6% for a 5% stronger exchange; the runs gave -.57 and -.49%, a third of that. The gap isn't mentioned. The nets are 6 to 8% off, so the runs settle nothing either way.
5. [limits] Even as claimed, 2% in bulk speed is 4% in friction at given push. The brief says rows ask one to two per cent.
6. [limits] "The one complete, number-free equation we have": the record names two unforced choices that bar it as final (`push_pairs_high_speed_derivation.md` (d)), and a common ride changes its answer.

1. THE RESCALING
- **Right [H].** Everything but the swirl-on-swirl term is linear in u, pressure included. So v = a u obeys the true swirl equations in the same mean U, and <vv> = a^2 <uu>.
- **The mean, exactly.** Multiply its balance by a^2: v sees a push a^2 times as large, and a viscosity a^2 nu in the mean balance only. The swirls keep nu. So u is, exactly, true swirls beside a mean with the wrong viscosity. That one term is the whole break.
- **Where it matters.** Its share of the stress is about a/(k y+): small in the log layer, all of it at the wall, and nowhere negligible at Re_tau near 100. There whether turbulence lives at all may change too.
- **Log slope times a: forced, on one condition:** the true flow away from the wall doesn't feel viscosity. Then the whole core difference (centre less any height there) is a times the true one. Swirl energies and stress there, over the push, don't change at all, so they can't show such an error.
- **Wall layer thinner by a: assumed.** Two readings, neither excluded:
  - the edge follows the swirls' own speed: y+ = 11/a, the page's;
  - the edge follows the mean shear against viscosity, U'y^2/nu. In the sublayer U' = u*^2/nu whatever a is, so the edge stays at 11.
  Write edge = 11 a^-m, m between 0 and 1 (my own bracket, not a bound). The page takes m = 1 without saying so.

2. THE TWO-LAYER FORMULA
- Formula and derivative are right for m = 1 [H]. "1 only at endless speed" holds for any m.
- d ln U_b / d ln a [K]:
  | Re_tau | 120 | 900 | 5000 |
  |---|---|---|---|
  | page: edge 11, m = 1 | -.36 | -.01 | +.17 |
  | same, edge 9 to 13 | -.21 to -.47 | +.13 to -.13 | +.29 to +.06 |
  | edge 11, m = .5 | -.06 | +.21 | +.35 |
  | edge 11, m = 0 | +.24 | +.43 | +.53 |
  | smooth mixing length, exact mean balance, five ways of damping | +.12 to +.45 | +.28 to +.59 | +.39 to +.66 (at 4500) |
- Exact averaging over the sublayer changes .06 at 120, nothing later. The sign change moves from about 360 to 2700 for edges 9 to 13, and disappears for m = 0 and in every smooth sketch, even where damping follows the swirls' own speed. The mean's viscous term, left out by the page, does that.
- The project's own runs would fit m near .6 at 120 (coarse nets, no evidence for m).
- **The 2% doesn't survive as stated.** A uniform 5% gives -2.4 to +3.3% over these choices. What survives: "less than the 5% itself, by these sketches at most about two thirds of it". Friction at given push: up to about 6 to 7%.

3. ERRORS THAT AREN'T ONE FACTOR
- **Only one factor can be absorbed [H].** Give each wave its own b_k and each trio its own strength g, the same for its three legs (energy). Then g = b_p b_q/b_k for every leg, so all b in a trio are equal in size. An error by size, direction or height has no such rescaling. What follows are sketches with a local a.
- **Wall and core pull apart.** Two layers, m = 1, bulk speed at 120, 900, 5000:
  | error in a | 120 | 900 | 5000 |
  |---|---|---|---|
  | -5% at the wall, +5% above | +4.3% | +4.5% | +4.6% |
  | +5% above only | +1.2% | +2.2% | +2.7% |
  | +5% at the wall only | -2.8% | -2.1% | -1.7% |
  The first is nearly the whole error: no cancelling. With m = 0 the wall column has no effect in this formula, so nothing cancels there either.
- **Growing with height** (0 at the edge to 5% at the centre, even in ln y): +.3 to +1.1%, one sign, nothing to cancel. Small only because the error sits high up.
- **Large swirls only:** no rescaling at all. If it acts on the core alone it is the second row above, more with speed.
- **Stress a few per cent wrong at given gradient:** between walls the push fixes the stress, so the gradient moves, by about half the error where stress goes as gradient squared, and by about all of it where the stress is linear in the gradient. The log slope takes that whole.
- **The record against one factor [R, H].** Exchange too strong by a, gradient held, no stirring: stress and energies must be too LOW by a^2.
  | Unstirred model flow | exchange per trio, given the true energies | one factor would give | recorded stress |
  |---|---|---|---|
  | 20 waves | 5 to 6% too strong | about -11% | +11.6% |
  | 192 waves | 1.5% too strong | about -3% | +7.5% |
  Wrong sign. On the stirred net R5 the same closure is 13% low in stress and 6% low in energy. So even the sign isn't one and the same from flow to flow.
- **High speed:** the argument on file is that pairs lose the 1/distance shear, with an error that grows with ln Re. That is no factor near 1, and nothing here softens it.
- **Must NOT be concluded:** that the pairs' 5 to 7.5% (or 13%) becomes 2% in bulk speed; that their errors cancel between walls; any sign or size of their friction error; that they have the right log slope or any log layer.

4. IS THE MEASUREMENT WORTH THE HOURS? NOT ON THIS ARGUMENT
| Outcome | What could be done differently |
|---|---|
| Pairs near in bulk speed | Nothing. A 5% wrong exchange passes too, and errors may cancel. Pairs stay barred as final (ride, two free choices) |
| Near in shear and energies by height too | Nothing now. "Yardstick at low speed" is what RESTART says already. No forecast for higher speed |
| Far off | Little. Pairs would lose the yardstick's place between walls, if that is promised beforehand. The search for an equation doesn't change |
| Deaths, unsettled, "no decision" | Nothing |
The twin at Re_tau 90 was dropped for this very reason ("no answer would change what we do next"), and the page's own section 2 drops B and F by the same rule. Section 3 adds no new action.
**If somebody first commits to an action for "far off",** the smallest deciding measurement, in outline:
- *What:* copies with random signs, M = 4 and 8, against the exact flow; same waves, motions and box; Re_tau 90; row guard first. One twin (M = 1) is cheaper but may not be read for pairs.
- *Net:* 13x13, degree 49, the smallest not ruled out, itself not shown adequate; then 17x17 for any word beyond "on this net".
- *Line:* one word only. FAR: mean shear or bulk speed more than 10% off after noise, at both M, not shrinking with M. Everything else: "no decision". Bulk speed alone never counts as near. Log slope can't be read at this speed.
- *Cost:* the plan's table has 13.6 core hours for one M = 8 run on 9x9 with 16+16 motions, T 400. Scaled by the committed twin seconds a step (6 times for 13x13, 17 times for 17x17, degree 49): about 85 and 235 a run, before settling, step tests, second starts, deaths. Some hundreds in all. A crude scaling, not a timing.
- *Solving the pair equations instead:* 31 core hours a solve at 109 by count, 23 GB against 15 GB of memory, and the steady loop has never found an unstirred state.
On the 5x5 to 9x9 nets it is cheaper and says nothing about the flow (`push_twin_run_audit.md` (d)).

5. WORDS
**May be used**
- "If all swirl-on-swirl terms were too strong by one factor a, a u would obey the true swirl equations in the same mean flow. Only the mean's viscous term breaks this."
- "At high speed, away from the wall, the mean shear would then be a times the true one, with stress and energies unchanged."
- "By crude hand profiles a uniform 5% error moves bulk speed by less than 5%, somewhere between -2.5 and +3.5% over Re_tau 120 to 5000. Sign and size depend on how the wall layer answers, which isn't known."
- "Errors that differ with height, size or direction needn't cancel, and can come through nearly whole."
**May not be used**
- "The wall layer is thinner by a" as a consequence; "nothing near 900"; "about 2% or less"; "a third or less" (`push/across.md`); "in our own runs" as support.
- "Roughly right in the exchange is good enough for friction rows"; "the pair closure is worth measuring between walls after all"; "complete" for the pair closure.
- Any use of this section to loosen section 4 of the brief, or as a forecast for a row.

NOT CHECKED: the runs behind .57 and .49%; what sets the edge when the mean's viscosity differs from the swirls'; pair programs; papers; `verify_logs.py` (section 3 has no script). My mixing-length sketch is a crude closure, used for spread only. Row guard: used on every sketch solve; one trial at Re_tau 450 was stopped near a row, and that speed was dropped and isn't quoted. No closed file opened, repository only read. Kept in my folder: this file and `sk.py`.
