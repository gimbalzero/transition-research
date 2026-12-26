# How a hard stirred state would be made: half a page for whoever goes on (Emmeline, 26 December, 18:30 UTC)
**Written before anybody tried it. Unjudged; a plan built on it needs a gate of its own.** Why it's needed: the search in factors (`factor_search_plan.md`) was never tried on a state with many cut motions that isn't made up. Part (a) found none, because its step 0.04 was too coarse for strong stirring.

**What goes wrong.** The exchange is stepped by predictor and corrector. When stirring is strong the swirls act on each other within a time shorter than the step, and the numbers run away inside a step. From a sudden start at energy 6 the first tenth of a unit is the worst.

**A rule for the step, so that nobody chooses it by the outcome**
1. Make the same start with step d and d/2 to t = 0.5. Accept d if energy and largest <uv> agree within 1% at every tenth of a unit, and the energy budget is missed by at most 1% of the work. Else halve d. Begin at 0.02; stop at 0.0025: "no step found".
2. The step is chosen at the strongest stirring to be used and kept for all others.
3. At the end the last unit is made again at d/2: within 2%, or the state isn't used.

**A gentle way in**
1. Begin with the weakest stirring (0.625 ran through at Re_tau 100 and 80) and let it run to t = 2.
2. Raise the strength by a factor of 1.4 at each whole unit of time, from the state that is there, its past kept. No sudden start.
3. After each raise count the motions cut in one block, by the factor program. The first state with at least 5, whose <uv> then holds for one unit, is the case. Its strength is whatever it is by then.
4. Up to strength 10, or up to the row guard's "no such flow"; then the next Re_tau (100, 120, 80). "Near a row" ends it.

**What may go wrong all the same**
- *Strong stirring may cut fewer motions, not more:* swirls forget faster when they are strong. The two states of part (a) with weak stirring cut 2 and 3. Then the other direction is right: weaker stirring, higher Re_tau, longer time. Case D of the second program (Re_tau 60, energy 1, not stirred) cut up to 6. So count at each strength before raising it, and turn round if the number falls.
- The state must be hard where the *steady* solution lies, not only on the way.
- 18 modes and 3 x 3 waves at step 0.01 cost about 5 minutes for the first unit and much more later, since every age is kept.

**Ready to be used again:** driver, words, guard, resume and failure logs (c935975b), and Fitzwilliam's list of how each condition was checked. Only `STEP`, `LADDER` and `begin` would change.
