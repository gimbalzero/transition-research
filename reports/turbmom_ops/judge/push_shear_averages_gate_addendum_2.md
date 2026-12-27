# Second addendum to the gate of reading A: the exchange sum of start II (Gundula, 27 December 2026)
Read at b949af80: the lines of page.md on the exchange sum, `closures.py`, `check_sum.py` and its log, `early_closures_II.log`, `joined.c`, `joined.py`. **I met nothing of start I's outcome** and opened no file that could hold it.

**RULING: this doesn't end start II. It may go on once the short-age closures, solved on all waves without the mirror shortcut, meet the same line of 1e-12.** The miss (2.1e-12) stays recorded. The line isn't raised.

**1. What it is.** Not rounding of the sum: that would be about 1e-16 to 1e-15. Each trio cancels by itself, also with the cap. I solved a made-up start (26 equal waves, D = diag(.6, 1.3, 1), nu .1, labels 3, no plan cell; `add2/`), candidate with cap:

| Exchange sum | S = 0, 12 / 24 ages to .2 | S = 3, 12 / 24 / 48 ages to .2 |
|---|---|---|
| mirror, cap (as run) | 6e-14 / 2e-13 | 9e-14 / 3e-13 / 4e-13 |
| mirror, no cap | - | 1e-16 / 1e-16 / 1e-16 |
| **all waves, cap** | 1e-16 / 2e-16 | 1e-16 / 1e-16 / 2e-16 |
| mirror, cap's mixed entry cleared where n3 = 0 | 2e-16 / 1e-16 | 2e-16 / 2e-16 / - |

- *Cause:* waves with n3 = 0 are their own mirror image, so their averages may not mix x3 with the other direction. The cap finds its direction by a search. When the two averages it compares are nearly equal (gap 1e-3 to 1e-5), that direction is off by about 1e-6 and the map gets a mixed entry of up to 1e-10. The sum over mirrored pairs then no longer cancels. Shorter steps make the averages more alike, so it grows, as seen.
- *Harm:* averages with and without the mirror differed by at most 2e-12 of their change. M is read to .001.
- In the plan's own cell this cause is **likely, not shown.** The test in 3 decides it.

**2. What the line protects.** The energy that partners hand over must sum to zero. A miss means a wrong or lost trio, or a broken symmetry. Rounding on all waves stays far below 1e-12 (at most eps times some 800 terms, about 2e-13), so 1e-12 is right there and needs no loosening.
*Normalisation:* the runner's measure is sound (sum of |tr X| is .6 of the sum of all |X|) and stays for all solves. It can hide a miss at early ages, where X is small. So on all waves it is also read age by age.

**3. The line, exact words (C8, for both starts and all solves alike)**
> "Exchange sum: the largest |sum of tr X| over the ages, over the largest sum of |tr X|, is at most 1e-12 in every solve. A solve with the mirror shortcut that misses it is recorded as a miss, isn't used, and is repeated once on all waves with the same equations, cap, net and ages. The repeat must meet 1e-12 in this measure **and** age by age (|sum of tr X| over the sum of |tr X| at the same age, first age included). If it does, it takes the place of the first. If it misses either, reading A ends for that start, and with it the whole answer. No further repeat, no other line."

Before the first exact draw of start II:
1. All eight short-age solves (candidate and 1c; S tau0 = 0 and 4; 12 and 24 ages) are made on all waves, **for start II and for start I alike**, and must meet both measures. C8 of start II then uses the all-wave ones.
2. Candidate, d = 1, S tau0 = 4, 48 ages to 1.5 tau0, for each start: Y on all waves against Y with the mirror, |change|/|Y| <= **1e-6** at 1 and 1.5 tau0. That is a thousandth of the last digit M is printed with. It checks the mirrored solves the reading uses.
3. `joined.c` stays as it is, `cap2` included. Only the list of waves changes. Programs, hashes and logs are pushed first.

If start I misses 1 or 2: stop, tell the coordinator, and mark start I's reading as pending. The 216 full solves meet the line as it stands (at most 7e-13) and aren't repeated.

**4. Not changed.** All other conditions, the 16000 pairs and seeds 911 and 912, and "a second miss of M or of the half width ends that start".

**Not checked:** the plan's own cells (I ran no closure there); the cause at labels 4 and 8; 1c in my test, although its short-age log line for start II at S tau0 = 4 also reads 2e-12 at 24 ages; the size of the mirror's effect late in the full solves, which is why step 2 is there. No exact flow was run, nothing was refused, and the repository is unchanged.
