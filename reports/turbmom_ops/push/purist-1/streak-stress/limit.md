# Why 2.2 blows up for a much wider streak: by hand, with a line before the run (Vivienne, 1 January 2027)
**JUDGED 1 January 2027: upheld with limits** ([report](../../../judge/purist_1_version_22_in_a_streak_audit.md)). The growth law stands (second program: ratios 1.37, 1.39). It doesn't show that a smooth start has no limit: one appears to exist. At finite width, and by hand for finite energy, the growth is bounded. Viscosity makes the link as well as shear.
Gudrid's run ([run/result.md](run/result.md)) is in: at s = S, St = 4 the answers grow without bound as the streak gets wider (d to 0). **Known to me when writing this:** all of that result. Unjudged.

**By hand** (k_x = 1, sum over q = +-d e_z, 2 D d^2 = s^2, d to 0). In (3) the term P B_m S_q has 1/d^2 in D. B_m at q = 0 gives nothing but through k.G_m = -q.G_m, so every term that is left has q once from B_m and once from G_(k+q). That leaves a *first derivative in the wave number, inside the memory*:

    dG(t,s)/dt = ... + s^2 (t-s) M d/dz int_s^t dr G(t,r) G(r,s),      M = P [ 2 e_z e_y^T + (k_y e_x - e_y) e_z^T ] / k^2

For a ripple exp(i zeta z) on G and a roughly constant G inside: h'' = i zeta mu s^2 tau h, mu an eigenvalue of M. One root always grows, whichever sign mu has: **exp( c s sqrt(|mu| zeta) tau^(3/2) ), finer ripples faster, no upper end.**
(Z has the derivative under one more time integral, so it is weaker. h has none.)
The exact average has no such link: in a uniform gradient each wave answers for itself.

**Claim.** In the limit of a much wider partner 2.2's equation for G is ill-posed: a ripple of any small size wins if it is fine enough. At finite d the growth stops at zeta about 1/d.

**Test.** s = .5, y0 = 2, to St = 4, d = .001. The linear motion is multiplied by 1 + eps cos(2 n theta), z = a tan(theta), eps = 1e-7. D(n) = largest change of G(St = 4, .) over eps, n = 8, 16, 32, 64.
**Line.** ln D rises at each doubling, and each rise is 1.2 to 1.7 times the one before (a square root gives 1.41; a power law 1; an ordinary exponential 2). Otherwise the claim fails as stated. The same with d = .125: the rises should shrink instead (1/d = 8).
**Free choices:** the wave, s, eps, where the ripple enters. **Can't say:** whether smooth starts have a smooth limit; such equations can have one and still be useless on a computer.

**Also run, no prediction, a look for the cause:** the fourth-order term in s of 2.2's E and F, with full and with linear answers inside the exchange, against the exact one.
