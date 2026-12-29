JUDGE REPORT  mode=GATE  item=`push/test-kit/`  commits=4167b176 [1], 03d87ea7 [2]  (Eadburga, 29 December 2026)

# VERDICT: CLEARED WITH CONDITIONS
Once (g) is met, a fail at some checks may stop an *equation as plugged in*, never an idea. A pass is worth little: a form I spoilt on purpose got through checks 1 to 5 on the kit's own nets unfailed.
[K] own runs, [L] their logs.

## (a) Can it fail a sound form? YES, in five places
1. **[decides] The kit's own helper gives a false fail [2].** `door.settle_given_R` (recommended in `howto.md`) drops averages that neither L nor Q links but the exchange makes. Rival 10, wave net, 1a: off by 7e-6 with its own solver, **39%** through the helper [K].
2. **[decides] The table moves the energy line [2].** The design keeps it at -.001, but in `table_low` an energy below -1e-12 of the largest returns -9. An idle swirl at -1e-11, nothing else wrong, fails [K]; 8 or 9 of 40 settled nets have idle swirls. R6 asks for non-negative energies, not a possible table; a form that withholds its foursomes escapes.
3. **[limits] "No answer" is a fail** at 1, 3 and, with a ride, 6.
4. **[limits] 1b reads more than the first correction.** My spoilt form, right through c³, "fails" by 2.7% on the second set, from later terms.
5. **[limits] 3a's margin is thinner than stated.** On net 2, loss 125, the stored "exact" energy is 1.9% above finer draws, with .7% quoted; forms good there reach 3.8% [K].

**Few swirls or many:** 1b's demand is exact, but pairs, off by 12 to 26% there, come within a few per cent in some model flows. A fail means "misses the neighbours' push", not "useless in a flow". Couplings in 3b and 3c don't keep energy, against the door's definition.

| May stop the equation | May only warn |
|---|---|
| negative energy at 1z or 2; 1a; 1b; 3b, 3c off by > 1% (unless the form rests on energy balance); 4a (form without random numbers); 5 | table; "no answer", until someone else's solver agrees; 3a's 5%; **4b; 6** |

## (b) Can a wrong form pass? YES
- **Form C** [1]: 1a and 1b pass where it is defined. Check 2 stops it: 9 and 13 of 100 marched nets on two sets. 3a does too. The trio with losses 5, 1, 1 was in no net of [1]; 1z now holds just that case.
- **My form, not in the proof:** rival 10 with a limiter, and hand-over cut by a made-up factor at strong exchange. Without friction, swirls never exchange energy.

| Check | first set | second set |
|---|---|---|
| 1 | pass | fail (1b); with half the factor, "can't tell" |
| 2, march; settled | 100 of 100; pass | 100 of 100; pass |
| 3a | pass | pass |
| 4a; 4b | pass; **"can't tell"** (10% off) | not run |
| 5 | pass | pass |

  Without friction its energies miss by 40% of the mean (median). **[decides] No check asks for closeness at strong exchange.**
- **[limits]** "Settled: pass" was printed with 29 of 40 nets unanswered (my form, first solver); form Q's with 20 [L].

## (c) The proof: HOLDS
Checks 1 and 2 replayed with an empty store and a second offset: exact passes; form B fails at 1b (6.7 and 10.9%), rival 10 at 2 (first net both times). At [2] also form C at 1z, the hand form at 3c [K]. Limits:
- *Offset* doesn't change 1z, 3b, 3c, 4a, 4b or 6.
- At the wave and lopsided nets, 4b, and 6 without ride, exact is compared with itself.

## (d) Rival 10 at 4b: BOTH A REAL FAULT AND A POOR CHECK
- *Real, not the plug:* without exchange between swirls, exact .50 (a plain integral), rival 10 .74; with side waves to four steps .25 and .69 [K].
- *The cut decides the figure:* the exact ratio is 1.09 ± .03 with side waves at one step, **.57** at two, **.50** at three [K]. Don't cite "19% off".

## (e) Lines, order, tuning
- Design 00:05:50, first logged run 00:11. Additions 5f80eff2 at 02:00:26; first logged run 02:01. **The order holds by git and log.**
- **Table slip: accepted as a slip.** It was nought over nought, a swirl at rest; -.001 didn't move. But the 1e-12 cut and the -9 rule aren't in the design (a2).
- **[limits]** Misses are printed in digits: halving my factor turned a fail into "can't tell". "Pairs" beside each miss invites ranking by nearness (rule 6).

## (f) Times, and check 6
- Checks 1 and 2: 1 to 5 minutes; check 4: 9 to 12.
- **[decides] Check 6 may not be used yet.** The exact answer gets "can't tell"; the proof's section is empty; of six pieces a set the store holds one or two. U .00005 borrows the unstirred flow's base stress; its four ride draws lie .5 to 1.3% above, against a 1% line. The exact answer must pass first.

## (g) Conditions
1. Mend the helper; rerun what used it.
2. Energy line back at -.001 beside the table.
3. The right-hand column of (a) only warns, check 6 even later.
4. No "pass" with unanswered nets.
5. A fail counts once someone other than the author has rerun it (rule 6), 1b also at smaller exchange.

**"Failed the kit" may say:** "this equation, as programmed, breaks [named demand] on small made-up nets." Not: the idea is dead.
**"Passed the kit" may say:** "no line was crossed", with every "can't tell" listed. Not: right, close, better than another.

**For the owner:** "Once mended, the kit quickly catches equations that break basic rules. Passing says little: a deliberately wrong equation got through, so judges and the sealed exam stay."

## Not checked
Replays of pairs at 1 to 4, form Q, rival 7; check 6 by own draws. One command was refused (too broad a stop command) and dropped. `verify_logs.py` can't take .txt.
