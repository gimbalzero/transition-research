# The dressed corner on the size 4 flows (Hildelith, route 6, 28 December 2026)
**Status:** 18:25 UTC. Part 1: S settled at ring steps .2, .1; U at .2; finer steps running. Part 2: first solved-corner answers at the coarsest grid (fails check a); passing grid running, expected 19:30. Odd: my scheduler shadowed a library module once (killed, restarted; no result touched).

## Lines, written before any run of this page
I know the exact, pairs and twin values from the rivals' pages. So this can refute or show promise; it chooses no form.

**Part 1, "a settled bare-ring answer exists at full weight"** (S and U, size 4):
- *Yes:* Newton's residual (largest change of G or C in one turn of the closed equations, relative) below 1e-6 at weight 1, at ring steps .2 and .1 and last ages 6 and 9, and the four stresses within .002.
- *No:* only if the branch followed from weight 0 by pseudo-arclength folds back before weight 1, at two steps. Even that says nothing of answers off the branch.
- *Anything else:* no decision. A stopped iteration isn't a "no".
- Reported with each answer: least energy, negative part of the spectrum of C.

**"Closes the gap"**, for any answer: d = (pairs' stress - new stress) / (pairs' - exact flow's), sizes of stress; exact .8105 (S), .697 (U); pairs .8774, .7789.
- *Closes (shows promise):* d >= .5 on both S and U.
- *Doesn't:* d < .25 on both (wrong way included).
- *No decision:* anything else.
- Twins are read beside it, not in place of it: exact flow minus twin in size is -.011 to -.027; pairs give 0.

**Part 2, a number counts only if** (a) the frequency-grid program with *bare* corners gives the time-domain first-order change of stress within .002 (S +.0103, U +.0070), (b) two frequency spacings and two ranges agree within .005, (c) exchange sums to zero over the waves to 1e-3 of its gross, and the exchange from loss and push equals the one from third moments to the grid's error. Otherwise "no decision (numbers)".
