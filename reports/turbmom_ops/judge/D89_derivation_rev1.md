JUDGE DERIVATION D89 rev1
JUDGE REPORT  mode=DERIVATION  item=D89 rev 1  commit=f0613e6084d409ac2d6af114b817c42fb27a57e5
VERDICT: SOUND WITH LIMITS

**Reason:** All ten earlier required changes are answered. The new algebra holds: the cofactor, its equality to Q when tr S = 0, the axisymmetric terms and the QCR-implied c_q = 2.40. One claim does not hold as written: "bit-identical in floating point". It is true only for one implementation reading, and the defining formula as written fails it. P89c′ also still has definition forks that the gate must close.

**WHAT I RAN AND CHECKED**
- `verify_logs.py --jobs 2 validation/turbmom_d89_stress_direction.py`, run on a scratch copy: OK. The log reproduces, and all CHECK lines are True.
- **Cofactor.** adj(S) = S² − I₁S + I₂I follows from Cayley–Hamilton, with eigenvalues (λ₂λ₃, λ₁λ₃, λ₁λ₂).
  - It vanishes on the plane for any planar raw S, including a compressible one. The script checks this with u₂₂ ≠ −u₁₁.
  - When tr S = 0 it equals Q.
  - In parallel shear it is diag(0, 0, −U′²/4), so R_yy − R_zz = c_q ν_t|U′|/4 is unchanged.
- **Axisymmetric terms.** adj_xr = −(V/r)S_xr. adj_xx − adj_rr = −(V/r)(U_x − V_r), which reduces to my earlier (V/r)(V/r + 2V_r) when div U = 0. For the pipe, C_θθ = −S_xr². The bound (c_q/4)γM²(u_τ/U_b)² = 2.08e-4 at c_q 3.51, M 0.2, u_τ/U_b 0.065, which is under the stated 2.1e-4. The derivation of the bound holds: ∫R_θθ/r dr ≤ (c_q/4)u_τ².
- **QCR algebra, re-derived by hand.**
  - With O = 2W/|∇U|, parallel shear gives τ_xx = −2c_cr1ν_t|U′|, τ_yy = +2c_cr1ν_t|U′| and τ_zz = 0. So R_yy − R_zz = 0.6ν_t|U′|, which implies c_q = 8c_cr1 = 2.40, with the same sign as the rule.
  - In the duct, QCR equals the T2 term with c₂ = 4c_cr1, because |∇U| = |S| at V = W = 0. E89.4 then gives c_d = 2.40. So the equivalence holds in the duct as well as in parallel shear.
  - The script only prints a hand formula for this (`turbmom_d89_stress_direction.py:166-169`). It is not computed from QCR's definition. My hand check covers it.
- **E89.3 reflection proof.** Reflect about the plane of (g, e_y). For an isotropic function under the full orthogonal group, this forces F_ny = 0. The proof is correct.
- **SEEN.** No committed log prints a duct secondary-flow maximum. The t14 log prints only asymmetries; `turbmom_square_duct.log` has none.

**STATUS OF THE EARLIER REQUIRED CHANGES**
- R1: partly met (see finding 1).
- R2, R3, R4, R5, R6, R7, R8, R9, R10: met.

**FINDINGS**
1. **The bit-identity claim (§10 R1, P89a′) depends on how the code is written.**
   - **Reading A:** C is evaluated as explicit cofactors of the raw S. Every in-plane entry is then a product with an exact zero, and the result is bit-identical.
   - **Reading B:** C is evaluated by the formula the entry gives, S² − I₁S + I₂I. I sampled 10,000 random planar S in float64 (scratch script). The in-plane components were nonzero in 8,636 cases, up to 7.6e-16·|S|². The result is not bit-identical.
   - **Reading C:** S is SU2's deviatoric strain, as used in its compressible Boussinesq term. Then S*_zz = −div/3, and adj(S*)_xy = S_xy·div/3 ≠ 0, which is an O(div) change rather than round-off.
   - The rule `R = 2ν_tS + c_q(ν_t/|S|)adj(S)` says neither "raw" nor "cofactor form". It also leaves out the isotropic/−⅔k part and the compressible deviator of the first term.
2. **R11 scope of P89a′.** R11 requires 3-D SU2 runs of planar rows. Commit 193d58e shows that an extruded 3-D run reproduces 2-D only to 1e-10. Out-of-plane gradients are then round-off, not exact zeros, so "bit-identical in SU2" cannot hold in 3-D runs. P89a′ does not say which dimensions it covers.
3. **The pipe clause in P89a′ ("moves by less than the E89.7 bound") does not say which quantity moves.** The bound is on density; the scored quantity is friction. Earlier finding 10's second half is still open. The SU2 incompressible axisymmetric pipe is exact only analytically; the discrete velocity is not shown to be unchanged.
4. **No constants registry for principle-pt2q.** `reports/turbmom_ops/constants/` has no principle-pt2q file, which the hard rule requires. The following are not registered:
   - the count of 7 constants;
   - c_q, labelled fitted;
   - the chosen structure: adj vs Q vs T4 (A89.3), the |S| = √(2S:S) normalisation, and zero where |S| = 0.
   `claims/D89.json` also has no entries for E89.7r, the QCR equivalence or P89a′–e.
5. **P89c′ definition forks, for the gate.**
   - Is the DNS maximum taken from the raw quadrant maps or from maps folded about the diagonal? The two differ by up to about a_S/2.
   - Are the runs at matched Re_τ or matched Re_b?
   - How are the two rows combined into one verdict?
   - P89b′ has no operational test of "eight cells, along the bisectors".
6. **Provenance of the measurement band.** The 9% and 5% come from fact 41/T14, which is screen-grade (sketch lane, "never evidence"). They measure pointwise y↔z asymmetry (max|V − Wᵀ|/max|V|), not the uncertainty of the maximum. I verified the values against the t14 log: 0.093 and 0.049. Using them as the band is a declared choice, not a measured spread of the target.
7. **Weak discrimination, stated honestly.** The c_q interval spans 2× (1.74–3.51). With the spread and the grid terms added, P89c′ fails only for a gross magnitude error. It separates the rule from Boussinesq (trivially, P89d′), not from S-A-QCR (c_q-equivalent 2.40, inside the interval). The entry says this (§10 R7, closing paragraph).
8. **Blindness depends on the freeze order.** The `claude/3d-baselines` helper is building an S-A-QCR duct. QCR's c_q-equivalent lies inside the interval, so any committed QCR duct maximum before the freeze would effectively reveal P89c′'s answer. At this commit none exists.
9. **E89.3 wording.** "Needs history or non-locality" is still stronger than the proof. The proof excludes only functions of ∇U. Local dependence on other fields, such as ∇P, is not excluded.
10. **Round jet (P89e).** It is honestly removed from the identity and marked report-only. The R11 mismatch is not forced by the rule. The V/r correction is O(spreading rate) and is dropped consistently by the thin-layer approximation, so the 1-D/2-D gap is a thin-layer truncation, not a rule defect. Near the axis, |S| does not vanish: it is about 3.5V/r, so the relative change is about c_q/7. "O(1)" overstates this.

**WHAT THE PREDICTIONS MAY CLAIM**
- E89.1–E89.4 and E89.6r as exact algebra.
- Planar invisibility of adj(S) built from the raw S, in incompressible and compressible form.
- Identity to round-off in 2-D codes.
- A blind magnitude and sign test of the frozen rule on the duct (P89b′, P89c′). The sign is cited from QCR, with the equivalence verified.
- c_q is calibrated on the channel; the total is 7 constants.

**WHAT THEY MAY NOT CLAIM**
- Floating-point bit-identity, unless C is computed as cofactors of the raw S and the out-of-plane gradients are exact zeros. Not in 3-D SU2 runs; not with a deviatoric S.
- Any separation from S-A-QCR on the duct.
- That the duct test is discriminating beyond Boussinesq.
- Any round-jet or bar statement for principle-pt2q.
- That c_q is derived or measured.
- That the 9%/5% band is a measured spread of the maximum.

**NOT CHECKED**
- The content of Spalart 2000 and of the TMR SA-QCR duct pages (no PDF read).
- Contents of the uncommitted `claude/3d-baselines` branch.
- How PT2 treats the corner (A89.4) and the duct solver path, which do not exist yet.

**REQUIRED CHANGES (text, before the freeze)**
1. Define S in the rule as the raw symmetric velocity gradient. State that C is evaluated as explicit cofactors. Restate P89a′ as bit-identical under that implementation in 2-D and 1-D codes, and as identical to round-off (with a stated tolerance) in 3-D runs.
2. Name the quantity and tolerance for the pipe clause in P89a′.
3. Commit a constants registry for principle-pt2q: 7 constants, c_q fitted with its interval, and the structural choices labelled chosen.
4. Fix the P89c′ and P89b′ definitions: how the DNS maximum is read (raw or folded), the matched Reynolds number, how the rows combine, and an operational topology test. Label the band source as screen-grade asymmetry.
5. Freeze before any S-A-QCR duct result is committed, and record that order in the SEEN list.
6. Change "history or non-locality" to "dependence beyond local ∇U". Replace "O(1) near the axis" with the estimate above (about c_q/7).