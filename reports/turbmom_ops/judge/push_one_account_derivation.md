JUDGE REPORT  mode=DERIVATION  item=push/what-is-kept-real/one_account (Ada-0101-12) and own_answer (Ada-0101-11)  commit=bfab7d1d  (Wiborg, 1 January 2027)
VERDICT, one_account: **UNSOUND as written, core right.** The model does become the rule, and its energy account closes. But a wave that is kept still spoils the trade among the crowd swirls it carries; the kept waves aren't the only free choice; the expected mended push isn't earned.
VERDICT, own_answer: **SOUND WITH LIMITS.** The term is right at leading order. The sentence saying what is left over is wrong.
Neither page predicts anything for a flow, so there is nothing to freeze.

Marks: [H] by hand, [K] my program, [R] read in the record, [M] memory.

## FINDINGS, one_account
1. **[decides] The ride.** "Kept waves carry the crowd exactly" holds for one swirl, not for a crowd-only trio.
   - *By hand.* Its three members sit in copies with three different U. In the flow the three turns add to zero; here they don't, and C and G over all copies fade with the ride. At strong ride V the joined exchange falls as 1/V. So pairs' old fault comes back through the kept waves themselves, and item 2 puts it only on "crowd swirls carrying each other". [H]
   - *Test.* U only turns (x1,y1) and (x2,y2) (trios 0,1,-1, allowed by the rule); crowd trios (x1,x2,z), (y1,y2,z), each 1,1,-2. In the flow z can't feel U at all. <z^2> at t = 1, 50 copies, errors .02 to .035 [K, ride.py]:
     | spread of U | flow | the rule |
     |---|---|---|
     | 0 | .439 | .444 |
     | 2 | .439 | **.818** |
     | 6 | .439 | **.701** |
   - *It was on file.* `shared_streaks.md` point 6 (branch claude/v4-mean-and-swirls, a source of T0832, which the page names as searched), judged wording: "With its own X for each copy, cross-copy trios lose the common ride." The page doesn't mention it.
   - For a streak varying across the span the ride is only part of what it does (same judge), so the size in a real flow is unknown.

2. **[decides] "It is the one free choice left" is false.** Not owned as choices:
   - *Averages over all copies whatever their U*, instead of over copies with a like U. The rule states it, nothing forces it, and finding 1 is its price. `average-last` took the other way.
   - *One sign per trio, or one table for all trios.* Page and program use the first (C has no cross parts); `average-last` form B and Vivienne's equations keep the cross parts. With own, evenly drawn U the two agree within error here. With the same U in all copies they part: at U = 2, t = 1, flow .439, one table .437, sign per trio **.804**. [K]
   - *Which basis.* A sign per trio depends on how the crowd is cut into waves. Free space gives waves but leaves the components; between walls the motions across are not forced. [H]
   - *Ties fixed in time.* That is the physical claim "pairs"; T0952 and `changing_ties.md` list others.
   - *The start:* U and crowd related or not, copies independent. `average-last` lists this as a gap.
   - *Where the mean flow sits.* The trio (mean, p, -p) must be true inside a copy or taken over all copies. If it counts as crowd-only, its stress gets random signs. Not said.

3. **[decides for the expectation] "I expect this rule to mend push and account" isn't earned.** The account, yes. For the push, its own list holds T0834 (over four fifths of the stress gap stays with streak trios true). The only support is Vivienne's held streak: another closure (full matrices about one streak, the same in all copies, no kicks), unjudged, whose lines gave no word.

4. **[limits] The twins are a poor stand-in.** In a single copy all three members share one U, so the twin keeps the common ride and the rule loses it. On the page's own six variables (U from 0, t = 1 to 4) [K, twin.py; row 2 is the page's]:
   | | 1 | 2 | 3 | 4 |
   |---|---|---|---|---|
   | flow | .72 | .64 | .59 | .59 |
   | rule, 120 copies | .69 | .70 | .76 | .79 |
   | twin, mean of its two kinds | .71 | .61 | .57 | .59 |

   The .52 and .29 are quoted rightly. Left out: at .03, where nobody dies, random signs cost 14% of the energy and 18% of the stress; and the .02 flow is ruled by its cut.

5. **[limits] The check tests the program, not the claim.**
   - Lines 1 and 2 are identities of the model for any M and any signs; only a coding error could miss them. Line 3 tests only whether 40 copies are many.
   - **The flow itself, and the plain twin, pass lines 1 and 2 exactly [K],** and line 3 has no meaning for them. So no line separates this rule from either.
   - eta and f were never computed, so "the model becomes the rule" wasn't tested.
   - **The printed twin promised in the lines is missing** from program and output.
   - Lines, program and result came in one commit (bfab7d1d): "before its run" can't be verified.
   - acc.py rerun: output identical.

6. **[limits] The late miss is real and reported fairly, but explained too kindly.** The flow isn't merely slow: at t = 40 <U^2> is still .63. This net keeps a second sum besides energy (weights 6.5, 6, 7, 0, 13, 3). The copies keep it too, and the even state with both sums has .829, so it isn't the cause. That few trios are to blame is a guess. "Decides nothing" was set beforehand, fair.

7. **[minor]** "Theodrada's judged form with its third group put back" isn't what this is. There a pair term (noise and drain) was to stand in for the crowd's push on U, with averages inside a course. Here that push is the true one and averages run over all courses.

## Question 1: does the model become the rule?
**Yes, for any finite time, by the usual argument for many randomly joined sites; no rigorous proof [H].** I solved the printed rule itself from its own C, G, eta and f [K, rule.py]: <U^2> from 0 is .711 +- .008 and .735 +- .007 at t = 1, 2 (step .05), against .692 and .701 (+- .015) for 120 copies. My energy error at t = 2 halves with the step (.59, .27 of 5), so agreement is good to about .03.
- *Averages over all copies:* right for this model. *G:* right if it is the mean answer of a crowd swirl to a small push on it, **with its own U and the rest of its copy free to respond**. The page doesn't say so; holding U would be wrong.
- *Averages between different crowd waves:* rightly absent with one sign per trio, and zero anyway if the streaks' places are evenly spread. The components of one wave must share the sign, so C and G are matrices there. Products U v: rightly absent; no crowd-only trio has a U leg.
- *Equal or mirrored waves:* the mirrored trio needs the same sign, or the fields aren't real. Two equal waves don't couple in free space (incompressible); between walls they can, and the noise then has twice the printed form. If <v v> without the star isn't zero (pattern at one place in all copies, walls), <f f> and a matching part of eta are missing.
- *f:* Gaussian with a law that ignores this copy, yes; v isn't Gaussian. **f isn't independent of the same copy's U:** past f has moved U, and f remembers. It is independent of the copy's start only.

## Question 2: why the account closes
| Item | Ruling |
|---|---|
| Energy | **Proved for the model**, every M, every sign [H]; for the rule as its limit, on average. One copy's energy isn't kept. With shear and viscosity: no false source, and the balance is the flow's (stress times shear, less friction), if the mean is booked rightly |
| No negative energy | Proved for the model; for the rule if a solution exists |
| Sliding | No spring for a copy's own pattern: holds for evenly spread places [H]. Pattern at one place in all copies: still none as long as only the unmixed averages exist. But then a sign per trio drops what the pattern does to all of them together (finding 2), and `<v v>` parts would know the place. "Can't know" is too wide |
| Equal sharing | Proved for the model with no shear or friction, on nets that keep it. With them there is no such state |
| Two ends | Trivially right. Nothing says the way between them is steady; finding 1 is a cost that appears only once waves are kept |
| No-go doesn't bind | Right, by energy on average alone. "Kicks aren't blind" is true of kicks on U; **f on the crowd is blind and Gaussian** |

## Question 4: what is new relative to our record
- *Not new:* joining copies by signs (walls-by-copies, form A); the crowd drawn and every trio with a kept wave whole (Theophanu's form C; the twins of T0834 and Ada-0101-4 are this rule with one copy); a kept set with pairs for the rest (average-last).
- **New as a worked form:** own kept waves in every copy, the crowd's trade over endless copies with whole memory. That replaces Theophanu's free strength and repairs T0832's lost push. T0832's page had named "its own X for each copy" and gave the objection of finding 1. T0952's objection (ties blind to a ride that differs between copies) applies as well.

## FINDINGS, own_answer
8. **[decides the sentence] "The account closes, up to how R and D go together" is wrong**, and so is "each copy's own closes exactly". The path the swirls see was itself made by earlier kicks, so the kicks aren't Gaussian noise of strength D once the path is known. U's gain has a further part, in neither R D product. [H; K, ownacc.py, step .1, 6000 draws]
   | pairs; start; t | U gains <U b> | swirls pay, mean R | with each copy's own R |
   |---|---|---|---|
   | 1; round; 1 | 2.33 +- .19 | 1.26 | 1.41 |
   | 8; U = 0; 2 | 1.53 +- .04 | 1.20 | 1.24 |
   | 8; round; 2 | 2.14 +- .11 | 1.53 | 1.64 |
   | 32; round; 2 | 1.08 +- .01 | 1.09 | 1.09 |

   **R and D together make up only a tenth to a fifth of what is missing.**
9. **[limits] The term itself is right at leading order** [H]: signs, both C parts and the memory. It closes the account at early times and with 32 pairs. "The right one for the account" needs that limit.
10. **[limits] The missed lines.** The main miss is reported plainly. Not reported on the page: at 8 pairs, round start, half step, the total's line is missed too (.283 of 2.303, asked under a tenth; .229 at step .1 just holds); with one pair the step line is missed (.07, asked .01). With 32 pairs from U = 0 the term doesn't help U (.937 with, .931 without, truth .811).
11. **[limits]** "Can be written with nothing chosen" clashes with its own choices list (mean R, Gaussian kicks: "forced by nothing"). The cause named for the drift was not tested.

## MY OWN DEMAND (not on the page, could fail)
**A kept wave that only turns or carries the crowd swirls together must leave their trade among themselves unchanged, however strong it is and however it differs from copy to copy.** The flow meets it exactly. The rule fails it: .44 becomes .82 (finding 1).

## MAY BE SAID
- "Copies with their own kept waves, joined only across crowd-only trios by one fixed sign per trio, become, for many copies at fixed time, real kept waves beside a drawn crowd with pair drain and pair noise. Argued by hand and seen on six variables."
- "In that model energy over the copies is kept for any number of copies; every exchange with a kept wave is paid by real swirls; no energy is negative."
- "A crowd-only trio loses the common ride on a kept wave, so pairs' fault with carrying stays."
- "From a still start on six variables the rule gives .79 where the flow has .60, and the plain twin .59."
- own_answer: "Putting back a swirl's loss through the long wave's answer closes the average account at early times and with many payers (32, to about .1 at two time units). It doesn't mend the wave's own energy."

## MAY NOT BE SAID
- That kept waves carry the crowd exactly, without "each swirl by itself".
- That only the kept waves are chosen, or that nothing else is free.
- That the small check supports the rule against the flow or the twin, or that its lines could have shown the limit wrong.
- That the rule is expected to mend the push, or that the twins show what it will do.
- That it is average-last with its third group put back; that sliding is free for every start; that f is independent of U.
- own_answer: that the account closes up to how R and D go together; that each copy's own R closes it exactly; that nothing is chosen.

NOT CHECKED: any flow, shear or walls by program; the size of finding 1 for real streaks; rule against copies beyond t = 2; whether the rule has solutions for long times; order of many copies and long time; literature; cost; Vivienne's numbers (read only); own.py and ownN.py weren't rerun (read; my rewrite uses the same scheme). Programs are .py.txt without .log, so tools/verify_logs.py doesn't apply. Two early commands printed too much and the tool saved the rest to a file; I didn't open those files and read the pages again from git. Nothing closed was opened, nothing committed, checkout unchanged.
Programs and logs: /tmp/claude-0/s/755704392552/scratchpad/judge_account/ (ride.py, twin.py, rule.py, ownacc.py; .log beside them).

Ledger: Ada-0101-12, change: outcome "held in part"; judged "with limits" (page unsound as written, core right); why "shown: many copies with own kept waves, joined over crowd-only trios, become the rule (by hand, and the rule solved directly on six variables), energy kept for any number of copies. But a crowd-only trio joins swirls from copies with different kept waves and loses their common ride: a kept wave that only turns the crowd should change nothing, and the crowd's trade goes from .44 to .82 (judge). The objection was on file in T0832's page, point 6"; happened "Energy and equal sharing hold by construction, so the check's lines couldn't fail the idea; from a still start .79 where the flow has .60 and the plain twin .59"; taught "Averaging the crowd over copies with other streaks brings back pairs' fault with carrying; a crowd trio whose members ride on different kept waves no longer trades as in the flow"; open "averages over copies with a like kept wave; one table or one sign per trio; the kept set; the mean's place; the size of the lost ride for real streaks; shear and walls"; reopen "a way to average the crowd's trade that keeps the common ride"; proof: this report; reason_checked "in full".
Ledger: Ada-0101-11, change: add to happened "the added term, judged: right at leading order; closes the account at early times and with 32 pairs"; add to why "what is left with few pairs is mostly (four fifths or more) that the kicks' law depends on a path those kicks made, not how R and D go together: 8 pairs, round start, t = 2, U gains 2.14, swirls pay 1.53, with each copy's own R 1.64 (judge)"; open "a payment that counts the path's dependence on its own kicks; swirls that act on each other; few payers; long times"; judged "with limits"; reason_checked "in full".
