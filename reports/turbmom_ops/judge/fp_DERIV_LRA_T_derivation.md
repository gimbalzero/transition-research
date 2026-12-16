# Judge report, DERIVATION mode: DERIV_LRA_T (commit 4d6d133), verbatim

JUDGE REPORT  mode=DERIVATION  item=DERIV_LRA_T (screen-grade, owner sandbox)  commit=4d6d133
VERDICT: UNSOUND (FAIL; not ready to freeze)
The derivation is not ready to freeze. The machine checks reproduce, but they cover homogeneous periodic boxes only, at least three steps marked EXACT or "follows" are really closure choices that are neither listed nor shown, the closure is still incomplete (M is not defined), and section 6 gives a pass band but no predicted number.

What I ran: tools/verify_logs.py --jobs 2 on fp36, fp38, fp39, fp40, fp41, fp42 and fpD1. All seven reproduce their logs byte for byte (OK). I re-derived the U''' Taylor term, the relation kappa = sqrt(I) from E-a, and the c = 2 short-time match from fp42 by hand. All three hold.

FINDINGS (most serious first)
1. A2, "Hence there is no history source H" (DERIV_LRA_T.md:65-67), is not shown. A1 (line 59) assumes the displacement X is independent of the disturbance. That is true for G. It is false for Q, where the "disturbance" is u(s) itself, and <X(t|s) u(s)> = ∫Q ≠ 0. Once Γ^R and M are present (fp41 (1): the first-order kernel is nonzero), the second-order truncation of the Q equation has extra pairings <X u(s)><X v> that the G equation does not have. YIK eq. 25 holds only because shear enters there through the linear term alone (NOTES.md:609-612), so it does not carry over. A2 is a separate assumption with no justification and no expected failure. M is kept and H is dropped even though both are absent from the published LRA (NOTES.md:640-641). No argument is given for treating them differently.
2. Using D for the rapid pressure but d/dt D for the constraint (lines 76-78) is asserted in one sentence. It is not derived from the cumulant expansion cited in line 61. Writing Γ^P = d/dt[Π(D)] acting on G assumes that the projector maps compose over successive time intervals, and nothing shows that. Its stated basis, "d/dt D = 2∫Q" (line 62), ignores the shear weight that line 21 puts into X: dX_1/dt = v_1 + U'X_2, so dD/dt gains U'(e1 D_2· + ...) terms, which are O(1) at Sτ ~ 1. This is a fork. Reading A (2∫Q only) and reading B (the full shear-weighted dD/dt) give different Γ^P.
3. "The constraint part is the LRA response operator itself" (line 62) is a match of forms at second order in a homogeneous isotropic box (fp42 checks the tensor). It is not an identity. Section 2 calls the list of forces (i)-(iii) EXACT (lines 29-36). The exact linearised Lagrangian dynamics also contain the pressure-Hessian term from the disturbance's own displacement of the trajectories, and the stretching by the fluctuating gradient. The note shows neither to be absent nor shows that they are included.
4. The walled log layer is not reached by fp41 or fp42. Both use a periodic box with one displacement mode of uniform amplitude and no wall. Line 46 ("homogeneous shear, which is exact for the log-layer pieces built from U' alone") is false, for three reasons:
   - log-layer eddies have size ~y, so the Neumann Green function differs from free space at O(1);
   - D(y) is inhomogeneous on the eddy scale, so gradient corrections of order dD/dy are dropped;
   - a Gaussian X_2 with D_22 ~ y^2 crosses the wall, which contradicts line 17.
   The wall kernels are not derived. Section 7a concedes they are not coded.
5. The second-order bookkeeping is inconsistent. X is truncated at first order (line 19, labelled EXACT). The exact mean-relative X_1 contains ½U''X_2², which gives a mean drift <X_1> ~ ½U''∫D_22, of the same order as the Γ terms in the log layer. It is omitted. The cross terms between U''X_2 and the first-order rapid-pressure kernel inside Γ^R are also absent: line 72 cites only the homogeneous fp41 (2) and the U''' term.
6. M is undefined. Line 73 does not say whether the first-order constraint pieces enter. The "same quadrature" for <X(t)X(r)> is unspecified. Section 7a says M is not coded. A closure with an undefined term cannot be frozen.
7. Section 6 does not give a prediction:
   - There is no number and no prediction uncertainty. Section 7c states that the error from A1 is unknown.
   - The band 0.37-0.42 is a merged spread across flows, "from memory, unverified" (line 123). The only committed target is data/superpipe_mckeon2004/README.md:43 (kappa = 0.421 ± 0.002). The channel and boundary-layer values are not drawn from data/.
   - Numerical error is not stated separately.
   - The solver, the grids, and the inner and outer cuts are not specified. The inner cut matters because U' = 1/(κy) is singular at y = 0 and u'^2 ~ ln(h/y).
   - There is no SEEN list.
   - There is no rival. The plain YIK LRA without Γ^R and M is not computed, so a pass would not show that the new terms matter.
8. The scale-invariance and convergence claims (lines 91-97) cite OUTSIDE_REVIEW_2, which concerns the older closure. They are not re-shown for Γ^R, M or the U''' D_22 term. A self-similar fixed point with an ln(h/y) uu term also needs the h-dependent part to decouple, and that is not shown.
9. The ledger (lines 110-113) gives no expected failure for A1, A2 or A3, and no physics justification for A2.
10. Minor points:
   - Line 64 calls fp36 an "independent route". fp36 tests the outside reply's (71)-(73), a different triad-time closure, not this closure.
   - Line 116 says YIK's form is "exact only to first order in Sτ". The claim is uncited and does not distinguish linear RDT (exact at X = 0) from displacement-shear coupling.
   - Line 45 says "random displacement fields"; the checks use a single phase-averaged mode, which is adequate only at second order.

CONSTANTS: none calibrated. The 2s (rapid pressure, U''' Taylor term) come from the equations. c = 2 comes from the Gaussian short-time curvature (lineD Q2), but its confirmation used K_o = 1.72, a value already seen. The discrete choices (finding 2) were made to reproduce the LRA.

WHAT IT MAY CLAIM: the fp41 and fp42 kernels are correct at first and second order for a homogeneous, wall-free, single-mode displacement. The LRA damping tensor coincides in form with an averaged displaced projector at second order. fp38, fp39 and fp40 hold as logged.

WHAT IT MAY NOT CLAIM: that the closure follows from Navier-Stokes plus A1 alone; that FDT and "no H" follow from A1; that the kernels hold in the walled log layer; that the result is a frozen blind prediction of kappa.

NOT CHECKED:
- The YIK 2003 PDF (eqs 9-25): not opened. Statements about it rest on NOTES.md and Q2.
- PRIORART_LRA_shear.md: not read.
- The fp39 and fp40 code internals: I compared only their logs.
- An independent recomputation of the second-order kernels: not done, because I may not write new scripts.
