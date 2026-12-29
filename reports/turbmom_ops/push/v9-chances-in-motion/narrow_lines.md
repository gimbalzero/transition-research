# Lines: does the narrow ladder reach the truth? (Oddny, 29 December 2026)
**Pushed before the program.** [local.md](local.md) compared the ladder cut to windows of k neighbours with the whole ladder, which hadn't settled. Here it is held against random paths, at rungs and ring lengths the whole ladder can't reach.

**Net.** The same ring: trios (i, i+1, i+2), equal strength, 1 a wave on average, losses 1, F = 4, 1, 4, 1, ...; seeds 21, 22. A longer ring is a *new draw*, not the old one with more added.
**Turned, one at a time from the middle case:** n = 10, 14, 20; R = 8 and 32; width k = 4, 5, 6; rung M = 7 to 12. Rulers .6 F and 1 F; **the worse counts,** both are shown.
**Truth:** random paths, two steps, under 1% in every energy, else more paths; what was redone is said.
**Read:** worst energy miss at k = 6, at M = 11 *and* 12 (one odd, one even).

| Outcome, for each R by itself; every row that applies is reported | Verdict |
|---|---|
| within 5% at both rungs, for n = 10, 14 and 20, both draws, **and** the miss at n = 20 is at most 1.5 points above that at n = 10 | **reaches the truth** on this ring at that R |
| above 10% at M = 11 or 12 for n = 20 in both draws | **doesn't reach it** by rung 12 |
| the miss at k = 6 isn't below that at k = 4, at M = 11 and 12, in both draws at n = 20 | width isn't what holds it back, or the cut in width doesn't settle to the truth |
| else | can't tell |

**Shown for every cell:** both rungs, both rulers, all three widths; "all equal theta*"; the step from M = 10 to 12 and from 9 to 11 (the ladder's own sign of its error); the unknowns, and the solve's residual.
**Control:** at n = 10 the new program must give the old one's numbers (`local.py.txt`, k = 4, 5, 6 at M = 7).
**What it decides.** Reaches: the same is asked of nets with more partners, with "at most s waves, anywhere" beside windows. Doesn't reach: rungs are still the wall, and narrowness only buys more of them; the count of rungs needed is then given to Ada as it stands.
**It can't show** anything for a flow, nor for energies stirred more unevenly than 4 to 1, which were harder before ([pace.md](pace.md)).
**My guess:** reaches at R = 8, can't tell at 32.
