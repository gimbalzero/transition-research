# Lines: what does the loss do in version 2.2's first correction? (Oddny, 30 December 2026)
Ada's question, 05:17 UTC: take 2.2's miss, split it into what stays at equal losses and what needs unequal ones, trace the second to one line of 2.2's derivation, name the assumption, no repair. **Gate: PASS WITH CHANGES** (Solbjorg, [report](../../judge/v9_loss_gate.md)); her seven are made below, before the runs. Programs [loss_split.py.txt](loss_split.py.txt), [pathdraws.cpp.txt](pathdraws.cpp.txt), reader [loss_read.py.txt](loss_read.py.txt). Not read: what versions 3 and 2.2 find in exact runs.

## 1. What 2.2 assumes at this order (by hand)
2.2's transfer of a trio is T = int G x G x G sigma(R): the *average answers* of the three swirls, multiplied, acting on the Gaussian source. It equals the pair integral with C = G R. This page takes one known piece out of its miss, D, and calls all that is left **everything else**, found by subtraction:
1. **C = G R.** Exactly C = G R + D. D comes from trios that already hang together at the start and are carried on (next-form, section 2):

       dD_k/dt = - n_k D_k + P_k sum_q B_m [ int_0^t e^{-n_q r} dr ] e^{-n_m t} < i (k.u_q) u_m u_k* >,     m = k - q,  B_m = -(n_m - n_k)

   with the settled trio average at first order, S/(n_k + n_q + n_m), S its Gaussian source. **D needs unequal losses.**
2. **Everything else** is at least four things, not parted here: answers multiplied as if the three were strangers; the Gaussian source; foursomes that hang together at the start; viscous terms of reading the trio on paths. Some exist at equal losses too (the loop does).

**Where D goes.** Into the two C lines of the pair integral. *Reason:* at this order each term of the exact trio average is one swirl's answer times two averages, so a change of an average belongs there. *Not forced for 2.2's own form:* one could put C/R into all three memories instead. That number is reported beside, no verdict; the judge finds it very different on free trios.

**Check by draws of G R + D:** the exact equations, order by order, with the fluid's own path shift (26 stirred waves with unequal energies). With loss q² the twelve averages agree with G R + D within 2.2 standard errors; without D they miss by 6 to 68. With loss alike D is zero and G R alone agrees, but for two values at the shortest ages (3.0 and 2.2 errors, at the coarser step; with the finer step the judge finds all within 2.3). The draws test the sum; G alone rests on next-form's judged derivation. Log: [loss_check.log.txt](loss_check.log.txt).

    miss of 2.2 = K + L - K' = D-part + everything else

## 2. Equal losses, how
Each trio is computed twice, with the same energies: with loss k², and with a loss alike for all waves whose sum over the trio's three waves is the same. Then the first-order transfer P is the same (2e-5, time grids), and

    M1 = miss with loss k²,   M0 = miss with loss alike,   loss part = M1 - M0 = D + [ everything else at k² less the same alike ].

*A choice, and the word can hang on it:* the miss at a loss c alike for all goes as c^-3. A large c makes the loss part the whole miss, a small one makes D look like nothing. So each cell's word at half and twice the mean loss is given beside, no verdict.

## 3. Runs
Trios 1 to 4, U1 and U2, loss k², as before; n = 8 at radius 5 with 480 steps; beside it n = 6, radius 6, and 960 steps. About 1.4 of the 1.7 core hours left. Loss k^(2/3) is dropped.

## 4. Lines, per cell (vectors of three, lengths)
*Every word is about the loss part at c = the trio's mean loss, with D in the C lines.*
*Settled:* loss part, D and everything else change by at most 3% of |loss part| from n = 6 to 8, from radius 5 to 6, and from 480 to 960 steps; a missing or unreadable number is not settled. *No loss part:* |M1 - M0| < .1 |M1|.
| | word |
|---|---|
| what is left after D is under a third of the loss part | **D** |
| D is under a third of the loss part | **the rest** |
| else | both |

**All (8 cells):** six or more "D": *the loss part is D.* Six or more "the rest": *the loss part is not D.* More than two not settled or without loss part: *not decided.* Else, six "both" included: *not one word.*
**Reported, no verdict, and free of c:** |D| beside 2.2's miss; 2.2's miss with D put in, beside the pairs' miss.

## 5. Seen, expected, meaning
**Seen before:** paths.log.txt holds loss k² and a loss of 1 alike for all eight cells. By the c^-3 rule M1, M0 and the loss part follow from it, so **only D is new**. I haven't done that rescaling. D itself was seen only on the check's 26 waves (2 to 8% of the change of G R at k = 1; a quarter to more than all of it at k² = 3).
**I expect** "the rest": D is small where the energy is.
**What it means.** *Is D:* the loss's fault in 2.2, so split, is the dropped piece of the two-time average. *Is not D:* it lies in what 2.2 assumes besides C = G R; **which of the four isn't told.** *Not one word:* said so.
**Not:** that the failing assumption is identified by "not D"; anything about how swirls forget; a size free of c or of D's place; a repair; real strength, shear, walls, the published theory. No number goes into a form.

## 6. Choices nothing forces
The mean as the equal loss; D in the C lines; vectors of three; a third, a tenth, 3%, six of eight; trios, spectra.

## 7. A fault in the program, 30 December, 06:02 UTC, after the first reading
In trios 1 to 3 D came out as "not a number": an exponential overflowed at large ages (trio 1 to 3 have a wave with loss 1, so ages up to 12). By the rule every such cell is not settled, and the first reading is *not decided* ([loss_read_first_nan.log.txt](loss_read_first_nan.log.txt)). **Seen then:** all numbers of trio 4, and M1, M0 and the loss part of the rest; not D there. **Changed:** one function, written from the slower of the two losses; nothing in lines, nets or steps. D alone is run again for all eight cells (`Donly`); trio 4 must come out as before.
