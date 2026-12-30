# The map: which trios' exchange and fading does the stress feel? (Thordis, 30 December 2026)
**AUDITED (Hallgunna, `judge/v7_stress_map_audit.md`): upheld with limits; its wording binds.** *Usable:* "In two closures, decaying box swirls, first order in weak sudden shear, t=1.6: one factor 1+-.1 on the exchange at equal times of a class of trios moves sigma by .65/.66 (ratio 1-2), .33 (2-4), about .013 (4-10) and .000 (above 10, too little exchange to say) of what the same factor on all trios does. No class holding at least .2 of the exchange moves sigma by .05 of the total or less. Most of the response of sigma goes with a like change in the swirl energy (.75 to .84 of it), so this is not a map of the shear stress apart from the decay. Screen-grade."
**Corrections (30 December):** (1) *Main:* for sigma per swirl energy, B's total at 1.6 is only -.108 (Kaneda) and -.143 (pairs); class 1-2 carries 1.12 and .94 of it, class 2-4 -.15 and +.04. (2) Values for class 4 to 10 aren't converged: check (f) allows more than its whole share. (3) Ratio above 4 holds 4.0 to 6.7% of the exchange on the base set, up to 7.7% on the net set. W moves up to .019 between sets. (4) Pairs' A for 4 to 10 has the opposite sign at 1.6 only. (5) F gives no word either; 15.2 had asked for F's words. (6) "98% within ratio 4" holds for B, A and Kaneda's F; pairs' F is 95%.

**Screen-grade, one hand.** Plan gated (`judge/v7_stress_map_gate.md`, C1 to C6). Two closures, decaying round swirls, weak sudden shear, no walls. `map.py.txt --run`, output `map.log.txt`, saved runs `map_runs.log.txt`; 272 runs, 4.35 core hours.

**Checks a to f: all pass** (a 8/8, b 16/16, c 264/264, d 264/264, e 24/24, f 72/72). From the base set to the range, step and net sets no share moves by more than .010 (line .02), no s by more than .003.

## The word
**None.** No class "doesn't matter" (C4), in either closure, at any set, with either W. Class above 10: too little exchange to say. "Nothing can be dropped" isn't scored: recorded as failed on values seen before the text (C1).

## s = d ln sigma / d ln(1+e), base set; in brackets s over that operation's total
| class (longest/shortest) | 1-2 | 2-4 | 4-10 | >10 | all at once |
|---|---|---|---|---|---|
| **t = 1.6** | | | | | |
| Kaneda, W uv / energy | .472 / .484 | .461 / .467 | .066 / .049 | .001 / .000 | |
| Kaneda, **B** | -.4277 (.65) | -.2188 (.33) | -.0094 (.014) | -.0001 (.000) | -.6559 |
| Kaneda, F | +.1365 (.65) | +.0688 (.33) | +.0036 (.017) | .0000 (.000) | +.2095 |
| Kaneda, A | -.2917 (.65) | -.1501 (.34) | -.0059 (.013) | -.0001 (.000) | -.4477 |
| pairs, W uv / energy | .490 / .508 | .456 / .452 | .054 / .040 | .001 / .000 | |
| pairs, **B** | -.3836 (.66) | -.1890 (.33) | -.0082 (.014) | .0000 (.000) | -.5807 |
| pairs, F | +.1092 (.52) | +.0884 (.42) | +.0105 (.050) | +.0002 (.001) | +.2090 |
| pairs, A | -.2747 (.74) | -.1007 (.27) | +.0023 (-.006) | +.0001 (-.000) | -.3732 |
| **t = .8** (decides nothing; no words for F) | | | | | |
| Kaneda, W uv / energy | .469 / .504 | .483 / .458 | .048 / .038 | .000 / .000 | |
| Kaneda, B | -.1786 (.75) | -.0575 (.24) | -.0018 (.008) | .0000 (.000) | -.2380 |
| Kaneda, F | +.0282 (.68) | +.0127 (.31) | +.0004 (.010) | .0000 (.001) | +.0413 |
| Kaneda, A | -.1505 (.77) | -.0449 (.23) | -.0013 (.007) | .0000 (.000) | -.1968 |
| pairs, W uv / energy | .480 / .521 | .475 / .445 | .045 / .034 | .000 / .000 | |
| pairs, B | -.1751 (.73) | -.0632 (.26) | -.0025 (.010) | .0000 (.000) | -.2408 |
| pairs, F | +.0276 (.53) | +.0220 (.43) | +.0020 (.039) | .0000 (.001) | +.0517 |
| pairs, A | -.1475 (.78) | -.0412 (.22) | -.0005 (.003) | .0000 (-.000) | -.1892 |

B + F - A, any class, set, time: at most .0005. Sum of |s_c| equals the total's size except where signs differ (pairs A at 1.6: .379 against .373).

## Beside it, as numbers only
- B raises nothing: more exchange of any class at equal times lowers sigma. F has the other sign: stronger fading raises it.
- B's shares are alike in the two closures (.65/.66, .33, .014). F's and A's are not: pairs put more of F on classes 2-4 and 4-10, and pairs' A for class 4-10 has the opposite sign to its total.
- B's share against uv W at 1.6: class 1-2 above its share of exchange, 2-4 and 4-10 below. No line about this survives C1; none is scored.

## What it doesn't say
That nothing, or something, can be dropped from the first line. That a memory rule may be wrong anywhere. Anything on far partners (ratio above 4 holds 5 to 7% of the exchange here), strong shear, walls, a stirred or settled flow, or which closure is right. s_B and s_F in the pair closure are derivatives of equations whose two-time averages are then impossible (C5), not the answer of any possible flow. One factor per class is one kind of error; errors of either sign inside a class can cancel. Kaneda's form has up to 11% too little energy left in this flow (it loses at most 4.9% too much; corrected after the audit).

## Lab book entry
### Does the stress feel some classes of trios much less than their share of exchange? (Thordis, 30 December 2026)
**Question.** In weak sudden shear on decaying swirls, does sigma hang on a class of trios that can be named (by longest over shortest wave)?
**Reasoning.** Multiply a class's exchange at equal times (B), its fading (F) or both (A) by 1+e; only A with all classes has an exact sum, sigma_lam(t; U0) = sigma_1(t; lam U0)/lam; B + F = A at first order.
**Outcome.** No class of those holding a fifth of the exchange is felt by less than .05 of the whole (two closures, four grids). No word. The first word was already decided by values read before the line was frozen.
**Label.** SCREEN; gated plan, result not audited.
**What broke.** Nothing in a theory; the claim "a class can be named" got no support in this flow.
**What it taught.** (1) This decaying flow (one start, one viscosity) has 93% of its exchange within a ratio of 4: it can't ask about far partners, which needs a wide range of sizes. (2) Check a line against values already seen before freezing it. (3) B and F one at a time give impossible two-time averages in the pair closure.
