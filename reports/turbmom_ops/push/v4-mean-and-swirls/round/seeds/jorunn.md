SEEDER REPORT  source=invention

Jorunn. I read and searched nothing. Four objects follow: a thing on segments, a thing on parcels' journeys, a thing on the whole set of steady states, and a thing on each point's own region. The worked checks are my own hand algebra, not run on a computer.

Notation: U is the mean velocity, Ω the frame rotation, ν the viscosity. In seeds 1, 2 and 4 the mean momentum equation is (U·∇)U + 2Ω×U = −∇P + ν∇²U + ∇·σ.

---

## 1. Span tension

**Core.** Momentum is carried by straight spans of fluid, not by points. A span that the mean flow stretches pulls its two ends together, a squeezed one pushes them apart, and a span that whirls in space holds less.

**Definition.** Through x, in direction n, take every segment from x−an to x+bn lying wholly in fluid: 0<a<A(n), 0<b<B(n), where A and B are the distances to the wall (possibly infinite). For each segment:
- length L = a+b;
- stretch Δ = n·[U(x+bn) − U(x−an)];
- v = U(x+bn) − U(x−an) + Ω×nL, the relative velocity of the ends in non-turning axes;
- kept share h = (Δ/|v|)², the fraction of the end-to-end motion that is stretching (h=0 if v=0).

σ_ij(x) = ∫dΩ_n/4π ∫∫ [da db/L²] · n_i n_j · Δ|Δ| · h

**Everyday picture.** A cat's cradle of elastic threads strung through the room. The stress at a point is the pull of every thread passing through it.

**Carried.** A tension belonging to a pair of points. No local gradient appears anywhere.

**Worked checks.**
- *Flat wall,* U = c ln y. Put a = yα/|n_y| and b = yβ/|n_y|. All y drops out, so σ_xy is the same at every height: the log profile is an exact constant-stress solution. h = n_x², and σ_xy = (16/105π)·I·c², with I = ∫₀¹dα∫₀^∞dβ ln²[(1+β)/(1−α)]/(α+β)², which converges. So κ² = 16I/105π, a pure number.
- *Uniform shear S between walls* a distance 2H apart, taken locally: σ_xy = S² y(2H−y) ⟨n_x²|n_x n_y| h⟩.
- *Same with rotation:* h = S²n_x²n_y² / [(S−Ω)²n_y² + Ω²n_x²]. So σ_xy(Ω) = σ_xy(S−Ω), and it falls as 1/Ω² for fast rotation of either sign.

**Puzzles.** 1: exact. 2, 3: through h and, on curved walls, through which segments fit. 4: threads crossing the zero-shear place still have stretched ends far away. 5: a thin cylinder intercepts few directions. 7: σ has no ν, so jets and wakes spread at pure numbers, different for round and plane. Changing to a moving or turning frame leaves Δ and v unchanged.

**Where it may break.** The weight da db/L² is one scale-free choice; any function of degree −2 in (a,b) is another. A mixing layer between two unbounded streams makes the integral diverge logarithmically. Stress falls under strong rotation but never reaches zero. It has no memory.

---

## 2. Doubling journeys

**Core.** A swirl is a parcel that has been thrown, and coasts under the mean forces only. Its journey is over when it has collected as much foreign energy as it was thrown with. Where no journey can ever end, there is no turbulence.

**Definition.** From x, throw a parcel with excess velocity m of size w, direction n uniform on the sphere:

dX/dt = U(X) + m,  dm/dt = −(m·∇)U − 2Ω×m.

The journey ends at the first time |m|² = 2w². Journeys that never end are discarded. Let d(x) be the distance to the nearest wall. Then w(x) is the largest throw for which (i) every direction that ends for a very small throw still ends, and (ii) none ends with d(X) > 2d(x). If no direction ever ends, w=0.

σ_ij(x) = −⟨time average of m_i m_j along a journey⟩ over ending directions.

**Everyday picture.** A courier sent out with a full bag, who turns in the moment the bag weighs twice as much. The throws are as bold as possible without anyone ending more than twice as far from the wall as the start.

**Carried.** The excess momentum of a coasting parcel, and whether it can ever come to an end.

**Worked checks.**
- *Flat wall, no rotation.* m_y is constant and m_x = wn_x − ΔU. The journey ends at |ΔU| = wτ, with τ = sn_x + √(1+n_x²) and s = ±1 the sign of the throw across the flow. The largest τ is 1+√2, so the rule reads **U(2y) − U(y) = (1+√2) w**. With U = c ln y, both w and σ_xy are constant in y: the log law.
- *Shear S with rotation* (dm_x/dt = (2Ω−S)m_y, dm_y/dt = −2Ωm_x). m_y² + [2Ω/(2Ω−S)] m_x² is conserved. From this, on the calm-leaning side (Ω<0) the largest |m|²/w² is 1 + n_y² S/(2|Ω|), and on the other side beyond 2Ω=S it is 1 + n_x² S/(2Ω−S). So journeys can end only if **−1/2 < Ω/S < 1**. Outside that window the flow is calm, with no number put in.

**Puzzles.** 2, 3: the window above, and the same ellipses on curved walls. 4: journeys cross the zero-shear place and use the actual U along the path. 5: d(X) is radial. 7: no ν in the journeys. 8: stress needs a flight time of order 1/S to build up. |m| is the same for any observer.

**Where it may break.** The rule U(2y)−U(y) also admits ripples periodic in log₂y. "Twice the energy" and "twice the distance" are stated claims. Viscosity acts only on the mean, so the slow approach in small flows comes only from that term. Without walls, clause (ii) is silent and (i) alone sets w.

---

## 3. The census flow

**Core.** A turbulent flow has no single state, but it has a complete list of states that could stand still. The mean flow is the plain average of that whole list, so the mean and the swirls are one object: the list.

**Definition.** Truncate Navier–Stokes, with its real walls, forces and Ω, to N modes. Find every real solution that is steady in some uniformly moving (or turning) frame allowed by the geometry: all roots u_k of the polynomial system F_N(u,c)=0, counting each translated family once and averaging over the shift. Then U_N = (1/K)Σu_k, σ = −(1/K)Σ u′_k u′_k with u′_k = u_k − U_N, and U = lim U_N as N grows. The roots can all be found by homotopy continuation (from memory).

**Everyday picture.** A census of every way the furniture could stand in balance; the mean room is their average, though no room looks like it.

**Carried.** The list itself. Nothing is modelled: each root obeys the momentum equation, so the average obeys the exact mean momentum equation.

**Worked check.** A two-mode toy: mean x and eddy a, with νx + a² = f and a(ν − x) = 0. For f<ν² the only root is x=f/ν. For f>ν² there are three: (f/ν, 0) and (ν, ±√(f−ν²)). The census gives x̄ = (f/ν + 2ν)/3 and ⟨a²⟩ = 2(f−ν²)/3. These satisfy νx̄ + ⟨a²⟩ = f exactly, and x̄ is continuous at the onset.

**Puzzles.** 2, 3: calm is a region where no root has any swirl; rolls are members of the list. 4: the roots' fluctuations do not vanish where the mean shear does. 5: the geometry is in F_N. 6: at low flow rates roots disappear one group at a time, down to one. 8 and moving views: frame speed is part of the unknowns.

A topological fact about the list (from memory): because the nonlinear term does no work, the roots counted with the sign of det ∂F/∂u add to +1, when the roots are simple. So the list is never empty and the root count is odd.

**Where it may break.** Equal weighting is a claim; weights 1/|det ∂F/∂u| or signs give other flows. The limit in N may not exist. It says nothing about flows that change in time on average.

---

## 4. Just-tame flow and the catchment

**Core.** Swirls supply exactly as much viscosity at each place as is needed for the surroundings of that place to be unable to feed any further disturbance. The surroundings are the places that are nearer to it than they are to a wall.

**Definition.** The *catchment* of x is K(x) = {p : |p−x| < d(p)}. For a flat wall it is a paraboloid with its focus at x and the wall as directrix. With no walls it is all space. For divergence-free v vanishing on ∂K, let

Lv = −[(U−U(x))·∇]v − (v·∇)U − 2Ω×v − ∇p.

The *taming viscosity* is ν*(x) = min over constant positive symmetric matrices M of max over v of ∫v·M Lv / ∫∇v : M∇v. The matrix M is the ruler in which the catchment looks tamest. Then σ = 2·max(ν*−ν, 0)·S, with S the mean strain rate.

**Everyday picture.** Each spot has its own parish, and pays exactly the tax needed to keep the parish quiet, measured in whatever currency makes the bill smallest.

**Carried.** One number per point, found as an eigenvalue of its catchment, and the ruler M that achieves it.

**Worked checks.**
- *Flat wall,* U = c ln y. K(y) is y times K(1), so ν* = C c y with C the eigenvalue of the unit paraboloid. σ_xy = C c², so the log law is exact and κ = √C.
- *Shear with rotation,* for disturbances uniform along the flow: M = diag(2Ω/(2Ω−S), 1, 1) makes the production vanish identically when Ω<0 or 2Ω>S.

**Puzzles.** 1: exact. 2, 3: the ruler M cancels production on the calm side. 4: the catchment reaches into shear on both sides. 5: around a thin cylinder the catchment has a different shape from the paraboloid. 6: ν* below ν means laminar. 7: in a free flow ν* is one number across each section, with no ν in it. Subtracting U(x) lets the catchment ride along with its centre.

**Where it may break.** max(ν*−ν, 0) has a corner, so approach to the log law is abrupt at onset. Stress is tied to the direction of the strain, with no memory. In unbounded plane flows the maximum over very wide disturbances may be infinite.

---

**Papers read:** none. Degree theory, homotopy continuation and the general idea of energy-method eigenvalues are from memory.
