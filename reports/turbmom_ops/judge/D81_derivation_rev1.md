JUDGE REPORT  mode=DERIVATION  item=D81 §2–§3 (rev 1, K2a)  commit=bc4b7f8
VERDICT: UNSOUND
§2's tensor form holds up and the 1D-base claim is right under conditions it leaves unstated. K2a cannot be frozen as written: the grid it names does not exist, the domain and the k/ω production are open forks, and the decision rule has gaps, so two implementers could reach different verdicts.

FINDINGS (most serious first)
1. Grid contradiction. reports/turbmom_derivations.md:12370 says "ny 120 and 240 (the same stretched grids as D80)". D80 used n 600 with y1⁺ 0.05 and n 1200 with y1⁺ 0.025 (validation/turbmom_d80_class_scan.py:64,79), and no 120/240 grid exists there. The first-node height is also unstated.
2. Domain fork. komega.solve is a half-domain solver with zero flux at y = δ (src/turbmom/komega.py:2). §3 does not say whether the eigenproblem runs on the full gap with the base mirrored (U antisymmetric for Couette) or on the half domain with centreline conditions. Reading B would impose a symmetry that can exclude the gap-spanning roll mode.
3. Production fork. The D80 equations that §3 adopts (:12358) have production ν_t S² and ω-production αS². The caller's reading is P = −R:∇U with the full R. With D81's b this adds 2k·(75/28)tr(S³)/ω². That term is zero in simple shear, but its linearisation about shear, −(3U′²/4)∂w′/∂z, is not. The base normal-stress term −(R22−R33)∂v′/∂y also enters P′. Reading A and reading B give different operators for D81 and for C1, but the same operator for C0.
4. Realizability. Fix 2 asked what the code does past S t = 2.01, and K2a still does not say (:12396 only reads off where it happens). Any clipping that rescales b would change b12 in the base, and then the "exact" claim of item 6 fails.
5. Decision-rule gaps (:12381–12388):
   - No tolerance on "max Re λ > 0", and no filter for spurious or infinite eigenvalues from the singular mass matrix or the finite-difference Jacobian.
   - The step size of the finite differences is not given.
   - The case where C1 or C0 is unresolved between grids is not covered.
   - "D81 does not, on both grids" can be read as negative on both grids or as not positive on both grids.
   - SURVIVES needs only a sign match on two grids. Growth whose rate rises with ny (ill-posed, grid-scale in y), or a peak at βh = 0.3 or 30, would count as survival.
   - The selected βh goes into K2b, but no 2% two-grid check is required and the β spacing is 12.5%.
   - UNINFORMATIVE leads to K2b with no kill carried forward. Fix 8 of §2 is not restated for that path.
6. 1D base (question 2): the claim is correct under conditions. I re-derived it. In simple shear (S·S)* = U′²·diag(1/12, 1/12, −1/6) and S·W − W·S = U′²·diag(−½, ½, 0) are both diagonal. So b12 = −U′/(2ω) and R12 = −ν_t U′ exactly. P = −R12 U′ because only A12 ≠ 0. R22 only sets dp/dy. Diffusion is isotropic σ*ν_t, and ω_wall = 6/(β y1²) is fixed (komega.py:42,48). The entry states none of these conditions, and all three are needed: no b-clipping, isotropic transport, a state-independent wall rule.
7. Wall rule for ω′ is not written. In the code, ω is fixed at the first two nodes (w[:2] = w_wall), so ω′ = 0 there. "Same wall rule as the base" leaves this to the reader.
8. QCR (C1) form. It is named as Spalart 2000 with c_cr1 = 0.3 and no c_cr2. In 1D the shear is unchanged: O12τ22 + O21τ11 = 0, and the isotropic part drops out. But the formula, the normalisation O = 2W/|∇U| and the production treatment (finding 3) are not written. The roll evidence is for an SA host (Coleman et al. 2014), not for k-ω.
9. W and A conventions are undefined in the entry. Only the script docstring says A_ij = ∂U_i/∂x_j, W = (A − Aᵀ)/2. With W = (Aᵀ − A)/2, b22 at second order flips sign (+0.051). "S" is also used both as the scalar dU/dy and as the tensor.
10. Smaller items:
    - "exact algebraic form" (:12308): exact only given A1–A5. Say "substituted".
    - A4's expected failure is "—".
    - A6 omits σ_d = 0, which appears only in validation/turbmom_oracle_baumert_inner.py:78. "Same override as D80" points at a 3750-member box.
    - No constants registry exists for the π-only closure (reports/turbmom_ops/constants/). §2 assigns it to "K2's freeze", and §3 does not do it.
    - "No period is chosen" (:12349): fastest growth is itself a chosen selection rule.

VERIFIED
- verify_logs on validation/turbmom_d81_rdt_tensor.py: OK.
- Substitution: (4/15)(15/4) = 1, (4/21)(225/16) = 75/28, (2/15)(225/16) = 15/8.
- Simple-shear reconstruction by hand matches 16/315, −26/315, 10/315.
- The RK4 error grows ×8.1 for t ×2, so it is O(t³) and the second-order terms are confirmed against the integrated equations.
- a3 = 0 is exact, since rotation preserves isotropy.
- The judge-1 fixes: 1 is applied, 2 is applied in §2 but its code behaviour is missing, 3 is partial (no registry, table gaps). The closure-status paragraph is honest.
- Blindness: no roll or QCR computation exists in src/ or validation/.

REQUIRED FIXES
1. Name the actual grids: n, y1⁺, and the full-domain construction.
2. Freeze the domain and the centreline treatment.
3. Freeze the k and ω production forms for D81, C0 and C1.
4. Freeze the realizability treatment and state it as a condition of the exactness claim.
5. Freeze the residual and mass-matrix definition, how the Fourier mode is formed (∂z → iβ or a periodic z grid), the step size and the eigenvalue filter.
6. Freeze a growth threshold, a rule that growth rate and peak βh agree within 2% between grids, and an interior-peak requirement.
7. Close the unresolved-control cases, and carry the "no rolls" kill into the UNINFORMATIVE path.
8. Write the QCR formula, ω′ = 0 at the two wall nodes, the W/A conventions and σ_d = 0.
9. Write the π-only registry entry, and fix the A4 and "exact" wording.

WHAT THE RESULT MAY CLAIM: the second-order b-series RDT tensor coefficients −4/15, −4/21, −2/15, 0 (computed, converged, O(t³)-checked), and that the 1D base is unchanged under the conditions in finding 6.
WHAT IT MAY NOT CLAIM: that K2a is frozen; that a K2a outcome as written is decisive; that the period is unchosen; "no fitted number".
NOT CHECKED: an independent analytic derivation of a1 and a2 (I relied on the RK4 check, which uses the same mode equations as the series); Piquet's published values; whether S t > 2.01 occurs in the buffer layer of the base.
