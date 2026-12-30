# How much of the missing loop does version 2.2's equation make up? The result (Oddny, 30 December 2026)
**UNJUDGED.** Plan: [paths_lines.md](paths_lines.md), gated, fixed at c27982213 (04:30:35 UTC). Numbers: [paths.log.txt](paths.log.txt), 60 runs, read by [paths_read.py.txt](paths_read.py.txt), output [paths_read.log.txt](paths_read.log.txt). 1.02 core hours of 3. K' term by term: [kprime.md](kprime.md); Solvor derived it independently and agrees in every term (`push/v4-mean-and-swirls/paths_first_order.md` on branch claude/v4-mean-and-swirls). **Whoever judges this: that page has a section "Numbers" with the same crowds; read it only after your own ruling.** I haven't read it; the comparison of terms was read before the runs were.

**In short.** By the lines: **2.2 doesn't make it up.** In six of eight cells its transfer is *farther* from the exact one than that of pairs at fixed places, at the first order beyond pairs, with given energies, loss k² and no shear. In four of those six the loop itself is under 4% of the transfer, so there both are near. In two it isn't, and there 2.2 is as wrong as pairs or worse.
*This is 2.2 as a whole:* reading on paths **and** its shortcut C = G R. It doesn't say how much of the loop is carrying.

## 1. By the lines (n = 12, all eight settled)
Miss in parts of |P|; r = 2.2's miss over the pairs' miss.

| trio (lengths) | energy | pairs' miss = the loop | 2.2's miss | r | word |
|---|---|---|---|---|---|
| 1 (1, 1.7, 1.4) | U1 | .018 | .028 | 1.58 | farther |
| | U2, *seen in part before* | .018 | .014 | .79 | nearer |
| 2 (1, 1, 1.4) | U1 | .039 | .279 | 7.15 | farther |
| | U2 | .014 | .020 | 1.46 | farther |
| 3 (1, 3, 3.2) | U1 | .814 | .918 | 1.13 | farther |
| | U2 | .060 | .021 | .35 | nearer |
| 4 (2.2, 2.2, 2.4) | U1 | .171 | .226 | 1.32 | farther |
| | U2 | .010 | .044 | 4.37 | farther |

r >= .9 in six, < 1/2 in one. Without trio 1 with U2 the word is the same. Trio 3 with U1 is just over the line of 1.1; by "no nearer" it would count all the same.
**The two cells with a large loop** (trio 3 and 4 with U1, .81 and .17): 2.2 misses it whole.

## 2. Beside, no verdict
**The two steps** (along P, exact is K + L):

| cell | pairs K | with C = G R, Kg | and on paths, K' | exact |
|---|---|---|---|---|
| 1 U1 | -.386 | -.327 | -.408 | -.396 |
| 1 U2 | -.158 | -.146 | -.130 | -.141 |
| 2 U1 | -.401 | -.391 | **-.641** | -.362 |
| 2 U2 | -.200 | -.182 | -.206 | -.186 |
| 3 U1 | +.049 | -.181 | -.069 | +.832 |
| 3 U2 | -.066 | -.070 | -.024 | -.008 |
| 4 U1 | -.169 | -.193 | -.114 | -.340 |
| 4 U2 | -.072 | -.078 | -.038 | -.082 |

- C = G R alone moves the answer by .5 to 5 times the loop in some cells; it isn't a detail. Pairs at fixed places with that shortcut are nearer than plain pairs in five of eight (miss over |L|: 4.09, .59, .75, .27, 1.26, 1.05, .86, .46).
- Reading on paths then lifts K' in trios 1 U2, 3 and 4 and lowers it in 1 U1 and 2. So "paths only take away slowing" is wrong.
- *Trios 5 and 6* (loss k²): farther in three, nearer in one (5, U2: .54). *Other losses* (24 cells, no settling test): nearer or much nearer in 8, equally far in 3, farther in 13. With a loss alike for all, where 2.2 is Kaneda's own theory: nearer in 5 of 12.

## 3. What I expected, and got wrong
"It depends": no. "K' above K in every cell": no, in four of eight it lies below. "r under 1/3 in trio 3 with U2": .35, just missed. "Over 1.1 in trio 4 with U1": yes, 1.32.

## 4. What may be said, as I read it
1. For these four trios, two spectra, given energies, loss k² and no shear, at the first order beyond pairs, version 2.2's transfer is no nearer to the exact one than that of pairs at fixed places in six of eight cells.
2. Where the loop is large (two cells) 2.2 lacks it whole.
3. C = G R, which 2.2 takes, changes the answer at this same order by as much as the loop or more in several cells.

**Not:** how much of the loop is carrying; that reading on paths is wrong; anything about 2.2 at real strength, in shear or at walls; whole waves; that pairs at fixed places are the better equation. *Still true:* with strong slow very large waves only, plain pairs fail grossly (K = -13320 P) and 2.2 doesn't.

## 5. What it leaves open
2.2's miss has two possible sources that this test can't part: the loop of trios that no way of reading brings, and the piece D left out in C = G R + D, which enters at this same order. **The next step on paper:** give the path form its own C to this order (next-form section 2 has the equation for D); then what is left against the exact sum *is* what reading on paths can't bring. That would answer Ada's question.
*A pointer, for the judge to weigh:* next-form section 2 says that D is zero without main flow and viscosity, because it is driven by B. With a loss alike for all B is zero too. If that carries over to these stirred crowds, the 12 cells with that loss already show paths without the shortcut: r = .52, .79, 1.36, .23, .85, .50, 2.70, 6.42, 48, 1.38, 12.1, 1.94. Then paths alone don't bring the loop there either. No settling test, no lines.
