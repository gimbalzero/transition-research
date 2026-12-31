JUDGE REPORT  mode=AUDIT  item=push/three-swirl-answer/test  commit=fd056657  (Wendelin)

# VERDICT: UPHELD WITH LIMITS
A stands as written. In B the frozen outcome ("CANCEL" by the line) follows from the data and the pairs' error does fall. But the statistic can't see a ring part that stays, and there is one: about -0.6% of h at share 0.65, not smaller at 24 points than at 16. "What is left at large size isn't rings" is wrong at share 0.65 and above.

## Findings
1. **(decides the reading of B)** A ring part that doesn't fall with partners is in the stored data and is confirmed on new nets (point 4).
2. **(limits)** The outcome test looks at sizes of errors. The ring part has the opposite sign to the same-trio part, so it makes r_geo *smaller* and p_geo look better. "ADD" (q > 2) couldn't have fired until far beyond 24 points.
3. **(limits)** Halving the error on 12 of 13 wave nets is not evidence that the form handles rings there: the stored same-trio-only solve (12 points, seed 1, range 10) already goes from +0.034 to -0.010.
4. **(limits)** `lines.md` and the results entered git in the same commit. That the lines came first rests on the examiner's own hash and time list.
5. **(minor)** The lines ask for the finest range that fits in B. Five of eight 15-swirl nets stopped at 20 though 40 fits.
6. **(minor)** "40 of 40" is for the worse twin. On single twins pairs are nearer on 3 of 80 (10, 30, 38, minus twin).

## Rulings
**1. Frozen: yes, as far as can be shown.** All three hashes match. Addendum 2 is harmless: errors of the runs stay under 0.004, and the scatter between nets is far larger. Range 40 for seeds 5 and 6 is what the line asks for, so it is no rescue. The missing net, counted as a miss, gives 12 of 14 with one miss: still "helps". Only if seeds 5, 6 *and* the missing net all count as misses is it 11 of 14 with three misses: "no decision".

**2. A: right and fair.** Recomputed from the 80 stored solves and the truth table: medians 0.0126 and 0.0959, ratio 0.128, nearer 40 of 40, signs 22 of 22 and 17 of 18, no miss. Replayed 38-, 27-, 12+ at all three ranges: identical to the last digit. Pairs weren't short-changed: they use a finer time grid than the full form, and doubling the period with half the step moves them by at most 0.09% (net 27), else under 1e-5. The rungs are stored answers with rates, a different class.

**3. The nets: right.** My own derivation of the couplings agrees to 1e-16, and energy is kept. Flipping one point's sign leaves every trio product alone, so averages of different swirls vanish exactly, scrambled or not. It is a cut set of waves with a made-up loss, not a flow. The scrambled nets are a fair control: same pair answer, ring products average to zero. (At four points half the draws equal the geometric net, so that size says little.) The random program takes nothing from the closure but the coupling strength. My own random runs: 4 points seed 1, h 0.3120(2) against 0.3129(3); 6 points seed 5, 0.2903(2) against 0.2907(4). Agreement within 0.3% (2.4 and 0.9 standard errors).

**4. The reading: must change.** At fourth order a trio's correction is a triangle of three couplings. With N partners of share s/N each:

    e_pairs = b s/N (same trio)  +  s K (mean ring product, N rings of s/N each)  +  random ring rest ~ s/N in the sum

K doesn't fall with N unless geometry makes it zero. Scrambling sets K = 0 and keeps b. So the statistic is the **signed** mean of d = e(geometric) - mean e(scrambled) against size, not r.

*Weak coupling, exactly* (moment equations; checked against an exact series on one net to all printed digits, and against the solver at share 0.03): the ring part of e per unit share is +0.0135(15), +0.0101(10), +0.0082(6), +0.0061(8) at 12, 16, 24, 30 points. The sum of the rings' sizes is 0.20. So about 95% cancels in h, not all.

*At finite share* (mine: seeds from 101 on, two scrambled draws a net, the examiner's checked random program):

| Share | Stored nets | My new nets | e scrambled, 24 points |
|---|---|---|---|
| 0.5 | -0.0029(41), -0.0049(30), -0.0028(16) at 12, 16, 24; all sizes -0.0034(13) | 16 points, 12 nets: -0.0006(17) | 0.022 |
| 0.65 | -0.0023(19) at 12; -0.0071(17) at 24, two nets only | 16 points, 12 nets: -0.0041(11); 24, 6 nets: -0.0061(15) | 0.021 |
| 0.8 | none | 16 points, 12 nets: **-0.0055(9)**; 24, 3 nets: -0.0060(11) | 0.017 |

- **Share 0.5:** all together -0.0024 ± 0.0010. Not excluded, hardly seen, bounded: its size is under about 0.005.
- **Share 0.65:** at 16 and 24 points together -0.0057 ± 0.0008. Seen. It is over a third of the pairs' error left at 24 points (0.014 to 0.016).
- **Share 0.8:** seen, about half of what is left at 24 points (0.011).
- **Growth:** plus and tiny at weak coupling, minus from about one half on, larger at 0.65, flat from 0.65 to 0.8 within errors. No law toward share 1 follows from this. The same-trio part falls with partners, this part doesn't between 16 and 24 points. So the pairs' error should level off, or change sign, near 0.5%. The power 0.92 may not be extended beyond 24 points.
- **By wave length** it hides less well: because of rings, pairs give the shortest sixth of the waves too little, by 1.3(4)% of its hand-down at 16 points and 2.6(3)% at 24 (share 0.65).
- **"Cancel" is too strong.** Right: "nearly cancel in the total hand-down".

**5. Restrictions.** *One direction per wave* matters most: with both, the ring part of h at weak coupling is 2 to 2.5 times larger (+0.017(1) at 24 points). The report's "about twice" is fair, but it applies to a part the report says isn't there. *Like sizes:* at weak coupling, a length range of 15 instead of 4 leaves the ring part of h small (within 0.003 per share). That says nothing about slow carrying or strong coupling. *Few points:* matters as in point 4.

**6. Book, "Taught".** 3 and 4 stand. 1 and 2 must change, as below.

**7. Widest true sentences.**
> "On 40 made-up nets of six swirls the full vertex was nearer than whole-memory pairs on every net (worse twin 1.3% against 9.6%) and saw every ring sign it was asked for. On nets of up to 276 like-sized waves with one direction each, the pairs' error in the total hand-down fell from 10% to 2% at a memory share of one half. Rings with geometric signs nearly cancel in that total. A part of about half a percent remains at shares 0.65 to 0.8 and doesn't fall between 16 and 24 points."

**May not be said:** rings cancel (without "nearly, in the total"); what is left isn't rings; pairs become exact with many partners; the error falls as 1/N_eff beyond 24 points; the form's gain on wave nets shows it handles rings; anything on share near 1, carrying, walls or turbulence.

## Corrections, in exact words
1. Report, verdict B: "rings CANCEL on these nets. The error of pairs falls like one over the number of partners that count, no slower than with signs drawn at random." -> "CANCEL by the line: up to 24 points the pairs' error falls about like one over the number of partners that count. The line can't see a small ring part of opposite sign. One is there: -0.0024 ± 0.0010 at share 0.5, -0.0057 ± 0.0008 at 0.65, not falling between 16 and 24 points (judge)."
2. Report, B: "**What is left at large size isn't rings.** It is there with random signs too" -> "**What is left at large size is mostly not rings at share 0.5; at 0.65 rings take off about a quarter.** Most of it is there with random signs too".
3. Report, form in B: add "On the one net tried, the same-trio triangle alone already does most of this, so it isn't evidence about rings."
4. Report, header: after "No line was changed." add "Lines and results were committed together; the order rests on my own time list."
5. Book, (B): "Rings cancel." -> "Rings nearly cancel in the total hand-down."
6. Book, Taught 1: "geometry gives rings no common sign that survives the sum: with many partners the pair closure with *whole memories* gets better by itself, by about 0.2/N_eff here. What is left there comes with random signs too (my reading: repeats of the same trio)." -> "geometry leaves rings a small common part in the total hand-down: about 0.5% of it at shares 0.65 to 0.8, not falling between 16 and 24 points; with both directions perhaps twice that. The larger part of the pairs' error, about 0.2/N_eff, comes with random signs too and falls with partners (reading: repeats of the same trio)."
7. Book, Taught 2: "So on these nets rings are no reason to give up pairs in a flow with many like-sized partners." -> "So on these nets, up to share 0.8, rings cost pairs about half a percent in the total hand-down, and a few percent for the shortest waves. That alone is no reason to give up pairs; a flow is not tested."

## Not checked
Full-vertex solves on the wave nets (stored numbers used; only small-share and ring-only solves run). Impossible averages in time. Crossed graphs. Share above 0.8. Two directions beyond weak coupling. The slopes at weak coupling. Osmund's truths beyond the stored table. My new nets are screen-grade: one time step (half step checked on two nets, no change), two scrambled draws. An early version of my own random program had a first-order step error of 3%; it was fixed before the values above. `verify_logs.py` not run (programs stored as .txt). No closed file opened, repository untouched, nothing refused, only my own processes stopped.
Programs and logs: this folder (`ring4.py`, `chkring.py`, `ring5.py`, `ringfin.py`, `sweep.py`, `sweep.jsonl`, `sw.py`, `stat.py`, `mine.py`, `recA.py`, `repA.py`, `half.py`).
