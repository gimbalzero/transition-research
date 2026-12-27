# Addendum to the gate of reading A (Gundula, 27 December 2026)
Read: page.md, programs and logs at 4dfc67b7; `settle_I_1.log` at 668d9b4d. No exact draw in shear exists. **Seen before this ruling:** C8's miss (M .019) and the closures' settling at d = 1. These are amendments, not readings of the old text, unless I say so.

**RULING: the run may go on, amended as below. "Stop" and "go on" can both be reached again. It is worth making as a test that can kill, no more.**

**1. C8: the miss stands, a second set is allowed once.** The line was mine and badly set: with 4000 pairs the half width is .019 to .029 even if the true M is 0 or .02 (`add/c8.log`). With 16000 it is .006 to .016.
- Record: "C8, first set: missed by noise (.023 against .02), M .019."
- C8 only: **16000 fresh pairs, never pooled** with the first set, never used for a reading. Seeds **901** (S = 0) and **902** (S tau0 = 4) for start I, **911 and 912** for start II. At S tau0 = 4 there is no 4000 set first. Lines unchanged.
- **A second miss of either line ends reading A for that start, and with it the whole answer.** No third set, no exact draw past .125 tau0 for that start. Words: "Programs not shown to agree at short age."

*Noise at the reading ages, frozen draws* (exact draws at S = 0, start I, no closure; `add/n1.log`, `n2.log`; d = 2 from 100 pairs only): half width .010 to .019 over all waves, .027 to .051 over k1 = 0 waves alone, which may rule late in shear. That is a fair chance against .06, **but only if the label change isn't added** (.036 to .069 at 1.5 tau0). Noise in shear is unknown.

**2. "My readings"**
1. **Wrong.** Exact words: "'Misses' needs only the candidate settled. 'Follows' needs candidate, memory off with and without cap, and trivial settled; if a rival isn't, the word is 'averages near, memory not tested'."
2. **Right as C7 is written, and it stays.** With the label change inside the ends it would leave most late cells undecided. Ruling 4 takes that change out; what remains is about .001 plus the half step.
3. Right. "Settled" now means ages only.
4. Right, with "settled" as in 3.
5. Right.
6. Right. For start II, C8 is made at S = 0 too, not only at S tau0 = 4.

**3. Equations as programmed: they meet C3 and C4.** By reading: h, S, Z and X drop a trio with a leg outside; the exact products are cut to the same labels without aliasing; the seven forms and the trivial one are as in C4. The logs back it (direct sum 4e-16, linear motion 5e-12 or better). I replayed one of seven lines of the second code (candidate + cap): same figures. *One gap [decides "follows"]:* memory off without cap is "broken" at S tau0 = 4 from 1 tau0 on. Beating a broken rival shows nothing. **C9, added:** "Where memory off without cap is broken, 'follows' needs memory off **with** cap to be worse by at least .05." This makes "follows" harder.

**4. C10 and labels.** With the runner's reading 1 "stop" can't be reached. With mine only the cells at 1 tau0 could count at start I, and all would have to miss: hardly a test. **So C5 is amended, before any draw in shear:**
- *Reason, which uses no closure's distance from another:* C3 puts closures and exact equations on the same cut waves. M is then a fair comparison on any net, and the label change of Y is no error of M. I took that line over from the plan, where the two had different edges. It measures how far the cut flow is from an uncut one, which limits the claim, not the test.
- **C5, new:** "Settled: ages 48 against 72 change Y by <= .03. The label change is printed, moves no end and bars no cell."
- **Instead, labels are tested on M itself.** The exact draws are repeated on the lower net (labels 3 at d = 1, 6 at d = 2) for S tau0 = 2 and 4, same numbers of pairs, seeds **111, 112, 211, 212**, and the candidate's M is read there with its closure on that net at 48 ages.
- **C10, added:** "A miss counts only if the upper 95% end of M(lower net) - M(wider net) is <= .10, else it is 'the cut's'. A 'follows' counts only if the upper end of M(wider net) - M(lower net) is <= .10. A miss that is 'the cut's' or 'the net's' also blocks 'go on'."
- All else in C10 stays: eight cells, four counted misses in both starts and both shears, .10 between densities.

**5. Worth it? Yes, with a stop before the cost.** When all closures at d = 2 are done and **before any exact draw in shear**, count the cells that are settled by ages. If they can't give four in both starts and both shears, don't run. *Both answers can be reached in principle;* "go on" is unlikely, since it needs at least two cells at S tau0 = 4 to beat memory off with cap.

**Claims, added to every outcome:** "for the equations cut to these waves, with none entering". Where the label change of Y is above .03, add: "the cut flow isn't settled there, so this isn't a statement on an uncut flow." The stop sentence then reads "... misses the exact exchange **of the same cut equations** by half or more ...".

**Before the next exact draw:** page.md, `read.py` and `draws.py` changed accordingly, hashes pushed. `read.py` now gates on labels, adds the label change to the ends and compares with the broken rival.

**Not checked:** noise in shear; settling at d = 2 and for start II; the changed programs; `joined.c` line by line; six of the second code's seven lines. I ran no closure on the plan's cells and no exact flow in shear. Nothing refused this time.
