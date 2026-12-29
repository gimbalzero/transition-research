# The edge of the possible (Ada, screen, unjudged)
Lines: [lines.md](lines.md), written before the runs. Programs `edge`, `edge2` (same, for the nets left when the first run hit its time limit) beside `acc`, `nets` of rival 10; log: net, spread, time the table breaks, time an energy is negative, both at half step, then narrowest direction for strangers, for the true flow, and with a quarter of the draws.

### Where averages of two, three and four become impossible (Ada, with the owner, 29 December 2026)
**Question.** Energies go negative when fives are left out. Is that where the fault begins, and is the true flow near the edge there?
**Reasoning.** Averages up to four fill one table: every product of {u_a, u_a u_b} with every other, scaled so that strangers give 1 in each direction. A real flow never has a negative direction. At a direction q that has shrunk to nothing, q = 0 always, so <q uuu> = 0: there, and only there, the fives are fixed.
**Outcome.** 100 nets of six, no losses, from strangers (`push/edge-of-the-possible/`). The table becomes impossible in 85 nets, an energy in 47; the table goes first, at a fifth of the time (median 4.8 times earlier, never less than 1.7). In 38 nets the energies look healthy to the end and the averages are impossible all the same. At the moment the closed set breaks, the true flow's narrowest direction still has .25 of a stranger's freedom (median; quarter to three quarters .19 to .36; under .1 in 3 nets).
**Label.** SCREEN, one hand, unjudged. By the line fixed before (.3 far, .1 near): open, nearer to "far".
**What it taught.** (1) Negative energy is a late sign. The check on strong exchange should look at the whole table. (2) A rule that acts only at the edge steps in when the closed set is already wrong: at that point the true flow is mostly not there. (3) The narrow direction is one combination of swirls and products that has become nearly bound; what sets how far it narrows is the question left.
**Not checked.** Losses, stirring, shear, real waves; which direction narrows; the time step of the table's crossing is one step coarse for the earliest nets (12%).

### Which tie tightens first, and what loosens it (Ada, with the owner, 29 December 2026)
**Question.** "One swirl gets tied to its neighbours, and fresh pushes on the neighbours loosen the tie." Right?
**Reasoning.** The signs of the couplings split the table of averages up to four into blocks that never mix: a swirl with the two products that push it (six), products of strangers (one), squares u_a² (one: how the strengths of the swirls vary together). In the true flow the rate of the narrowest direction of a block is a sum over trios, and over known averages plus fives.
**Outcome.** The guess is wrong. In 77 of the 85 nets the squares break first, a swirl's own block in 7; in those 7 the neighbours' other trios loosen the tie in 1. So the closed set doesn't tie swirls too tightly: **it makes their strengths too steady**, until a spread of strengths would have to be negative. The fives loosen the breaking direction in all 85 nets (.8 of strangers' value, median). In the squares they enter only as k5(a,a,b,j,k), that is: *does an exchange change when a swirl is just now strong or weak?* The closed set answers no. Of this, the trio's own members carry .88 (median; .75 to .95 for the middle half). At least .8 in 50 of 77 nets: just short of the two thirds asked, so by the line "members and onlookers both".
**Label.** SCREEN, one hand, unjudged.
**What broke.** My picture of a swirl bound to its pushers. In the true flow that is indeed the narrowest direction in 63 of 85 nets, but it isn't where the closed set fails.
**What it taught.** A meaning for the missing piece: *what a swirl gives depends on how strong it is at that moment, not only on average.* A drained swirl can't go on giving. That is a statement on one trio and the strengths of its members.
**Not checked.** A second hand; losses, stirring, shear, real waves; big nets, where a trio has far more onlookers. The squares are the largest block (six directions against three), which favours them somewhat. The balance of trios is off by .09 in one net (80), under .035 elsewhere. No form is proposed; whether our record holds one built on present strengths is to be searched first.

### "What a swirl gives depends on its present strength": first form, and do tiny nets mislead? (Ada, with the owner, 29 December 2026)
**Question.** Can that sentence be an equation without a number? And is the fault it cures only a fault of nets where a swirl has two trios?
**Reasoning.** *One trio alone* closes on the strengths: with theta = u_a u_j u_k, ds_a/dt = 2A_a theta, dtheta/dt = A_a s_j s_k + A_j s_a s_k + A_k s_a s_j. *In a net* the law of one trio's three swirls obeys an exact equation in which every other trio enters by the mean push it gives, seen from this trio. Assume in words: **that push depends only on the present state of the swirl they share.** Then du_a = own push + sum over other trios of E'[A u_m u_n | u_a], E' read from their own laws. No number; a real process, so averages stay possible; energy kept; strangers of equal energy stay so; a uniform ride drops out, since E[ride | u_k] = 0.
*It fails by hand on a fed swirl.* du = -n u + x_1 + ... + x_N, independent pushes of variance v, fast damping. Truth: n² <u²> = N v. The form: from trio i the others look like (1 - 1/N) n u, so u = N x_i / n and n² <u²> = N² v: **N times too much.** Two pushes that feed the same swirl are strangers, but once the swirl is given they lean against each other; the form forgets that the push is also fresh. It is also a rule that divides, and misses k4 at the first order beyond pairs.
**Outcome.** The form is out by hand, by a must-pass case (its author's own calculation: a second hand should repeat it). *Size* (`push/edge-of-the-possible/size.log.txt`): every three swirls a trio, 24 nets a size, no losses.

| swirls (trios a swirl) | table impossible | energy negative | median time, table | energy |
|---|---|---|---|---|
| 6 (10) | 24 | 24 | .83 | 4.4 |
| 9 (28) | 23 | 23 | .55 | 3.5 |
| 12 (55) | 24 | 24 | .53 | 2.9 |

By the line fixed before (half or more at 12): **the fault is real for many partners too,** and not milder. Squares lead there as well (median weight .7).
**Label.** SCREEN and hand calculation, one hand, unjudged.
**What it taught.** (1) A swirl's drain has to answer to its present strength *and* the pushes have to stay fresh: mean push alone gives the first without the second. (2) Pairs have both (a random push, and a drain through the swirl's own answer), which is why they never go negative; what they get wrong is the shared ride. (3) So the piece wanted is: pairs' answering drain, on a whole trio, with the part of a push that all three members share not counted as forgetting. Routes with a standing sea lacked the answer; route 9 and fives in full are the neighbours in our record.
**Not checked.** Steady, stirred nets with many partners; starts of nearly equal energies; whether the fault shows at the strength of exchange real flows have.
