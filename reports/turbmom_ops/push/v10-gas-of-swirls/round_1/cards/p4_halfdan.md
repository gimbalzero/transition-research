GROWER REPORT  idea=P4 "Stress as a holding force"  commit=2cd8e23
Labels: [D] derived, [P] checked by program (screen-grade), [G] guessed/claimed, [M] from memory.

**Core.** Borrowing from a given mean shear is linear and exact. The mean flow takes a shape at which no disturbance that fits borrows more than the rest of the turbulence takes from it; the momentum current is whatever holds that shape. Nature would need: (a) a drain on each large disturbance that is simpler than the full nonlinear transfer and fixed by the surviving shapes, and (b) a turbulent mean that sits on that limit.
Everyday picture: a sandpile, with the critical slope computed instead of measured. Carried: shape by shape, earnings and losses.

**First question (what closes the drain).** [D] If the drain on every shape is worked out exactly, P_k + T_k - D_k = 0 holds for every shape in any steady state. Break-even then selects nothing. So the core has content only if the drain is a simpler object, and that is the claim. [D] The transfers sum to zero, so what drains the surviving shapes feeds others: the census of survivors is not the whole fluid.

**Form 1. Instant break-even; drain = the viscosity the mean flow itself feels.**
For every solenoidal u', no slip:  -∫ u'_i u'_j S_ij  <=  ∫ 2 ν_e s'_ij s'_ij ,  with equality for the shapes that carry the stress;
ν_e = ν + ν_t, ν_t defined by the mean balance (1-D: ν_e = τ/U'); and -<uv> = ν_t U' = sum over the equality shapes.
Claim [G]: a large disturbance cannot tell the rest of the turbulence from a thicker fluid, with the thickness the mean flow feels.
Choices: plain kinetic energy (forced: it is the only positive quadratic the nonlinear terms conserve [G, M]); "instant" (the only threshold without a number besides "for ever"); scalar ν_e (NOT forced); same ν_e for momentum and disturbance (NOT forced); which profile when many satisfy the inequality (NOT forced). Constants: none; calibration flows: none.
Log layer [D]: put U' = u_τ/(κy), ν_e = κ u_τ y. The problem is scale-free, and
  κ² = sup [ -∫ u v dy/y ] / [ ∫ y |∇u|² dy ]   at unit wavenumber.
[D] For ν_e linear in y, the forms ν|∇u|², 2ν s:s and ν ω² give the same drain. Away from the log layer they differ (by ν'' terms), a choice left open.
[P] **κ = 0.6243** (κ² = 0.38967). The maximum is at streamwise-uniform rolls (angles 75, 60, 45, 0 deg give 0.6145, 0.5853, 0.5366, 0.3533). v peaks at βy = 0.73; half the stress (weight dy/y) lies below βy = 0.26. The shapes slip at the wall in this outer limit (ν_e -> 0 there). A second discretisation with no slip at ln y = -8, -16, -32, -64 gives 0.5735, 0.6006, 0.6127, 0.6186, tending to 0.624 as 1/|ln y| [P].
The log law itself is no evidence: any constant-free closure gives it on dimensions. Only the number is.

**Form 2. "No shape may grow for ever" (same drain, spectrum instead of energy).**
Largest real part of  σ u' = L(U, ν_e) u'  equals zero.
[D] Streamwise-uniform shapes never grow (v only decays, u is driven by v), for any κ. [P, unconverged] Oblique shapes (0, 30, 60, 80 deg), κ from 0.4 down to 0.012: no growing mode at 12, 18, 24 functions; decay rates still move with resolution. So in the log layer alone this form picks no finite slope. With an inner layer it may; not computed. [M] Eddy-viscosity Orr-Sommerfeld studies (Reynolds and Tiederman 1967) found turbulent channel means stable with room to spare.

**Form 3. Drain made by the surviving shapes' own motion (a census integral over sizes).**
Survivors: a self-similar family, uniform in ln k (forced by constant stress). Each moves under the drain, and the viscosity they make is Taylor's integral ν_e(y) = Σ <v(t) v(0)> integrated over t at height y. v decays by M dv/dt = -κ u_τ A v (M energy, A dissipation; exact linear), so ∫v dt = A⁻¹M v0/(κ u_τ), and self-consistency is
  κ² = ∫ v (A⁻¹M v) ds/s²  /  ∫ (-u v) ds/s ,  s = ky.
No constant. Claim [G]: momentum is mixed as a tracer by the survivors. Choices not forced: Taylor's formula (pressure on the momentum ignored), Eulerian for Lagrangian time, the amplitude taken from the u/v ratio of Form 1's shape.
[P] With Form 1's shape: **κ_self = 0.5919** (single-time estimate 0.5963).
**This is the self-test of the core, and it does not close exactly:** break-even asks 0.624, the shapes' own mixing gives 0.592. With the second, the Form 1 shape still earns 11% more than it loses. How much the nearness means [P]: random v, each with its own best u, give κ_self 0.63 / 0.71 / 0.90 (5/50/95%), so an order-one agreement is cheap; random independent u, v give 0.35 to 3.0.

**Exact limits.** Change of frame: Galilean yes [D]; only strain enters. Rotating frame: the Coriolis force does no work, so **Forms 1 and 2-energy are blind to rotation in the threshold** [D]; Form 3 is not (v and u couple), not computed. No shear: nothing borrows, ν_t is not constrained (gap). Zero stress (centreline, jet axis): τ/U' is 0/0 (gap; needs the whole-width problem). No viscosity: the log result; ν enters only near the wall. Laminar: ν_t = 0 while no shape can break even [D]. Wall y³: shapes give uv ~ y³ [D]; that the whole ν_t does is [G], the near-wall problem (an inequality with contact set) was not solved. Vanishing in plain shear, so no plain-shear list can test it: Form 3's Coriolis coupling.

**A prediction that would surprise (and may well be wrong).** No steady wall layer can have dU+/dy+ above 1/(0.6243 y+) = 1.60/y+ at large y+: a steeper mean has disturbances that gain faster than the thickened fluid drains them. The slope constant at finite Reynolds number approaches this number only as 1/ln.
**Stated plainly:** the textbook κ of about 0.4 [M] is steeper than this bound. If it stands, shapes in real flow out-earn the mean's own viscosity by (0.624/0.4)² = 2.4, and Form 1 fails as written. A drain taken from only the smaller swirls should be weaker than ν_t and move κ further up [G].
**Second exposed point.** Form 1 makes laminar flow inadmissible above the energy Reynolds number (plane Couette 20.7, pipe about 81 [M]), while laminar flow is known to persist far above [M]. With no rest present, "the rest" takes only viscosity. Form 2 errs the opposite way (never leaves laminar in Couette or pipe [M]). The two constant-free thresholds bracket the fact; the core has not said what lies between.

**Reach.** Wall layers: κ computed; channel and pipe need the global contact problem (convex in ν_e where uv<0 [G]; which solution is meant is open). Jets, wakes, mixing layers: the same supremum over the layer width gives a pure number per family, none computed. 2-D/3-D: the inequality is already tensorial; the multiplier of the constraint is a covariance Σ a² u'u', so the stress is non-negative by construction [D], with ν_e still the weak scalar.

**What would kill.** Form 1: a measured or exact steady log layer with κ < 0.624; or a steady laminar flow above its energy Reynolds number counted against it. Form 2: a proof of no growth with the inner layer too (no finite slope). Form 3: a second equally exact writing of the self-made viscosity giving a different κ (expected: Taylor's form is one of several), or a Lagrangian version far from 0.59. Core: showing that any drain simple enough to leave break-even a real condition disagrees with the exact transfer it replaces, shape by shape, by order one; or that no unforced choice can be removed from "which mean flow".

**Missing.** A derivation of the drain operator from the equations (tensor, not scalar; memory, not instant); the rule picking one mean flow; the near-wall contact problem; Lagrangian time for Form 3; a free-shear number.

**Forms tried: 7** (3 carried, 4 dropped; 2 numerical variants not counted: no-slip basis, single-time estimate).
D1. Local pointwise break-even "U'y²/ν_e = R": R undefined without the variational problem; absorbed into Form 1.
D2. Weighted energy (to let rotation in): for streamwise-uniform shapes without rotation the best weight drives the threshold to zero, i.e. Form 2; the measure becomes a free choice.
D3. Full closed census with feeding and draining (random-coupling / direct-interaction): constant-free, but the Eulerian one is not right under sweeping (R1), and with the transfer complete break-even selects nothing. A Lagrangian version was not tried.
D4. Census with drain only (swirls compete, a_k >= 0, idle ones at loss): swirl on swirl would destroy energy.

**Comparisons I could not avoid.** Textbook κ about 0.4 and laminar persistence (memory); the brief's 0.53-0.77 for restricted models (0.624 and 0.592 fall inside; not used to set anything). No data file, score or wall flow was opened or solved.

**Questions for the librarian.** 1. Has the energy (not eigenvalue) criterion with ν_e = τ/U' been computed for a log layer or channel, by us or in print, and was 0.62 obtained? 2. Is there a judged record on scalar eddy-viscosity drain for disturbances versus the transfer measured or computed exactly? 3. Has a marginal-shapes-carry-the-stress construction (self-consistent quasilinear) been closed or dropped here, and on which assumption? 4. Any exact result on which member of the energy-stable set of means is selected (Malkus-Howard-Busse bounding)?

**Sources (all from memory, none opened; no web search, so novelty is unchecked).** Joseph, energy stability (plane Couette 20.7); Reynolds and Tiederman 1967; Malkus 1956 marginal stability; Taylor 1921 diffusion; Kraichnan direct interaction. Read: the packet, the two seed reports, choice.md, requirements.md, leads_v3_v4_common.md (in full).

Programs beside this card: hs.py (Form 1), fd.py (second discretisation), self_drain.py (Form 3), modal.py (Form 2), checks.py (random shapes, no-slip basis), shape.py.
