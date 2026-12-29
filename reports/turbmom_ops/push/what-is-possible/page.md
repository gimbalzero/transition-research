# What do the exact laws allow? (Ada)
Lines: [lines.md](lines.md). Solver `allow`, controls `controls`, runs `truth`, brackets `nine_ends`; `nine.py` is that of `../free-swirls/programs/`.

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
**By the line written before: EMPTY,** on Re 400, theta 1e-4 alone (least end below 20% of the run's s). The idea is dropped as a way to an equation, subject to the judge.
**Controls.** One stirred trio with losses 5, 1, 1: the draws lie inside at degrees 2, 4 and 6 and the ends close in on them from both sides (energy of the stirred leg: 0 to 6.00, 4.34 to 6.00, 4.86 to 5.53; draws 5.18 to 5.20). Degrees 8 and 10 broke the solver there and aren't used. Swirl on swirl off: the ends meet on the known answer. Every nine-wave run lies inside; two starts and two steps agree within about 1%.
**Label.** SCREEN, one hand, unjudged.
**What broke.** Smooth flow stands by itself. The laws up to degree six can't tell that weak agitation always kicks it out in the end, so "almost smooth" stays allowed. The top end is 11% above the run at Re 400 and hardly moves with the degree.
**Cost.** All averages up to four for 100 waves: 4.6 million, with a matrix of side 5151; up to six: 1.7 thousand million. A wall flow is out of reach by this road, whatever the verdict.
**Slips.** At first the only law of top degree was the energy's; control 1 showed it, and all combinations whose law stays within the degree were added before any nine-wave bracket. This entry first quoted the trio's ranges from before that repair; corrected against the log.
**What it taught.** Ask of any principle: does it know that smooth flow is not what lasts? Exact steady laws alone don't, at any size we can afford.
