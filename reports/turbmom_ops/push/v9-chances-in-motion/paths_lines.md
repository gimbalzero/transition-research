# Lines: how much of the missing loop is just carrying? By formula (Oddny, 30 December 2026)
Ada's question, 04:15 UTC, 3 core hours. For a gate before the runs. Program [paths.py.txt](paths.py.txt), checks [paths_check.log.txt](paths_check.log.txt). No crowd number for K' has been computed; K and L of trios 1 to 4 were seen in [crowd_result.md](crowd_result.md).

## 1. What is compared
At the first order beyond pairs, energies given, no mean shear: **exact = P + K + L** (confirmed there by a judge). Pairs at fixed places give P + K, so they miss **L**. Version 2.2's equation, pairs on paths ([next-form](../next-form/page.md), (3) to (8), C = G R, main flow zero), gives P + **K'**: the same trio integral, with its own answers changed at first order in the partners (pressure loss h, scattered parts S and Z). It misses K + L - K'.
All three are vectors of three numbers, the transfer into x, y, z.

    r = |K + L - K'| / |L|        paths' miss over pairs' miss
    share = (K' - K).L / |L|²     how much of the loop paths supply, along the loop

**Crowds:** as before: whole waves in a ball, unit 1/n, U1 = k² exp(-k²), U2 = exp(-2k), loss k². K now counts pairs at the ball's edge once (the fault Ragnheid found). n = 4, 6, 8, 12 at radius 5; n = 8 also at radius 6.
**Trios:** the four of before; *beside them, no verdict:* 5 (1,0,0; 1,2,0) and 6 (1,1,0; 1,1,2). *Also beside:* loss k^(2/3) and loss alike for all, all six trios, n = 8, radius 5. (With a loss alike for all, the scattered parts vanish: Kaneda's theory as published.)

## 2. Checks, passed
- A. My plain-sum typing of (3) to (8) against Ermengild's `settle.cpp` (net 3, reading A, 26 waves, weak start): 1e-4 at three steps. *First try failed by a factor of 6 to 24:* I had used the cube option, in which that program lets waves leave at every step; my misuse, not its fault.
- B. The closed forms used in the crowd against the plain sums, steady energies: 2e-3 falling to 5e-4 or less.
- C. Strong slow very large waves only: K is -13320 P, K + L -39, K' -7. Carrying drops out of both, as it must.
- D. Equal energies: K' = 0. Time steps halved: 2e-4.

## 3. Lines, per cell (trios 1 to 4, U1 and U2, loss k²), at n = 12, radius 5
**Settled:** each of K, L, K' changes by at most 2% of |L| from n = 8 to 12 and from radius 5 to 6 at n = 8. Else *not settled*, and r isn't read.
| r | word |
|---|---|
| under 1/3 | paths supply the loop |
| 1/3 to .9 | paths are nearer |
| .9 to 1.1 | no difference |
| over 1.1 | paths are farther |

**All together,** 8 cells: *the loop is mostly carrying:* r < 1/2 in at least 6. *Paths don't supply it:* r >= .9 in at least 6. Else: *it depends on the trio and the spectrum*, and on which.
**Reported, no verdict:** share; what is left, |K + L - K'| over |P| and its sign along P; trios 5 and 6; the other losses, and whether they change the word.

## 4. What I expect
Paths take away the slowing by carrying, so K' lies above K along P in every cell. That helps where L.P > 0 (trio 1 U2, trio 2, trio 3) and hurts where L.P < 0 (trio 1 U1, trio 4). So: *it depends*, with r under 1/3 in trio 3 with U2, and over 1.1 in trio 4 with U1.

## 5. What each outcome changes
- *Mostly carrying:* for smooth given energies, no shear, at this order, reading on paths is the right road, and what it leaves is small.
- *Paths don't supply it:* what pairs lack is a loop of like-sized swirls that no way of following them brings; its size is |K + L - K'|.
- *Depends:* said by trio.
- **Not in any case:** a verdict on version 2.2 at real strength, in shear or between walls; that a smaller miss at this order makes a better equation at full strength (Kaneda's step alone was 14 to 16% low in decay where pairs were within .5%, version 2.2's page 8d). No number goes into a form.

## 6. Choices nothing forces
Trios, spectra, loss, given energies held in all three; r by the length of three numbers; 1/3, 1/2, .9, 1.1, 6 of 8, 2%.
