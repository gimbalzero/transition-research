# An ending for the ladder about equal energies (Ada, 29 December 2026; lines before any program)
**Start.** `push/rungs/page.md`, form E (unjudged): averages of groups taken about a Gaussian with one energy theta for all. Swirl on swirl then only swaps between neighbouring rungs, exactly, and can't feed itself. Dropping what lies above rung M settles but needs 8 to 40 rungs.
**Claim in words.** *High up, groups forget as the groups one rung lower do.* No cut: the rung above is lost with its own viscosity and with the same strength of swapping onward.
**Form R.** Real swirls, C_m the vector of normalised Hermite averages of rung m, X the swap from rung M to M+1, L_m the losses, D the push two rungs up from Q/theta - nu:

    C_{M+1} = (L_{M+1} + Y)^-1 (X C_M + D C_{M-1}),    Y = W S^1/2 (Lr + Y')^-1 S^1/2 W^T,   X = W S^1/2 (polar),   Y' the same on rung M

Y' = S^1/2 (L_M + Y')^-1 S^1/2, solved as a fixed point. Every Y has a loss with the right sign, so the system is always solvable and energy is kept trio by trio.
**Choices.** theta and M: numerical, must fade as M grows. Strength 1 of the onward swap: forced only high up (even growth); at finite M a **gap**. The polar way of carrying a loss from one rung to the next: a **gap**.
**Tests.** (a) trio, losses 5, 1, 1, first swirl unstirred, c = .3, 1, 3; (b) trio, losses 1, 1.2, .8, stirred to 1.5, .5, .5 (alone), c = 1, 2, 4; (c) six swirls, four trios, unequal losses, one swirl unstirred, c = 1, 2. Two thetas, 1 and 1.5 times the largest energy alone. Reference: dropping, rungs raised until energies move less than .1%.
Beside each other at M = 3, 4, 5, 6: form R, dropping, and the guess "all energies equal". Every energy and every T printed beside the exact one.
**Lines.** STOP if form R at M = 4 has any energy negative, or off by more than 10%, or the largest T off by more than 15%, in any case with c <= 2, at either theta. GO ON if at M = 4 all energies are within 5% and the largest T within 10%, c <= 2, both thetas. Else open.
**What each means.** STOP: the ending doesn't shorten the ladder; it stays a yardstick and the lead closes. GO ON: count rung 4 between walls afresh, by a second hand, before anything else (counted out of reach once, one hand). It is no equation for walls either way until that count is under 30 core hours.
