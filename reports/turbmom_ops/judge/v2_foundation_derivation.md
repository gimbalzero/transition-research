JUDGE REPORT  mode=DERIVATION  item=V2 foundation  commit=7bed445
(First asked at 1312772. The script and log are unchanged since then.)

VERDICT: UNSOUND as written. SCREEN: MAY RUN AFTER CHANGES.
The pipe operator and N1 are right. Four general statements are false or too strong (findings 1 to 4), and the screen leaves choices open.

**FINDINGS**

1. **decides. N4 is too general.**
   - "Any eddy viscosity ... non-local or not" holds only for a finite scalar multiplying the local gradient, -uv = nu_t(y) U'(y). There nu_t may depend on anything.
   - It is false for the usual non-local eddy viscosity, uv(y) = -∫nu(y,y')U'(y')dy'. A finite kernel gives stress where U' = 0.
   - "Version 1 is out for this reason alone" does not follow. An offset it cannot make is not shown to exceed a row limit.
   - Meyer is cited through a D90 report that is not in this commit.

2. **decides. The N4 sign is conditional.**
   - I re-derived y_max - y_0 = (T/c)K', and it is correct for scalar gradient transport and linear total stress.
   - "The rough side" also needs K to rise toward the rough wall at the velocity maximum. K is an output of the closure, so this is assumed.
   - Tensor transport adds terms such as uv·d(vv)/dy.
   - "By the same argument" fails for the annulus, where total stress is not linear in r and cylindrical transport has extra terms.
   - No script checks N4.

3. **decides. "Exact" is claimed for D in walled flows (section 5).**
   - Rapid pressure is exact for C(n) only in homogeneous turbulence. Using it point by point in a pipe or channel is a closure assumption, and it is missing from A1 to A6.

4. **decides. N2 is an overclaim.**
   - The missing production of v, w at kx = 0 is correct.
   - Section 0 says flatly that Couette "needs" two points, while N2 calls itself "an argument, not a proof, for closures with transport".
   - Matching S k/eps and P/eps does not exclude "any map from local state".
   - The headline should cover 1-D solutions only. One-point closures solved in the cross-plane can produce curvature rolls (my general knowledge, not checked here).

5. **limits. "Spanwise rotation and curvature have A = 0" is wrong.**
   - In the page's own notation, curvature has S = 0 and A = r d(V/r)/dr, not zero.
   - The E6 formula is right, but the script types its matrix in rather than deriving it.

6. **limits. Pipe operator.** I re-derived it: S, A, the signs and rotation counted once are all right, as are E0 to E5b.
   - E5b's growth^2 leaves out the turning of k. The script says so; the table headed "Exact" does not. The true value is u_r''/u_r = growth^2 - 2(As+Sc)^2 (my sympy check). This strengthens the reading.
   - "Reverses the sign on the longest-lived eddies" is too strong. At A = 0 the c = 0 mode is neutral, and small tilts are amplified for one sign of c and stable for the other.
   - E3 is for k_r = 0 only, so it does not tie the full <u_r u_theta> to tilt.
   - "The same fact, not two" needs a slow term proportional to u_theta u_z.

7. **limits. S-RDT did leave A out** (`rdt.py`: S and Omega only).
   - This voids the general conclusion ("not the cause", "the suppression is not linear"), not the test.
   - The register must say: *failed for axial shear plus rotation without the azimuthal shear A, isotropic start, one rotation-blind lifetime; the full linear operator is untested.* The count of 2 stays.

8. **decides for the screen. S-RDT's printed values are not converged in time horizon.** I ran its own function, still with A = 0, at lifetime 0.38:

   | N | F, tmax 6 (printed) | F, tmax 12 | F, tmax 24 |
   |---|---|---|---|
   | 0.25 | 0.969 | 0.989 | 0.990 |
   | 0.5 | 0.974 | 1.038 | 1.040 |
   | 1 | 1.147 | 1.489 | 1.538 |
   | 2 | 1.655 | 2.674 | 3.644 |
   | 4 | 1.217 | 1.877 | 3.015 |

   - The old failure gets worse. The control "must return the printed values" fixes a truncated answer, and the horizon is not among the numerical checks.

9. **decides for the screen. Open choices and lines.**
   - *A from <u_r u_theta> = 0* is legitimate: the momentum balance gives nu·A. But no search range, sign or choice among several roots is stated, so two readers can differ.
   - *L2 is called "the old line, unchanged".* The band is; the decision is not. Before, any N outside meant "otherwise not". Now a kill needs N = 0.5 and 1 both outside.
   - *L1 and L3 failing everywhere* is still only "undecided", although it would refute section 3.
   - *L1 is weak:* a constant p of 1.8 passes all four N.
   - *L3* has no A = 0 value beside it, so it may not discriminate.
   - *"Broken: A3 or A2"* omits isotropic start, the 0.38 lifetime and local homogeneity.
   - *"Explains the pipe, and D goes on"* is too strong. Measured S k/eps and Omega k/eps are inputs, and D's nonlinear part is not in the screen.
   - "Consistency test" is the correct name.

10. **limits. Constants.**
    - D's 7 is a lower bound. The repository's elliptic-blending model has CL, Ceta, CT, A1 and a blending exponent where D counts 2.
    - The loss form 3n.R.n/q^2, isotropic return and scalar transport are choices counted as nothing.
    - Y's "2 to 3" cannot be counted while its rate is unwritten.
    - A1 to A3 are honest but incomplete (finding 3).

11. **minor. N1 is valid,** both the linear part and the topological part, for continuous, autonomous, finite states over all initial spectra. Its scope note should add that it says nothing about the restricted states real flows visit. So "direction must be in the state" (80%) is a bet, not a consequence.

12. **minor. "As large as the local rotation"** holds to about N = 1; A/Omega is 0.6 and 0.4 at N = 2 and 4.

**WHICH CANDIDATE:** neither yet. D is the only one defined well enough to derive, but its rotation-blind loss already failed blind (N3: +0.121/+0.128 against +0.037/+0.039), so that part comes first. Y has no written rate and is not a derivation.

**MAY CLAIM:** the exact homogeneous operator with A; N1 as scoped; S-RDT's kill narrowed.
**MAY NOT CLAIM:** that A explains the pipe; that two points are proven necessary; that all non-local eddy viscosities are excluded; 7 or 2 to 3 as final counts.

**CHECKED BY RUNNING:** `verify_logs` on the identities script: OK.
**NOT CHECKED:** the new screen (not run, no root computed); Meyer, Hanjalic & Launder and the other papers; the S-bend and curved-shear scores; Y's cost; novelty. No scores, vault or injection data opened. Worktree removed.
