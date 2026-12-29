JUDGE REPORT  mode=GATE  item="v9 examiner of memory 2"  commit=2b2b797   (Alfdis)
VERDICT: PASS WITH CHANGES. Conditions 1-4; if they aren't met in the file before a program, read this as NOT READY.
As written, the "impossible" row would decide the unstirred-leg kinds by something that isn't memory. The nets, the exact side and the comparison itself are sound and cheap.

Own programs, /tmp/claude-0/s/982888984227/scratchpad/alfdis/: net.py (exact ladder, all six waves, both components), t2.py, t10.py (rungs), cl.py, run_cl.py (the matrix closure given the exact R), fdt.py (C = G R). memory_geo re-run: same as its log.

FINDINGS
1. [decides] "A negative C(k,w) means the closure can't hold the energies" misleads for unstirred waves (memory2_lines s.3, s.5).
   (a) By the closure's own energy budget, the fitted Q minus the true stirring equals exactly the transfer miss. For an unstirred wave, Q = (exact transfer matrix - closure transfer matrix) summed over its trios. Its true value is zero, so any miss of either sign, in either component, makes it non-positive, however small. D(w) falls off at large w, so C(w) then goes negative there.
   Own check: tr Q = 4 nu F + 2 sum(Pi_ex - Pi_cl) holds on every wave run, to the step error.
   (b) Own runs. "Holes" nets L (pair 1; R = 1, 2, 4), S pair 1 (R = 4), S pair 2 (R = 4): every one has an unstirred wave with one negative eigenvalue of Q (e.g. L R=1: -.034, +.052) and C(w) < 0. So all would be "impossible". Yet on L, rho = .990-.997 at R=1, .981-.996 at R=2, .969-.994 at R=4, i.e. "right" by section 5. The sign holds with half step and twice the range (checked at L R=1). The one stirred net run (S uneven 1, R=4) has all Q positive.
   (c) So the four "-h" kinds would likely read "can't hold the true energies" whatever their memory, and section 6 would send that to versions 2 and 7 as a fault.
   (d) "Beyond rounding" is undefined, and the verdict hangs on it. The negative part is only 4e-7 to 7e-6 of the peak of C(w). One tolerance gives "impossible", a looser one gives a rho.
2. [decides] rho depends on how the energies are held, and only half that choice is listed. Section 7 lists "equal-time averages rather than stirring", not that the holding is done by a constant (white) matrix Q. That sets the short-time shape of C. Own run, same equations for G, C = G R instead (a different construction, not the same closure): L holes R=4 gives rho 1.18-1.21 where white Q gives .97-.99. That is "right" against not right. Nothing in the file forces white Q (rule 11). "The closure's memory" means this construction's, fictitious stirring included.
3. [limits] "rho is the closure's memory over the true one" is more than shown. Basis, phase and equal push: confirmed (momentum leaves no second-order average between different waves here). But rho also holds:
   (i) the exact fourth-order cumulant, which adds to the source and need not be a duration (the plan says it counts it);
   (ii) three push terms that nearly cancel and, in the closure, need not share one memory, since C isn't G R;
   (iii) the fictitious stirring of findings 1 and 2;
   (iv) a projection that leaves the across part out of the verdict.
   Own case: S holes 1, R=4, trio (0,2,4), counted (12% of the largest): rho .78 ("too short") with an across part of .30. That is mostly a wrong share among the legs.
4. [limits] Section 6 claims more than the rows test. "What it gets wrong in energies there isn't memory" does not follow: a "right" verdict ignores the across part (finding 3), the trios left out under 5%, and up to 10% in rho. An energy miss on the closure's own feet is not examined by any row.
5. [limits] Rows. There is no precedence between "can't hold" (half the nets) and "not examined" (under 4 count). Under half impossible lets the rest read "right" with a net dropped. "Examined" doesn't say whether "can't hold" counts. A negative rho would be called "too short".
6. [limits] Copies, in part (first gate, point 9). L kinds are 4 shapes x 3 stirrings. Se and Sv are 2 shapes x 3, so "at least 4" and "three quarters" can be met by one or two triangles. N pools the same shape and stirring at two losses. "Sv against Se: size held" holds for the trio; the other waves' losses change too.
7. [limits] Regression from the first plan. Its guard for unstirred waves (no answer before its nudge) is gone, although memory_record names that trap. Two starts don't replace it (judge/push_real_waves_audit.md: other solutions from other starts).
8. [limits] Settling is feasible but not certain. Own trial: rung 9 (219,562) 10-22 s, rung 10 (617,194) 40 s and 6.2 GB per solve at R=4; 18 nets fit well inside 10 core hours. Four such solves at once don't fit in 15 GB. Moves 8 to 9 at R=4 were .4-1.2% (L, ruler .6) and 3-5.5% (ruler 1). S holes 1, R=4, ruler 1, trio (0,1,3): 9 to 10 moves 3.7% of the largest leg, so not settled by that reading, and about 2.9% if |Pi_t| is the vector length.
9. [minor] Not fixed: the norm in "|Pi_t|"; which ruler's and rung's Pi enters rho; that B is symmetric in (b,p),(c,q), on which X and R rest; index order and conjugates in the closure; whether negativity is by lowest eigenvalue. No control asks for rho -> 1 as R -> 0.
10. [minor] "R=8 if hours are left": section 6 has no row for it.

ANSWERS
1. Defined, basis and phase free; push the same: yes. "Only memory": no (finding 3).
2. Matrices are right in outline and Q is fixed (linear, four numbers a wave). The sign misleads for unstirred waves (finding 1). A negative Q is unphysical, but it says "the closure hands this wave more, in some component, than truth", by any amount.
3. Yes. Nets unique, no two shapes copies, one wave of each opposite pair in every trio (checked). R, X, theta* defined given the symmetric B.
4. Yes at R = 1, 2; at R = 4 most likely, with a risk on S at ruler 1 (finding 8). Random paths not tried.
5. Findings 1, 5, 6. For -h kinds, "right" and "too long" can hardly be reached. 3% per leg against a 10% band is adequate.
6. Points 1, 3, 4 (in name), 5 and 7 (mostly) are answered. Point 2 is answered except unstirred waves; point 6 except findings 5 and 9. Missing choices: findings 1, 2, 9. Nothing else against the rules.
7. No. The few-per-cent excess for like-sized stirred trios at true energies is already on record (push_endless_partners_audit), so "right" or near it there would add little. A trio-by-trio exact comparison with long and unstirred legs is not in what I read.

CHANGES (all on paper)
Conditions:
1. No kind gets a verdict from the sign of C(w) or Q unless the file shows that the sign measures something other than the sign of the closure's transfer miss. Say what is reported for every converged net, and what a negative Q is then called. Define any tolerance.
2. List the white constant Q as an unforced choice, and limit every verdict and consequence to "this closure with this way of holding the energies".
3. Rewrite section 6 to what the rows of section 5 can show: rho along the exact direction, counted trios; no "isn't memory" without the across part, left-out trios and tolerance.
4. Declare that my numbers above (rho on L holes 1, S holes, and the negative Q) were seen before these changes, and give each change its reason from the equations, not from them.
Others:
5. Precedence and meaning of the rows (finding 5); say how repeated shapes and pooled losses count.
6. Restore a causality test, or show it is automatic in the solver.
7. Fix the items of finding 9.

WHAT A RUN MAY CLAIM: for this closure, built this way, at true equal-time matrices, on these nets and R: how its trio transfers compare with the settled exact ones.
WHAT IT MAY NOT CLAIM: that rho is a memory time; that "impossible" shows a memory fault; that energy errors aren't memory; anything on Kaneda's form, version 2.2, many partners, a flow or walls.
NOT CHECKED: random-path side; R=8; equal-loss nets and most of the 18; my closure has no independent second code (its checks: energy identity, step and range at one point, rho -> near 1); step/range on rungs beyond those listed; lab_book and literature; no closed file opened; nothing written in the worktree or main checkout.
