EXAMINER REPORT  mode=LINE  commit=1a94fc1adbcb4b20f601ca84eb548ebaf3bf74b6
# Added lines for "large motions exact" (Oriane, 2026-12-26). marks.md binds unchanged; these add to it. No outcome computed; no solve.
Words: pass / kill / between as in the marks. Gross = the loss term alone of the same group of swirls. All checks are paper,
random fields or small matrices, minutes. Where a form can't be evaluated without time-stepping: no decision, never a pass.

## L1. Every border on the table; each trio counted once (stands in for 1.11 when there is no border)
- Check: list every weight that decides "exact" or "averaged": cut, filter shape, size ratio, time ratio, what is conditioned on, averaging window, number followed, tie rule.
  Before the closing assumption, feed the stand-in exact averages (from the same draws) and compare the whole right side with the exact one on 12 to 30 random waves, for 3 weights (step, ramp, moved 1.5).
- Pass: agrees to 1e-10 for all 3. Kill: any trio counted twice or not at all (above 1e-6), or an unlisted weight the card can't derive. Between: sampling error only, interval covering zero.
- Controls: must fail, restricted model; must hold, exact mean/fluctuation split. Hits: form.

## L2. Mark 3.3 on paper (screen before any wall solve)
- Check: made-up scale-free spectra and shear cospectra over 3 decades. The total swirl-on-swirl action (exact part plus stand-in, with the form's own times) past probe sizes 10x from either end.
  Each border choice x1.5 and /1.5, then all together in the worse direction.
- Pass: every probe moves at most 5% (= 0.019 in K). Kill: all probes, both spectra, move by one common factor (equal within 2%) differing from 1 by over 11%:
  by the judged kappa/c rule K then moves over 0.037. Between: anything else (a change that depends on probe or field can't be turned into K on paper). Passing does not pass 3.3.
- Controls: must fail, fixed eddy viscosity with a moving cut; must hold, Smagorinsky in the inertial range (width moved, field fixed: drain unchanged). Hits: form.
- Changed after asking: comparing only the stand-in's share would kill every right split (the share must move), so the total is compared.

## L3. One swirl, one account (give and take across the two roles)
- Check: for trios of very unequal and of like sizes, mean energy rates of all three members, each taken from the equation in which it actually stands, noise and named reservoirs included.
  And the same swirl's energy as followed and as used in the average.
- Pass: sum zero and the two energies equal (1e-10, or interval within 5% of gross). Kill: interval wholly beyond 11% of gross. Between: otherwise.
- Controls: must fail, thinning 1,4,4 (severin.md b) and replayed noise the parent answers (TB); must hold, exact equations, DIA.
- A one-way drain that states no receiving swirl: no answer here (1.4 still applies), so eddy-viscosity closures are not killed. Hits: form; the claim only if it says the two roles need not match.

## L4. Equipartition stays still (kick against loss)
- Check: finite random net, no viscosity, no mean, Gaussian, equal energy in every wave: exact equations keep it. Evaluate the form's rate (or second time derivative) for each size group, borders in place.
- Pass: within 5% of gross (1e-10 where algebraic). Kill: any group's interval wholly beyond 11%. Between: otherwise. Averaged part with no energy of its own: no answer.
- Controls: must fail, unequal thinning; must hold, exact equations on the net, EDQNM. Hits: form.

## L5. Does it close
- Check: list every unknown on the right side and the equation or formula giving it; then add one more band of larger motion and list again. State whether a conditional average needs the large motion now or its history.
- Pass: no new kind of object; the one physical assumption is in words. Kill: unwritten objects remain (no form). Stopped at a chosen depth d: not a kill, d is a choice under 3.3 (d-1 and d+1).
- History kept: the cost of storing it goes into L8. History dropped: reported with its size on a 4x4 linear example, no line (a line would kill Markov closures that work in box turbulence).
- Controls: must fail, a moment hierarchy cut at a chosen order; must hold, linear Gaussian system (closes exactly). Hits: form. Core only after three differently built forms stop at the same object.

## L6. Like sizes
- Check: swap the labels of two equal-size swirls; say what "size" is for a streak (kx=0) and for a wave that shear tilts from one class to the other; energy across that crossing.
- Pass: same answer and no energy jump (1e-10). Kill: answer depends on label or tie rule, or energy appears or vanishes at a crossing. Undefined size: parked. A sharp weight alone is no kill (it falls under L1, L2).
- Controls: must fail, "exact if larger than its partner", ties by index; must hold, exact equations, DIA. Hits: form. Whether like sizes come out right is not decidable on paper (2.4, 2.5).

## L7. An explanation of the slope error
- To account for (ties: K within 0.037, friction within 5 points): (A) restricted, all waves, K 0.71 to 0.77: too high. (B) one wave 0.53, nearer than all; binds only once both are shown from one setup.
  (C) cut series, spanwise: -15 rising to 0. (D) streamwise: -20, +10, +15, +7: sign change, then fall. C, D carry a subgrid constant and give friction, not K. Re trend 0.71/0.77: no decision (windows differ). Hand-picked 0.41: a fit, not a target.
- Check: one named piece of the equations, its sign shown on random fields or small matrices (95% interval excludes zero), then the runs.
- Pass: A, B, C's direction and D's sign change from that one piece, nothing sized by these runs, plus one stated prediction about an unused result (Calliope's ranking, written before it is seen).
- Made to fit (= fail): a size taken from any of these runs; a different mechanism per series; admissible inputs allow either sign; as many adjustable elements as facts explained.
- Kill: wrong sign on A, or on B if it binds. Between: A right but D not reproduced and not traced to a published setting (subgrid model, box), so a true account is not killed by an artefact.
- Controls: must fail, "error grows with the amount dropped"; must hold: none published is known to me (keep everything, no error, is only the end point). Hits: that explanation, never the class.

## L8. Cost of two roles (section 4 table and factor-3 rule unchanged)
- Check: count followed numbers, draws, pair-average storage and history at Re_tau 180, 360, 720 in wall units; p from the counts.
- Pass / stop: as section 4. A form that follows every size in time in its "large" role does at least a full simulation's work (21 core hours, severin.md): it needs a count under 1.4x that, and is otherwise parked. Stand-in under 10% of the loss: a simulation.
- Controls: must fail, exact simulation; must hold, the 1-D reference models. Hits: never physics; "parked: too dear".

## Known beforehand (not blind)
The published numbers in L7; severin.md's results on thinning, strangers and TB; textbook facts used as controls (equipartition, DIA/EDQNM balance, Smagorinsky in the inertial range). L7's ties were set seeing the numbers.
Not checked: the GQL and restricted papers themselves; no control was run.
