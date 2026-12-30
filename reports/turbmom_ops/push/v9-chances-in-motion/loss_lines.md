# Lines: what does the loss do in version 2.2's first correction? (Oddny, 30 December 2026)
Ada's question, 05:17 UTC: take 2.2's miss, split it into what stays at equal losses and what needs unequal ones, trace the second to one line of 2.2's derivation, name the assumption, no repair. For a gate. Programs [loss_split.py.txt](loss_split.py.txt), [pathdraws.cpp.txt](pathdraws.cpp.txt), reader [loss_read.py.txt](loss_read.py.txt). Not read: what versions 3 and 2.2 find in exact runs.

## 1. What 2.2 assumes at this order (by hand)
2.2's transfer of a trio is T = int G x G x G sigma(R): the *average answers* of the three swirls, multiplied, acting on the Gaussian source. It equals the pair integral with C = G R. At the first order beyond pairs the exact transfer differs from it in two places only:
1. **C = G R.** Exactly C = G R + D. D comes from trios that already hang together at the start and are carried on (next-form, section 2):

       dD_k/dt = - n_k D_k + P_k sum_q B_m [ int_0^t e^{-n_q r} dr ] e^{-n_m t} < i (k.u_q) u_m u_k* >,     m = k - q,  B_m = -(n_m - n_k)

   with the settled trio average at first order, S/(n_k + n_q + n_m), S its Gaussian source. **D needs unequal losses.**
2. **The trio's memory is the product of the three swirls' own memories.** Everything else of this order is a swirl of the trio meeting another swirl of the same trio through others: joint terms. They exist at equal losses too (the loop is one).

**The answers G themselves are not a third place, by draws:** the exact equations, order by order, with the fluid's own path shift (26 stirred waves with unequal energies, loss q²) give the average <u_k(t) on its path, u_k(0)*>. *That includes the check of D.* With loss q² the twelve averages agree with G R + D within 2.2 standard errors; without D they miss by 6 to 68. With loss alike D is zero and G R alone agrees, but for two values at the shortest ages (3.0 and 2.2 errors, at the coarser step). Log: [loss_check.log.txt](loss_check.log.txt).

So, exactly at this order: **miss of 2.2 = K + L - K' = D-part + joint part.** The joint part is found by subtraction.

## 2. Equal losses, how
Each trio is computed twice, with the same energies: with loss k², and with a loss alike for all waves whose sum over the trio's three waves is the same. Then the first-order transfer P is the same to the last digit, and

    M1 = miss with loss k²,   M0 = miss with loss alike,   loss part = M1 - M0 = D + [ joint(k²) - joint(alike) ].

*A choice:* other equal losses would split otherwise; this is the one that leaves P alone.

## 3. Runs
Trios 1 to 4, U1 and U2, as before; radius 5; n = 8 with 480 steps, n = 6 with 480, n = 8 with 960. Beside: loss k^(2/3), n = 8 only. At most 1.5 of the 1.9 core hours left.

## 4. Lines, per cell (vectors of three, lengths)
*Settled:* loss part, D and the rest change by at most 3% of |loss part| between n = 6 and 8 and between 480 and 960 steps. *No loss part:* |M1 - M0| < .1 |M1|.
| | word |
|---|---|
| rest after D under a third of the loss part | **C = G R** |
| D under a third of the loss part | **the trio's product** |
| else | both |

**All (8 cells, loss k²):** six or more with one word: *that assumption breaks.* More than two cells not settled or without loss part: *not decided.* Else: *not one line.*
**Reported, no verdict:** |M1|, |M0|, whether 2.2 with D put in comes nearer than pairs; B, the viscous part of the answers; loss k^(2/3).

## 5. Seen, expected, meaning
**Seen before:** K, L, K' for loss k² (paths_result.md) and at a loss alike of 1 (other size than here); D only on the check's 26 waves, where it is 3% of the change of G R at k = 1 and a quarter to more than all of it at k² = 3 late.
**I expect** the trio's product: D is small where the energy is.
**What it means.** *C = G R:* the fault is a missing piece of two-time average, one swirl at a time. *The trio's product:* with unequal losses three swirls that meet don't forget as three strangers; the loss acts on pieces bent within the trio. *Not one line:* said so.
**Not:** a repair; that the same fault rules at real strength, in shear or at walls; anything on the published theory's success. No number goes into a form.

## 6. Choices nothing forces
Equal losses by the same sum; vectors of three; a third, a tenth, 3%, six of eight; trios, spectra; putting D into the two C lines of the pair integral (the same place where 2.2 puts G R).
