# Rotation/curvature corrections on the free-shear rows (family F7)

**Result: free shear is identical to the parent model by derivation.** In the similarity equations of
[rows_f7_f5t.md](rows_f7_f5t.md) section 2 the factor `fr1` of S-A-RC, SST-RC and SST-VRC is exactly 1 wherever there is
shear, and multiplies a zero production where there is none. A value printed for these rows under an -RC or -VRC name
would be the parent's value (S-A, SST), not a new pass. k-omega has no column. No free-shear row was opened or solved.
(Page of the free-shear source: `solver_equations_free.md` and `b1d_free.py` at 6b64fb3e, branch
`claude/b1d-solver-free`.)

## Derivation

Equations as in [baseline_rc.md](baseline_rc.md) section 2: `fr1 = (1 + cr1) 2 r*/(1 + r*) (1 - cr3 atan(cr2 rh)) - cr1`,
`r* = S/W`, `rh` proportional to `N = 2 W_ik S_jk (D S_ij/Dt + frame-rotation terms)`, `cr1 = cr3 = 1`; SST clips the
result to [0, 1.25].

The seven rows are solutions of the **thin-shear-layer** equations: the only mean velocity gradient the models see is
`a = dU/dy` (plane) or `a = dU/dr` (round, no swirl), and no frame rotates.

1. **S and W.** `S_12 = S_21 = a/2`, `W_12 = -W_21 = a/2`, all other components zero, so `S = W = |a|`. Hence
   `r* = 1` and `2 r*/(1 + r*) = 1` wherever `a != 0`.
2. **N.** `M_ij = W_ik S_jk` is diagonal: `M_11 = a^2/4`, `M_22 = -a^2/4`, `M_12 = W_11 S_21 + W_12 S_22 = 0`. `D S_ij/Dt`
   has only the 12 and 21 components, `(1/2) Da/Dt`: in the plane flows the basis is fixed; in the round flows without
   swirl the basis `(e_x, e_r)` does not turn along the mean flow, and `e_theta` carries no strain. A diagonal matrix
   contracted with an off-diagonal one is zero, so `N = 0` **although `Da/Dt` is not zero**: the principal axes of the
   strain stay at 45 degrees to the flow.
3. **Factor.** `fr1 = 2 * 1 * (1 - atan 0) - 1 = 1`, inside SST's clip.
4. **Where `a = 0`** (the axis, the far edges) `r*` is 0/0. `fr1` is bounded for every `r*` and `rh`, and what it
   multiplies vanishes with `a` (S-A: `cb1 |a| nt`; SST: `P_k = mu_t a^2`, `P_w` proportional to `a^2`).
5. **S-A's destruction** has no factor, and `ft2 = 0` here (no molecular viscosity).
6. **Strain or vorticity production.** `S = W`, so SST-RC on the strain-production base and SST-VRC are the same, and
   both are the frozen SST with vorticity production.

## Limit of the statement

It is a statement about the thin-shear-layer equations the rows are scored in. The full mean equations keep the normal
strains (`dU/dx`, `dV/dy`, `V/r`); with them the principal axes turn, `N != 0` and `fr1 != 1`, at the order of the
spreading rate. Those terms are dropped for the parent models too; their size is not derived here.

## Check

`validation/turbmom_b1d_rc_free.py` (log beside it). On manufactured profiles (not solutions), for each of the flows of
the frozen free-shear source and both models: the factor, evaluated with the column's own `b1d_rc.factor` on the
source's discrete shear, is exactly 1 at every node; `N` from matrices with arbitrary `Da/Dt` is exactly 0; and a
control with normal strain added gives `N != 0`, so the check can fail.
