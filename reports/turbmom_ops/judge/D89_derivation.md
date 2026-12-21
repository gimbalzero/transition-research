JUDGE DERIVATION D89
JUDGE REPORT  mode=DERIVATION  item=D89  commit=acb21d7872a13223d0539e835a887a2831648815
VERDICT: UNSOUND

Reason: the duct algebra holds, but two of the "exact" planar and axisymmetric invisibility claims are false as written. P89a is built on them. The SEEN list contains a false statement, and the linear scaling behind P89c's interval is argued from the wrong comparison.

WHAT I RAN AND CHECKED
- `verify_logs.py --jobs 2 validation/turbmom_d89_stress_direction.py`, run on a scratch copy of the snapshot: OK, the log reproduces.
- I re-derived the ω_x equation from the stated momentum equations. Its source term is ∂y∂z(R_zz−R_yy)+(∂y²−∂z²)R_yz with R=−⟨uu⟩, which matches the entry. The script's printed source line has the opposite sign on the first term (`turbmom_d89_stress_direction.py`, E89.4 block). It is not asserted, but it is inconsistent with the entry.
- E89.1, E89.2, E89.4 and E89.5 are correct. The weights ½, ¼, −¼ and c_d=2c2+c3−c4 are right. I confirmed the sign chain independently: Q_zz=−U′²/4 gives w²−v² = c_q ν_t|U′|/4, so c_q = 4(w²−v²)/|uv| > 0.
- E89.4 is in fact exact for any local isotropic tensor function, not only the quadratic ones. At V=W=0, U(y,z)e_x is locally a parallel shear rotated about x.
- The freeze order is right in git: part 1 (36248a5, 00:05:54) adds §1–5, and part 2 (4cc8f30, 00:06:51) only adds text. The c_q block is absent from the 36248a5 log. The gap is 57 s, though, so git cannot show that the value was not computed before the rule was committed. Commit order is the only evidence.

FINDINGS
1. **E89.6 is false in compressible form.** With a planar gradient that is not divergence-free (sympy): Q_xy = ½(u11+u22)(u12+u21) = div·S_xy and Q_xx−Q_yy = (u11−u22)·div. With the deviatoric S*, Q_xy = div·S_xy/3. The script only tests the case u22 = −u11. So "invisible … in compressible form" does not hold. The planar bit-identity also fails at the discrete level in SU2 incompressible or low-Mach runs, where the reconstructed divergence is not zero. P89a ("bit-identical … in SU2's compressible form") is therefore not an exact consequence. The entry also does not say which S (raw or deviatoric) enters Q in compressible form. That is an implementation fork.
2. **E89.7 is false for the round jet.** With V≠0, S_θθ = V/r ≠ 0, so S does not lie in the (x,r) plane. I computed Q_xr = −S_xr·V/r and Q_xx−Q_rr = (V/r)(V/r+2V_r). The round jet's shear stress therefore changes by roughly c_q(V/r)/(2|S|). By my estimate this is about a few percent in the shear layer and O(1) near the axis; the entry does not quantify it. The round jet is a bar row (`coverage.md:13`), and R11 requires SU2 2-D/3-D runs. P89a's "every … free-shear row … identical" fails for it in SU2. "The similarity driver drops it" also misidentifies which term changes.
3. **Q is not traceless (tr Q = −½tr S²), yet it is written into "R_dev".** Reading A adds Q itself: planar in-plane stress and pressure are unchanged. Reading B uses its deviator, T3: in a planar incompressible flow the velocity is unchanged but the static pressure shifts by about c_q ρν_t|S|/12, so Cp and wall-pressure rows change. The entry must say which is meant.
4. **The linear scaling in P89c (§5) is not justified.** The entry compares secondary-flow advection with U_b. The relevant comparison is with turbulent diffusion, V·L/ν_t. With V of about 0.01–0.02 U_b, L of about 0.3h and ν_t of about 0.003–0.004 U_b h (u_τ/U_b = 0.058–0.065 from `turbmom_square_duct.log`), this ratio is O(1). The feedback of V,W onto U(y,z) (isovel bulging) changes the forcing (U_y²−U_z²) at first order. No script checks the claim. The interval [0.93X, 1.87X] is therefore not shown to follow from the c_q interval.
5. **P89c is a frozen rule's output, not a number from the derivation.** That is acceptable only as a blind test of the frozen rule. The uncertainty comes from a heuristic (finding 4), not from the stated assumptions. The interval is lopsided: under-prediction by up to about 1.9× passes. Because the near-wall anisotropy is 1.9× the outer value and the forcing is concentrated near walls, that is the likely direction of the error. The falsifying edges are defined against prediction, spread (fact 41: 9% and 5%, which I verified against the `t14` log, a_S 0.093 and 0.049) and grid separately, which is good.
6. **Discrimination.** P89b, and probably P89c, would also be passed by S-A-QCR, which is a standard model; corner-directed eight-cell flow is the textbook QCR result. P89d covers only Boussinesq. No QCR prediction or separating outcome is stated. The P89b sign is said to come "from E89.4 with c_q>0", but the step from the forcing sign to the circulation direction is neither derived nor checked. It rests on literature that the entry does not cite.
7. **The SEEN list is false.** It says "No solver has been run on a duct with any rule". In fact `validation/turbmom_square_duct.py`/.log (9cc1989, an ancestor of this commit) runs the principle on the Pirozzoli duct at Re_τ 150–1055. Duct solvers also exist (`src/turbmom/duct.py`, r94/r96/r97 ducts). Those runs carry no secondary flow, so blindness is not broken, but the statement is wrong. I found no committed log that prints the DNS secondary-flow maxima.
8. **c_q is labelled "measured".** It is a DNS ratio inferred through the model identity ν_t|U′|=|uv|, with a chosen window (0.2–0.7), a chosen Re_τ (550) and a chosen averaging (mean of the ratio). The window alone moves it by 1.9×. It is a calibrated constant on the channel, so the fitted count becomes 7, not "six … unchanged". The calibration rule itself was committed before the value.
9. **E89.3 overstates.** "No local tensor function" is shown for six terms. The general proof, reflection about the plane of (g, e_y), holds only for isotropic, non-chiral functions, and the entry does not state it. "Needs memory" is too strong: non-locality would also do.
10. **The E89.7 bound hard-codes u_τ/U_b = 0.05 and is called "≤".** At Re_τ 180 (u_τ/U_b ≈ 0.064), c_q = 8 and M = 0.2, I get 4.6e-4, above the stated 3e-4. At c_q ≤ 3.51 the bound holds. The P89a pipe criterion is stated on density, not on the scored friction. E89.5 and E89.7 are not cited as checks in `claims/D89.json` (this is declared there).
11. **Cited constraints.** D54/fact 54 (Couette 1.85× anisotropy), fact 46 (1.5–2.3×) and D55 rev 2 (0.1118) are quoted correctly and are consistent with the entry's scope.

WHAT THE RESULT MAY CLAIM
- Boussinesq rules give no secondary flow of the second kind.
- Every quadratic term leaves R_xy unchanged in parallel shear.
- Duct forcing depends only on c_d, and is fixed locally by the parallel-shear cross-plane anisotropy.
- Q is invisible in incompressible planar flows and in the fully developed incompressible pipe.

WHAT IT MAY NOT CLAIM
- Compressible or SU2 bit-identity of the planar rows.
- Invisibility in the round jet or any developing axisymmetric row.
- That c_q is "measured".
- A P89c interval from linear scaling.
- That the duct test discriminates against QCR.

NOT CHECKED
- The sign and topology of the circulation produced by c_q > 0: this needs a solve.
- The literature claims about Wallin's thesis.
- PT2's ownership in duct corners (A89.4).

REQUIRED CHANGES
1. Correct E89.6 and P89a to incompressible form, or define S and Q for compressible flow and show what happens to the discrete divergence.
2. Correct E89.7 for V≠0 axisymmetric flows, bound the round-jet change, and remove the round jet from P89a's identity claim.
3. State whether the added stress is Q or its deviator, and say what happens to the pressure.
4. Justify the linear response by a stated argument, or remove it as the basis of the P89c interval.
5. Relabel c_q as fitted or calibrated (channel, rule 36248a5) and update the constant count.
6. Correct the SEEN statement about duct solves.
7. Add a QCR expectation, or state that P89b/P89c do not discriminate against it. Derive the P89b sign or cite it.
8. Narrow E89.3 to isotropic local functions and replace "memory" with "history or non-locality".
9. Fix the E89.7 bound's assumed u_τ/U_b.
10. Fix the sign in the script's printed vorticity source.