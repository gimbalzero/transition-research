> **Contains scores. Not for anybody who builds or tests a rule.** Copied unchanged but for one count, marked in brackets. On "whose published figure doesn't add up": what was found, and no more, is in [Ulrike's reading](../judge/weak_shear_figure_reading.md).

# Second opinion on the four options (Leopold, 2026-12-25; paper, unjudged)
My view before reading Isolde: `own_view_first.md`, same folder. "Mine" = unchecked estimate. Contains scores: not for people building rules.

## A. Is "stuck" earned?
**Yes for this equation as a road to the 115 rows. No for averages with memory as a class.**

*Strongest case against:*
- Days of work, one-minute screen-grade checks, no form solved between walls.
- The weak-shear target is shaky: one simulation, whose published figure doesn't add up. Settled shear misses narrowly (0.41 against 0.44).

*Why I still say yes:* cost. At 5 to 25 days per solve, over 100 rows can't be scored. An older wall version gave a log-law slope constant of 1.43 to 1.93, against 0.4.

*Where I differ from Isolde:* her "38% spread in the slope" isn't an error of the equation. It has no adjustable strength, so it makes one definite prediction. The 38% shows how little the box test proves.

The small simulation on hold shouldn't delay the choice: even a memory wrong by a factor 2 wouldn't trigger its stop.

## B. Option 2: numbers from our own simulations
**It changes where the numbers come from, not whether the rule's form is right.** Published stress transport has good numbers and passes few rows. [count left out by the coordinator: it included rows that aren't to be quoted]

| Kind of number | Flow | Cost on 4 cores | Problem |
|---|---|---|---|
| Pressure coefficients in stress transport | uniform shear | 19 machine-hours per 3000 shear times (from measured speed). The pilot's own rule asked for 41,000: about 10 days | steady rotating states: one died out, others are spoiled by the box |
| Wall layer | small channel, low speed | 3 to 7 hours (mine) | no channel code; speed unmeasured; many such channels are rows |
| Log-law slope | channel at Re_τ 1000 | narrow box 11 days, full box 90 (mine) | too slow: our notes ask for about 5000 |
| The whole stress-to-shear relation, measured directly | channel at Re_τ 180 | about 11 days (mine), using a [published shortcut](https://arxiv.org/abs/2306.13625) that needs 13% of 144 runs | belongs to that one flow |

**Conflict with the rules?** Partly. A computed number that *is* the quantity in the rule is allowed (16 December). A coefficient set to match a simulated statistic is a fit, our own simulation included (18 December). The owner would have to rule:
1. that a coefficient read off term by term counts as computed, not matched;
2. that uniform shear is admissible although its [box width sets the turbulence's size](https://arxiv.org/abs/1601.01646), so "box shown converged" can't be met;
3. that simulations may start before the equation stands;
4. that no scored flow supplies a number.

**Reach.** *Possible in form:* plain channels, pipes, annuli, moving walls, injection, sink flow, jets and wakes. *Doubtful:* rotation and curvature (27 rows): our rotating simulation failed. *Not reached:* rough walls (13) and supersonic flow (7), which need other numbers.

**The test that could end it in a day, on paper.** Write down one rule and every number it needs, each marked "read directly" or "matched", with the error it brings to friction. *Stop if any number behind the log-law slope must be matched, or can't be had to about 1%.* I expect a stop. In the usual two-equation form the slope hangs on the difference between 1.92 and 1.44: an error of 0.02 in one moves friction about 3%.

**Isolde's version** (low-speed channels as they are) nearly looks up the answer.

## C. Option 4: the paper
| Claim | Judged | Missing |
|---|---|---|
| 1. 115 open rows with source-based limits; standard models and ours scored by one verified code; none is close to complete | yes, with limits | a human expert; 67 of 106 wall limits are our chosen floor; targets not set blind |
| 2. For a defined class of local rules, wake over jet spreading lies strictly between 1/4 and 1/2, so none meets both our limits | yes, with limits | a full literature check; so far "known parts, new combination" |
| 3. One linear pressure law with fixed numbers doesn't fit our uniform-shear flows together | yes, with limits | it is marginal: one of its two tests passes if errors are 10% larger; cause unknown |
| 4. All six models tested give too short an eddy just above the wall layer | yes, with limits | the data side is known; no link to friction shown |

The benchmark is the paper; claim 2 is the best exact result; the memory work is an appendix at most.

**Worth it?** Yes. It keeps its value whichever rule comes later. But no outside reader has seen it. **Publishing or contacting anyone needs the owner's yes.**

## D. A fifth option
**Exact demands as the smaller goal.** A checklist of what any rule must obey (wall behaviour, energy, rotation, the 1/4 to 1/2 result), for others to run on their models. Nothing is fitted; much of it is judged. It fits in the paper. Rigorous friction bounds don't help: they are 11 to 16 times off for flow between moving walls.

## E. Odds and recommendation
Isolde's odds use a different target per option, so they can't be compared. Mine (guesses) use one: *more than version 1r's 32 rows*.

| Option | Odds | Why |
|---|---|---|
| 1. Go on | 1 to 2% | a solve costs too much |
| 2. Our own numbers | 3 to 5% | better source, same form; the slope is out of reach |
| 3. Fit once | 40%; about 15% if only rows outside the fit count | by the judge's count, fitting plain flows alone gives 33, with nothing learnt; refit plans were stopped twice |
| 4. Write up | no new rows; 60 to 65% for a publishable paper | material exists; novelty is open |
| 5. Exact demands, inside 4 | 70% for a useful section | modest news |

All rows right: under 1% for every option.

**Recommendation: option 4, with the exact demands in it, and the one-day paper test of option 2 beside it.** Pause option 1 without declaring it dead. Take option 3 only if the owner openly gives up "nothing fitted".

## Not checked
Judges' reports read in part; no log replayed. Wall-flow costs assume our shear code's speed. Web sources read only in part.
