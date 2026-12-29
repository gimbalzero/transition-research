JUDGE REPORT  mode=DERIVATION  item=v9 limit of endless rungs  commit=9253dda  (Hallgerd)
VERDICT: SOUND WITH LIMITS
(1), (2) and (4) are correct and the old cut's limit does keep the ruler, but the F1 and independence wordings, the size count and the choice table need repair, and the three predictions are not fit to be frozen as written.

Paths are under reports/turbmom_ops/push/v9-chances-in-motion/. "RL" is ruler_limit.md. My programs are in scratchpad/hallgerd/ (trio.py, four.py, five.py, five2.py, four4.py).

FINDINGS (most serious first)

1. [decides claim 7] Prediction 3 (RL 5) cannot fail at s = 4 as written. "Nets A, B and C" are not on the nets of partners.md; they are the FOUR-wave nets of bridge_lines.md:12. With n = 4 and s = 4, s = n, so (1) with (4) is the exact law, which is positive by construction. The sentence names no s.

2. [decides claim 7] Prediction 1 tests the program, not the claim. (1) with (4) holds no Theta by inspection, so two rulers can differ only through the basis truncation, and "once rungs have settled" excuses a difference. The 1% line is also loose: the OLD form at s = 4 < n passes it easily at weak exchange (five.py/five2.py: rulers .6, 1, 1.5 F agree to about .07%). Prediction 2 can fail, but has no n, rung, draw count, measure of "nearer" or margin. None states a number, numerical error or target spread. The cases are all seen; only the new form's output is unseen.

3. [decides claim 3, wording] "(4) holds exactly when groups that share nothing are allowed to share nothing" is false as an "if and only if". Independence across a split is sufficient for the joined part to vanish, not necessary. RL section 3 itself states only the sufficient direction.

4. [decides claim 3, wording] "F1 doesn't unless one group shares nothing inside" is wrong. F1 factorises, F1(A+B) = F1(A) F1(B), so it vanishes whenever either factor does. For three waves F1 is only the triple joined part, which can be zero while the waves share in pairs. four4.py: a 2+3 law, the three sharing pairwise (9.8e-3), F1 = 1e-17. The conclusion "F1 is out" survives, since F1 is not zero for every independent split (committed check, 5e-4).

5. [limits, size] "One function of s variables for each group whose waves can meet ... less by about n" (RL 3) is not supported. Waves that cannot meet in one product still share through their strengths, so their p_S is not a product. (1) with (4) needs p for EVERY group up to s. Dropping the others is a further, unstated cut; the zero-sum saving applies to averages of one product, not to whole laws. Also "s variables" assumes one real number per wave, while the ride claim needs cosine and sine as one wave (at least 2s variables, more with polarisations).

6. [limits claims 4, 6; "equation"] What a wave is, is a dial of the same standing as Theta. It is a continuous family of bases, nothing forces it, and it drops out only at s = n. RL rejects the old form as "no equation" for exactly that reason, then heads the new one "without a ruler" and closes the lab entry with "no number is needed". The gap is admitted and called the weightiest, which is honest, but by the page's own test (1) with (4) is not yet one equation either. Separately, s = 4 is itself a number. The table calls it "numerical limit if answers settle; at fixed s it is the claim". A flow cannot reach s = n, and 4 was picked from runs on these nets (s = 3 off, s = 4 near). Under rule 11 that is an open choice, and it should be listed as made after results.

7. [limits claim 6] The table is incomplete or mislabelled.
 - Kirkwood superposition (the product form) also respects independent groups, has an explicit formula and keeps chances positive (four4.py, error 2e-17). RL names only the maximum-disorder rule, "no formula". What would separate (4) from Kirkwood, namely consistent marginals and total chance, is not used.
 - Missing choices: which decay or function class p_S must lie in once q is gone; whether every group is kept or only groups that can meet; how the products in (4) are truncated "in the ladder's functions".

8. [limits claim 5] "Whatever five swirls share is made of what fewer of them share" does not pin down (4). Kirkwood, maximum disorder and F1 fit the same words. The claim is about chances of waves in a chosen basis, not of "swirls", and it covers six and more too.

9. [limits] Old closures and sources. (4) = 0 is the Ursell / cluster-expansion truncation of BBGKY and the cumulant-neglect closure for stochastic oscillators. F1 and F2 look like the Lancaster and Streitberg interaction measures, where the failure of F1 on factorisable laws is the known point. I say this from memory and checked no source. RL names none and records no search for them, so no novelty or "a new form" may be implied. At s = 3, on four different waves with zero means and no third moments left over, (4) sets the fourth cumulant to zero: the quasi-normal step on distinct quadruples. RL contrasts itself with that step without saying this. At s = 2 the three-wave joined part is cut, which removes transfer for zero-mean waves. "Known to give negative energies" has no citation on this page.

10. [minor, claim 2] RL's argument shows the CONDITION (2) depends on Theta, not yet that the solution does; with no exchange, groups up to s are exact on any ruler. The conclusion is nevertheless right. My own cuts, s < n:
 - four waves, s = 3, c = 1, rungs to 25 (settled to 4 digits): wave 2 = 3.5138, 3.5325, 3.5558 and wave 3 = 1.3411, 1.3099, 1.2819 on Theta = .6, 1, 1.5 F;
 - at s = n = 4 all three agree;
 - five waves, s = 4, c = .3, rungs to 17: wave 1 = 3.8778, 3.8780, 3.8786. Real but small.
 So "gives no equation" stands. The run numbers in RL 2 (1.3 to 2.0% on 1 F) are misses against a truth, from rungs not settled at 12, not a direct ruler comparison.

11. [minor] The limit (claim 1) rests on: a solution with p/q square-integrable (itself a condition on Theta, roughly Theta above half the largest F, per push/rungs), polynomials enough, the rung solutions converging, one solution. RL names the first two only, marked "not shown". F_i in (1) is not defined on this page.

12. [minor] ruler_limit_check reproduces the committed log exactly. It checks only (2) and the F1/F2 contrast, on five waves at |S| = n. It does not check (1), (3), marginal consistency, the energy law or the ride.

THE OPEN QUESTIONS
- (1) is rightly written, with p of groups of s+1 and s+2 (when one or both of j, l lie outside S), given N has no self-term. It closes with (4).
- Marginals under (4) are consistent: the joined part integrates to zero over any one wave identically, by induction for s+2 too. Checked on 6 waves, s = 3, 4: 3e-16.
- Energy law: holds. It needs only that the same trio law enters all three waves' equations.
- Uniform ride: holds only if "one wave" holds everything the shift mixes, at least cosine and sine of one wavevector. These nets have no ride and cannot test it.
- Independent groups: a product of the parts' solutions solves (1) with (4). That is existence, not uniqueness.
- Positive chances: not merely "not seen"; (4) does give negative chances from positive lower laws (four4.py, down to -4e-3). This does not show the solution of (1) with (4) is negative.

WHAT MAY BE SAID
- With rungs without end, and under the assumptions of finding 11, the old cut to s waves is (1) with (2).
- (2) holds the ruler, and the answers for s < n depend on it, so that form is a family of equations, not one.
- (1) with (4) has no ruler, has consistent marginals, keeps total chance, the energy law and independent groups, is exact at s = n, is not linear, and does not guarantee positive chances.
- It keeps a uniform ride if a wave includes both phases.
- It is an unrun HINT resting on one postulate, with s and the basis unforced.

WHAT MAY NOT BE SAID
- That (1) with (4) is an equation for turbulence, free of choices or of numbers.
- That (4) is forced, or follows from the independence demand.
- That F1 fails unless a group shares nothing inside, or that (4) holds "exactly when".
- That it is new.
- That it is nearer the truth, or has a solution, or one solution.
- That only groups that can meet must be carried.
- That the three predictions as written could refute it.

FOR THE OWNER
On paper, the old shortcut turns out to depend on an arbitrary setting, and the proposed replacement removes that setting but still depends on how the flow is split into "waves" and on stopping at four, and nobody has yet run it.

NOT CHECKED
(1) with (4) was not solved (not my task). tools/verify_logs.py was not used; I ran the check script directly. The judge-extended rung-18 runs behind RL 2 were not re-run. The limit as rungs go to infinity was not proved. My five-wave s = 4 check is at weak exchange only; at c = .6 and 2 it had not settled. Literature named in finding 9 is from memory. No closed file was opened; git status of the worktree is clean; my processes have ended.
