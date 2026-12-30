GROWER REPORT  idea=Edge  commit=a9ab03fb3b839abf60c3fab75eeb009022b1ac8f
Torunn. All numbers are screen-grade. I wrote no repository files, and my scratch directory is removed.

**Status: PARKED as an equation.** Missing: (a) a derivation of what damps a test swirl, and (b) something that forces the region, or a test without one. The forms below can still be broken.

## 1. The core, restated
The mean profile sits where the flow it makes can just no longer feed a further swirl. With t = -<uv> and τ the total stress known from the forces: t ≥ 0, gain ≤ 1, and t·(1 - gain) = 0 at every place. In nature, a turbulent mean would have to be neutral, under some definite test, everywhere momentum is carried by swirls.

**Everyday picture.** A sandheap. The slope stays at its limit, and the flow is whatever you pour.

**Count of conditions.** In parallel flow the edge gives one condition per height and momentum gives another, for the two unknowns S = U' and t. So the mean can be fixed. The swirl energies get **no** condition from the edge itself.

## 2. Form A: an energy bound on each point's region (integral over a neighbourhood)
- **Equation.** K(x) = {p : |p-x| < d(p)}, with d the wall distance. Λ_x[S] = max over div-free v, v=0 on ∂K, of -∫S_ij v_i v_j / ∫|∇v|². Then ν_e(x) = max(ν, Λ_x) and ν_e S = τ.
- **Inputs, constants.** Forces, walls, ν. No constants. This is exactly "ratio one or no flux", with ratio = Λ/ν_e.
- **Carried.** Nothing. There is one eigenvalue per point.
- **Three flows.** Same equation. Only τ (linear, linear in r, constant) and the shape of K differ.

**The ruler M of the seed is forced to 1.**
- The nonlinear term conserves ∫|v|²/2, but not ∫v·Mv/2 unless M is a multiple of I. The pressure term also survives, because div(Mv) ≠ 0.
- With M = I, v·(Ω×v) = 0. **So the certified energy edge is blind to rotation.** At the same τ the profile is identical at every Ω. This is a proven miss on the rotating family.
- Unequal M lets Ω in, but certifies the linearised motion only.

**Flat-wall log layer.** S = a/y is exact, and κ = √C, where C is a pure eigenvalue of the paraboloid.
- **Proven: κ ≤ 1/j01 = 0.416.** The horizontal section of K at height p is a disc with R² < 2yp. Use |v_x v_y| ≤ (v_x²+v_y²)/2, then Poincaré on the disc.
- **Computed: C ≥ 0.0496, so κ ≥ 0.223.** The Ritz values on the paraboloid rise towards 0.0496 and stay below it (0.0486 at the best). On this evidence C = 0.0496 and **κ ≈ 0.22, which misses the measured value of about 0.4**. The eddy viscosity at given τ is then about 3 times too small. This is not proven from above, apart from 0.416.
- 1/j01 is a bound, not an attained value. I do not use it as the law.
- **No maximiser.** The sup is approached by disturbances arbitrarily far above x, as infinite tubes. So the addendum's strength formula k(x), which needs v*, has nothing to stand on at a flat wall. Also, in an unbounded layer the far field sets ν near the wall.

**Limits.**
- Zero stress: S = 0 while ν_e = Λ > 0.
- Zero shear everywhere: Λ = 0.
- No viscosity: ν drops out and the onset goes to zero.
- Change of frame: translation drops out, and rotation does too (the miss above).
- Wall: K shrinks to nothing, so the flow there is laminar.

**Terms vanishing in plain shear.** Coriolis (absent) and normal stresses (never produced).

**Open.** Uniqueness of the fixed point. The map S → τ/Λ[S] reverses order and has degree -1, so it is not a contraction.

**Cost.** One 3-D linear eigenproblem per height per iteration, seconds each with about 100 basis functions. Heights grow like log Re_τ.

## 3. Form B: a population of marginal swirls (weights carried over disturbances, no region)
- **Equation.** Unknowns are S(y) and a measure μ ≥ 0 over disturbances of the whole layer:
  - momentum: νS - <v_x v_y>_μ = τ;
  - every v present: ∫(ν_s|∇v|² + S v_x v_y) = 0;
  - every other v: that expression ≥ 0.
- **Count.** One weight per marginal mode, one condition per mode. The problem is square, answering the worry that one zero-growth number fixes one amplitude.
- **Strength.** <v_i v_j> = Σμ v_i v_j. It comes from the multipliers, with no extra relation.

**Provable statement (ν_s = ν).**
- The stable profiles form a convex set, because the test is linear in U.
- The mean is the profile in that set closest to laminar in the ∫ν(U' - U'_lam)² norm. **It exists and is unique** (Hilbert projection).
- The stationarity condition of that projection is exactly νU'' + G = d<uv>_μ/dy. The swirl covariance is the Lagrange multiplier. Uniqueness of μ is not claimed.
- G and the wall speeds are the only difference between channel, pipe (r-weighted) and Couette.

**Why it fails as it stands.** A disturbance of size y at height y needs S ≲ ν/y², so U+ saturates and there is no logarithm. That is a dimensional argument, not a proof for sign-changing S. The related published bounds give constant drag.

This applies to **any size-local edge that uses molecular ν alone**. The test swirl must be damped by the other swirls, and that is a closure of swirl on swirl, however it is worded.

**Repair with no constant.** ν_s = τ/S, the same viscosity the mean feels.
- A log law then becomes possible.
- Convexity and the uniqueness theorem are lost.
- The isotropic damping of a swirl as large as the mean variation is a choice nothing forces.
- Our record, quoted through the prior-art page and not recomputed: whole-layer energy neutrality gives 0.564 to 0.624 in the log layer, against 0.38 to 0.41. That is a miss on the high side.

**Exact limits and plain shear.** As for A, with rotation again invisible.

## 4. Form C: a quiet region under the full nonlinear motion (a dynamical condition)
- **Equation.** ν_e(x) is the smallest viscosity at which the full disturbance equations in K(x) (mean held, Coriolis, v=0 on ∂K, viscosity ν_e) sustain nothing. Again ν_e ≥ ν and ν_e S = τ.
- **Carried.** The region's whole motion. There is no norm, horizon or "best" disturbance.
- **Proven bracket.** Linear (modal) marginal viscosity ≤ ν_C ≤ Λ_x. Above Λ_x the energy only falls. Below the modal value rest is unstable.
- **Rotation** enters, but only inside the bracket.
- **What follows.** ν_C ≤ Λ_x, so if C = 0.0496 it also has κ ≤ 0.22. **Every "quiet paraboloid" rule, modal, transient or nonlinear, inherits that miss.**
- **Strength.** The motion at the threshold, if that threshold is a jump. This is not derived.
- **Weaknesses.**
  - "Sustains nothing" is ill-posed if turbulence in the region is transient.
  - ν_e stands for other swirls while the region's own swirls are also followed, so they are counted twice.
- **Cost.** A threshold 3-D computation per height. The region Reynolds number is set by the threshold, not by wall Re. I have no time estimate, and nothing was computed.

## 5. The region: why this one
K(x) is also the set of centres of all wall-free balls that contain x. That is a neat reading, but **nothing forces it**.

| Region, viscosity | log-layer κ |
|---|---|
| ball of radius d(x) about x, ν constant | ≥ 0.135 (C ≥ 0.0183; upper bound 0.416) |
| paraboloid, ν constant | ≥ 0.223 |
| ball, ν ∝ wall distance | ≥ 0.22 (κ² ≥ 0.049, not converged) |
| whole layer, ν ∝ y (record) | 0.56 to 0.62 |

The choice sets the answer by a factor of about 4. I choose none of them by its number.

**Plane Couette, form A.** At the mid-point C = 0.00542 (in units of S h²), so **the flow is exactly laminar up to (U_w/2)h/ν ≤ 185**. The rigorous lower bound on that onset is 11.6. I assumed the mid-point has the largest Λ and did not check it. I did not compute channel or pipe onset.

## 6. A surprising prediction (A)
At a given total stress, the mean shear does not depend on how much swirl energy is present. Stirring a flow from outside without changing τ leaves S unchanged, because ν_e = Λ[S] has no k in it. A k-ω believer expects otherwise. From memory, free-stream turbulence does raise skin friction, so this may well be a miss, and it is the cleanest test.

## 7. Reach, and what would kill
**2-D and 3-D.** A and C carry over with the full strain and regions bounded by any wall. Stress along the mean strain is a further unforced choice. B's convex theorem is lost once the mean has advection.

**Free flows.** With no wall, K is all space and ν_e is one number per section. Our record says no neutral planar free layer was found (D78).

**What would kill each.**
- A: κ (as computed), rotating channel (proven blind), or the stirring test.
- B with ν: no logarithm. B with τ/S: its log constant.
- C: C ≤ A, so it falls with A's κ unless the region changes.
- The core: a measured or exact turbulent mean where swirls carry momentum and a disturbance still has net gain under the damping that acts on it. Or two different means both at the edge under one forcing.

## 8. Choices, and what forces each

| Choice | Forced? |
|---|---|
| energy measure M = I | yes, by the nonlinear certificate |
| region (A, C) | no |
| damping of the test swirl | no |
| constant ν over region, or ν(p) | no |
| stress along strain (2-D, 3-D) | no |
| test type: energy, modal or nonlinear | no; C's is the least arbitrary |
| plain region v=0 boundary | no |

## 9. Forms tried: 11

| # | Form | Outcome |
|---|---|---|
| 1 | A: region energy bound | standing, with misses |
| 2 | B with τ/S damping | standing, with misses |
| 3 | C: nonlinear quiet region | standing, not computed |
| 4 | B with molecular ν | dropped: no log (the convex theorem is kept) |
| 5 | A with unequal M | dropped: not preserved by the nonlinear term |
| 6 | Weighted exact nonlinear life cycles, break-even | dropped: **every bounded exact cycle breaks even identically**, so the weights get no condition |
| 7 | Linear life cycles, break-even | dropped by charter: this is the published restricted model |
| 8 | Neutral modal eigenvalue on the region | dropped, not computed: lower end of C's bracket; blind to non-normal growth |
| 9 | Local Kelvin-wave law, ν_e = growth rate / k² | dropped: plain shear has no exponential growth, and a finite horizon is unforced |
| 10 | A with ν ∝ wall distance | variant: moves the number (table above) |
| 11 | Poincaré bound used as the law | refused: an inequality is not a value |

## 10. How the numbers were got
Rayleigh-Ritz, one core, every run under a minute. v = curl A, with A = w²·monomial·e^(-ay), where w = 0 on ∂K (w = 2y-1-x²-z² for the paraboloid with x at height 1). Production is weighted by 1/y (by 1 for Couette). The answer is the largest generalised eigenvalue against ∫|∇v|². Each value is a lower bound, up to quadrature.
- Far field: a unit tube along y with shear 2, v ∝ e^(iky). The largest value is at k=0: 0.04943 at degree 3 and 0.04958 at degree 5.
- Ball: 0.01814 to 0.01834 (degree 4 to 5).
- Couette: 0.005409 to 0.005415 (degree 4 to 6).

## Lab book entry (for the coordinator)
- **Question.** Can an edge condition fix mean and strength without swirl-swirl memory?
- **Outcome (screen-grade).** The mean can be square. With ν alone there is a unique convex projection but no logarithm. With a swirl damping there is a logarithm, but the constant is set by an unforced region. The certified energy form cannot see rotation.
- **Taught.** The test swirl's damping is the closure; "no forgetting" does not remove it.

## QUESTIONS FOR THE LIBRARIAN
1. In D78's 0.564 / 0.624, was the damping ν(y) in strain form, and over which disturbances? Were multipliers or the stress of the marginal modes computed?
2. Has "the laminar profile projected onto the energy-stable set, with stress as multiplier" been recorded or published (Malkus, Howard or background-method literature)? My two theorem-like statements need that check.
3. Did D83 E83.5 cover the pressure term, as I argue in section 2?
4. Was anything in Konrad's size-by-size ladder, the obvious candidate for deriving the damping, ever computed?
