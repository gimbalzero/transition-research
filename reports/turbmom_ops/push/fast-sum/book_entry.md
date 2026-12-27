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

## 12-26, does the cap spoil a steady solve, and how does one reach a state that holds itself up? (Fitzwilliam)
**Question.** With the cap on, my rounds ran away from states that should be steady. Is it the cap, its kinks, or my rounds? And how can a state without stirring be looked for without guessing it?

**Reasoning.**

    cap:        M = least of tr(S M) + tr(R M^-1), 0 < M <= 1;  a lower bound from the dual problem certifies each map
    kink:       M turns where a direction starts to be cut; pushes from 1e-2 to 1e-6 at a stirred state answer in proportion within 0.02%: no kink that matters
    following:  length² = |dR|²/|R|² + (dq)²/supply²   given;  energy E, stirring q, mean flow and R all solved for
                so a turning of E or of q is an ordinary point;  a state without stirring is a zero of q on the path

**Outcome.** `TESTED` on a small stirred flow at Re_tau 20, second hand by Barnaby: the cap leaves that state steady and attracting; it overshoots with time steps 0.05 and 0.1 and settles with 0.025. Following: `TESTED` on made-up flows with known zeros (found to 1e-4), ruled fit to run. The search at Re_tau 150 has no answer yet.

**Broke on.** Two claims of mine. "Every renewal leaves the steady state with the cap": withdrawn, that state was held by a computed stirring which took out most of what it gave. Prescribing the energy: E itself turns back, shown by the judge's flow.
**Taught.**
- Ask first whether the state one renews is a state of the equation. A made-up one, held by a computed stirring, isn't a test of the cap.
- Prescribe nothing that can turn. The length of the way can't.
- A zero solved to 1e-4 is exact for the ages chosen, not for the equation; a memory that the cap keeps alive must be tried at longer last ages.

**Unsure.** Whether 1c has a state without stirring at Re_tau 150; what the last age does to it.

## 12-26, net A: does form 1c have a steady state with swirls and no stirring at Re_tau 150? (Fitzwilliam)
**Question.** Follow the stirred steady state up from laminar flow; does the stirring q needed to hold it come back to zero?

**Reasoning.** As in the entry above: only the length of the step is given, and a state without stirring is a zero of q on the path.

**Outcome.** `NO ANSWER`, word "not finished": 12 hours, 23 states, last energy 0.2492 with q = +0.0011 (1% of the supply); planned end 24. Nothing follows about form 1c, in either direction. States 15 to 23 have averages below zero in 2 to 5 of 126 blocks.

**Broke on.** The inner linear solve, from energy 0.23 on. It holds the memory fixed, so the cap's switching isn't its cause directly. Cause not found; next entry names a place.
**Taught.**
- The small tests at Re_tau 20 showed that the path is followed rightly, not that the inner solve gets through at 150. Try the inner solve at the real size and a real energy before a long run.
- A residual line set against the whole supply is loose for a wave with a millionth of the energy: averages there went below zero unseen. A line per wave is needed.
- With stirring only 1% of the supply, a line of 1e-3 of the supply is 10% of the stirring: too loose to see q turn.

**Unsure.** Whether states solved to a line per wave would be free of negative averages; the question itself.

## 12-27, where net A's rounds become hard to solve (Fitzwilliam)
**Question.** Net A's inner solves failed from energy 0.23 on. What in the linear system of a round makes them fail?

**Reasoning.**

    a round holds the memory G and solves  own(d) + gain(d) + partners(d) + mean(d) = -b   for the change d of the averages
    guided system = that, times the inverse of own;   looked at: its smallest stretches, the values reached, the steps to 0.1 left

**Outcome.** `NOT FOUND` for the cause; a place is named. At kept states 20 to 23, memory held, a round's guided linear system is almost singular (smallest stretch about 0.001 to 0.007, middle 0.94), and the solve for the stirring takes 31 to 35 steps to 0.1, where 30 were allowed. At state 23, holding waves (4, 0) and (4, 4) removes the small and negative values reached, and the solve takes 10 steps. This names a place, not a cause or mechanism. One program, Re_tau 150. States 15 to 23 aren't states of possible averages in 2 to 5 of 126 blocks ([negative.md](follow/negative.md)). Nothing follows on form 1c.

**Broke on.** My first answer, "the system passes through zero, and so net A stalled", didn't survive the audit (`judge/push_net_A_stall_audit.md`); it stands below as withdrawn. An even change in the number of negative values shows no zero. And a system nearer zero was solved faster, so nearness isn't the reason.
**Taught.**
- An even number of values changing sign proves no zero: a complex pair can do it. Read the determinant's sign.
- Before "A, therefore B", look among one's own controls for a case with A and without B. Mine had one.
- Holding something and seeing the trouble go names a place. A cause needs a control of the same kind, and each part held alone.
- Push the lines, then start the runs. Doing both in one command leaves no proof of the order.
- Judge a direction by its change over each wave's own energy; by absolute size everything seems to sit in the strongest streak.
- A one-sided difference lets the solver believe 0.0009 where 0.09 is left.

**Unsure.** The cause. Whether the cap, the ages or the impossible averages have a part in it. What the trial states looked like at which net A failed before state 20.

### Withdrawn entry (not upheld; not to be entered)
> **12-27, why net A stalled: the held system passes through zero (Fitzwilliam)**
> **Question.** Net A's inner solves failed from energy 0.23 on. Is that the program, or something in the equation it solves?
>
> **Reasoning.**
>
>     a round holds the memory G and solves  own(d) + gain(d) + partners(d) + mean(d) = -b   for the change d of the averages
>     own:       L d + (loss S) d, brought back to 1;    partners: the change of S that d makes, times R
>     stiffness of a direction = 1 + gain + partners + mean;  zero means the round has no answer there
>
> **Outcome.** `TESTED` on net A's kept states, one program, memory held. Partners comes to -1.06 and -1.12 in the two softest directions, gain and mean flow to under 0.02. Negative values: none at energy 0.229, two from 0.243, four at 0.249; the same with half the age step and twice the last age. With waves (4, 0) and (4, 4) held the system is as easy as before the passage. The guide, the cap and rounding aren't the cause.
>
> **Broke on.** The assumption that a round with the memory held stays solvable along the path.
> **Taught.**
> - Judge a direction by its change over each wave's own energy. By absolute size everything seems to sit in the strongest streak.
> - Look at the system where it fails, not at the last state where it works.
> - Count the signs of the values nearest zero at every kept state; the count told more than the steps.
> - A form in factors sees the same directions, so it meets the same zero.
>
> **Unsure.** Whether the full equation, with the memory moving, is singular there too: then swirls of wave 4 along the flow, living on the streak, may start a branch of their own. Whether the averages below zero in the same waves come from the passage.
