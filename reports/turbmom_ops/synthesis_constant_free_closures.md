# Why a constant-free one-point closure was not found (synthesis, 2026-12-18)

Status: synthesis of judged entries only; nothing here is new evidence. Each statement carries the scope its judge
allowed. Screen-grade items are marked. Written at the owner's request after the 2026-12-18 change of direction
(goal.md). Judge AUDIT of this file: pending.

## The question

Goal (goal.md, owner decisions 2026-12-16 and 2026-12-18): one rule for wall flows, jets, wakes and mixing layers
with no fitted number. A number set so that a model reproduces a statistic of a reference flow is fitted, whether
the statistic is published or computed by our own code (two owner rulings, 2026-12-18). This file collects what the
project learned, in four derivations judged this week, about whether a closed one-point moment closure (mixing
length, Spalart-Allmaras, k-ε / k-ω, Reynolds-stress transport) can meet that goal.

## What each entry established, within its scope

| Entry | Question | Standing verdict | What may be claimed | What may not |
|---|---|---|---|---|
| D80 | Can any k-ω-class member give both channel and plane Couette core mixing? | SOUND WITH LIMITS (two first-judge reports) | On the 3750 grid points of the frozen boxes (σ up to 4.0), with κ = 1/√(2π) and the inner layer to y⁺ 100 from Couette DNS, at channel Re_τ 2000 and Couette Re_τ 1975, no member has both drag errors within ±3%; the best Couette error is −5.3%, at a box corner | Anything off the grid, beyond σ 4, at other κ or with another inner layer; "no two-equation model can" in general |
| D82 | Can the D81 host's numbers be set from canonical flows instead of chosen? | SOUND WITH LIMITS (rev2), closed by owner ruling | Exact algebra E82.1-E82.5. Baumert's π-only set is equivalent to P/ε = 2, a₁ = 0.45 and decay exponent n = 1, which committed uniform-shear DNS contradict. **S1 (exact):** in a k-ω-type skeleton a statistically stationary homogeneous-shear state forces β = αβ*, and with the skeleton's log layer that forces κ = 0. No steady canonical problem fixes any of the five host numbers on its own | That β*, α, σ are measured (they are fitted by ruling); any prediction (P82, P82r withdrawn) |
| D83 | Does the componentwise structure of the nonlinear term (robust marginality) fix the log-layer κ? | SOUND WITH LIMITS | Within A78.1, A83.1 (unknown feedback with a free gradient part), A83.2 (static constant multipliers) and the natural wall condition, κ_S = κ_E = 0.6243 (L_ev0) and 0.5643 (L_ev1): componentwise weights collapse to the energy method at every oblique wavenumber. Paper negative; the run is bookkeeping | That the componentwise structure of Navier-Stokes cannot fix κ; derivative-weighted (helicity) forms were not examined |
| D84 | Do the exact limits listed in L84 fix κ in constant-coefficient one-point closures? | **UNSOUND** (second opinion, different model family; stricter reading stands). First judge: SOUND WITH LIMITS | The formal overlap scaling: κ² is proportional to the length-scale diffusion coefficient in k-ε, k-ω and Rotta + IP Reynolds-stress models, and κ is a free coefficient in mixing length and S-A (these identities are textbook, N0). Discrete numerical non-uniqueness: on the solved grids κ took values from 0.29 to 0.49 (k-ω) and 0.30 to 0.50 (S-A) | Joint satisfaction of L84 (the eddy-viscosity witness gives v² ~ y², not the exact y⁴; final-period exponent 5/2, not the listed 3/2; frame indifference not proved); an open interval of wall solutions; any class-wide impossibility |

Also this week, screen-grade only (host constants chosen, fact 64): D81 rapid-distortion stress series on the
π-only k-ω host. Its Couette rolls brought the drag error inside ±3% on every one of six time-accurate 2D-3C jobs
(−1.80 to −2.66), but K2c and K2d both gave NO VERDICT (seed and time-step tests; run-to-run scatter 0.33). Not
evidence for a law.

## What the four entries say together

Stated as a reading, not a theorem:

1. **In one-point closures the log-layer κ is carried by a coefficient that the homogeneous limits do not see.** D84's
   surviving content (the overlap scaling) and D82 S1 point the same way: the coefficients that rapid distortion,
   decay and stationary homogeneous shear constrain are not the ones κ depends on, and in the k-ω skeleton the
   stationary-shear constraint is incompatible with a log layer at all (κ = 0). Whether some exact limit that a given
   family can carry does fix κ is **open**: D84 did not establish the class statement.
2. **Fixing those coefficients from a canonical flow is fitting by the owner's rulings**, whether the canonical
   statistic is published (D82 route b) or computed by our own code (route c). So, under the goal as written, a
   constant-free one-point closure would need an exact limit that reaches the κ-carrying coefficient. None was found
   this week.
3. **A stability-criterion route did not supply one either** in its simplest structured form (D83): componentwise
   energy weights add nothing beyond the energy method once pressure is treated exactly.
4. **The route-independent fact is the scatter, not the closure.** In D81 the time-averaged drag of an unsteady roll
   state scattered by about a third of a point between runs; any future resolved or partly resolved route must budget
   for run-to-run scatter, not batch SE.

## What remains open (not ruled out by anything above)

- An exact limit, carried by a specific family, that reaches the length-scale diffusion coefficient (D84's open
  items: wall blocking, rapid distortion of inhomogeneous shear, flux realizability).
- Derivative-weighted (helicity) structured stability criteria (D83 not examined).
- Resolved or symmetry-reduced simulation routes (scout 2026-12-18 charters 1 and 2), which are not one-point
  closures; their cost on this hardware is the obstacle, and charter 2 needs an owner ruling on κ read from our own
  simulation.

## Sources

`reports/turbmom_derivations.md` (D80, D81 §10.5-§10.7, D82, D83, D84 and its status note);
`reports/turbmom_ops/judge/` (D80_derivation*.md, D82_derivation_rev1-2.md, D83_derivation_rev1.md,
D84_derivation_rev1-3.md, D84_second_opinion.md); `reports/turbmom_ops/second_opinion.md` (record row D84);
`reports/turbmom_ops/ideas/scout_2026-12-18.md`; prior art: `prior_art_reports/d84_kappa_impossibility_before.md`,
`prior_art_reports/charter3_robust_marginality_before.md`.
