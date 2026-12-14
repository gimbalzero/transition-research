# Judge report: DERIV_LRA_T section 9 (rival a''), DERIVATION mode, commit 0d135d4 (2026-12-14)

Stored verbatim.

JUDGE REPORT  mode=DERIVATION  item=DERIV_LRA_T section 9 (rival a'')  commit=0d135d4
VERDICT: UNSOUND as written. In your scale this is PASS WITH REQUIRED CHANGES: the paper steps mostly hold, but 9.6 may not be frozen until items R1-R9 are fixed.
Reason: the run script does not compute the predicted quantity. One closure step and one code fork are not in the assumption table. The sensitivity and uniqueness checks have no consequence for the verdict. And the coarse pass has already been run, under a clause that still allows the numerics to change.

FINDINGS (most serious first)
1. There is no committed kappa evaluation and no committed evidence for 9.4(i). fp62_a6_solve.py prints no I, has no stopping rule at dr<1e-3, and writes its states to a scratchpad outside the repo (fp62:58-60). The only committed .py that uses markov/UniformLog is fp62, which has no log. The claims of triad conservation to 1e-5, "T/noise 0.0015", "+1.1%" and the converged coarse state (dr 2.6e-6, E 38.3) rest on uncommitted scratch scripts (a6x/tprof/angx). The converged state is not even in NOTES; it appears only in 9.6:583-590. The earlier re-review condition C1 (driver and I evaluation committed before kappa) is unmet again.
2. A closure step is unlisted. 9.1-9.3 define A6 with dg/dtau = -eta(tau) g and eta(0)=0. The code (markov.py docstring, transfer_a6) uses g = exp(-mu tau) with mu = eta(tau -> infinity), so theta = 1/(mu_k+mu_p+mu_q). This exponential, asymptotic-rate Markovianisation is a further assumption that changes theta by O(1). It is not in the table and has no expected failure.
3. There is a code fork. fp62:35-40 sets mu from eta + eta_sub, that is, the A7 eddy-viscosity rate is added to the memory rate. 9.6:534 says mu comes from the S1 response. Reading A (S1 only) and reading B (S1 plus A7) give different theta, and so different kappa.
4. On point 1 of your brief, 9.2 is EXACT only in the continuum. Conservation per triad (symmetric theta, any common weight) follows. F >= 0 follows: the noise is a Schur product of PSD blocks (transfer.py), N = 2wP NN P^+ is Hermitian because PP=P, and the alpha/S1 weights are positive (quad.py, solve.py:74-85). Three gaps remain. (a) The legs R_p at off-table angles come from Dirichlet interpolation (field.py:31-40), which has negative weights, so R_p, and with it F_k, need not be PSD. (b) MuField uses the same interpolation, so theta >= 0 is not guaranteed. (c) Conservation needs the W-orthogonal projector (NOTES 07:00: relative error 1.0 with pinv). The A6 damping is not dissipative in the energy norm (fp60 log, smooth space: max +15 and +92), so stability of B is an outcome, not a consequence. 9.2 does say this.
5. On point 2: dropping the cut (9.5) is fairly described as removing an assumption. The window is listed (9.6:547). However, I is integrated over the window only (driver.kappa_of). The stress that A7 carries (nu U') is neither included nor declared excluded. That is a fork, at about the 1% level by my estimate.
6. On point 3: A7 is declared. The C_s=0.256 arithmetic (0.441/K_o) checks. The central value 0.2 ("Kraichnan-type") and the lower bound 0.15 have no citation, and Chollet-Lesieur and Kraichnan 1976 are not in papers.md. K_o=1.72 is the homogeneous LRA value, not A6's own, and the K_o check of 8.10 item 3 is still owed. The rule "A7-dependent" does not say whether a run labelled A7-dependent can PASS, or what happens if kappa at 0.15 or 0.26 leaves the band.
7. On point 4: the prediction may not be called blind without qualification. (a) The coarse pass is in effect already run at the frozen settings (9.6:583). E is printed, and E and I use the same measure (driver.py:90-101), so kappa^2 = (I/E)*38.3. Any standard stress/energy ratio then maps E to a kappa estimate: ratio 0.1-0.15 gives kappa about 2; passing needs I/E about 0.004. (b) The validity thresholds (-5%/+1%, dr<1e-3) and Anderson m=6 were set after this state was seen, and that state meets all of them; +1% sits just below the +1.1% seen at 12:30. (c) The cut was removed (9.5, aaebf50 08:27) after P_tot=0.86 was printed (implying kappa about 0.66), and 9.6 does not say so. (d) 9.6:561-562 still lets the numerics change until the first kappa, which is the clause the earlier re-review flagged (C2).
8. On point 5: the band merges target spread and margin. There is no central value, no prediction uncertainty from A6/A7, and the numerical error is not stated separately. Edge cases (for example fine 0.432 with a 2% grid difference) are undefined. The xi_min/xi_max checks ("should move under 2%") have no consequence. "Uniqueness checks" vary parameters, not the starting field, and the verdict for multiple fixed points is undefined. psi=8 is not refined between coarse and fine. From memory, not checked in the repo: the RNG kappa of 0.372 lies inside the band, so the band discriminates only modestly.
9. 9.4(iv) refers to "8.11", which does not exist.

REQUIRED CHANGES before freezing
R1. Commit the kappa evaluation (function, measure, angle sum) and the full commands for coarse and fine: n, its, relax, NR, NT, AAM=6, start (fresh, not a .npz), stopping rule and output path inside the repo, each with a log for verify_logs.
R2. Commit check scripts and logs for 9.4(i) on UniformLog: triad conservation, B spectrum, PSD.
R3. Add the exponential/asymptotic Markovianisation to the assumption table, with justification and expected failure.
R4. Settle the eta_sub fork in the text.
R5. State whether I includes the A7 stress.
R6. Define the verdict for: each A7-range outcome, the xi_min/xi_max shifts above 2%, non-uniqueness under at least one alternative start, and band edges with numerical error. State the prediction uncertainty, the target spread and the numerical error separately.
R7. Remove the clause allowing the numerics to change. Either discard the existing coarse state, or declare that the frozen coarse run re-runs from scratch and that the state has been seen.
R8. Extend SEEN: E=38.3 at the fixed point and its relation to I; the thresholds and Anderson settings chosen after convergence; the 0.86 seen before 9.5. Label the prediction "kappa not evaluated; fixed-point energy seen", not "blind".
R9. Cite and register the C_s sources; fix the 8.11 reference.

WHAT IT MAY CLAIM (after R1-R9): the kappa of one Markovianised, scalar-memory LRA (A1, A2', A6 plus exponential memory, A7, window) against [0.37, 0.43].
WHAT IT MAY NOT CLAIM: a blind prediction in the strict sense; a constant-free result if it is A7-dependent; a test of LRA-T or of the 8.6 terms; a pipe-versus-channel distinction; uniqueness of the fixed point.

NOT CHECKED: fp58 and fp59 were not re-run (15 and 20 min). fp60 and fp61 re-run: OK. I did not run fp62 (no log, more than 30 min). I did not read the internals of triad_ops' damping or s1_operator. I did not check the RNG 0.372 value against any source in the repo.

---

# Re-review, DERIVATION mode, commit b086386 (2026-12-14), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=DERIV_LRA_T 9.6 (rival a''), re-review  commit=b086386
VERDICT: SOUND WITH LIMITS once F1-F3 below are committed. Not freezable as written: answer NO.
Reason: R1-R9 are substantively met. But the solver runs at the frozen settings were launched at the moment of this commit (14:00:04 UTC), before judge sign-off and before any FROZEN line. 9.6 does not record this, and it does not state which verdict wins when the rules disagree.

RULING ON R1-R9
R1 met. Commands, env (NT, NPSI, AAM=6, ALT, OUT), stop rule (dr, dmu < 1e-5 or 80 its), fresh start and in-repo output are all fixed; fp63_kappa.py evaluates I_window + I_A7. Residuals: the S1 psi count stays hard-coded at 8 (fp62: s1_quadrature(NR, 8, ...)), so NPSI=12 on the fine pass refines only the alpha quadrature; state this. "Diagonal-kernel field" is in fact a Gaussian kernel in s (variance 0.36); rename it.
R2 met. I re-ran fp64 with verify_logs: OK. The local residual is 3.1e-3 and 1.2e-3 (n = 32 and 48), and the gate passes. The PSD check covers only the test field, not the solved states; 9.6 says so. The docstring's "O(h^6)" contradicts the observed order of about 2; the section text is correct.
R3 met. A6' is in the table with justification and a signed expected failure.
R4 met. Reading B is chosen and argued.
R5 met. I_A7 is included and its formula is stated (fp63).
R6 met, with one gap (F2).
R7 met in text: no-change clause, fresh starts, new C_s. But see F1.
R8 met. SEEN lists 2I prints, the 0.86 before 9.5, E = 38.3, the I/E relation, and post-hoc thresholds and Anderson depth; the label is "not blind in the strict sense". Gap: SEEN does not say that the central C_s was moved from 0.2 to 0.256 after the E = 38.3 fixed point at 0.2 was seen. The move is to the one value with a derivation, which is defensible, but it is a constant chosen after a peek and must be stated as such.
R9 met. Chollet-Lesieur, Kraichnan 1976 and Orszag 1970 are cited; two rows were added to papers.md. Both rows read "details from memory, unverified" and neither paper has been read. Recorded as a limitation. The 8.11 reference has been fixed (line 502). The 0.195 "reading found in use" has no source; it serves only as a sensitivity value.

REQUIRED BEFORE FREEZE
F1. Discard the runs launched at 14:00 and rerun every scored run (all seven tags) after the FROZEN commit. Each fp62/fp63 log must record the commit SHA. Reason: the hard rule (no solver before the DERIVATION judge passes), and fp62 prints E at every iteration, so those runs expose fixed-point state before the freeze. Evidence: commit time 14:00:04, an empty fp62_fine.log committed in b086386, and an untracked fp62_coarse.log in the working tree (I did not open it). Alternatively, keep them and disclose in SEEN the launch time and the fact that they ran before sign-off. F1 (rerun) is the clean option.
F2. Add one line on how the headline verdict combines rules 2-6. Rule 3 says that a central FAIL is a FAIL. Rules 4 and 5 do not say whether INCONCLUSIVE (window or multiple fixed points) overrides a rule-2 PASS or FAIL. State also whether the rule 3-4 alternatives (coarse only) are judged with or without a delta.
F3. Add the C_s 0.2 -> 0.256 change to SEEN as a post-peek choice. Fix the "diagonal-kernel" wording and the S1 psi = 8 note (R1 residuals).

WHAT IT MAY CLAIM (after F1-F3 and the runs): what 9.6 lists. That is, the kappa of one Markovianised scalar-memory LRA (A1, A2', A6, A6', A7, W) against [0.37, 0.43] under rules 1-6.
WHAT IT MAY NOT CLAIM: everything in the 9.6 "may not" list. Also: verified C_s provenance (the papers are unread), and fine-pass refinement of the S1 angular quadrature.

NOT CHECKED: fp62 and fp63 not run (fp62 needs well over 10 minutes and must only run after the freeze). I did not read the untracked fp62_coarse.log. I did not compare the stored judge/lra_t_9x_derivation.md byte for byte with my report.

Applied: F1 (runs stopped and deleted unread, rerun after the freeze), F2 (rule 7), F3 (SEEN extended, kernel wording, S1 psi = NPSI in fp62).
