# Rough walls for version 2: D90 reworked

**Status: the fully rough part is D90 revision 1 (`../../turbmom_derivations.md`), judged SOUND WITH LIMITS. That entry governs where this page differs: R4, R9 and R10 are not met, all 13 roughness rows are
calibration (SPEC section 9, which also bars the sand relation and any other number from rough-wall data), and the shift puts the log law's origin at y = −δ (its section 11). **D90 revision 2** replaces the form (judged SOUND WITH LIMITS) and is the one
rough form for version 2; revision 1 is superseded, not refuted. Screens and their count are in the coordinator's register, `b1d/versions.md` on its branch (436 in all on 2026-12-22). The transition is an open gap.**
It follows [rough_wall.md](rough_wall.md) (D90, [judged](../judge/D90_derivation.md)
SOUND WITH LIMITS). Screens: [plan](../b1d/screen_rough_plan.md), [results](../b1d/screen_rough.md). No benchmark row was solved and nothing was compared
with a row's target. All numbers are screen-grade.

## 0. Where it stands

| Part | State |
|---|---|
| Fully rough walls (7 rows) | a defined form with one imported number, B_s = 8.5. It is the simplest form, **not distinguished from its rivals** |
| Transitional walls (6 rows) | **no form**, printed as "cannot run", which counts as not passed: an open gap. The one chosen (sand's law for every surface) failed the line written for it; four rival laws failed the same line |
| Flows | channel, pipe, annulus, Couette flow, two different walls: two independent codes agree within 10⁻⁶ on 31 cases ([log](../../../validation/turbmom_rough_two_codes.log)) |
| Blind prediction | section 6: a fully rough one with no blind source found yet |

## 1. The judge's eight findings

| # | Finding | Answer |
|---|---|---|
| 1 | E-shift, E-rough and E-smooth need A135; l(0)/k_s is not exact | Accepted. Section 3 keeps only what holds without A135; the rest is in section 5 |
| 2 | "No new constant" was unfair; R9 not discussed; Colebrook wrong at the smooth end | Accepted. Constants are counted in section 4. **R9 is not met**: k_s comes from measured drag. Colebrook is dropped; section 3 gives a reason that uses no data |
| 3 | No fully rough row is a blind test; no law in k_s alone is known to fit all surfaces | Accepted, and now shown for one pair: at k_s⁺ 14, sand's fit and one cube surface differ by about 1.0 in ΔU⁺ (S-ROUGH-B), given the source's k_s |
| 4 | S1's miss is the form's own δ/(κy), not low Reynolds number | Accepted. It is a property of the form. S-ROUGH-A finds the same size in added length, changed damping and k-ω, to within 0.17 |
| 5 | P90 doesn't test this form | Accepted, and wider than the judge said: at equal ΔU⁺ no friction or outer-velocity measurement does |
| 6 | Entry conditions for a version not met | Pipe, annulus and Couette flow now have a form and a code. B_s is approved by the coordinator as an imported constant, provisionally, until judged. **Owed:** the prediction for the 7 rows, made at the freeze gate of version 2 by the row runner, with no comparison shown |
| 7 | What k_s means differs by source | Carried as an input uncertainty; nothing is converted |
| 8 | Meyer 1979 is not blind | Not used |

## 2. Equations

Mean momentum, averaged in time and along the wall. Above the highest element the total stress follows from the pressure gradient alone: linear in y in a
plane channel, τ_w(1 − y/R) in a pipe, a r + b/r in an annulus, constant in Couette flow. y starts at a zero plane that the case supplies, and τ_w is
that stress carried down to it. The layer among the elements, where drag acts on them, is not resolved.

## 3. What follows without a closure

- **Momentum:** the stress laws above.
- **Dimensions:** near the wall U⁺ depends on y⁺, k⁺ and the surface's shape. When viscosity no longer matters, the log intercept against y/k is a number for each
  shape. k_s absorbs that number; this is its definition. Nothing fixes ΔU⁺ at finite k⁺.
- **Small roughness (conditional).** *If* the surface is statistically isotropic in the wall plane and the mean flow responds smoothly to a small change of
  its wall condition, ΔU⁺ has no term linear in k⁺.
  1. For k⁺ → 0 the flow around the elements is Stokes flow. Seen from y ≫ k it is a shear plus a slip velocity L·s, with s the wall shear vector and L a
     2 × 2 tensor set by the geometry.
  2. An isotropic surface has L = ℓ I, because only multiples of I are unchanged by every rotation.
  3. So the streamwise and spanwise velocities both slip by the same length ℓ, and the wall-normal velocity is of order k². To first order this is a smooth
     wall at y = −ℓ.
  4. A moved smooth wall changes U⁺ at height y⁺ by about ℓ⁺/(κ y⁺), which vanishes in the log layer. Hence ΔU⁺ = o(k⁺).

  It covers random grit if the grit is isotropic over the averaging length. It excludes Colebrook's law, which is linear at the origin, for such
  surfaces. It does not choose among the others. The smooth response is assumed, not proved.

## 4. Assumptions and constants

| # | Statement | Should fail |
|---|---|---|
| A134 | away from the elements the rule is unchanged | large k_s/h; ridges |
| A135 | the whole effect on the length is one shift δ of the wall distance, in the length and the damping | among the elements. At equal ΔU⁺ no outer measurement can tell |
| A136 | Colebrook's transition | **dropped** (section 3) |
| A137 | every surface follows sand's transition | **failed** on cubes (S-ROUGH-B) |

**Constants added: one for fully rough walls**, B_s = 8.5, imported from Nikuradse's sand pipes; the five rough-pipe rows then count as calibration. The
failed sand law would have added a second (90). Inputs per case: k_s and the zero plane. Everything else is computed from the rule's own smooth profile, so it
moves by itself if version 2 changes the damping.

## 5. The fully rough form (under A134 and A135)

    l = D κ (d + δ) (r/r_w)^q min(τ̂^p, 1),   D = 1 − exp(−(d⁺ + δ⁺) √τ̂ / A),   U = wall speed at y = 0
    U₀⁺(δ⁺) = ln(k_s⁺)/κ + B₀ − B_s

U₀ is the rule's smooth constant-stress profile and B₀ its intercept. ν_t is not zero at y = 0, so R7 applies to smooth walls only.

- **Shift identity.** With constant stress the equation contains y only as y + δ, so U_r⁺(y⁺) = U₀⁺(y⁺ + δ⁺) − U₀⁺(δ⁺), and the intercept falls by exactly
  the input (test: within 2·10⁻⁴).
- **Large k_s⁺.** δ/k_s → e^(−κB_s) = 0.0331 and l(0)/k_s → 0.0133. The approach is slow: δ/k_s is 0.099 at k_s⁺ 90, 0.054 at 300, 0.036 at 1000
  ([log](../../../validation/turbmom_rough_fully.log)).
- **Smooth wall.** k_s = 0 takes version 1's own function: bit-identical (tests).
- **The formula alone is not a form for every k_s⁺**: below about 4 it asks for a negative ΔU⁺, and between there and fully rough it overshoots. Used without a
  transition law it would need a validity window, which R4 forbids. At k_s⁺ 80 and 100 sand's law differs from it by 0.013 and 0.

**Equations per flow** and 16 agreement cases: [rough_equations.md](../b1d/rough_equations.md). Two walls each carry their own u_τ and δ. The split at zero
stress is the true position. First code: [`b1d_rough.py`](../../../src/turbmom/b1d_rough.py), two grids within 2·10⁻⁶ on every case.

## 6. Prediction for the fully rough part

One fully rough and one smooth wall, h√(Gh)/ν = 5000: **τ_rough/τ_smooth = 1.745 (1.710 to 1.780) at k_s/h 0.02 and 2.015 (1.972 to 2.058) at 0.04**. The band is
B_s ± 0.2 together with an error of 0.2 u_τ of the rule's own outer velocity on one side; both are chosen ranges. Grid error below 10⁻⁵. D90's 1.757 and 2.022 contained
Colebrook's term.

- **Version 1's own outer error matters here.** 0.5 u_τ in the centre-line velocity moves the ratio by 1.0 to 1.3% if both sides share it and by 3% if only the smooth
  side has it, more than B_s does.
- It tests A134, B_s and zero stress at the velocity maximum. **It does not test the shift**, and two textbook log laws gave D90 nearly the same number.
- Meyer 1979 reports that zero stress and the velocity maximum differ in such channels. A miss may come from that.
- **Ribbed channel of Meyer & Vogel 1979 (KfK 2885): considered on paper and rejected**, results not opened. One could take k_s from one wall spacing and predict the stress
  ratio at the others. But the ribs are 0.04 to 0.14 of the wall spacing, so 0.08 to 0.28 of the half gap, where A134 is stated to fail. As I recall, ribs of this pitch have k_s
  about 8 times their height, so k_s/h of 0.6 and more, against at most 0.105 in the fully rough rows and 0.02 to 0.04 in the prediction. They are also two-dimensional. A miss would
  say nothing about the rows, and a pass would be luck or a different claim.
- **No source to test the prediction is known yet** (two searches). Needed: fully rough on one side, k_s found independently of the asymmetric run.

## 7. What is missing for the transition

A second surface property that sets the **width** of the transition, not its place: a free factor on k_s did not save any of the five laws. I have no
mechanism for it. A spread of element heights is the obvious candidate, but Nikuradse's sand was, as I recall, sieved to nearly one size and has the
broader transition. A drag balance was looked at on paper: [rough_drag_balance.md](rough_drag_balance.md); it closed
because its reference height can't be had from geometry ([rough_reference_height.md](rough_reference_height.md)). A momentum balance inside the element
layer stopped too, because it leaves two functions without a source ([rough_element_layer.md](rough_element_layer.md)). No route is open here.

## 8. Seen

The set-up of both simulated flows; ΔU⁺ of the collocated cubes, after the line; geometry statistics of the grit, graphite and Barros surfaces; the prior-art report on
transitional roughness; the row inputs of the 13 rough rows; D90's page and judge report. Not opened: Results 39 and 49, any score, `b1d/run3/diagnosis.md`, the
injection/suction data, any result of Ma, Alamé & Mahesh.

**Not checked:** the cube values against the paper by me; the sand relation, k_s sources and reviews at first hand (all through the prior-art report).
