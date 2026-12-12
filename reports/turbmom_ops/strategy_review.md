# Strategy review

Written by the coordinator at every second heartbeat ([lines.md](lines.md#strategy-review-reports-to-the-owner-unprompted)).
Newest first. Each entry answers the five questions and ends in one recommendation.

## 2026-12-12, about 00:50 UTC (third entry)

1. **Movement.** None for a third review. The bar is 45.2% and held-out 1/8. The bar now carries a caveat: the
   wall-jet rows are marked NOT CONVERGED ([walljet_march_convergence.md](walljet_march_convergence.md)), so one
   passing free-shear row of the best rule is in doubt and the bar may go down when R105 is judged.
2. **Negatives in a row.** Since the second review: five ideas tried and dropped by their own rules without reaching
   the entry exam (I7 vorticity-gradient length, I11 shear-time gain, I8 one-dimensional turbulence on the published
   record, I6 extra-strain factor, and the `stability` foundation after four sketches). Three class statements were
   written and judged (D45, D46, D47); each holds only in a narrowed form and none has its second opinion yet.
3. **Due for change.** `stability` and `nonlocal` are on the bench on their leads' recommendations. Only `wildcard`
   is active (one judged attempt, D45). Three slots are open and no audition has survived to fill one.
4. **The frame.** The instrument is weaker than the second review feared, and the evidence is now in hand, not
   suspected. (a) A scored row of the best rule is the 40th iterate of an inner iteration that does not converge;
   making it converge moves both wall-jet values across their band edges (diagnosis, not yet a result). (b) Five
   committed logs differed on the CI machine; two were print formatting, one was an unconverged run the coordinator
   should not have merged, and two are the wall jet. (c) The outer iteration of the step solver diverges on some
   rounding paths at the settings two scripts use. (d) From the lines: a constant spreading rate of 0.100 sits in
   three free-shear bands, so those rows test an idea weakly; and the wake against jet difference looks like a
   flow-wide level of eddy viscosity, about a factor of two, not a local response (screen-grade). No one has shown
   that the remaining scored rows are converged in the sense R105 applies to the wall jet.
5. **Recommendation.** Treat the bar as provisional and audit the numerics behind every scored row before counting
   any further audition: for each solver path on the scorecard, log the inner-iteration residuals at the scored
   settings and state whether each row is a converged solution, as R105 does for the wall jet. Run it as one
   claim-lane result after R105, with the plan judged first. This is a recommendation to re-check the benchmark's
   numbers, not to change the goal or the direction of the lines. The owner is told, because no line has moved the
   bar or the held-out score for three reviews and because this concerns the benchmark.

## 2026-12-11, about 20:50 UTC (second entry)

1. **Movement.** None on the scoreboard: 45.2% and held-out 1/8, as at the first entry. Two reviews without movement
   is the owner-notification condition; the owner is told in this session. What moved is off the scoreboard: D43 and
   D44 are merged and confirmed by a second judge from a different model family, and three lines ran for about 25
   minutes before the shared usage limit stopped everything for two and a half hours.
2. **Negatives in a row.** No line has a judged attempt yet. Screen-grade only: `nonlocal` closed Villermaux's
   published forms, a profile-window reading and a streamline kernel; `stability` closed uniform-eddy-viscosity modal
   marginality and a net-amplification rule (the round jet is out by a factor of about ten in both).
3. **Due for change.** Nothing. The trial period (three judged attempts per line) has not started to count.
4. **The frame.** Three independent sources now point at the same place. (a) `nonlocal` and `wildcard` both reduce the
   wake/plane-jet row to streamwise development: a temporal wake is a temporal jet, and local rules scaled on velocity
   difference and half-width are bounded below the measured ratio (D45, D46, both still to be judged). (b) The scout
   finds the benchmark weaker than it looks: about six or seven independent free-shear rows out of eleven, reference
   model scores that are partly solver artefacts (four k-omega rows inside their bands but counted as failed), a
   separated family whose maximum is 3/5 until an airfoil and an unsteady solver exist, so tier 2 is unreachable for
   any rule today, and a scored row that flips with the grid. (c) The literature checks say the failing rows are
   decades-old named problems. Separately, the fast solver has a silent failure mode (a converged-looking wrong
   answer in 1 of 20 perturbed runs at CFL 200), so no number that used it can be trusted until that is fixed.
5. **Recommendation.** Before any line reaches the claim lane, spend one coordinator cycle on the instrument, not the
   physics: fix the fast solver; audit the benchmark against the scout's eight frame points (independent rows, band
   widths against the initial-condition spread, the reference models' unconverged rows, the unreachable tier); and
   ration the shared usage limit, which the three leads and their literature checks exhausted in under an hour.
   No change of direction or goal is recommended.

## 2026-12-11, about 17:30 UTC (first entry; written when the line structure was adopted)

1. **Movement.** None. The bar is 45.2% (benchmark v3), unchanged in substance all day: 46% in the morning, 44% after
   the grid-checked re-score, 45% after a counting fix. Held-out 1/8, unchanged.
2. **Negatives in a row.** Seven judged or pending-judgment derivations on the algebraic-length foundation (D38-D44),
   plus two screens of new ideas, all negative.
3. **Due for change.** The incumbent line (Result 61's algebraic length) is far past three negatives. It goes to the
   bench and stays on the scoreboard as the score to beat.
4. **The frame.** The benchmark is our own construction and has never been reviewed outside the project. D44 and
   D39-D43 are candidates for impossibility results about a class of rule ([goal.md](goal.md)).
5. **Recommendation.** Start three lines on foundations that do not use wall distance as the source of the length
   (stability, non-local, wildcard), give the fourth slot to the scout's first surviving audition, and assign one
   derivation to turn D44 into a class statement.

The owner raised the stagnation before the coordinator did. The review exists so that this does not happen again.
