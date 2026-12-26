# Brief for the idea team "large motions exact" (Imogen, 2026-12-26)

Facts and the question only; the lead grows nothing. Labels as in the [theory book](../../theory_book/README.md).

## The question
Follow the largest motions exactly and treat the rest by averages. Published relatives drop or replace what the small swirls do to each other, and their wall slope constant comes out near 0.71 to 0.77 instead of about 0.4.
1. **Which dropped piece makes that error?** An argument from the equations and from published runs, with what would refute it.
2. **Can the piece be put back from the equations,** with no number and no border whose place changes the answer?
3. A swirl at height y is large for its smaller neighbours and small for its larger ones, so a fixed border is wrong in principle. **Is there a form in which every size plays both parts, the same at every height?** Write it down completely, or name the step that stops it.
4. **What does it cost?** Counted, with the growth in Re_tau.
"It closes here, for this reason" is a full result.

## Known
| Fact | Where |
|---|---|
| Restricted model, nothing added: 0.71 at Re_tau 350, 0.77 at 950. One wave kept: 0.53. Hand-picked waves: 0.41, a fit | `prior_art_reports/round_4_real_motion_before.md` |
| Generalised quasilinear, moving the cut: friction error in one series -20, +10, +15, +7%, in the other -15, -3, -2, 0%. Not monotonic in the first. Both use a subgrid constant; no slope constant quoted | same |
| Every conservation law allows N = 0 and any multiple of N, so none gives the size of the missing piece | `ideas/round_4/test/severin.md` (c), TESTED |
| Swirl-on-swirl multiplied by c gives slope kappa/c. Slow carrying fixes c = 1 | theory book, sections 2 and 3, JUDGED |
| Carried motions that stand for unequal numbers of real ones: kick and loss can't both be right at second order through the same trio | severin.md (b), TESTED |
| Strangers instead of true partners: long carriers scramble small swirls at a rate that doesn't fall with size | severin.md, R1, TESTED |
| Averages played back as noise need a named payer, because the parent answers the kick | severin.md, TB, TESTED |
| For swirls of like size, rings oppose a trio's own losses and exceed them, at a Gaussian start | `judge/round_4_rings_derivation.md`, JUDGED |
| Anything that follows unsteady motion over the whole depth costs about Re_tau² or more. The line at that growth is 0.01 core hours at 180 | severin.md (a), (d) |

## What binds
- `ideas/round_4/marks.md` in full. **Mark 3.3 is the real test:** every choice moved by 1.5 must leave the slope alone (at most 0.019). A border is a choice.
- A number is exact, comes out of the solution, or is a listed choice. None comes from an experiment or a simulation, ours included.
- Theory book section 3: closed roads. Reopen one only by breaking its condition.
- Faults to avoid: severin.md, end of (d).
- No scored or closed file (push page, rule 5). No benchmark flow solved. No simulation: whoever needs one writes what it would decide. Algebra, random fields and small matrices of a few minutes are fine.
- [Calliope's](../switch-off/) team is to measure which class of interaction shapes the mean flow. A prediction made here before that is worth more than an explanation after it.

## Hand-over
Files go to an own scratch directory; the lead stores them unchanged. A card has at most 130 lines, shows its equations, and lists every number and every form tried.

## Corrections (05:10 UTC, before any card; found by Oriane)
1. "0.71 to 0.77" belongs to the restricted model only. The cut-moving series give friction, no slope constant, and carry a subgrid constant.
2. 0.53 with one wave isn't on the page cited above. It is in `prior_art_reports/forced_linear_response_I10.md`: Farrell et al. 2016, the same flow in which all waves give 0.77 (Re_tau 970 and 882, full simulation 940). So the two may be compared, and line L7 (B) of [lines.md](lines.md) binds.
3. "A fixed border is wrong in principle" is too strong. An exact split with its exact stand-in is right at any border. The demand is that the answer doesn't depend on where it lies.
