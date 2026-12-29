# Particles that carry impulse (C2), by hand (Tyra, 29 December 2026). **Judged with limits** ([report](../../../judge/v6_pair_at_r_derivation.md), findings 7 and 8); corrected after it. Nothing run
**What it is.** Let m = u + grad(phi), chosen so that pressure disappears:

    dm_i/dt + u.grad m_i + m_j d_i u_j = nu lap m_i + G_i,        u = P m   (P takes the part without divergence)

Exact in each flow. For chances of m at one place two averages are missing: **E[u|m]** and **E[m_j d_i u_j|m]**, beside the viscous one.

**What it gains.** u is *linear* in m elsewhere: E[u(x)|m] = integral of P(x-x') E[m(x')|m(x)=m]. With pressure the average of a *product* elsewhere was needed. So less is asked of the neighbour: only the average m around a particle, not its scatter. (The vorticity form of the chain has the same gain; Novikov 1968, not read.)

**What it doesn't gain.**
1. *The hidden patch is still there.* Give the patches of T1 an m with a gradient part, whose far flow differs between the shapes (with m = u it doesn't work; judge): same chances at n places, different E[u|m].
2. *Viscosity isn't exact at one place.* It is so only for jittering paths with one m each, whose average is the field. Whether the chances of a path's m settle is open (*my "never settle" had no argument*).
3. *phi needs a start and a wall condition that nothing in the flow fixes:* a choice.
4. **No hand-over at one place.** See the rule below.

> **A parity rule (judge's wording).** "In round turbulence, a rule that finds the chances at more places from the one-place chances of a vector and its pair averages, has one answer and treats v and -v alike gives no third averages. A rule that uses the equations' own rates is not of this kind."

*Withdrawn:* "no one-place vector rule can work" and "something odd must be followed". The equations themselves tell v from -v: from a Gaussian start third averages grow with a definite sign, at a rate made of pair averages.

*"The rule itself prefers a sign"* is the case of the meetings in K1: only fluid that approaches meets. That is a claim about direction in time, stated in words, and not a number.

**Outcome.** C2 is parked, not out. It gains linearity: only averages of m elsewhere are missing, not products. With one place it needs a rule that uses the equations' own rates.

## What the round taught, in one line each
- Least disorder thrown away, least push, likeliest neighbour: each "least" sets to zero exactly what turbulence does. A principle of *least anything* has to be told about the hand-over.
- What can carry it: a rule that prefers a direction in time (meetings), or the gradient. *Next, by hand:* can the rate of meetings and their length come from the pair of particles itself, for example from how fast two particles at distance r approach (then the length is r, followed, not chosen)?
