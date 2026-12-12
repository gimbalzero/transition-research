# What the 2-D mean equations leave free in the Reynolds stress (row A37, on paper)

Line `cleanslate`, 2026-12-12, at the coordinator's request. Exact algebra only; every step is checked symbolically
by [`sketches/a37_check.py`](sketches/a37_check.py) ([log](sketches/a37_check.log)). No data, no constants.

**Prior art (independent check, rated N1).** Perot & Moin (1996), "A new approach to turbulence modeling",
*Proceedings of the CTR Summer Program 1996*, pp. 35-46 (open: NTRS 19970014654), read in full on 2026-12-12. They
split the Reynolds force by a Helmholtz decomposition f = ∇·R = ∇φ + ∇×ψ: the turbulent pressure φ is absorbed in the
mean pressure, and the turbulent vorticity ψ carries the stress's effect on the mean flow. For 2-D mean flows their
eq. 7, ∇²ψ₃ = R₁₂,₂₂ − R₁₂,₁₁ + (R₁₁ − R₂₂),₁₂, is the torque T below: **T = ∇²ψ₃**, and their notation is used where
it is the same object (R_ij = ⟨u'_i u'_j⟩ = τ_ij here). With one inhomogeneous direction ψ₃ = R₁₂, which is §2's thin-layer
limit. They computed φ and ψ from DNS of a separating boundary layer and a backward-facing step. They found ψ₃
enhanced in the separated shear layer by the streamwise inhomogeneity, and noted that the double differentiation
"is only marginally resolved by the mesh". From the eddy-viscosity form they derive ψ ≈ ν_T ∇×u (their eq. 10b,
neglecting second derivatives of ν_T) and call the DNS "consistent" with it by inspection of contours. Sliwinski &
Rigas (2023) count four unknown fields for two equations (cited by the coordinator's check, not read here).
**What this line adds** is not the algebra. It is a quantitative data comparison in separated flow: test T7r compares
the torque that a scalar eddy viscosity implies, with ν_T taken from the data's own R₁₂ and strain, against the data's
torque. It does so over 29 DNS bubbles, region by region, in a cell-integrated form that needs no second derivative.
The independent check did not find this done, but did not search for it specifically.

## 1. The general statement

Steady 2-D mean flow, τ_ij = ⟨u'_i u'_j⟩ in the plane (τ_zz never enters):

    U·∇U = −∇P + ν∇²U − ∇·τ,        ∇·U = 0.

**(a) One scalar carries all the effect of the stress on the mean velocity.** Taking the curl gives the mean
vorticity equation, U·∇Ω = ν∇²Ω + T, in which the stress appears only through the **turbulent torque**

    T = −curl(∇·τ) = ∂_x∂_y(τ_xx − τ_yy) − (∂_x² − ∂_y²) τ_xy.          (check 1)

With T(x, y) given, the mean velocity follows from the vorticity equation, continuity and the boundary conditions.
The pressure then follows from either momentum component. The isotropic part of τ (and so k) drops out of T
altogether.

**(b) What is free.** Adding an Airy stress

    τ_xx += χ_yy,   τ_yy += χ_xx,   τ_xy += −χ_xy

for any scalar χ(x, y) leaves ∇·τ = 0 exactly (check 2). It changes neither U, V nor P. Adding an isotropic part
q δ_ij changes ∇·τ by ∇q and is absorbed by P → P − q (check 3). There are three in-plane stress unknowns and two
momentum equations once P is known. So the realised mean velocity and pressure fix the in-plane stress up to one free
scalar field χ, and fix nothing about τ_zz.

**(c) What a rule must choose.** A rule needs to supply one scalar field: T, or equivalently the stress modulo Airy
fields. It does not need a full tensor. A tensor rule is judged on the mean flow only through T. At a no-slip wall
every stress component vanishes, which constrains χ there (χ_xx = χ_yy = χ_xy = 0 on the wall).

## 2. Thin layers (boundary layers, wall jets, marched free shear)

With x = X/ε slow (δ/L = ε) and stresses of comparable size,

    T = ∂_y² τ_xy + ε ∂_X∂_y(τ_xx − τ_yy) + O(ε²).                      (check 4)

At leading order the torque is the second y-derivative of the shear stress alone. Integrating twice in y, with the wall
and edge conditions, gives the usual statement: the thin layer needs only τ_xy(x, y). Here the scalar a rule must
choose is τ_xy. The normal-stress difference N = τ_xx − τ_yy is the field that the thin-layer rows cannot see. It
enters at O(δ/L).

In fully developed parallel flow, ε = 0 and A36 holds: the realised mean fixes τ_xy exactly. So parallel rows
constrain only which mean profile is selected, and they carry no information at all about N.

## 3. Separated flows (step, hill, hump, airfoil near stall)

Near separation and reattachment ∂_x ~ ∂_y, so the two terms of T are of the same order:

    T = ∂_x∂_y N − (∂_x² − ∂_y²) τ_xy,      with |N| typically 2-4 |τ_xy|.

A rule that specifies τ_xy alone leaves T undetermined, because the N contribution is of the same size. The scalar a
rule must choose here is **T itself**, or one relation between N and τ_xy that closes it.
- A scalar eddy viscosity (row A19) makes that choice implicitly. N = −4ν_t ∂_xU and τ_xy = −ν_t(∂_yU + ∂_xV), so one
  field ν_t fixes both and hence T. The alignment of A19 is then the statement that selects the free scalar.
- Any other rule must say which relation between N and τ_xy it imposes, or supply T directly.

## 4. What this means for the project (requirement R11: one closure object from 1-D to 2-D)

1. **Every parallel-flow row is blind to the half of the 2-D closure that matters in separated flow.** A rule
   calibrated on channels, pipes and Couette flows has, by A36, been tested only on its choice of mean profile.
   N never enters those rows. Thin-layer rows see N only at O(δ/L).
   So the N-to-τ_xy relation that a 1-D rule implies in 2-D is **untested by construction** until a separated row
   is scored. This is an exact reason, independent of any particular rule, why a 1-D rule need not extend uniquely
   to 2-D. The project met this case in D39, which I have now read only in the negatives ledger's one-line form.
2. **The well-defined target for a 2-D rule is one scalar field, T(x, y), not a tensor.**
   - T can be formed from any DNS or LES that gives N and τ_xy on a 2-D grid.
   - It can be compared with the T implied by a given rule on the same fixed mean field. That comparison tests the
     rule's choice of the free scalar directly, without a solver.
   - This is a candidate for the charter's "second product: a statement in terms of quantities the ledger shows are
     well defined". It is proposed as a test, not as a rule. Its first step would be checking which committed 2-D
     data (periodic hill, step, hump, Coleman bubble) carry N, τ_xy and the grid needed for second derivatives. That
     check is not done yet.
