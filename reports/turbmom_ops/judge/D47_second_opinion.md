# D47 second opinion

JUDGE REPORT mode=DERIVATION item=D47 commit=d6aad4718589ba3dad8894c7ac1ca9e33b538964

**VERDICT: SOUND WITH LIMITS.** The reduced overlap equations leave the shear free when the momentum equation fixes a unique positive intensity. The retained-viscosity example selects a logarithmic asymptote only on a particular solution branch.

## Findings

1. **The intensity-root step needs the uniqueness used in the proof.** D47 §§3–4 and `validation/turbmom_d47_scale_source.py:32–50` use A2 to infer constant q from Π²m(Π)=1. Strict monotonicity gives at most one root, and the no-root case has no solution. A2 says “monotone.” In the weak sense this allows a plateau at 1, so neither constant intensity nor zero intensity flux follows from A2 as literally written. The proof of the stated dichotomy covers the unique positive root case. The local statement also assumes S>0, where the specified coefficients proportional to 1/S are defined.

2. **The retained stress selects a formal asymptote within F1.** Taking τ in Π to be the imposed total shear uτ² in F1, I recover q⁺²=1−S⁺ and d(w²/2)/dS=2S(1−S)². On the decreasing C=0 branch, w∼−√2 S and S′∼−√2 S², giving κ=√2. The zero-flux wall imposes C=−1/6 and excludes this branch. In addition, writing r=1−S near the wall on C=0 gives w=−rr′/(1−r)→−1/√3 and q⁺²=r∼(2y⁺/√3)^½. If q is a physical RMS velocity, that is incompatible with smooth no-slip fluctuations, whose variance is at most quadratic in wall distance. The branch is a local example of asymptotic selection. It provides no physical wall-to-overlap solution.

3. **The deduction is local and conditional.** The dimensional null space and the cancellation of S follow once the allowed inputs and A0 are imposed. The closure’s dimensionless functions and the F1 choices are assumptions. No coefficient is calibrated. The curvature example yields a conditional κ for given q and leaves the energy equation open. The scale-source list is conjectural, and the first integral says nothing about selection by global boundary conditions or matching to an outer layer.

**What I ran.** Pinned replay of `validation/turbmom_d47_scale_source.py` passed. I checked the dimensional null space, constant-q cancellation, F1 first integral, asymptotes and wall condition against the entry and replay.

**What the result may claim.** Under A0, with an isolated admissible intensity root fixed throughout the layer, the stated local balances do not determine κ. Keeping molecular stress can select κ on a formal solution of those balances.

**What the result may not claim.** That every wall-distance-free model lacks a determinate log layer, or that F1 yields a physical turbulent solution from the wall.

**Not checked.** Other viscous constructions, global matched solutions, or multi-intensity transport. I knew the public synopsis and wrote this assessment before opening the first judge’s report.

## Differences from the first judge

I agree with the final SOUND WITH LIMITS verdict and the first judge’s A0 and zero-flux qualifications. The additional issues here are the distinction between weak monotonicity and a unique intensity root, and the explicit fourth-root behavior of the formal F1 intensity at the wall. The latter follows from the wall singularity the first judge identified.
