## 12-26, why is the sum over partners dear, and why do steady solves crawl? (Fitzwilliam)
**Question.** What is the cheapest right way to sum over partner swirls, and how many rounds does a steady state need?

**Reasoning.** Both troubles are one: large slow swirls carry small ones along, so gain and loss are nearly equal and far larger than their difference.

    sum:      (p x q)² = (k x p)²  for p + q = k.  Left: terms p²q² that cancel down to k²p².  Right: k outside, nothing cancels for small k
    points:   sum_x W_kx F_xi F_xj = int f_i(p) f_j(k-p) dp   for every pair of basis functions; the right side is known exactly      -> x, W
    drift:    C_p, G_q ~ exp(-i p_x X), exp(-i q_x X);  p_x + q_x = k_x, so any X comes out of the sum                               X = age x U
    fading:   Q d_i d_j (a_j v_i) = Q (d_i a_j)(d_j v_i)      one derivative on each swirl: every part is positive
    rounds:   gain held, loss b implicit:   error shrinks by  1 - net/gross   a round, 0.93 to 0.99
              memory held, X(r) solved:     error shrinks by  0.14 to 0.17    a round, at every speed tried

**Outcome.** The sum: `TESTED`, no judge (`push/fast-sum/report.md`). The rounds: `HINT`; replayed in part, not repeated by a second program. 1% with 14 waves and 28 points, 60 times faster than before. 3 to 15 evaluations instead of over 100 with the old renewal, on form 1c in a round field; the same gain between walls on a made-up state.

**Broke on.** Three wrong turns of mine. A net of ages too short, found only because Kaneda's constant came out wrong. A shift guessed from the averages, which read noise at early ages. Weights from normal equations, which lose half the digits exactly where gain and loss cancel.
**Taught.**
- Look for the form in which the small quantity stands outside the sum, before buying points.
- Check a solver against a published constant before counting anything with it.
- A small residual isn't a near answer when gain and loss are both large.
- After a change to the numerics, rerun the reference too. Mine broke, and made the method look 100% wrong.
- Ask somebody else to break it: very long streaks slipped between my waves, and no average of mine had them.

**Closed.** "A sum on waves spaced by ratio needs 24 waves and 100 points." **Unsure.** The cap's kinks and a moving mean flow in the solve; Re_tau 5000.
