# Lines: do the equations fix the ruler? (Oddny, 29 December 2026)
**Pushed before the run.** The ladder expands p about a Gaussian with one energy Theta for all waves. Until now Theta was a dial: "above half the largest F". Nothing forced it, and at finite rung it moves the answer ([pace.md](pace.md); `push/even-ladder/`).

**On paper (HINT).** Which Theta is allowed is decided by the *tail* of p, the rare strong motions. At total energy E exchange runs at a rate c sqrt(E), loss and stirring at rates that don't grow with E. So the stronger a motion, the more completely exchange has shared it out before loss acts, **however small c is.** Averaging loss and stirring over the shell of energy E gives, for large E,

    p -> function of E alone,  falling as exp(-E/(2 theta*)),   theta* = sum(nu F)/sum(nu),

*if* exchange alone reaches the whole shell (shown for this set of couplings; false for one trio). Two things follow:
1. **A tail no longer remembers F.** The bound "Theta above half the largest F" isn't needed; Theta above theta*/2 should do.
2. **One value is singled out: Theta = theta*.** Then p/q goes to a constant times slower factors at large E instead of growing or dying exponentially, and at strong exchange p = q outright. theta* is made of losses and stirring only.

*What could be wrong:* the averaging may fail along directions where exchange stands still (a single wave alone doesn't exchange), and those directions carry the largest F. That would spoil 1. *Known to be against it:* the judged remark that one theta for a whole net lets waves that never meet know of each other. That stands for nets that aren't linked.

**Test.** Theta = theta* and nothing else changed: D, P, W on nets A, B, C at R = 2, 8, 32, 128, M to 14, truths as before. Beside it, always: the two old rulers, the bare guess "all equal theta*", and every method in every table.

| At Theta = theta* | Verdict |
|---|---|
| for one and the same method M5 <= 8 at R = 8, 32 and 128 in A, B **and** C | **works at strong exchange:** a judge, then more waves at strong exchange with coupling per trio held |
| for every method some cell at R >= 8 has no M5 up to 14 | **stops:** the ruler isn't what was missing |
| else | can't tell |

*Rows can apply together with the next two, and each is reported:*
- **Tail argument wrong:** P's distance from q keeps rising with no sign of levelling (last step from M = 12 to 14 more than a tenth of the step from 2 to 4) in any cell with R >= 8.
- **Nothing gained:** the method isn't at least twice as near as "all equal" at M = 14 in some cell with R >= 8. A pass that only repeats theta* is no pass.

R = 2 is shown but decides nothing (the tail may begin too far out there). M5 is as before: worst energy within 5% at M and M + 1, *and* at every higher M that was run (the judge found the old wording unsafe).
**My guess:** works in A, not in B and C, where one wave holds nearly all the stirring.
**Free choices.** Nets, R, M, the 5%, the tenth. None changed after a number.
