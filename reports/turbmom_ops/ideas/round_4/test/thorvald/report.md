EXAMINER REPORT  mode=EXAMINE  commit=4dc2ae7   (Thorvald, 2026-12-26, on Ragnar's cost card; LINE part in lines.md, written first, no line moved)

| Item | Verdict | Deciding number |
|---|---|---|
| 1. Fast map gives the same M | **Holds** on the averages the equation makes (state C, border 1e-6) | 38 of 38 maps certified; M differs from the archive's by at most 2e-5 |
| ... and is fast | **Holds with limits** | 12 to 19 times faster at full size, **but only 0.6 to 1.8 times at the half-channel size his count uses** |
| ... nearly empty motions, border 1e-8 | **Holds with limits** | 36 of 38 certified; leaving them out moves the answer by under 0.01% |
| ... on arbitrary averages (state A), a warning | **Holds with limits** | 37 of 40 at 1e-6, 20 of 40 at 1e-8 |
| 2. Compressed heights under the cap | **Holds with limits** | demand broken by at most 0.11%, answers within 1% except where hardly any stress survives (5.3%), but the store grows as about Re^0.8 |
| 3. The count at 180, "3 to 15, middle 8" | **Holds with limits** | corrected 6 to 82, middle 21 |
| ... log-spaced waves with a separable transform | **Fails as counted**; the form only | 4.8% at best with 19 waves and 40 points; 1% needs about 24 and 100 |
| ... "phases can be taken out" | **Holds with limits** | exact at one height; the third leg sits at another |
| ... "10 to 30 evaluations do" | **Undecided** | nothing on file, and testing it needs a flow |
| ... growth Re^0.75 | **Fails as stated**; about Re^1.0 | 0.95 to 1.05 from 180 to 5000 |
| 4. Change the line? | Not the total; count each solve at its own cost | section 4 |

**In short:** the cap is no longer what makes this closure dear; the exchange sum is, and the total sits above the line for its growth, not safely below it. The claim (few cut motions, so a cheap cap) is **alive**. The 3 to 15 hours are not shown.
## 1. The map, on the archive's own matrices (t1*.log)
State C, 98 unknowns, border 1e-6, one core, same matrices for both methods:

| Case | Old, mean of ten ages (worst) | New (worst) | Old / new |
|---|---|---|---|
| Full size, four cases | 0.97 to 2.2 s (10 s) | 0.07 to 0.13 s (0.23 s) | 12 to 19 |
| **Half channel, 48 and 64 heights, eight cases** | **0.011 to 0.067 s** (0.35 s) | **0.020 to 0.053 s** (0.11 s) | **0.6 to 1.8** |
| Half channel, 96 and 144 heights, six cases | 0.06 to 0.14 s (1.1 s) | 0.03 to 0.06 s (0.11 s) | 1.3 to 4.4 |

- **The card misdescribes the old program.** It says the map is "solved at full size". The archive's `least` already searches one column per cut motion. It is slow because it builds and factors a dense matrix in all those unknowns; Ragnar applies that matrix instead. At half size and half the cuts the dense way is cheap too. So most of the fall from days comes from the mirror symmetry, which the archive had guessed at (10 to 30 times). The new method pays at larger sizes and heavier cutting.
- **Heavy cutting is dearer than counted.** On my wall-like averages at 64 unknowns a first-age map took 0.3 to 0.6 s (old: 4.8 s), against his 0.045. His start with 3 spare columns was too few there; my second try with 15 is in the time.
- **Same M:** shown three ways: my certificate, my gap between least value and bound (at most 6e-8 of S), and a full solve in n² unknowns for four small cases (at most 24 motions; M within 2e-5).
- **A miss by the letter.** Mark 1b asks energy taken within 1e-3. At the last age of one case it differs by 2.5%, but there only 8e-5 is taken, against 0.19 at first. Elsewhere at most 2e-3. (At half channel M itself differs by up to 1e-3 in motions that hardly count; survivors by 2e-5.) My mark should have allowed for almost nothing taken.
- **Cuts at the first age, 48 / 96 / 144 heights:** smooth averages 12/13/13 and 13/13/13; rough ones 10/14/20 and 10/16/18. So the number stands still once the averages are resolved, and only then.
- **Ages:** the cap must act at every moment. Ten steps to one drain time are within 0.4% of eighty, five within 0.7%. His 30 ages are enough for this part.

## 2. Compressed heights (t2v*.log, t2c.log)
Made up: two velocity components, structures from 8 wall units to the half gap, lift-up, decay and carrying; 10 to 13% of the survivors' energy is taken by the cap.
**My first setting was no test** (0.1% taken) and was replaced, by looking at the uncompressed reference only; both runs are kept. I had asked for cuts in three height decades at 5000 and got two.
Blocks cut to low rank at 1e-3, border 1e-6; worst of the cases:

| Re_tau | Demand broken by | Stress profile | Energy taken | Forced motion | Stored pairs, one parity | Cuts, true -> compressed |
|---|---|---|---|---|---|---|
| 180 | 0.10% | 0.07% | 0.11% | 0.42% | 672 | 7-9 -> 8-10 |
| 1000 | 0.10% | 0.13% | 0.50% | 0.75% | 2970 | 7-11 -> 8-14 |
| 5000 | 0.11% | 0.10%; **5.3% near the wall in one case** | 0.48% | 0.75% | 10 200 | 7-13 -> 13-19 |

- **Does spoiling the nearly empty motions matter? Hardly.** Compression makes some of them slightly negative and adds false cuts, up to twice as many. They carry almost nothing, so the answer stays.
- *The 5.3%:* survivors there keep 0.7% of the present stress, and the reference itself moves 3% with its border. Against the present stress the miss is about 0.04%. At 1e-4 it is 1.7%.
- **What does spoil it: leaving motions out too early.** With the border raised to the compression error (1e-3), stress is off by up to 120% near the wall and forced motion by 5 to 7%. Even without compression a border of 1e-4 costs 2.4% in forced motion (near the wall 6.8%). *Rule: border at 1e-5 or below, whatever the compression.*
- **Values at chosen points, interpolated** (his way): with his bare number of points the demand is broken by up to 34%. With three times as many, stress is right to 0.4% at 1000, but with cuts at every height the demand is still broken by 5 to 10% and energy taken by up to 3%. Low-rank blocks are the better form.
- **Store grows as Re^0.86, then Re^0.77,** not as his Re^0.4: by my mark a fail of the assumed growth, not of compression.
- **Good news:** motions above the border grow as 36, 52, 67 while unknowns grow as 64, 212, 656. The map took 0.4, 0.55, 0.9 s, not N³. The cap needs no compression of its own.

## 3. The count by hand
| Factor in count.py | Finding |
|---|---|
| Exchange, 100 transforms per pair and age | Fair: I count 81 (27 forward, 54 back) |
| Fading, another 100 | About three times too many: I count 20 to 40 |
| **Products at the points** | **Missing.** 0.3 to 0.8 of the transform's time |
| **Transform, 19 waves and 40 points** | **Too coarse** when gain and loss must cancel at early ages (t3.log). 24 and 100 give 0.9%: 6.7 times the operations, 3.4 times the assumed time. The error jumps about with the settings; mine is a plain cubic spline, a better basis may need less |
| His check B | Interpolated the *logarithm* of R. That isn't linear, so it can't be combined with a separable transform. It shows that 19 waves can hold R, not that the sum can be done so |
| Memory | Fair; 1% of the total |
| Cap | Time fair for light cutting, up to ten times short for heavy. Its N³ growth is far too high |
| Pairs of heights when compressed | Too few by 1 to 4 |

**Phase.** Where all three legs are at height y the phases multiply to 1. But the exchange needs swirl k at y1 with p and q at y. What is left is exp(-i k_x [U(y1) - U(y)] t). It is the same for all partners, so it does come out of the sum, exactly. It doesn't vanish: the ages must still follow it, and so must the comparison S <= R. The harm is mild, as the two heights lie within about one swirl size.
**Evaluations.** From a coarse start 10% off, 10 evaluations need each round to cut the error by a fifth, 30 by a fourteenth. Slow layers may not. A Newton step costs one evaluation for each inner step. 10 to 30 is a hope; the archive's 100 isn't refuted.
**Numerics or a change of the equation?** The rank form is the same problem, spare choice for singular S included. Border and compression are numerics *if* the border is shown to settle, which it does here. Mirror symmetry is exact only for mirror-symmetric states: it can't see others. Nothing in the card changes the equation unseen.

## 4. The line
Under the rule already in marks.md, section 4, **1c is "between"**: middle 21, above the 2.4 for its growth, below the stop at 30, with a range that crosses both. That asks for a cheaper way, or a timing of ten steps, before a wall solve. No new line is needed to say so.
Recommended, each defensible before anyone saw a number:
1. **Keep the total** (23 000 core hours, 30 per solve on average). It comes from machines and days, not from a form.
2. **Count time on the machine that will do the work.** A step that has been timed counts as timed; anything else counts at 1e9 a second. Same for every form, back to the earlier ones.
3. **Count each prescribed solve at its own cost,** coarse ones cheaper, restarts by the evaluations they need. His 2.5 full-price solves aren't shown; two starts on the fine grid plus coarse and tighter ones look like 3 to 5 instead of 8. This eases the line by about 2 for all forms, and doesn't bring 1c under it.
   Don't set a line from this closure's growth or its hours.
The nearer obstacle is another line there: ten solves at Re_tau 700 within 500 core hours. By my middle they take about 840, by his 220.

## 5. Corrected cost, core hours for one steady solve (cost.py)
Low: 10 evaluations, light cuts. Middle: 18. High: 30, heavy cuts, no saving from fewer transforms.
| | Re_tau 180 | 1000 | 5000 | Growth |
|---|---|---|---|---|
| Card, timed speeds | 3 to 15 (8) | 14 to 71 (34) | 44 to 195 (100) | 0.75 |
| **Corrected, timed speeds** | **6 to 82 (21)** | **19 to 400 (90)** | **130 to 2700 (610)** | **1.0** (0.8, then 1.2) |
| Corrected, at 1e9 a second | 38 to 570 (140) | 130 to 2000 (500) | 760 to 10 000 (2800) | 1.0 |
| Corrected, no cap, timed | 5 to 44 (15) | 16 to 300 (70) | 120 to 2400 (560) | 1.1 |

With 100 evaluations instead of 18 all middles are 5.6 times higher. With his transform made to work at its size, the exchange falls about 3 to 5 times and the middle at 180 to about 10.

**Worth another look if** a transform on log-spaced waves reaches 1% near 20 waves and 40 points; or a steady solve of any pair closure shows its number of evaluations.
**Not checked:** real averages from a solved state; many waves together; the memory G inside the exchange in compressed form (only its store: about as large as R's); positive energy after compression over many ages; finer sizes than half a structure; Reynolds numbers with real spectra; the papers. Test 2 has two draws at 180 and 1000, one at 5000; interpolation at 180 was skipped. For 144 heights I gave the archive's random generator more rows. **Computing:** about 8 minutes, one core. No flow solved or stepped; the repository is unchanged.
