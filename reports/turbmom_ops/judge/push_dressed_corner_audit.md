JUDGE REPORT  mode=AUDIT  item=`push/dressed-corner/page.md`  commit=b0028fba  (Wendelgard, 28 December 2026)

# VERDICT: UPHELD WITH LIMITS
Equations and numbers stand. The page's own lines give "no decision" for another reason than it says. The headline "closes .30" hides that the scrambled twins gain as much as the flow.
[K] own program, [T] theirs with my settings, [L] logs. Couplings and pair solver are the project's.

## (a) Equations: right
- Triangle, one half in the loss and push, index types and mirror are the judged page's. [K] Plain sums over all signed trios, without their storage tricks, on 11 frequencies, flow and twin 1: triangle and second turn agree to 1e-7, loss and push to 5e-16.
- The corner's own loss and push are inside the lines: 2e-15 [K].

## (b) Do the numbers count?
- **[decides] By the frozen text, part 2 doesn't count.** It needs (a), (b) *and* (c), "otherwise no decision (numbers)". (c) is missed: 2.3e-3 (S), 4.7e-3 (U) against 1e-3. The page gives d between .25 and .5 as the reason: right word, wrong reason.
- Part 1 misses its .002 line too; step .05 was added afterwards (owned). Strictly also "no decision".
- **As evidence, not by the lines, I trust them.** The left-over falls .035, .007, .002 as the range grows, while the stress moves .0023, then .0004.
- **Second hand, bare ring at full weight** [K]: own operator without a list of placings, own Newton, started at weight 1 from pairs:

| | step .2 | .1 | limit | theirs |
|---|---|---|---|---|
| S | .8711 | .8727 | **.8732** | .8724 |
| U | .7671 | .7681 | **.7684** | .7678 |

  It closes .06 and .13.
- **[limits]** U's widest range crashed (`c_U0_64_20`). The page doesn't say so; U rests on ranges 9.8 and 14.7.

## (c) Settled, but from where?
- **[limits] The page misstates the start.** The flows' solved corners began from the *withdrawn* answers (`jobs_c.py`; first log line .86848), not from the bare ring. All flow grids are one chain.
- I ran S on a coarse grid (range 7.4) from pairs with the corner's weight raised from 0, from 1.5 times and from .6 times the pairs' averages: **.86751, .86748, .86746** [T]. So the start isn't the worry on S. U and the twins have one start each. Other answers aren't excluded.

## (d) The twins
Change in size of stress, pairs to solved corners:

| | flow | twin 1 | twin 2 | twins' mean |
|---|---|---|---|---|
| S | -.020 | -.027 | -.017 | -.022 |
| U | -.026 | -.030 | -.018 | -.024 |

- **[decides the wording]** The flow gains no more than its twins. Flow minus mean twin is +.002 (S) and -.002 (U); exact, about -.018 and -.021. *What sets the flow apart from its twins isn't supplied, on these two draws.*
- Most of what pairs miss at size 4 the twins miss too, and that part is nearly gone by 192 waves. So ".3" can't be carried to wide boxes.
- Two draws can't fix a sign: they differ by .010.

## (e) Order by order
*Follows:* at size 4 solving the corner does more than the bare ring, the right way, and leaves about two thirds.
*Doesn't follow:* that the next order brings the rest, that the series settles, or that it can't. On S: bare first order +.010, bare solved -.005, corners solved -.020. "The rest needs crossed corners" isn't shown.

## (f) Choices
Missing: vertex uuu set to zero by hand although a cut frequency range makes it nonzero; U's small stirring; the starts in (c). The owned ones are open gaps: **no candidate**.

## (g) Words
**May be said**
- "At size 4 the bare ring has a settled answer at full weight; two hands agree within .001. It closes about a tenth of the pairs' miss."
- "With solved corners about .3 of the miss is closed on both flows, .33 to .49 on four twins. By the lines fixed before: no decision."

**May not be said**
- "The missing rings are a third found", anything on 192 waves, walls or rides, "the next order will do it", "the series fails".

**For the owner:** "The next full correction was solved on the small model flow: it goes the right way and removes about a third of the error, but it helps the scrambled comparison flows just as much, so it doesn't yet explain what is special about the real flow."

**Lab book corrections.** *Outcome:* "no decision, because the exchange line was missed; d also lies between the lines"; add "the twins gain as much as the flows". *What broke:* add "at size 4". *Taught:* strike "two to four times" for "about .020 and .026 against .005 and .011".
Page: name the real starts and the U crash; `c_S_32` and `c_U_32` in the main folder are withdrawn logs, unmarked.

## Not checked
The solved corner's stress by an own full solve, its widest grid, second starts for U and twins, exact draws, the made-up nets. `verify_logs.py` can't take .txt.
Nothing refused, repository unchanged. Programs and logs in `r6/`: `wring.py`, `wsolve.py`, `wcorner.py`, `starts.py`.
