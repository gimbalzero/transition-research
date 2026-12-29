# Card E
Numbers are rough, one hand, not checked.

## Claim
A group forgets at exactly the rate at which the swirls outside it are, at that moment, pulling its members out of shape with one another: the root mean square of their velocity gradient across the group, and nothing else of the carrying, counts.

## Picture
Three rowers in choppy water. Being swept downstream together costs them nothing. What costs them their common stroke is how hard the water is, just now, twisting one boat against the next.

## Forms
Swirls u_a, pair averages R, exchange T = <u_a u_j u_k>, S(R) the part of dT/dt built from the trio's own pair averages, L all linear motion. Γ is the loss rate.

- **A, one rate per trio.**
dT/dt = L T + S(R) - Γ T,  Γ² = Σ_{p not a, j, k} g_p R_p,
where g_p is the mean square velocity gradient of swirl p at unit energy, taken over the ground the trio covers. g_p is geometry.
- **B, one rate per member.** Γ = η_a + η_j + η_k, with η_a² = Σ_p g_p(a) R_p over the swirls outside the trio. Each member is pulled on its own ground.
- **C, the same read as a memory.**
T(t) = ∫^t exp(-∫_s^t Γ) e^{L(t-s)} S(R(s)) ds.
The record of past sharing fades by today's pull today and by yesterday's pull yesterday.

All three are offered for every state: any R, any moment, in a box or between walls. Between walls Γ joins heights through g_p and vanishes on the wall where the gradients do; this is not worked out.

## What it says about being carried
- **Very slow large carrier:** its common velocity counts for nothing. Its gradient counts, at its own strength. Being slow neither raises nor lowers that.
- **Like-sized one:** all of its gradient counts. No size is singled out; a swirl of any size enters the same sum with its own gradient.
- **Lasting streak:** its shear across the group counts as any other gradient does, for as long as it is there. How long it has been there does not enter.

## Rows M1 to M8
By hand.

| Row | A, B, C |
|---|---|
| M1 | Yes: one T per trio enters all three gains. |
| M2 | Yes: a uniform speed has no gradient, so Γ and S are untouched, whatever its law. |
| M3 | Yes: with A times c and u over c, A u is unchanged, so Γ is a rate of the same size; R goes as 1/c², T as 1/c³. |
| M4 | Yes: Γ stays finite, so over a vanishing time it takes nothing; linear motion runs back exactly. |
| M5 | Yes: T and the old pair averages do not jump, and S is built from old pair averages only. The newcomers are carriers, and enter Γ from that instant. |
| M6 | Gives no fourth averages: can't be tried. |
| M7 | Yes: Γ goes as e, so at finite time the memory goes to the linear one. |
| M8 | Gives no two-time average of the triple product: can't be tried. |

Also by hand: energy is kept trio by trio; equal energies without loss or forcing give no net exchange; a still flow stays still. Whether the averages stay possible from every start is not shown.

## Unknowns taken and given
Numbers followed: N energies and one T per trio. No histories. What is given: the card doesn't say.

## Choices, and what forces each
- The factor between pull and rate is taken as one. Nothing forces it.
- The pull is the whole gradient, turning included, not the stretching alone. The card doesn't say what forces it.
- A trio's own members do not count in its Γ, so that their exchange is not booked twice.
- Where "the ground the trio covers" is, for long waves against short. The card doesn't say what forces it.
- B against A. The card doesn't say what forces it.

## What was run
Not run. On paper only. Comparisons run: none. No wall flow and no scored flow solved.

## Surprising prediction
Take two carriers with the same mean square gradient, one a streak that lasts for ever and one renewed many times in a turnover. The trio forgets equally fast under both. Persistence, which is what most pictures of carrying turn on, has no say.

## What would count against it
A flow where the loss of a trio's shared part, at fixed gradient strength around it, changes with how long the carriers live.

## Weakest point
Nothing forces the factor one: the claim is that the pull is itself the rate, and a reader may hold that a rate proportional to the pull is as natural.
