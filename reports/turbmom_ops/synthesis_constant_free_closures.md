# Constant-free one-point closures: an index of this week's judged claims (2026-12-18)

Status: an index of judged entries, revision 2. AUDIT: first version NOT UPHELD (`judge/synthesis_constant_free_audit_rev1.md`); revision 1
UPHELD WITH LIMITS (`judge/synthesis_constant_free_audit_rev2.md`); its two text fixes applied here. Nothing here is new evidence. It
collects, for each entry, the claim its standing judge reading allows. It makes **no general statement about
one-point closures**. Written at the owner's request after the 2026-12-18 change of direction (goal.md).

## The question

The goal (goal.md, owner decisions of 2026-12-16 and 2026-12-18) is one rule with no fitted number. Coefficients set by
the flow's own state are allowed. A number set so that a model reproduces a statistic of a reference flow counts as
fitted, whether the statistic is published or computed by our own code (two owner rulings, 2026-12-18).

## Per-entry claims (standing readings)

| Entry | Question | Standing verdict | May claim | May not claim |
|---|---|---|---|---|
| D80 | Can any k-ω-class member give both channel and plane Couette drag within ±3%? | SOUND WITH LIMITS (`judge/D80_derivation.md`, `_rev1.md`) | On the 3750 grid points of the frozen boxes (σ up to 4.0), with κ = 1/√(2π), the inner layer to y⁺ 100 from Couette DNS, channel Re_τ 2000 and Couette Re_τ 1975, no member has both **drag errors** within ±3%. The best Couette error is −5.3%, at a box corner. | Members off the grid or beyond σ 4; other κ or inner layers; other rows or Re; a mixing deficit of a stated size; **state-dependent coefficients**; "no two-equation model can" in general |
| D82 | Can the D81 host's numbers be set from canonical flows instead of chosen? | SOUND WITH LIMITS (`judge/D82_derivation_rev2.md`); closed by owner ruling (route b counts as fitting) | Exact algebra E82.1-E82.5; β* from uniform-shear DNS only to about ±24% (window drift); P82r stated with its fail rule (withdrawn, never evaluated) | That β*, α or σ are measured (fitted by ruling); a Re-independent log-layer a₁, or anything above Re_τ 4200; any prediction. **Unjudged §12 text:** S1 (stationary homogeneous shear forces β = αβ*, giving κ = 0 with the skeleton's log layer; its algebra is judged only as D79 E7, `judge/D79_derivation_rev1.md`) and "no steady canonical problem fixes any of the five numbers". **Reading only:** Baumert's set equals P/ε = 2, a₁ = 0.45, n = 1, which committed uniform-shear DNS do not support |
| D83 | Does the componentwise structure of the nonlinear term (robust marginality) fix the log-layer κ? | SOUND WITH LIMITS (`judge/D83_derivation_rev1.md`) | Within A78.1, A83.1 (free gradient part of the unknown feedback), A83.2 (static constant multipliers) and the natural wall condition, a static constant-multiplier componentwise certificate gives κ_S = κ_E (0.6243 L_ev0, 0.5643 L_ev1). Paper negative; the run is bookkeeping. (That the class itself collapses to the single-constraint class at oblique wavenumbers is the judge's own paper argument, finding 1, not part of the claim.) | That the componentwise structure of Navier-Stokes cannot fix κ; derivative-weighted (helicity) forms; a blind or experimental kill; a true robust threshold below κ_E |
| D84 | Do the exact limits listed in L84 fix κ in constant-coefficient one-point closures? | **UNSOUND** (`judge/D84_second_opinion.md`, different model family; stricter reading stands). First judge: SOUND WITH LIMITS (rev1-rev3) | The formal overlap scaling: κ² is proportional to the length-scale diffusion coefficient in the k-ε / k-ω and Rotta + IP forms (paper level for k-ε and Rotta + IP; SSG and TCL undecided), and κ is a free coefficient in mixing length and S-A. These identities are textbook (N0). Discrete numerical non-uniqueness under reduced tests: κ took values 0.29 to 0.49 (k-ω, σ* fixed; the joint σ* = σ family on one grid only; wall diagnostics on the fine grid only; decay from one integration) and 0.30 to 0.50 (S-A) | Joint satisfaction of L84 (the eddy-viscosity witness gives v² ~ y², not the exact y⁴; final-period exponent 5/2, not the listed 3/2; frame indifference not proved); an open interval of wall solutions; any class-wide impossibility; that non-identification within a family excludes a parameter-free member |

D81 (screen-grade only; host constants chosen, fact 64; `judge/D81_derivation_rev11.md` to `_rev13.md`), the
rapid-distortion stress series on the π-only k-ω host:
- Couette: K2c and K2d both gave NO VERDICT. All six time-accurate 2D-3C D81 jobs read drag errors inside ±3%
  (−1.80 to −2.66), but none is certified inside by more than U.
- Channel: K2c gave NO VERDICT, because of a numerical clip defect. The `hz_row` option (dae7c85) removes the clips (its check 1 PASS) but fails its realizability and 1% time-accuracy checks (2 and 3); it is unjudged, and the channel has not been rerun.
- No claim about the law, stability, uniqueness or 3D.

## Reading (hedged; not a theorem, and not part of any judged claim)

1. **D84 and D82, read together.** In the families where D84's overlap scaling holds (paper or solved level as in
   the table), κ depends on the length-scale diffusion coefficient. In k-ω it also depends on α, β and β*, which
   homogeneous shear does constrain. That is how S1, an unjudged §12 text whose algebra was judged as D79 E7, reaches
   κ = 0. Whether the limits of L84 themselves fix κ is **open**, because joint satisfaction was not shown. Whether
   any other exact limit fixes it is open too.
2. **Constant-coefficient closures only.** If κ in such a closure must come neither from a reference flow (fitted by
   ruling) nor from choice, an exact limit reaching the κ-carrying coefficients would be needed, and none was found
   this week. State-dependent coefficients, which goal.md allows, are outside every judged scope above. Nothing here
   bears on them.
3. **D83.** Given A83.1 (free gradient part of the feedback) and A83.2, componentwise energy weights did not improve
   on the energy method for this question.
4. **D81 (screen-grade, not evidence).** The time-averaged drag of the D81 roll state scattered by about 0.33 points
   between runs, two to three times the batch SE.

## What remains open (not ruled out by any judged claim above)

- Whether L84's own limits, satisfied jointly by a member of a family, fix κ (D84, second opinion: joint
  satisfaction was not shown).
- Whether the limits D84 lists as not covered (wall blocking, rapid distortion of inhomogeneous shear, flux
  realizability) fix κ.
- Derivative-weighted (helicity) structured stability criteria (D83 did not examine them).
- Closures with state-dependent coefficients.
- Resolved or symmetry-reduced simulation routes (scout 2026-12-18, charters 1 and 2). These are not one-point
  closures. Their cost on this hardware is the obstacle, and charter 2 needs an owner ruling on κ read from our own
  simulation.

## Sources

- `reports/turbmom_derivations.md`: D79 E7, D80, D81 §10.5-§10.7, D82 (§12 unjudged), D83, and D84 with its status note.
- `reports/turbmom_ops/judge/`: D79_derivation_rev1.md, D80_derivation.md, D80_derivation_rev1.md, D81_derivation_rev11-13.md, D82_derivation_rev1-2.md, D83_derivation_rev1.md, D84_derivation_rev1-3.md, D84_second_opinion.md, synthesis_constant_free_audit_rev1.md.
- `reports/turbmom_ops/second_opinion.md` (D84 row).
- `reports/turbmom_ops/ideas/scout_2026-12-18.md`.
- Prior art: `prior_art_reports/d84_kappa_impossibility_before.md`, `prior_art_reports/charter3_robust_marginality_before.md`.
