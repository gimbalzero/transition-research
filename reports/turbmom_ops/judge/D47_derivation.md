# Judge report: D47 (DERIVATION mode)

Stored verbatim. Derivation by the former `nonlocal` lead, branch `line/scalesource`, commit 42ecff8 (backlog I9).

## Report 1 (2026-12-11)

```
JUDGE REPORT  mode=DERIVATION  item=D47  commit=42ecff8
VERDICT: UNSOUND
The ν-free, single-intensity core (L1-L3) is correct. But the class named in the falsifier includes ν, and I built a closure in that class that fixes κ. The counterexample breaks A1, which the entry says no counterexample could do. The list of scale sources is only asserted to be exhaustive, and the class does not say whether spatial derivatives of the intensities count as members, so membership cannot always be decided.

FINDINGS (most serious first)
1. Counterexample inside the stated class (D47 §6, derivations.md:4118-4120; §3 "Viscosity supplies only ν/u_τ", :4090-4091). The falsifier's class is "τ, intensities, S and ν". I worked in plus units with z = κy⁺ and took ν_t = (q²/S)·G^p with G = νS/q² (the group L1 allows), p ≠ 0, h constant. Momentum then gives q⁺² = A z^{2β}, with β = p/(2−2p) ≠ 0. In the energy equation, production is 1/z and dissipation is a function of z alone. Diffusion appears as κ²·T(z), with T ∝ z^{4β−1} ≠ 0. I chose g(G) as a sum of two powers of G (positive, local), with one coefficient set by a target κ0, so that 1/z − D(z) + κ0²T(z) ≡ 0. A log layer with any κ ≠ κ0 then leaves a residual (κ²−κ0²)T(z) ≠ 0. So S = u_τ/(κ0 y) is a solution and no other κ gives one: κ is determinate. The price is intensities that drift with Reynolds number (q⁺ ∝ y⁺^β). Nothing in 𝒦 or A1-A3 excludes that, although it is unphysical. The claim that a counterexample "would break A2 or A3" is wrong: this one breaks A1, read as a statement about the closure (A1 is worded as a property of the flow). §8(c) admits the viscous case is "not worked out", yet §3 and §6 state it as settled. Done by hand algebra; I ran no script for it.
2. The list of sources is asserted, not proved (:4082-4091, "at high Re only these remain"). No argument shows the five sources exhaust the possibilities, and sources 3 and 4 are not defined as disjoint. Item 1 above is one omission (singular dependence on νS/q²). A second is a term in the second derivative of the intensities that is not a divergence. Write ∂y = (S/u_τ)∂ξ with ξ = U/u_τ. Then a term like (q³/S)q″ contains (S′/S)q_ξ, which equals S·(−κ q³q_ξ/u_τ²) in a log layer, so κ appears explicitly. I did not show that consistent solutions exist with varying anisotropy. Even so, item 2 of the list covers only "higher derivatives of the mean", not of the intensities.
3. Class membership is undecidable (:4074-4076, A3 :4098). The class never says whether gradients of τ or q_i are admitted, yet its own diffusion term uses ∂y q². By the ξ-substitution I checked: closures with first derivatives and divergence-form transport stay degenerate. Non-divergence second derivatives are not covered by L1, which counts no derivatives.
4. L2 is proved only for one intensity at constant q (script: Pi = q/u_τ only). "Several intensities add only more ratios" (:4076) is not checked. With n intensities, momentum fixes one combination and A2 no longer makes Π constant, so the diffusion terms do not drop out. I checked on paper that, under the ξ-substitution, the ν-free system with divergence-form transport is autonomous in ξ with no S left. So the conclusion holds there, but the entry's proof does not cover it.
5. Screen-grade numbers in a shared derivation (:4108-4113). "max/min 1.10-1.12" and "spreads 1.6 and 3.3" come from the I7 audition, which the backlog marks screen-grade with "numbers stay on the branch". They are used to explain a result ("which is why the coefficient was flat"). The disclaimer at :4114 does not cancel that use. The S3/S5 results (:4115-4116) are stated as fact with no screen-grade tag.
6. L4 fixes κ only for a given q (κ = C²(q/u_τ)³/c). The I7 energy equation is not checked, so "the source does supply the missing scale" is shown only for the momentum equation.
7. Citation: von Kármán 1930 (:4086) is not in reports/turbmom_ops/papers.md. Pope 2000 is.

WHAT I VERIFIED: I ran `tools/verify_logs.py --jobs 2 validation/turbmom_d47_scale_source.py`: OK at 42ecff8. I re-derived L1 (null space τ^(−1/2)q; with ν the second group is νS/τ, the same as νS/q² once τ ~ q²), the constant-q energy residual S·q²(m−g) in L2, L3, and the κ formula in L4. Pressure-strain (rapid ∝ Sq², slow ∝ εa_ij), time-derivative terms and Lagrangian history terms all vanish or stay homogeneous in S in steady parallel flow: no counterexample there. Anisotropy ratios with divergence transport: no counterexample (finding 4). The entry claims no prediction and calls itself a class statement: honest on that point.

WHAT THE RESULT MAY CLAIM: in a parallel constant-stress layer, a steady ν-free closure that is single-intensity and S-homogeneous (in which ν_t, ε and the diffusivities depend only on τ, q and S, with divergence-form transport) leaves κ undetermined. Under A2, either no equilibrium exists or every S(y) is a solution.

WHAT IT MAY NOT CLAIM: that the result holds for the class with ν; that the five (or four) sources are exhaustive; that a counterexample must break A2 or A3; that viscosity "cannot" fix the log layer; that the multi-intensity case is proved; anything supported by the I7 or S3/S5 numbers.

NOT CHECKED: whether the solutions in item 2 exist; the scout's corollary on velocity-difference criteria; the I7 branch and the nonlocal sketch files (not in this worktree's scope); prior-art novelty.

Files: /tmp/claude-0/s/755704392552/scratchpad/wt_d47/reports/turbmom_derivations.md (D47 at 4058-4135), /tmp/claude-0/s/755704392552/scratchpad/wt_d47/validation/turbmom_d47_scale_source.py and its .log.
```
