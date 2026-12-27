JUDGE REPORT  mode=GATE  item=push/truth-library/plan.md  commit=36f674647cc848efabe08a8e994ced3f00cef5d6
VERDICT: FROZEN WITH CONDITIONS (four, below).
**Runs A, B, C, D may start now as written:** no condition changes their equations, grids, seeds or times. No average may be read, and no run
used by a team, before conditions 1 to 4 are pushed. Run E waits for condition 3 as well.
Reason: the program holds up under every check I could make. The error bars are likely too short, and the marks don't say how they are computed or what a miss leads to.

## Conditions (exact wording)
**C1. Replace "Intervals 95%, from blocks of 5 time units, both walls averaged first." by:**
"Intervals 95% (Student t), both walls averaged first, from blocks of 5, 10 and 20 time units, using only lengths that give at least four blocks; the widest counts, for every
quantity and for the drift test. Where only blocks of 5 fit, the interval is doubled. Every difference in M3 and M4 is printed with its joint interval."
**C2. Add under the table of marks:**
"The script that computes M1 to M6 is committed before any average is read. M6 holds for A and B; if either fails it, both are extended once by 100. For M4 (not M3), rms values are about
the average over plane and time: the variance in time of the momentary plane means of U and W is added to uu and ww. If M1, M2 or M4 fails, no team uses any run until the
cause is found, repaired and judged. If M3 fails or is undecided, A is called 'not converged' unless the finer run agrees with A within 2% with its whole joint interval inside 2%.
A miss on M5 or M6 is printed beside every use."
**C3. Add to section 2:**
"Order: D, A, B, C, then the extension and the finer run if the marks call for them, then E. E starts only if it can end by 27 December, 07:00 UTC, and only after its start (A repeated twice each way
plus noise) is a committed program with a check that, before the noise, it has A's profiles to round-off. Each run's bulk number goes through the row guard before it is printed or committed;
if the guard doesn't say clear, neither friction nor bulk speed of that run is printed. Of the published data only file CH12__PG.WL7 is opened, and only percentage differences from it are printed or committed."
**C4. Replace "It never sets a number, chooses a form or adjusts one (push page, rule 3)." here, and the matching sentence in howto.md, by:**
"Allowed use: an idea's equation, with all its numbers, and the line it must meet are committed first; then it is compared, once, and the answer is 'misses here' or 'not shown wrong here'.
These data never set, start, bound or adjust a number, never pick or rank rival forms, and never count as support; being the only one of several not shown wrong is no reason to choose it. An idea changed
after a comparison is a new idea, says that it has seen these data, and can't use them as a test again. Data put into an equation in place of something it should predict are a diagnosis: labelled so, and no part of the rule."

## Findings
1. **Error bars too short** (decides, C1). At a fixed push the bulk speed drifts back slowly. My estimate from the wall stress growing as bulk speed^1.75: [a published value over 1.75; both numbers taken out by the coordinator, 27 December 2026] time units. Blocks of 5
   are then about 0.7 correlated and give error bars about half the true size (factor 2.05; blocks of 20: 1.28). M6 could say "settled" when it isn't. The discarded 10 units leave about a third of a starting
   offset; the drift test is there for that.
2. **Marks open to two readings** (decides, C2). No committed script computes them. M6 names no run. Only M3 says what a failure leads to; for M1, M2, M4 and M5 nothing is said. "Undecided" has no consequence.
3. **Different fluctuations are compared in M4** (limits, C2). `chdns_stats.py` (`Reader.avg`) takes fluctuations about the momentary plane mean; averages over plane and time are the usual definition,
   and I take the source to use it. Near the middle the gap may approach the 2% mark (rough estimate).
4. **Run E can't be started as described** (decides for E only, C3). `Channel.load` copies wave by index, so a longer box gets A stretched, not repeated; the driver adds no noise to a loaded state.
5. **The replaced energy line: earned, not a loosened line, but for the program only.** The old line would still fail: 1.7e-4 against 1e-4 at step 0.001. A faulty term would leave an error that stays when the step
   shrinks. This one falls 1.3e-3, 1.7e-4, 2.1e-5 (order 2.9, 3.0) as a third-order scheme should, and swirls on swirls do no work to 1e-12. It says nothing of the
   production step: the 0.08% quoted there is in no committed log. M2, with its 1% line, tests that step and must not be waived. The change was declared; the first line itself is known from the plan's words only.
6. **The missing budget term: a proper repair.** The production by the momentary cross-stream mean is in `budgets()`, follows from the equations, and all four budgets close below 1%.
7. **Exact enough:** yes. No model or fitted term in the program; pressure removed by projection; products fully integrated. I reran the checks: output identical to the log (19 s). The four unit
   tests pass, resume bit for bit among them (tested within one process, not through the driver). That is a verified program, not yet a converged flow: M1 to M4 decide that.
8. **Resolution and boxes** (limits). A's spacing (15.0, 7.5) is close to the source's (18.4, 7.4); B is coarse, as declared. The finer run's 20 units are about two of the slow times in finding 1, so
   it may well end undecided. C and D have no second resolution of their own: "converged" may be said of A only.
9. **Comparison data:** the file's header confirms "about 2061 delta/u_tau" and Re_tau near 150; it states no uncertainty. The plan rightly calls 2% a convergence line, not a spread. Its terms led this
   project to print only ratios and percentages; the plan didn't say so (C3).
10. **Rows** (limits, C3). Guard rerun with 150 and [published value]: clear afterwards, nearest row [distance taken out, same reason] off. Before the solve, without an expected range, it says "can't tell yet", not "clear" as the plan has it. A small box may have
    another bulk number, hence the check per run. No sealed run is touched. **Friction and bulk speed may be printed at this speed**, once the guard says clear for that run.
11. **Use** (decides, C4). "Chooses a form" leaves two doors open: picking the last idea standing, and feeding measured pair averages into a closure and keeping what works.
12. **Time** (limits). A to D 6.7 h; extension of A and B 4.3 h; finer run about 4 h; E 6.7 h: about 22 h one after the other, with some 27 h left. It fits only in a fixed order with E last; the plan gives none.
13. **Files** (minor). One line per snapshot makes the profiles about 8 MB for C and 10 MB for D before compression, over the plan's own 5 MB line. Split them; don't thin them.

WHAT THE RESULT MAY CLAIM: after M1 to M4 pass, averages of A at Re_tau 150 with these error bars, and that a stated idea misses them.
WHAT IT MAY NOT CLAIM: a logarithmic slope; anything about motions longer than the box, other speeds or other flows; support for an idea; D or C as a full channel (D: near the wall at best);
   that three-way agreement of A, B and the source measures the true uncertainty.
NOT CHECKED: `verify_logs.py` itself (I ran the script and compared outputs); costs per step and the 0.08% trial; the two papers cited from memory; line by line reading of `_chdns.cpp`; the source's own definition of
   its fluctuations; other teams' plans that use this channel; disk space. No production step was run.

(Coordinator, 12-26: one published value at Re_tau 150 taken out where it says [published value], since its source reserves its rights. Nothing else is changed.)
