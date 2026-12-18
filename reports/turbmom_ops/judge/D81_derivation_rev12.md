JUDGE REPORT  mode=DERIVATION  item=D81 §10.6 (K2d)  commit=fa9fb1a
VERDICT: UNSOUND (narrowly; three text/code fixes)
The per-seed Richardson rule is coded as written and its error estimate is never looser than K2c's first-order one. But it depends on "seed = roll state", and nothing enforces that. A seed whose three time steps settle in different roll states would still get a verdict, and the PASS wording claims "both roll states" whether or not two states actually occur.

FINDINGS (most serious first)
 1. Roll-state identity is assumed, not tested. §10.6 justifies K2d with "the seeds settled into different roll states (m 6 … 7) … K2d therefore judges each seed's state on its own". Yet `validation/turbmom_d81_k2d.py` (`seed_outcome`) reads m peak as a reading only. Each dt is a fresh chaotic run from the same initial field, so b_h or b_q can settle at m=6 while b (dt0) is at m=7. When that happens, d1 and d2 mix a state difference (K2c spread 0.55) with the time error. r can then come out anywhere, and the script still prints PASS, FAIL or SPLIT. The procedure must state what a within-seed change of m peak does to the seed's outcome.
 2. The PASS wording is unearned as written. The script and §10.6 print "D81 holds Couette within ±3 % in 2D-3C for both roll states" on any double PASS, even if both seeds end in the same m. The claim must depend on the m peaks actually observed.
 3. The backend limit is misstated and cannot be checked. Result files do not record the backend: `backend` is None in all three K2c Couette files (I loaded them). The driver takes the backend from the environment. The limits line ("agreement within twice the round-off floor") treats backend differences as round-off-sized. In an unsteady roll flow (batch spread about 0.4 point) a round-off difference grows into a different realisation, so its effect is SE-sized and is covered only by SE, not by the 6.6e-10 check. Seed a's dt0 and dt0/2 jobs finished at 00:42, after the 00:35 switch, so their backend history is mixed and unrecorded. The limit text must say this.
 4. Noise in r (limit, not a misread of the verdict). From the committed SEs (0.13, 0.24, about 0.2): SE(d1) is about 0.27 against d1 = 0.86, and SE(d2) is about 0.31 against an expected d2 of about 0.43. If the error is exactly first order, my hand estimate gives each seed roughly a 35% chance of NO VERDICT by the S1b guard (r ≤ 1.2 or d2 < 0) from noise alone. Overall that is roughly a 55–60% chance of NO VERDICT. When d2 comes out small by noise, r is large and E = |d2| understates the dt0/4 error. U's 2 SE(x4) term protects the verdict except near the band edge. SE comes from 4 batches (3 dof; `batches`, d81_k2c_run.py:127-139), so "2 SE" covers about 86%, not 95%.
 5. There is no discrimination check against the reference. K2d has no C1/QCR job. QCR's −3.77 is at R1, dt0. D81's own shift from dt0 to dt0/4 is expected to be about +1.3 point. If QCR shifts similarly it lands inside the band. §10.5's contrast with QCR is not time-converged.
 6. The grid test is carried over at dt0, where the time error (about 1.7 point) is 50× the grid difference (0.030). Its tolerance (0.467) is almost all SE (`tol`, turbmom_d81_k2c.py:46). The grid error at dt0/4 is not measured and is not part of U. This is stated as a limit; it stands.
 7. Freeze order. K2c's x1, x2 (seed a) and x1 (seed b) were seen; this is disclosed. Dropping the seed-agreement test after it failed by 0.549 against 0.536 is post hoc. It is mitigated because both seeds must pass separately, and E ≥ |d2| is never looser than first order. Two of seed a's three inputs are already known, so seed a's outcome is largely foreseeable. The test is not blind.
 8. The claim "Tested on synthetic cases before commit" has no committed test; I checked the branch logic by reading it. Batch 1 of K2c's a_h (−1.13 against −2.05/−2.20/−1.79) suggests a transient may remain at T0 = 100.

Ran: `python3 tools/verify_logs.py --jobs 2 validation/turbmom_d81_k2d.py validation/turbmom_d81_k2c.py`: both OK (K2d log is PENDING, 3 jobs missing). I loaded the three K2c Couette result files: x, se, batch values, backend = None.

REQUIRED FIXES
 1. Define the seed outcome when the m peaks of a seed's three jobs differ, in §10.6 and in `seed_outcome`.
 2. Make the PASS verdict text depend on the observed m peaks: "both roll states" only if they differ at dt0/4.
 3. Correct the backend limit (finding 3), and record the backend in each new job's result or state that it is unrecorded.

ADVICE (not required)
State the estimated chance of NO VERDICT from noise in r. Commit the synthetic tests or drop the sentence.

WHAT K2d MAY CLAIM (once fixed): screen-grade, 2D-3C, Couette only. Each seed's dt0/4 value lies inside or outside ±3% by more than 2 SE plus a three-point time-error estimate, at R2.
WHAT IT MAY NOT CLAIM: grid convergence at dt0/4; a bound (E is an estimate); "both roll states" without differing m; that D81 beats QCR or any standard model (no refined reference run); anything about the channel, 3D, stability, uniqueness or the law; a blind test.

NOT CHECKED: the ±3% band's origin in the data README (fixed by earlier judged freezes); the flow3d_rans C++/Python check itself; the claim that Lie splitting is first order; whether `Job` behaves correctly at dtf = 0.25 beyond reading `self.dt = DT0*dtf` (no job run).
