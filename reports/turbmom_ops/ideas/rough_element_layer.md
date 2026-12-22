# Momentum balance inside the element layer: do the two ends fix the transition?

One page, paper only, not judged. Terms: coordinator, 2026-12-22, and SPEC section 9 (nothing from rough-wall data but B_s = 8.5). No comparison with sand, cubes or rows.
**Sections 1 to 4 were pushed before any number; section 5 came after.**

## 1. Exact

Average over the wall plane, solids counted as zero velocity; φ(y) is the fluid fraction (1 above the crests), G the driving force per volume, U the mean velocity of the fluid at height y:

    0 = φ G + d/dy [ ν d(φU)/dy − φ⟨u′v′⟩ − φ⟨ũṽ⟩ ] − f_p − f_v

u′v′: turbulent stress. ũṽ: dispersive stress, from the steady flow around the elements. f_p, f_v: pressure and viscous force on the elements per volume.
Integrated over the layer: force on the wall per plan area = stress at the crests + G ∫φ dy.

- **The total force equals the linear stress carried down to the mean height of the surface**, because ∫φ dy up to any height above the crests is that height minus the mean height. So the mean
  plane is the right one for τ_w. It is not shown to be the origin of the log law.
- Nothing else is exact. Unknown functions of y: U, the turbulent stress, the dispersive stress, f_p + f_v. One equation.

## 2. Closure, with what must be dropped or assumed

- Dispersive stress: dropped, or counted in the turbulent stress. No smooth-wall quantity gives it.
- Turbulent stress: the rule's l²|U′|U′, with some length l inside the layer. **Open function 1.**
- Force: f = ½ C(Re_e) a(y) U², Re_e = U s/ν, a the frontal area per volume and s an element's width. **Open function 2: C(Re_e).**

## 3. What the two ends fix

- **High end.** With l given, k_s fixes one number, C_∞.
- **Low end, k_s⁺ → 0: it fixes nothing.** In the layer U⁺ ≤ y⁺, so U⁺ at the crests is at most k⁺, and ΔU⁺ → 0 for *every* C and every l. The smooth wall is recovered whatever the drag law is. Even the
  Stokes coefficient stays free.

So by this argument the path between is **not** fixed: C(Re_e) and l inside the layer remain. Section 4 asks only whether that freedom is large enough to matter.

## 4. Decision line, before any number

A generic layer, no real surface: a uniform over 0 < y < k, φ = 1, s = k, λ = ak = 0.1; constant total stress; k_s/k = 1 and 3. Then ΔU⁺ = U₀⁺(k⁺) − U⁺(k⁺). C_∞ is set again for every variant, so
that all have the same k_s.
- *Drag laws with the same two ends:* C = [C_∞ⁿ + (24/Re_e)ⁿ]^(1/n), n = 1 and 4. (24/Re_e is Stokes' exact solution for a sphere, used only as an example of a common low end.)
- *Lengths:* the smooth κyD, and the undamped κy below the crests, with n = 1.

**Stop** if either pair differs by more than 0.3 in ΔU⁺ (SPEC's floor) anywhere in 5 ≤ k_s⁺ ≤ 90, at either k_s/k: then the open function decides the answer and has no source.
**Go on** only if both pairs stay within 0.3 at both k_s/k. Numbers count if two tolerances agree within 0.01.

**Expected:** stop.
