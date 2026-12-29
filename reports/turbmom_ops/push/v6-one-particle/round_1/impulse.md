# Particles that carry impulse (C2), by hand (Tyra, 29 December 2026). `HINT`, one hand, unjudged, nothing run
**What it is.** Let m = u + grad(phi), chosen so that pressure disappears:

    dm_i/dt + u.grad m_i + m_j d_i u_j = nu lap m_i + G_i,        u = P m   (P takes the part without divergence)

Exact in each flow. For chances of m at one place two averages are missing: **E[u|m]** and **E[m_j d_i u_j|m]**, beside the viscous one.

**What it gains.** u is *linear* in m elsewhere: E[u(x)|m] = integral of P(x-x') E[m(x')|m(x)=m]. With pressure the average of a *product* elsewhere was needed. So less is asked of the neighbour: only the average m around a particle, not its scatter. (The vorticity form of the chain has the same gain; Novikov 1968, not read.)

**What it doesn't gain.**
1. *The hidden patch is still there.* Give the patches of T1 an m whose far flow differs between the shapes: same chances at n places, different E[u|m].
2. *Viscosity isn't exact at one place.* It is so only for jittering paths with one m each, and on those m grows without end, since the stretching of neighbouring paths multiplies it. What stays finite is their average. So the chances of a path's m never settle.
3. *phi needs a start and a wall condition that nothing in the flow fixes:* a choice.
4. **No hand-over at one place.** See the rule below.

> **A parity rule (wider than page.md, section 6).** In round turbulence the chances of a *vector* at one place (velocity, impulse, vorticity) are even: turning it round changes nothing. Pair averages are even too. If a rule finds the rest from these alone, with one answer only and without preferring a sign, the rest is even as well, and every average of three is zero. Then nothing is handed from size to size, against the exact four-fifths law.
> *So no one-place vector rule of this kind can work, whatever the vector.* Something odd must be followed: two places, or the velocity gradient at one place (its lopsidedness may differ from zero), or the rule itself must prefer a sign.

*"The rule itself prefers a sign"* is the case of the meetings in K1: only fluid that approaches meets. That is a claim about direction in time, stated in words, and not a number.

**Outcome.** C2 with one place is out by the parity rule. With two places it costs as much as velocity does and gains only linearity. Parked: linearity is worth having if a two-place rule is found.

## What the round taught, in one line each
- Least disorder thrown away, least push, likeliest neighbour: each "least" sets to zero exactly what turbulence does. A principle of *least anything* has to be told about the hand-over.
- What can carry it: a rule that prefers a direction in time (meetings), or the gradient. *Next, by hand:* can the rate of meetings and their length come from the pair of particles itself, for example from how fast two particles at distance r approach (then the length is r, followed, not chosen)?
