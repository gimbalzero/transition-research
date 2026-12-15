# Judge, DERIVATION mode: DERIV_LRA_T 9.7-9.8 (rival a‴), commit 62c9a94 (2026-12-15), verbatim

JUDGE REPORT  mode=DERIVATION  item=DERIV_LRA_T 9.7-9.8 (rival a''', with the two addenda)  commit=62c9a94
VERDICT: UNSOUND. Do not freeze 9.8 as written.
Reason: The 9.8 equations follow from 9.2-9.3 under A6, and the code implements them. But the ledger leaves out two simplifications that matter over the memory times a''' now uses, it ignores the window failure that has been measured, the smoke script prints E (which leaks kappa), and owed items 1-6 do not cover these.

What I ran: verify_logs on fp66, fp67_memory_check and fp68 (all three OK). I read memory.py, fp67_a6m_solve.py, markov.py and response.s1_operator, NOTES (2026-12-15), the last entry of lessons.md, the a''' prior-art report and the earlier 9.x judge report.

Ruling on (1), equations and code:
- Under A6 and A2' (Q = gR, G = gP), the 9.2 one-time form gives theta = int g_k g_p g_q, symmetric in the three legs.
- G_q(tau) = G(phi_q; |q| tau)/|q| and a_k(q) are 9.3 term by term.
- The code does the same: solve_g; the trace identity tr(W P S1 R) = tr(S1 R W P) in s1_contribs; linear interpolation of G in angle, consistent with linear interpolation of g. fp67 reproduces fp66 (5.253), and theta changes by 6.6e-5 when the s grid is refined.
- fp67 confirms eta_inf = mu at the a'' state.

FINDINGS
1. Unlisted simplification: the shear weight in X. 8.5 (lines 259-262) says C_bi = int S_bc(t-r) Q_ic dr, which contains the U'(t-r) u_2 term. 9.3/9.8 use C = [int g] R^T with no such term. That is the YIK (a') form, and dropping it is the 8.10 A1 issue. It appears in no ledger. With half-lives of about 0.5-0.7 and U' = 1/xi, S tau is O(1) at xi ~ 1, so the term cannot be dismissed as small.
2. Unlisted simplification: the advection phase. 9.3 (line 486) writes "(advection phase)" in C and then drops it. 9.1 says only that differential advection is lost inside the triad memory, not inside the response. Fork: an "operator response" (item 5) without the phase and the shear weight gives one size for the A6 error; with them it gives another. Item 5 must say which version is the fuller one.
3. The window finding is missing from 9.7 and 9.8.
   - ximin003 gives kappa 1.933 against 1.471, +31% (fp63_kappa.log). fp68 shows the whole state, energy and mu included, scaling with xi_min.
   - 9.7 names only A6' and says the evidence "points to A6', not A7". That attribution goes too far: fp66 measures theta at fixed R and does not show that A6' explains kappa.
   - The 9.8 ledger keeps W with an "expected failure" that has in fact been observed. 8.8's claim that the fixed point does not depend on h is contradicted numerically for a''.
   - NOTES 01:03 owes a test of the xi_min dependence at the a''' state, but 9.8's owed list does not include it.
   - Under the lessons.md rule (a shortcut that moves the result by more than about 10% is removed, not frozen), W at 31% blocks a freeze unless the measurement at a''' says otherwise.
4. The smoke script leaks kappa. Owed item 2 says the smoke prints no kappa, no I and no production, but fp67_a6m_solve.py prints E at every iteration. NOTES records I/E = 0.064 for a'', so kappa is about sqrt(0.064 E).
5. Owed item 5 has no threshold, no consequence and no specified state.
   - It does not say which quantity is measured (theta, rates, transfer; not kappa), on which state, or what follows when a size exceeds 10%.
   - "Nt 8 vs 12" changes the R tables as well, so it does not isolate the interpolation of g.
   - A7' has no defined fuller version to compare against.
   - The xi_max 60 and Nt 12 runs duplicate frozen alternative and fine runs. Running them before the freeze makes them seen.
6. The code check is incomplete. Nothing checks that transfer_mem with g = exp(-mu s) reproduces transfer_a6. 9.8 claims a'' is "recovered exactly", but a'' interpolates mu trigonometrically (MuField) while a''' interpolates g linearly, so the limit is exact only in the continuum. There is also no UniformLog conservation check (as in fp64) of the memory-weighted transfer.
7. The claimed consequences are conditional.
   - Realisability and theta > 0 need theta to be finite, i.e. eta_inf > 0. The code truncates at s = 1e4 (right=0) without a check.
   - The "Gaussian start" holds only for s << 1/|q|max (about 3e-4 for the coarse window), and A7' makes the start exponential. "This is why theta exceeds 1/sum(mu)" is a heuristic, not an exact statement.
   - Energy conservation holds: theta is symmetric and common to the six members.
8. The validity rules do not carry over. Rule 1's dmu has no counterpart in a''': it needs criteria for convergence of the g solve (maxit is reached silently) and for g(s_max).
9. Item 6 depends on an unread paper.
   - "K_o ≈ 1.72" rests on GRH 1992; GKB 1988 has not been read.
   - The text does not say what is done if the check fails, or how the code, which runs on the wall grid, reaches the isotropic limit.
   - C_s = 0.441/K_o is a constant taken from the EDQNM closure, not derived from a''''s own closure. The owed sub-grid limit of 9.4(ii) is dropped without comment.
10. The formal a'' verdict (the fine pass) is still pending. The a''-class coarse-fine numerical error is therefore unknown.

WHAT AN ACCEPTABLE FREEZE MUST CONTAIN (item 4):
- the band [0.37, 0.43], with the target spread, the measured shortcut sizes (prediction uncertainty) and the numerical delta kept separate;
- rules 1-7 adapted to a''' (finding 8);
- the run table with fp67 commands, recording SHAs;
- SEEN: every a'' kappa (1.47, 1.47, 1.57, 1.93), the theta ratio 5.25, the half-lives, fp68 profiles, I/E = 0.064, the 25x estimate, any item-5 runs and the prior-art K values;
- the label "not blind".
Items 1-6 are not sufficient without findings 1-8.

WHAT THE RESULT MAY CLAIM: a''' removes A6' (exponential memory), and its memory equations are consistent with 9.2-9.3.
WHAT IT MAY NOT CLAIM: "adds no assumption apart from A7'"; that the a'' failure is attributed to A6'; that the prediction is independent of the window; that the prediction is blind.
NOT CHECKED: no a''' solver run exists, so B stability and the fixed point are unknown. I did not read triad_ops or field interpolation internals. GKB 1988, Kraichnan 1959 and Kaneda 1981 not read.
