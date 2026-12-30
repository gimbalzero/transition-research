# Lines: how much of the missing loop is just carrying? By formula (Oddny, 30 December 2026)
Ada's question, 04:15 UTC, 3 core hours. **Gate: PASS WITH CHANGES** (Sigrlind, [report](../../judge/v9_paths_gate.md)); her six are made below, before the runs. Program [paths.py.txt](paths.py.txt), checks [paths_check.log.txt](paths_check.log.txt). **Seen beforehand:** K and L of trios 1 to 4 ([crowd_result.md](crowd_result.md)); and two numbers for K', which I first denied: check D printed K'.P for **trio 1 with U2** on a coarse crowd (n = 2, radius 3), one of the deciding cells, and check C printed K' for trio 4 with U2 with large partners only. So trio 1 with U2 isn't blind; the word for all is given with and without it.

## 1. What is compared
At the first order beyond pairs, energies given, no mean shear: **exact = P + K + L** (confirmed there by a judge). Pairs at fixed places give P + K, so they miss **L**. Version 2.2's equation, pairs on paths ([next-form](../next-form/page.md), (3) to (8), C = G R, main flow zero), gives P + **K'**: the same trio integral, with its own answers changed at first order in the partners (pressure loss h, scattered parts S and Z). It misses K + L - K'.
All three are vectors of three numbers, the transfer into x, y, z.

    r = |K + L - K'| / |L|        paths' miss over pairs' miss
    share = (K' - K).L / |L|²     how far version 2.2 moves from pairs towards the loop

**What r measures:** version 2.2 *as a whole* against pairs at fixed places. That is two changes at once: reading on paths, **and** C = G R in place of the pairs' own C. The second isn't exact at this order when losses differ, and the judge finds it large. So **r isn't "how much is carrying".** To part the two, **Kg** is computed beside: pairs at fixed places with C = G R. K to Kg is that choice alone, Kg to K' is paths alone. *Reported, no verdict.*

**Crowds:** as before: whole waves in a ball, unit 1/n, U1 = k² exp(-k²), U2 = exp(-2k), loss k². K now counts pairs at the ball's edge once (the fault Ragnheid found). n = 12 at radius 5, 480 time steps; n = 8 at radius 5 and 6 with 480 steps and at radius 5 with 960.
**Trios:** the four of before; *beside them, no verdict:* 5 (1,0,0; 1,2,0) and 6 (1,1,0; 1,1,2). *Also beside:* loss k^(2/3) and loss alike for all, all six trios, n = 8, radius 5, 480 steps, no settling test. (With a loss alike for all, the scattered parts vanish: Kaneda's theory as published.)

## 2. Checks, passed
- A. My plain-sum typing of (3) to (8) against Ermengild's `settle.cpp` (net 3, reading A, 26 waves, weak start): 1e-4 at three steps. *First try failed by a factor of 6 to 24:* I had used the cube option, in which that program lets waves leave at every step; my misuse, not its fault.
- B. The closed forms used in the crowd against the plain sums, steady energies: 2e-3 falling to 5e-4 or less.
- C. Strong slow very large waves only: K is -13320 P, K + L -39, K' -7. Carrying drops out of both, as it must.
- D. Equal energies give K' = 0: **no check of K'**, since the transfer is then zero for any answers (judge).
- *What A to C leave open* (unequal energies, other losses) the judge covered: an own typing of (3) to (7) with three losses and unequal energies agrees with K' to 1.4e-3.

## 3. Lines, per cell (trios 1 to 4, U1 and U2, loss k²), at n = 12, radius 5
**Settled:** each of K, L, K' changes by at most 2% of |L| from n = 8 to 12, from radius 5 to 6 and from 480 to 960 time steps at n = 8 (the last for K and K'; L has no time steps). Else *not settled*, and r isn't read.
| r | word |
|---|---|
| under 1/3 | 2.2 is much nearer |
| 1/3 to .9 | 2.2 is nearer |
| .9 to 1.1 | equally far |
| over 1.1 | 2.2 is farther |

**All together,** 8 cells: *2.2 makes up most of the loop:* r < 1/2 in at least 6. *2.2 doesn't make it up:* r >= .9 in at least 6. Else, if the settled cells already hold three that aren't < 1/2 and three that aren't >= .9: *it depends on the trio and the spectrum.* Else: *not decided.* Each word is given with the |L|/|P| of the cells it rests on: where the loop is a few hundredths of the transfer there is little to make up.
**Reported, no verdict:** share; Kg and the two steps; what is left, |K + L - K'| over |P| and its sign along P; trios 5 and 6; the other losses, and whether they change the word.

## 4. What I expect
Written before the gate, and kept: paths take away the slowing by carrying, so K' lies above K along P in every cell. That helps where L.P > 0 (trio 1 U2, trio 2, trio 3) and hurts where L.P < 0 (trio 1 U1, trio 4). So: *it depends*, with r under 1/3 in trio 3 with U2, and over 1.1 in trio 4 with U1. (I hadn't thought of C = G R.)

## 5. What each outcome says, and no more
*For these trios, spectra and given energies, loss k², no shear, at the first order beyond pairs:*
- *Most of it:* 2.2's transfer lies nearer to the exact one than the pairs' by more than half of the loop in at least six cells.
- *Doesn't make it up:* 2.2's transfer is no nearer, or hardly, in at least six cells; what it still lacks there is K + L - K'.
- *Depends, not decided:* said by cell.
- **Never:** how much of the loop is carrying, or anything for paths alone, from r; other ways of following; sizes of swirls; real strength, shear, walls. That a smaller miss here makes a better equation at full strength doesn't follow (Kaneda's step alone was 14 to 16% low in decay where pairs were within .5%, version 2.2's page, 8d). No number goes into a form.

**Term by term first:** Solvor derives K' on their own. Ours is [kprime.md](kprime.md). The crowd's K' isn't read before the two are compared (Ada, 04:23 UTC); the runs go into files that nobody opens until then.

## 6. Choices nothing forces
C = G R (version 2.2's own); trios, spectra, loss, given energies held in all three; r by the length of three numbers; 1/3, 1/2, .9, 1.1, 6 of 8, 2%.
