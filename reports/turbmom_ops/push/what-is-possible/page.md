# What do the exact laws allow? (Ada)
Lines: [lines.md](lines.md). Solver `allow`, controls `controls`, runs `truth`, brackets `nine_ends`; `nine.py` is that of `../free-swirls/programs/`.
**JUDGED (Tordis, [report](../../judge/push_what_is_possible_audit.md), whose wordings bind): UPHELD WITH LIMITS. Form dead, core parked; the first explanation was wrong.**

### What do the exact laws allow? A toy test (Ada, 29 December 2026)
**Question.** Among all lists of averages that obey the exact steady laws, with no square averaging negative, which carry the least and the most momentum? Do the two ends close in as larger groups are included, and on the true flow?
**Reasoning.** No closure, no memory, no number: laws <L phi> = 0 for every product phi of swirls up to a degree, moment matrix M(y) >= 0, least and greatest s = 1 - <a1>. Toy: nine waves of a sheared flow between walls, mean included, with molecular agitation that gives the fluid at rest energy theta a wave (`push/what-is-possible/`; lines pushed at 79375e12, before any program).
**Outcome.** Averages up to six (degree 6); the run's own s beside them:

| Re | theta | run | least, degree 2 / 4 / 6 | most, degree 2 / 4 / 6 |
|---|---|---|---|---|
| 100 | 1e-2 | .731 | -.137 / -.075 / .127 | .986 / .924 / .876 |
| 100 | 1e-3 | .532 | -.015 / -.007 / .045 | .851 / .794 / .760 |
| 100 | 1e-4 | .151 | -.002 / -.001 / .007* | .835 / .767 / .718* |
| 400 | 1e-2 | .849 | -.143 / -.106 / -.053 | 1.030 / .997 / .979 |
| 400 | 1e-3 | .811 | -.016 / -.011 / -.003 | .900 / .893 / .890 |
| 400 | 1e-4 | .790 | -.002 / -.001 / **-.0002** | .885 / .878 / .875 |

*\*Not counted: the solver left a residual of .5 there.*
**By the line written before: EMPTY;** every counted cell is below the line, and Re 400, theta 1e-4 alone suffices. *Judge:* the form (this bracket, fixed degree up to six) is dead as a road to the equation; the claim behind it is parked, not dead. The starred cell was left out by a residual rule that isn't in the lines; the written rule would count it, with the same verdict.
**Controls.** One stirred trio with losses 5, 1, 1: the draws lie inside at degrees 2, 4 and 6 and the ends close in on them from both sides (energy of the stirred leg: 0 to 6.00, 4.34 to 6.00, 4.86 to 5.53; draws 5.18 to 5.20). Degrees 8 and 10 broke the solver there and aren't used. Swirl on swirl off: the ends meet on the known answer. Every nine-wave run lies inside; two starts and two steps agree within about 1%.
**Label.** SCREEN. JUDGED: upheld with limits (`judge/push_what_is_possible_audit.md`, whose wordings bind).
**What broke.** The laws up to degree six allow lists with almost no swirls. These aren't a flow that lasts: at Re 400, theta 1e-4 smooth flow is gone within about two viscous times (judge). *The first explanation here, "smooth flow stands by itself and is rarely kicked out", was wrong for this cell.* The top end is 11% above the run at Re 400, but the mean flow it leaves is 40% too low, and at Re 100 it is 20% to nearly 400% too high.
**Cost.** 100 waves, averages up to four: 4.6 million, about 84,000 once symmetry along the wall is used, not plainly out of reach; up to six: 21 million with symmetry. A resolved wall flow (5780 waves) needs 7e10 already at four: out of reach (judge's counts).
**Free choices.** Besides those in the lines: s as the only quantity; the residual rule. Nothing forces the 20% or the "twice".
**Slips.** At first the only law of top degree was the energy's; control 1 showed it, and all combinations whose law stays within the degree were added before any nine-wave bracket. This entry first quoted the trio's ranges from before that repair; corrected against the log.
**What it taught.** Up to degree six, in this toy, exact steady laws don't pin the turbulence down. Not earned: "exact steady laws alone can't give the equation". And test the explanation of a failure too, by one run, before writing it down.
