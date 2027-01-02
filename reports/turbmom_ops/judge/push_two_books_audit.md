JUDGE REPORT  mode=AUDIT  item=push two-books  commit=36c8b6c8af880beb0f68855f00f0a5498ce2d0ca
Judge: Hereburh. [O] own code or run (own.py, t1 to t11, same folder), [R] read in committed files, [M] memory, not confirmed.

**VERDICT: UPHELD WITH LIMITS.** The equations are right and the verdict "narrows but doesn't pick" stands. But three own numbers in the final table come from a reading error, the page misreports why numbers jumped, and "says nothing about that net" and the reach of the unplanned finding are too strong.

| Claim | Ruling |
|---|---|
| 1. equations, mean and stress back on it | **upheld** |
| 2. accuracy | **not upheld** for the followed swirl and the reading rule; step and truth are good enough |
| 3. verdict by the lines | **upheld** (also after correcting the error); plain-words reading **too strong** |
| 4. one followed swirl, larger error | **upheld at T = 1** for these nets; **not distinguishable at T = 2**; not shown for the largest swirl |
| 5. guess; "must turn round" | guess **untested**; "must come down again" **upheld** |

## FINDINGS
1. **LIMITS (2, 3). Three own numbers are an artefact of `nan`.** read.py.txt takes `np.argmin` of J. On a row holding nan, numpy returns the place of the nan. At T = 2 nets 4, 5 and 15 have J = nan at lambda = 1.5 (the solve blew up), so read_15_points.log gives all three "own 1.50". Their lowest J isn't there.
   - Net 4's committed row: .2373 at lambda .6, .4411 at 1.2. My closure at 1.5: .48, .19, .26 for nets 4, 5, 15 [O, t5].
   - Corrected with the page's own rule: **.62, 1.13, .88** [O, t6].
   - Corrected table, T = 2: nearer than pairs **11 of 16** (net 4 comes in, net 15 goes out); nearer than with the next net's number **6 of 16** (page: 7); correlation -.06; median ratio .965. **The verdict doesn't change.**
2. **LIMITS (2, 3). The page's reason for the redo is wrong in its example and understated in size.**
   - "Some own numbers jumped (net 4: .65 to 1.50)": that jump is finding 1, not the sample points. Nets 5 and 15 likewise.
   - "J moved by up to 14%": in the committed logs, lambda .2 to 1.2, J moves by up to **107%** (net 10, T = 2) and 88% (net 2); H by up to 78% [O, t10].
   - "Net 9 blew up at step .1": so did nets 4, 5 and 15 (nan), and nets 1 and 12 at T = 2 and net 4 at T = 1 (values from 4 to 1e108), all at lambda 1.5 with 15 points. Not said.
3. **LIMITS (2). Fifteen points aren't converged either.** J at T = 2, 15 against 23 points: net 10 moves by 13% and 12% (lambda .6, 1), net 2 by 4% and 5%, net 7 by 2 to 5% [O, t11]. J is flat: within 10% of its lowest value at two or more of the eight lambdas in 12 of 16 nets; net 7 has two low points, and .4 to 1.2 all lie within 10% [O, t4]. A single net's own number is soft by some tenths. By project rule 7 (2%) these are unconverged.
4. **MINOR (2). The rest of the accuracy is fine.** Half step: J about 1%, K up to 2.7%. Truth noise .005 to .018 against K of .05 to .30; only net 8 (K about .025) is near it. Three comparisons at T = 2 are ties (nets 3, 11 and the corrected 15: difference below .001), so "11" could be 10 to 13 by noise alone. The second count (6) misses its line regardless.
5. **LIMITS (3). "Says nothing about that net" isn't earned.** With 16 nets a correlation of -.06 leaves about -.54 to +.45 open. Over all 15 ways of pairing with another net, own wins 6 to 10 times (mean 8.3: chance). Mean error is .1325 with own numbers and .1376 with shuffled ones; shuffling does as well in 8% of cases (as read by the page: 23%) [O, t6]. So: no sign found, a weak link not excluded. One common number (.85) also beats pairs in 11 of 16, and a common .6 gives a lower mean error (.125) than the own numbers.
   "Isn't supported for this family" **is** earned: both counts miss their lines. What was tested is one constant lambda on nets of one shape.
6. **MINOR (3). The redo was fairly handled in its outcome.** All nets were redone, both passes are shown, and seeds, lines and family didn't change [R, git diff]. It turned the second count from met (11) to missed (7), which the table shows. The verdict is the same with either pass. The reading rule came after net 1 was seen; the page says so.
7. **LIMITS (4). Real at T = 1, not at T = 2.** Own code, new draws (300000), 11 points, all 16 nets [O, t3b]:

   | | H > K | median H/K | single cases (net, q) worse |
   |---|---|---|---|
   | T = .5 | 13 of 16 | 1.11 | 68 of 112 |
   | T = 1 | **15 of 16** | 1.36 | 88 of 112 |
   | T = 2 | 10 of 16 | 1.09 | 68 of 112 |

   - At T = 2 four nets (1, 4, 10, 15) lie within 3%; 11 of 16 by chance alone has odds of about 1 in 10. That is "not distinguishable". At T = 4 (three nets only) H is below K in two.
   - H against K is a fair comparison at T = 1: the median over q also exceeds K in 15 of 16, so the root mean square isn't what makes it. It isn't one of lambda either: with each at its best lambda H is above K in 16 and 15 of 16. But one followed swirl helps in 24 of 112 cases at T = 1.
8. **LIMITS (4). Who carries the error:** both, the followed swirl most. At T = 1 its rms error is .101, against .065 for a swirl when another is followed and .053 when none is. It holds 29% of H^2 (equal share 14%) and keeps too much energy in 103 of 112 cases. The others alone are also worse, in 15 of 16 nets.
9. **LIMITS (4). Following the largest swirl isn't shown to hurt.** Ranked by starting energy, following the largest gives at T = .5 a **smaller** error in 13 of 16 nets (median ratio .72), at T = 1 a larger one in 9 of 16 (1.07), at T = 2 in 10 of 16 (1.05). The harm at T = 1 comes mostly from the weaker ones. The nets have no sizes, loss, shear or steady push. So "it bears on large-and-small roads" isn't supported beyond a caution.
10. **LIMITS (4, 5). Part of it is that averaging everything is favoured here.** With equal starting energies the truth stays equal. All seven averaged keeps this exactly (my error falls from .0075 to .0019, net 1, on halving the step). One followed breaks it by **.10 to .12 at T = 1** (each energy .7; three nets) [O, t7, t9]. Nets without loss run towards equal sharing, which favours book 0. That mean plus average feedback breaks equal sharing is on record (T0942, Vivienne-0101-7 [R]); the page doesn't make the link.
11. **LIMITS (5). The guess is untested.** Nothing in the logs separates it from other causes. Finding 10 shows a broken balance, not why.
12. **MINOR (5). "With all seven followed it would be exact":** right, and then it is the flow itself, averaged over draws. The error must come down somewhere; a single turn doesn't follow. Coarse check (5 points a direction, T = 1, nets 1, 4, 8, 13): two followed is worse than one in 4 of 4; three (four sets only) is lower than two in 3 of 4 [O, t9].
13. **Equations [O].** Written anew in integral form (answer and correlations row by row), from x' = Axx split into mean and swirls: brake, kick, mean term 2A m and A:C on the mean all agree with tb.py. J, which holds no truth, at T = 1 / 2, mine against the page's: net 1 .482/.154 and .489/.153; net 4 .429/.376 and .432/.380; net 9 .683/.273 and .682/.276; net 13 .643/.435 and .640/.434. H agrees within 2%. K agrees within the noise of the draws. e0 itself isn't logged, so it is confirmed only through J, K and H.
14. **MINOR. No baseline is missing for the claim** (pairs is it), but the common-number comparison is only in the log, not on the page. Log and programs don't run through verify_logs.py (.txt names); I didn't try.

**On record or textbook.** The closure with a mean: Kraichnan's direct interaction for uneven flows [M]. Setting a number by asking two levels to agree: Germano and Lilly's dynamic procedure [M; also in the free-split report, R]. Agreement isn't truth: T0940 [R]. Claim nothing as new.

## MAY BE SAID
- "On 16 made-up nets the strength at which the two books agree best did not beat pairs, or another net's number, often enough to pass the lines. We found no sign that it follows the right strength."
- "By the line: narrows but doesn't pick."
- "In these nets at T = 1, following one swirl and averaging the rest gives the pair closure a larger error than averaging all seven (15 of 16, two codes). At T = 2 the difference is too small to tell."
- "Averaging everything keeps equal sharing exactly; following one swirl breaks it."

## MAY NOT BE SAID
- That a net's own number "says nothing about that net".
- That net 4 jumped because of the sample points; that J moved by at most 14%; that only net 9 blew up; that 15 points is converged.
- That following a large swirl hurts a closure, or anything on large-and-small roads in a real flow.
- That the effect holds at T = 2 or later.
- That the cause is known, or that the error turns round once.

## NOT CHECKED
The literature. tb.py itself was not re-run. Own curves over lambda only for nets 1, 4, 5, 12 and 15 (step .1). Truth with a step other than .02 and .04. Nets with loss, shear, sizes or another pattern of trios. Four or more swirls followed. T = 4 beyond three nets. Step .05 for nets other than 1, 4, 9, 13 and the first six of t2. The 14% figure's own origin.

Ledger: change Ada-0102-14. judged: "with limits". why: "shown by two hands for the closure: the number a net finds does no better than another net's (6 of 16 after a reading error at three nets is put right) and shows no link with the right one (correlation -.06, about -.5 to +.45 open)." happened: "Own number nearer the truth than pairs in 11 of 16 at T = 2, 6 of 16 at T = 1. Following one swirl made the error larger in 15 of 16 nets at T = 1 (two codes); at T = 2 not distinguishable (11 and 10 of 16). For the largest swirl no clear harm." taught: "Agreement between two books isn't nearness to the truth. Averaging all keeps equal sharing exactly; following one swirl breaks it, and nets without loss favour the first." open: add "whether following the largest swirl helps; the own number with converged sample points". sources: add the stored judge report.
