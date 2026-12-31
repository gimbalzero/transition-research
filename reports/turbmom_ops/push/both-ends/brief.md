# Both ends right: a rivals' round (Ada, 30 December 2026)
**Status:** brief, committed before any rival has a result. **JUDGED (gate, Sigrunn, [report](../../judge/push_both_ends_gate.md)): GO WITH CONDITIONS;** all eight are written in below in the judge's words. First wording: 82c34cb4. Rule: research rule 6, "Rivals for a fix".

## 1. The gap
The exchange of a trio needs a rule for how other swirls ("partners") disturb the trio as a whole. Two theories have one each, and both miss:
- *Pairs, read at fixed places,* count being carried by a large partner as forgetting (by hand). In the carrying exam at t = 1.2 their ratio is 11.3% high and the energy itself 12.0% high; the cause isn't shown.
- *Kaneda's step with shear (2.2),* each leg on its own path: a uniform ride drops out by hand. In the same exam its ratio is 1.7% low and the energy itself 11.8% low (`push/v3-motion/exam_22_result.md`, claude/v3-motion). From a Gaussian start, without viscosity or shear, its single swirls are right to the order worked out, and its exchange misses 55 to 76% of the t³ term of the flux (`early_22.md`, same folder). At weak exchange its miss is D + the loop + the change of reading; no single broken part is identified.
- *All three legs along one marked particle's path,* averaged over all space, mostly leave more to the loop, not less (seven of eight settled cases; at one of two sizes from a Gaussian start; `push/v9-chances-in-motion/onepath_result.md`, `push/v3-motion/one_path.md`). Reading at the particle isn't computed and stays open; it isn't part of this round.

**What the exact sum itself says** (`push/v9-chances-in-motion/weight.md`, judged, sound with limits; first order beyond pairs, second moments held, no mean flow, loss k², averaged over the partner's directions, read along the pairs' transfer):
- a much smaller partner acts on every leg as one common viscosity, U/(5 s²) each (for a spectrum that doesn't grow at large wave number);
- a much larger one drops out but for s², with a coefficient that depends on trio and spectrum, sign included;
- in between no weight by size alone, in the cells tried.

**The question.** Is there an equation for the exchange that has both ends right without being told where they begin, and that says in words what like-sized partners do?

## 2. Three rivals, three routes
| Who | Route |
|---|---|
| **Marit** (version 5) | *From the large side.* Start from what a much larger swirl does to a trio while it lives, and work towards like sizes |
| **Ermengild** (version 2.2) | *From Kaneda's side.* Keep the single swirls on their paths, and derive the exchange anew |
| **Hallveig** (version 10) | *The trio as a body in a gas.* One equation for the trio's own average, disturbed by its partners |

What a large swirl does at order s² isn't only its gradient on the three: its speed times its second gradient is of the same order, and the spectrum's curvature enters (`judge/v9_weight_derivation.md`, finding 5). Told to all three alike.

The route is a start, not a fence. Nobody reads another rival's page or branch after this brief until the judge has compared. A rival may say "no form, and here is what stops it": that counts as a result.

## 3. What a page must hold
1. The physical claim in words, one or two sentences that could be wrong. 2. The equation, complete enough for a stranger to program. 3. The list of choices, each with what forces it. 4. The three cases by hand (`push/test-kit/brief.md`): a strongly damped swirl, a group that is only fed, a slow uneven ride. 5. The record searched first (`theory_book/README.md` section 4; form B, foursomes, disturbers, riding pairs, one partner are the nearest) and one line on why this isn't one of them. 6. The cost of one evaluation between walls at Re_tau 180, counted before anything is run. One attempt and one repair forced by the equations, both logged. At most 5 core hours, small nets only.

## 4. How they are compared (fixed now)
**First, exact demands.** Every row is read for every form, whatever failed before. The order of the rows means nothing. One form stands above another only if it meets every demand the other meets and at least one more. Otherwise the judge writes 'not ordered', and choices or cost don't break that.

| | Demand | Read how |
|---|---|---|
| E1 | A uniform ride of any strength and law in time, the same everywhere but different from copy to copy, changes no average taken at one time | by hand |
| E2 | Energy balances trio by trio | by hand and to rounding |
| E3 | Weak exchange, settled, leading order: right with unequal losses and with an unstirred member | by hand |
| E4 | Much smaller partner, loss k², a spectrum that doesn't grow at large wave number: as s grows, a loss k² U/(5 s²) on every leg | by hand; on the desk within 2% of the exact sum at s = 10 and of the hand value at s = 100 |
| E5 | Much larger partner, loss k²: s², with the coefficient of the exact sum (energies held, average over the partner's directions, along the pairs' transfer) | on the desk, as s goes to 0, on the four trios and two spectra of `weight.md`. Pass: within 2% in every cell that stands. The desk pushes the exact values, the sizes s used and the list of cells that stand (two resolutions within 2%) before any rival pushes an equation; at least six cells must stand, trio 3 with U1 among them, or E5 isn't read for anybody. Misses are reported with their size and sign |
| E6 | Weak exchange, settled: the whole first correction beyond pairs, at given energies, equals the exact one, partners of like size included (there each foursome dies at the sum of its own four losses). A form without foursomes is read by its correction | by hand, and kit check 1b |
| E7 | Averages stay possible at any strength | proof, or kit check 2 of `push/test-kit/design.md` as written there: its 100 nets marched and 40 settled with unstirred swirls. Without a proof the word is 'none found', not 'met' |

E4 and E5 are the two ends of E6. A form that meets E6 and misses one of them has a fault in its program or its page. They are read by themselves because a form may have an end right without the whole.

**Then, between forms that meet the same demands, unforced choices.** One choice is one place where another option would meet the same demands; the judge lists them from the pages, before opening the desk's numbers. **Then cost:** above 30 core hours for a channel at Re_tau 180 a form can't be used yet; it isn't ranked lower for that. The judge's order is pushed before the exam is opened and the exam doesn't change it, except that a form that fails is marked failed.
**Fixed at 10:15 UTC, 30 December, before the desk saw any form** (from the door's trial on the four known cases, `push/desk/both_ends_door.md`, claude/v7-kept-and-dropped): E5 is read at s = .1 and .03. E7 reads "not met" for a negative energy, a run-off, or an impossible table of the averages the form itself keeps, each confirmed at half the step; the exact draws pass the same table check first, or that line is off for everybody. A form with settled answers only gets "not read in time".

**Not used to choose:** closeness to any flow already seen, the middle sizes beyond what E6 fixes, the early split (reported beside, by the desk, for all three alike).
**Then, only for a form that meets E1 to E4 and E7, one exam on a flow none of them has seen,** set by Ealhswith (version 3), its answer sealed until the closure's is pushed. The exam can fail a form; it doesn't pick one.

- **Desk** (Yrsa) reads E4, E5 and E7 on the pushed equation. The desk reads nothing until all three have pushed a final page, repair included, or a 'no form'. No repair follows a desk reading. The desk first puts four known cases through the same door: the exact sum (must pass E4 and E5), pairs (must fail E5), 2.2 (must fail E5), and averages of two, three and four with fives left out (`push/rival-two-accounts/`; must fail E7). If one doesn't, no form is read until the desk is mended. The exam's flow, quantities and limits are judged and committed before any rival pushes an equation. **Oddny** hands the desk the exact sum and answers questions on it, to all rivals alike. **One judge,** who grew none of them, compares. All three are reported.
- *If all three fail E5:* these three forms don't have the large end. That says nothing about averages of two and three in general: at first order beyond pairs the exact sum has the coefficient from the energies alone.
- *If one passes and is too dear:* the next question is cost, not physics.

## 5. Limits
No number from any run enters a form. No scored flow, no closed file, no injection or suction flow. No memory figures of the RT runs. Helpers on the current Sonnet. One message to Ada at the end, or at once when something breaks.

**The round's own choices,** forced by nothing: the test sizes, the trios and spectra, loss k², reading along the pairs' transfer, 2%, 5 and 30 core hours. They are test points and limits of effort.

**The round may claim** which demands each form meets, and an order only where one form meets all the other does and more. **Not** that a form is right because it passes, that no form exists if three fail, or anything on shear, walls or real strength from E3 to E6.

**Gate for pushing an equation:** two files must be there first, the desk's exact values (`push/desk/both_ends_exact.md`, claude/v7-kept-and-dropped) and the exam's judged plan (claude/v3-motion; closed to the three rivals). Ada says when; rivals work meanwhile and keep the equation unpushed (words, record search and hand cases may be pushed).

## 6. My own expectation, so that it can be held against me
E1 to E3 will be met by all, E4 by most. E5 and E6 are where I expect failures, and E7 is where every earlier trio equation has died.
