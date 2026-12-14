# Judge re-review, DERIVATION mode: DERIV_LRA_T section 8 / 8.9 rival (a), commit ebb72d7 (verbatim)

JUDGE REPORT  mode=DERIVATION (re-review)  item=DERIV_LRA_T section 8 / 8.9 rival (a)  commit=ebb72d7
VERDICT: PASS WITH CONDITIONS for the rival (a) solve only. LRA-T itself is still not ready to freeze.
Reason: the U=0 derivation of the response term (8.5) and the S1 wall operator check out, and 8.9 is blind and falsifiable as far as committed history shows. But the code that would produce kappa is not committed, the frame and shear-weight step in C is asserted rather than derived or tested, and the numerics leave forks open.

What I ran: tools/verify_logs.py --jobs 2 on fp43, fp44, fp45, fp46, fp48, fp49, fp50, fp52, fp53 and fp54: all OK. fp47 FAILs under verify_logs because it opens "fp40_transfer_energy.py" by a relative path. Run from its own directory it matches its log exactly. fp51 not run (it has no committed log). By hand I re-derived the S1 sign and factor (Pi -> -K'K'K'K'/K'^2, giving -2(K'.C.K')K'(K'.d)/K'^2), the I = kappa^2 normalisation, the d^2q = rho^2 d(ln rho) dpsi weight, and the X_1 shear weight from (8.1).

(i) Findings 1-10
1. Partly answered. A2' is now its own assumption (DERIV_LRA_T.md:203-209). Still missing: the H rival is "to be derived" (:305), the expected failure is "from memory, unverified" (:207), and the claim "exact in weak-shear limits" is not shown.
2. Answered for U=0 (8.5, fp44 reproduces to 1e-6). With shear, C = int S Q (:259) is stated, not derived.
3. Answered. The force list in (8.1)-(8.3) is complete. fp43 checks it in a 2D kinematic background only.
4. Partly answered. S1 on the wall grid is coded and checked: pairing identity 5e-16, and the homogeneous-limit error falls as sigma^-2 to 1.9e-2. The wall-crossing argument holds at second order. All other terms are open.
5. Answered as a list (S3, cross terms). Not coded or checked.
6. Partly answered. M is defined, but :77 writes the time-convolution form (int M G(r|s)) while :277 says TCL "as 8.5 shows", and 8.5 has no memory term. F3 and F4 act on delta a, not on G, so the G equation is not closed in G. Not relevant to rival (a).
7. Partly answered. Committed targets, a SEEN list and a convergence rule are now given. There is still no point prediction and no prediction uncertainty. The band [0.37, 0.43] merges the pipe and channel targets plus a 0.01 margin.
8. Answered by counting only (8.8). The cut test at :384 is "reported" with no decisive criterion, so the h-independence claim is never put at risk.
9. Answered for A2'. The size of the A1 error is still unknown.
10. Open but minor. ":68 independent route" and ":120 exact only to first order" stand uncorrected.

(ii) Prediction 8.9
- Falsifiable and blind on the committed record: no committed log evaluates I or kappa. Targets come from committed files (data/superpipe_mckeon2004 README:43; fp53 from data/channel_dns).
- The SEEN list leaves out earlier closure outputs (fp31 EDQNM b12 = -0.160; fp34).
- The scope is stated honestly (:352-358): a fail does not separate A1, A2' or the omitted terms.
- :353 calls this "the published LRA". However, C carries the shear weight, which NOTES.md:631 presents as a correction. No committed text shows that YIK's damping has it.
- Forks: none of these is fixed in 8.9:
  - the xi map scale L and the tau map;
  - the Magnus substeps (fp54: 8e-3 error at 4 substeps);
  - whether rho [1e-4, 1e4] applies to the alpha quadrature, the q quadrature or both;
  - the I quadrature (theta rule, the xi=0 node under dxi/xi);
  - the iteration scheme, start guess and tolerance;
  - the G_eul -> G_lag table conversion.
- Uniqueness (section 6) has been dropped.
- :374 lets numerics change after kappa is seen, with disclosure only.
- The build-order tests in SOLVER_PLAN:39-46 are not run: K_o at large xi (module 3), and the isotropic S1 limit recovering fpD1 (module 4). The plan says nothing is solved before all pass.
- Expected failure 5 (:398) cites fp51, which has no committed log. The working tree, which is not evidence for this commit, holds an untracked fp51 log in which the coarse alpha grid (16x32) differs from the reference by 51% on the 0.1<xi<10 rows. That puts the 2% coarse/fine rule at risk.

(iii) S1 operator (lra_t/response.py, lra_t/solve.py:83-109)
- The Pi tensor, the Neumann row, the factor 2 and the elementwise pairing follow 8.5 and 8.7 (fp52).
- The phase e^{+i q_x U(y) tau'} on X's row, applied on top of Q_eul = G_eul R, matches assemble.py:32-35. It removes sweeping correctly for X at y.
- The shear weight (solve.py:98) matches X_1 = int(v_1 + U'(t-r) v_2) dr, which follows from (8.1).
- Unstated step: 8.5-8.7 are derived in labels at U=0. Using them in an Eulerian G with the Eulerian projector, Eulerian D at k+q, and a phased Eulerian Q in place of the Lagrangian Q is a step written nowhere. Only :349 names it.
- No committed script tests the C construction: phase sign, shear weight and transpose. fp54 (3) runs with no background, and fp54 (4) checks the time-step order only.
- solve.py has no fixed-point driver and no I evaluation.

CONDITIONS (all committed before any kappa)
C1. Commit the driver and I evaluation, and fix every fork in (ii) in 8.9.
C2. State that any change to the numerics after the first kappa makes the result non-blind. Define the verdict when the fixed point is non-unique or depends on the start guess.
C3. Either add a committed check of the C construction, or record that the result may not claim it is verified.
C4. Write the Eulerian-frame step as a labelled assumption or derivation. Correct the "published LRA" label, or support it.
C5. Commit the fp51 log. fp47 must pass under verify_logs.
C6. Run the SOLVER_PLAN module tests, or declare them dropped.
C7. Give the cut test a decisive criterion, or record that the result does not test h-independence.

WHAT THE RESULT MAY CLAIM: the kappa of one plain-LRA-type closure (S1 only, shear-weighted C, A1 and A2') on the wall grid, against [0.37, 0.43].
WHAT IT MAY NOT CLAIM: a test of LRA-T, of the terms in 8.6, or of A2'; a pipe-vs-channel distinction; h-independence; a first-principles kappa with a stated uncertainty.

NOT CHECKED:
- fp51: no committed log, and it takes about 10 minutes.
- The YIK PDF.
- The internals of transfer.py and quad.py beyond their logs.
- The conventions inside the T sweep.
- Whether the 2% convergence rule can be met.
