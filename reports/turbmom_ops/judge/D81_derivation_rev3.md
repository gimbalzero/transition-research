JUDGE REPORT  mode=DERIVATION  item=D81 §6 (K2a frozen against src/turbmom/rolls.py)  commit=baae3ef
VERDICT: UNSOUND
Reason: §6 closes the rev2 fixes as properties of named code, and I found no sign or form error in rolls.py by hand. But the committed check does not exercise any term that decides GROWS or DECAYS, the base check on the decisive Couette flow cannot fail, and one class definition sends the KILL branch two ways.

WHAT I RAN AND READ
- `python3 tools/verify_logs.py --jobs 2 validation/turbmom_rolls_operator_check.py`: OK at baae3ef.
- I read rolls.py in full, komega.py lines 1-60, D81 §4-§6, the rev2 report and the draft registry.

REV2 FIXES, AS IMPLEMENTED
1. Per-node relative ε: closed (`_step`). The k exactness argument is correct. Every row is at most quadratic in k: R, P and ν_t are linear in k, the k diffusion is bilinear, and `Pw = -2ω b:A` has no k. So central differences are exact for any step.
2. Newton: closed (`newton_base`, relative-update criterion, RuntimeError means VOID).
3. DECAYS now requires two-grid agreement: closed.
4. No eigenvalue filter: closed. The Schur block Laa is invertible, and row equilibration does not change X. Units are stated.
5. Roll requirement: closed, but with a fork (finding 2).
6. Items (a)-(f):
   - (a) Woods: closed. I checked the `a_row` solve.
   - (b) Fixed-ω rows: closed, they are eliminated.
   - (c) 2/nz: closed, and check 1 would catch a factor of 2.
   - (d) Step check: closed.
   - (e) Couette walls held fixed: closed, but see finding 3.
   - (f) QCR floor: closed. The non-smooth point is only the channel centre node, where the central difference gives the symmetric derivative, 0.
7. K2b seeded kill: deferred to K2b's freeze, as allowed.
8. Registry, SEEN and R6: mostly closed (finding 5).

Hand checks:
- Vorticity forcing (∂z²−∂y²)R23 − ∂y∂z(R33−R22): correct.
- A-tensor entries (A21 = Om + ψzz, A22 = −ψyz, tr A = 0 exactly): correct.
- rdt2 coefficients: correct. They reduce to b22 = −26/315 and b33 = 10/315 (St)², and give the realizability threshold 2.010.
- QCR form: correct, with R33 − R22 = 2cν_t U′.
- Colouring: the true interior stencil radius is 2, so RADIUS 3 and STRIDE 9 are safe.

FINDINGS
1. The check does not validate the physics terms that decide K2a (operator_check.py, checks 1-3).
   - The laminar residual never builds A, R, P or the k and ω rows.
   - In check 1 the operator is block-triangular (its docstring says so), so the eigenvalues cannot detect an error in the lift-up term `v dy(u)`.
   - Check 3 only tests self-consistency: coloured against uncoloured, and step halving. It cannot detect a wrong equation.
   - Not validated by any committed run:
     - the face-tensor shear divergence;
     - the stress forcing of Ω;
     - b_model 'rdt2' and 'qcr' for general 3D gradients;
     - P and the ω source;
     - the k and ω diffusion, convection and wall rows.
   - Roll growth comes from the loop between lift-up and the stress forcing of Ω. A sign error in either link flips GROWS and DECAYS, and the C1 control is not a known answer on a k-ω host (§4 says so).
   - §5 item 1 promised "a manufactured check of the finite-difference Jacobian against an analytic Jacobian". It was not delivered, and §6 does not disclose the substitution.
   - The docstring says the RADIUS is "checked against uncoloured columns". It is not: the uncoloured path truncates at the same RADIUS.
2. GROWS-NO-ROLL is a fork that changes the verdict (§6: "A growing mode with a smaller roll share").
   - Reading A: the other GROWS conditions hold and the share is below 10⁻³ on either grid. A D81 growth that disagrees between grids is then UNRESOLVED, which means no verdict.
   - Reading B: any g > 10⁻³ with share below 10⁻³. The same case is then a KILL.
   - The case where the share is below 10⁻³ on only one grid is also not defined.
3. The Couette base check is vacuous. With the walls held at 0 and 2U_c, antisymmetry makes the bulk velocity equal U_c to round-off, so "bulk velocity within 1%" cannot fail. The wall shear τ_w, which sets the wall-unit scaling of g, is not checked. The "printed digits" agreement in the base probe is therefore no evidence.
4. VOID scope is undefined. A step-check VOID for one model, or for the channel (which has no criterion), could void all of K2a or only that row. `full_vector` is needed to form ψ for `roll_share`, but it is not among the named functions. The golden-section bracket is undefined when the scan maximum sits at a scan end.
5. A7 and A8 have no physics justification or expected failure. The registry omits the β_p window [0.4, 25], the 2% tolerances, the scan range and nz, and the numerical parameters EPS_REL, QCR_FLOOR and STRIDE. The base probe and the timing run behind SEEN have no committed script or log, so "no turbulent eigenvalue computed" is self-declared.
6. Limit, not a fork: the step check normalises by max|L|, which is dominated by the near-wall ω and 1/Δy² entries. It cannot see relative errors in the outer-layer entries that drive the rolls.

REQUIRED FIXES
1. Commit a known-answer check, with its log, before any turbulent run:
   (a) a manufactured residual. For analytic z-varying u, ψ, k and ω, compare `residual()` for boussinesq, qcr and rdt2 against an independent symbolic evaluation of the §4 equations (u, Ω, k, ω rows) on two grids, showing second order.
   (b) The off-diagonal block of L(β) on laminar Couette must equal −iβU′ exactly.
2. Define GROWS-NO-ROLL exactly, including the case where the share is low on one grid only.
3. Add a Couette τ_w check (within 1% of 1 on each grid; VOID otherwise).
4. State the VOID scope, name `full_vector`, and define the end-of-scan bracket.
5. Complete A7 and A8 and the registry entries. Commit or withdraw the base-probe numbers.

WHAT IT MAY CLAIM: the laminar 2D-3C operator (diffusion, Woods walls, Poisson, projection and Schur reduction) reproduces the exact Couette spectrum at second order. The k-step exactness argument and the colouring are correct.
WHAT IT MAY NOT CLAIM: that the turbulent operator is validated; that K2a is frozen; any KILL or SURVIVES under the current text.
NOT CHECKED: I ran no code beyond verify_logs, so I did not execute the turbulent rows. Not checked: Newton convergence on the turbulent bases; whether the share threshold of 10⁻³ is marginal (a hand estimate gives 0.03-0.1 for a real roll mode); whether linear QCR roll growth is published; Baumert's derivation.
