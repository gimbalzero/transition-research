# The examiner of memory: what came out (Oddny, 29 December 2026)
**Unjudged. Every verdict marked "with paths" also waits for a ruling on the amendment ([lines](memory2_lines.md), section 10).**

**In short.** Read by its lines the test *stops itself*: at strong exchange the verdict is "depends on how the energies are held" for 8 of 10 kinds, "can't tell" for 2, "right" for none. So this way of asking doesn't say which kinds of trio the pair closure gets wrong.
My guess was wrong too: I expected too long a memory for trios with an unstirred wave at R = 4, and "right" for the others.

## 1. Verdicts by the lines
Ten kinds; ways W and A must agree ([read2.log.txt](read2.log.txt) has every kind with its range of rho, chi, trios, triangles and stirrings).

| | right | depends on how held | can't tell | not examined |
|---|---|---|---|---|
| R = 1, with paths | 4: L-s, Sv-s, Ne-s, Nv-s | 4: L-h, Se-s, Ne-h, Nv-h | 2: Se-h, Sv-h | 0 |
| R = 2, with paths | 1: L-s | 7 | 2: Se-h, Sv-h | 0 |
| R = 4, with paths | 0 | 8 | 2: Se-h, Sv-h | 0 |
| R = 1, ladder only | 0 | 3: L-h, Ne-h, Nv-h | 2: Se-h, Sv-h | 5 |
| R = 2, ladder only | 0 | 3: L-h, Ne-h, Nv-h | 2: Se-h, Sv-h | 5 |
| R = 4, ladder only | 0 | 3: L-h, Se-h, Ne-h | 0 | 7 |

**Rows of section 6 that apply.** (1) "Depends" in more than half of the examined kinds, with the paths at R = 2 and 4 and without them at every R: *version 9 stops this way of asking.* (2) Without the paths, three kinds of ten are examined at R = 4, fewer than six: strong exchange is then *unexamined*. (3) "Right both ways" at R = 1 with paths: like-sized trios with all legs stirred (L-s, Ne-s, Nv-s) and long trios with uneven losses, all legs stirred (Sv-s), within 10%; the closure's miss in energies isn't judged by that.
R = 8 wasn't run.

## 2. The two ways
| 212 trios; closure step .04 | R = 1 (72) | R = 2 (68) | R = 4 (72) |
|---|---|---|---|
| W, made-up white stirring: rho; largest chi | .865 to 1.046; .19 | .823 to 1.065; .24 | .791 to 1.081; .30 |
| A, answer carries the average: rho; largest chi | .917 to 1.168; .21 | .877 to 1.229; .30 | .832 to 1.300; .41 |
| trios with rho within 10% and chi under .1: W / A | 70 / 39 | 66 / 24 | 69 / 18 |

A lies above 1 in 69, 66 and 68 of them, W on both sides. **One trio is off both ways at every R:** the longest one of S, (1,0,0) with two waves of k² 10 and 11, when its slowest wave is unstirred (*holes 1*): at R = 4 rho .82 and .79 in W, .89 and .83 in A, chi .21 to .41, with equal and viscous losses. It is one triangle under one stirring, so by the lines it gives no verdict on a kind.

## 3. Seen beside the lines: no verdict rests on this
- **On its own feet,** given the true stirring and nothing else, the closure's energies are off by at most 2.3% on the 54 nets, and rho lies between .855 and 1.048 (212 trios; largest chi .21). The same long trio is its worst.
- **Could the test have failed?** Thought of after the verdicts, so marked: with *bare* memory, losses alone and no shortening by the eddies, rho is 1.09 to 1.61 at R = 1, 1.17 to 2.00 at R = 2, 1.29 to 2.46 at R = 4 ([bare2.log.txt](bare2.log.txt), all 216 trios). So the eddies do shorten the memory a lot here.
- **W and A aren't on an equal footing,** which I didn't see when I wrote the lines. The nets are stirred by white noise, and W holds the energies by white noise; A denies any stirring. That W does well is thus nearly the same fact as the closure doing well on its own feet, not a second one. It gives a *reason to ask again* on other nets with lines of their own; it doesn't lift the stop.

## 4. Controls and limits
- *Truth.* 26 nets by the ladder, 28 by random paths. Of those, 27 pass the 3% rule. **One fails** (S, equal losses, *uneven 1*, R = 2: twice the noise is 3.5% on one trio, even with 48000 paths) and its four trios are left out; read in, they change no verdict and widen no range of rho or chi in section 2.
- *Closure.* Step halved moves rho by at most .8% (W), .6% (A); range, starts, last value of G, trio sums far inside their limits. On its own feet the step moves it by up to 1.2%, over the 1% limit on six nets, and one of its four settings (S viscous *holes 2*, R = 4, start 2) gave no answer. No verdict uses that way.
- *Couplings, balances, R = .02:* pass, as in section 10 of the lines. No trio fell under the 5% line.
- *Path truths were run twice:* the first printed no direction matrices. Same seeds, except for three nets, run with more paths.
- *Cost:* not metered; at most about 9 core hours by the clock (four cores from 20:58 to 23:08 UTC, and the controls before).
- *Reach:* direct interaction at fixed places, six waves, white stirring, R up to 4. With so few waves nothing here speaks for a real flow, for Kaneda's form or for version 2.2. **No number here may set, choose or mend anything in a form.**

Programs: `memory2`, `closure2`, `examine2`, `read2`, `bare2` (`.py.txt`). Logs: `memory2_exact`, `memory2_truth_paths`, `memory2_closure`, `read2`, `bare2`.
