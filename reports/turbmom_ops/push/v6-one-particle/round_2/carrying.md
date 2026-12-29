# What only version 6 has: the pair's own motion as the clock (Tyra, 29 December 2026). **UNSOUND as a derivation** ([judge](../../../judge/v6_carrying_clock_derivation.md), wordings bind)
> - "The first term is exact, holds no number and involves only the velocity difference g. It is reversible transport, not a loss of memory."
> - "F1c is a suggested form. Whether following two places fixes the usual constant is not known; the whole two-place distribution would have to be solved, and nothing shows that it picks one value."
> - "From a Gaussian start the first departure from T = tE is at t^3 (inviscid). Its advection and pressure parts can be computed; they overlap and partly cancel, so their sizes are not shares."

*First wrong step:* the count. The pair's own joint fourth averages are a further unknown, and in a steady range T_pair is zero, not an unknown. *Counterexample to "clock":* fluid turning as a solid has r/|g| = 1/Omega and forgets nothing. *Also false:* "pair averages at fixed places get sweeping wrong" (at one time they don't; two-time closures do).
**F1c is set aside; the measurement at the end is not made, since it wouldn't mean what I said.** Text as it stood:


**Why.** Oddlaug's F1 has a free constant *unless* something without a duration in it moves the pair's third averages. In a two-place equation there is such a thing, and it is exact:

    d f_2/dt = - g.grad_r f_2 - (push),     g = v' - v         (same averages everywhere)

A pair with relative velocity g leaves the distance r after about r/|g|. So lopsidedness made at r is carried off, and mixed with what comes from other distances, at a rate that comes from the pair itself.
**What is exact about it**
1. *No clock is put in,* and none can be: the rate is g/r.
2. *No sweeping.* A uniform ride adds the same to v and v'; g doesn't change, so it can't shorten the time. A slow large swirl enters by its velocity *difference* across r only. Pair averages at fixed places get this wrong and need special repair.
3. It holds all averages of the pair, two-place fourth averages included. A closure on averages has to model them.

**Tried against it (before asking a judge)**
- *It mixes, it doesn't forget.* Carrying alone can be run backwards; it makes finer and finer detail in g. Low averages can settle all the same, or come back. Not known which.
- *It needs the push to keep the fluid even.* Pairs carried without push crowd together. From a Gaussian start this begins at t⁴: at t² the density of pairs changes by ½ d_i d_j <g_i g_j> = 0 since <g_i g_j> has no divergence, and at t³ by third averages, zero at the start.
- *The part that is left is still a guess:* fourth averages at three places, inside the push. If the push's part of the forgetting is as large as the carrying's, the clock is only half exact.
- *Smooth large swirls:* there g goes as r, and r/|g| is one over the strain, the same at every small size. Right for fluid below the smallest swirls.

**The form this suggests (F1c).** Two places followed, exact carrying; push from Oddlaug's m and Q; three-place T = E[R]/(mu_k+mu_p+mu_q), with mu read from f_2's *own* third averages, which carrying moves; three-place fourth averages (joint part) set to zero. Round flow: one function mu(k), one function T_pair(k). The constant would then come out of the carrying.
*Not forced:* the sum of three rates; one rate a size; no joint fourth average; two places.  Also open: that mu(k) exists and is positive (question from version 3, see joint_part.md). **It is part version 2** (the trio form) and part version 6 (the clock). Ada should know.
**What has to be known first, cheaply:** *how much of the forgetting of the pair's third averages does carrying do, and how much the push?* From a Gaussian start this is a definite question: at order t³ the exact third average has a part from carrying two-place fourth averages and a part from the push's fourth averages at three places. If carrying does little, the clock isn't the pair's, and F1c is version 2 with a small correction.
