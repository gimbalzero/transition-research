---
name: turbmom-quick-screen
description: Screen a candidate turbmom unification rule in minutes (data-only a-priori checks, closed-form similarity, scorecard fast mode) before committing a full research session to it. Use before launching or starting any new rule.
---
# Quick screen

Every number here is screen-grade: it decides where to spend time and is never evidence. A
negative found by a screen needs at least one solved confirmation before it is reported as a result. No held-out or sealed data, and
no run of our rules on the 1-D benchmark: only a judged, frozen version is scored there, once (SPEC section 9).
Every screen on a flow of that benchmark, in any solver, is logged in `reports/turbmom_ops/b1d/versions.md`.
Every solve of a new wall-flow screen, coarse grids and search points included, goes through `tools/b1d_row_guard.py` (from a solver's own case: `guard.run`; for a root finder: `guard.each`; for a pipe or annulus say `own_term=True` or `False`; never leave out `guard.close()`, which is what shows a stop that was swallowed; `check_repo` refuses a new screen script without it, but a pass is no proof: it can't see an integrator of your own, one unguarded solve beside guarded ones, or a problem's name in a variable): it stops within 2% of a
scored row under any name (an open channel is half a plain channel). A twin that is a calibration flow is declared in advance. Its log is committed.

Most negative results (Results 54, 56-59) could have been predicted by a cheap screen. Screen in this order and
stop at the first decisive failure.

1. **Data-only (a priori), minutes.** Evaluate the rule's nu_t, or eddy length, on the measured profiles, with no
   solve. Loaders are in `validation/turbmom_unify_invariant.py` (Result 51): channel, pipe, Couette, open channel,
   BL, APG, wall jet, plane and round jet, mixing layer, and wakes at an assumed S. Templates:
   `validation/turbmom_region_apriori.py` (Result 56) and `turbmom_shape_apriori.py` (Result 58).
   Look for a plateau of the rule's constant across classes. A class-to-class spread above 20% predicts failure.
2. **Ratios first.** The discriminating rows are wake/plane jet (0.55-1.05), round/plane jet (0.82-1.0) and,
   since Result 61, round wake/plane wake (2.6-9.4). A local mean-shear length gives wake/jet about 0.4 and round
   wake/plane wake about 0.8 (Results 36, 58, 61). Any rule that cannot move these is dead.
3. **Similarity solve.** `unify.symmetric(kind=...)` for plane_jet, round_jet, plane_wake and round_wake: seconds
   to minutes each.
4. **Closed loop before any fit.** If the law was checked with exact inputs, let it carry its own state on a case with a known exact answer, and write that error down before
   a constant is fitted: good with exact inputs says nothing about this, and a fit can hide it (the entropy closure: 15 to 35% too much shear stress on its own state).
5. **Scorecard fast mode.** `from turbmom.scorecard import score; score(model_dict, "fast", row_cache=True)`.
   Full mode is the slow path. With `row_cache=True`, rows the new option
   does not act on are reused from any earlier run of the same code, so a full-mode check of an option that acts
   on a few rows costs only those rows (see `reports/turbmom_ops/infra_speed.md` for measured times).

Write the decisive test and its kill threshold down before running it. If the idea is your own, hand the card to `turbmom-examiner` instead of
screening it yourself (`turbmom-idea-round`). A failed screen kills the equation, not the physical claim. Report the screen in the derivation or the result
file, or in the backlog if the idea is dropped.
