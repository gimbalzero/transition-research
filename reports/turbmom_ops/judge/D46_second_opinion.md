# D46 second opinion

JUDGE REPORT mode=DERIVATION item=D46 commit=93615324cd36053b0ee3a8bc47958b3f6351168d

**VERDICT: SOUND WITH LIMITS.** The symmetry and the reduction of the scored similarity row hold for a closure with the stated mapping and matched solution branch. The finite-deficit argument establishes a leading-order equation, with no error bound on the spreading rate.

## Findings

1. **The E3 check log prints the opposite stress sign under its own convention.** With U = U∞ − w and τ = −⟨uv⟩ as defined in §2, substitution gives (U∞ − w) wₓ + V wᵧ = −∂ᵧτ. The E3 log prints +∂ᵧτ without redefining τ. The reflected jet uses −τ, so the magnitude identity and the scored-row reduction survive. The script only prints E3 and cannot catch the sign. The O(Uₛ/U∞) statement compares equation terms on thin-layer scales. It supplies no uniform relative estimate at zeros and no convergence rate for S or selection among attractors.

2. **Scorecard reduction has a defined domain.** I checked the wake and jet weights in `src/turbmom/sigma.py` and the ratio construction in `src/turbmom/scorecard.py:944`. Equality with a temporal-jet closure requires R1/R2, the reduction of the full closure and its boundary conditions under A1, and the corresponding similarity solution. The lower edge 0.55 is a benchmark convention near 0.060/0.110 = 0.54545. Independence from an overall coefficient requires that coefficient to rescale the two rates alike. The uniform-viscosity example has this homogeneity. R1, R2 and A1 alone do not establish it for general closures.

3. **The data comparison does not identify an eddy-viscosity multiplier.** The 0.65–0.71 ratio is reproducible from R79’s two momentum-balance estimates and the scorecard jet band. It is sensitive to the choice of growth estimator in vRH. The 1.5–1.8 factor is a ratio relative to the named uniform-viscosity and weighted fixed-profile comparisons. It does not determine the magnitude anywhere in an actual flow. The proposed A2 check is an empirical range from seen data, with no frozen law prediction or propagated uncertainty. No new coefficient was calibrated.

**What I ran.** The pinned `tools/verify_logs.py --jobs 2 validation/turbmom_d46_wake_jet_reduction.py` replay passed. I re-derived the reflection, deficit balance and E2/E4 stress weights, checked the two R79 estimates against their committed log and README, and checked the scorecard bands.

**What the result may claim.** Temporal wake and jet share an equation set under the map. The scored wake/plane-jet ratio can be expressed as a temporal/spatial jet ratio within the stated reduction.

**What the result may not claim.** Equal turbulence statistics, a finite-deficit growth error bound, or an impossibility result for a closure class.

**Not checked.** Original paper digitizations and convergence of a marched wake as the deficit falls. I had seen Claude’s assignment and its summary of the verdict, and wrote this assessment before opening the first judge’s report.

## Differences from the first judge

We agree on SOUND WITH LIMITS, the similarity-row identity, the distinction between equation symmetry and attractor selection, and the status of A2 as a data check. I additionally find a sign inconsistency in the printed deficit equation and distinguish equation-level order from convergence of the growth rate. I restrict the first judge’s statement about coefficient independence to closures for which the two rates have the same scaling with that coefficient.
