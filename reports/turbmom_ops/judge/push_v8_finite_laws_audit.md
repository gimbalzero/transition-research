JUDGE REPORT (Frideswide)  mode=AUDIT  item=v8 finite laws and reference  commit=a3c379b
VERDICT: UPHELD WITH LIMITS
The word REFERENCE DECIDES follows from the lines as written and the numbers reproduce, but "exactly one reference has a state" is a product of the box test, and neither reference's n=6 solution is a state outside its box.

FINDINGS (most serious first; V8 = reports/turbmom_ops/push/v8-likeliest-state/)

1. limits (serious). V8/report.md:14, "in A exactly one reference has a state". It holds only as the label given by the 2% / box x1.3 rule. I took the solved multipliers (A, theta 4, n=6, base) and evaluated the exponent outside the box. For PLAIN its maximum exceeds the base-box maximum by 4.9e3 (natural-log units) on the x1.3 box, 4.5e5 at x2.2 and 3.6e7 at x4. THERMAL: 4.4e4, 7.8e6, 6.4e8. So neither density can be normalized on the unbounded space. The top term of the exponent has degree 7 (odd) unless its multipliers drop out, and they do not. The wider-box run is a new solve that pushes the rise further out.
   Plain H(n=6) at box x1, 1.3, 1.7, 2.2 is 58.12, 58.03, 57.95, 57.88 (the 1.3 value from the log, the others mine, last two on coarser grids that agree at x1). The n=4 value goes 56.00 to 55.18 at x2.2. So plain drifts slowly and passes the rule; thermal drifts fast (my x1.7 run: n=5 goes 8.23 to 5.77; n=6 not solved, 12.2). Neither has been shown to have a state. The unbounded-space values were not computed.

2. limits. 19.0, 6.9, "factor three" and "factor eight" (report.md:12) are box values, not "thermal rest's answer". The page's lab book (page.md section 7) does say thermal "has no true state", but quotes 19.0 and .13 as handover numbers. In B, by the report's own rule, neither reference has a state (plain 1.56 to 1.60 is 2.5%, thermal .133 to .114), so "plain hands over three times too much, thermal a quarter" (report.md:15) quotes two stateless cells. page.md section 7 marks only the plain one "(no state)".

3. limits. report.md:19, "both answers in A move towards the draws with n, as 4.1 of the page says they must if states exist". 4.1 gives only an upper bound on D(p*|p_n) that does not rise. It does not make H move monotonically: B thermal goes .0532 to .0484 from n=3 to 4. And the report itself says thermal has no state, so the premise is not met. The rise with n is an observation at n up to 6 on a box, not a consequence of 4.1.

4. limits. A lines check was not done and not disclosed. lines.md requires "The draws obey the laws within their error". draws() computes H, energies and mean z only; the log has no law residual; report.md:16 lists checks without it. I ran it (A theta 4: 43 laws, 3000 members; B: 23 laws, 6000): no law beyond 2.2 standard errors. It passes.

5. limits. The second lines check is missing from the committed log for one quoted cell. There is no "fine" run for thermal, theta 1, n=6 (table value 6.9); the log stops at n=5. So "'Grid finer' was run for both references" is incomplete. I ran it: 6.9301 against 6.9292. It passes.

6. minor. The fallback line ("If n=6 can't be solved, the highest even n that can for both is read, and the page says so") was not applied to theta 1; the report calls the cell "not counted". Applying it reads n=4 (.95 against 55.4, thermal no state by .95 to .85): same word.

7. minor. report.md:10 shows "-" for B thermal wider box n=4; the log has .0435.

8. minor. "Finer grid: H moves by .001 (plain)" is true at n=6; lower n move by up to .025.

9. minor. Program and log are .txt, so tools/verify_logs.py does not apply (research rule 7). The log is several runs put together, with no commands in it.

10. minor. page.md section 7, "Plain disorder's 11% in one system is luck": "luck" is not shown. report.md:19 "by hand it depends on the number of swirls" rests on 4.2, a hint with only the energy law binding, not on laws up to six.

THE CLAIMS
1. The program solves what lines.md states, on a box: YES. Checked: L = f.grad + D d2 with noise strength 2D; D = theta*(10,1,8/3) for A and (20+5 theta, theta, theta) for B; the exchange conserves energy; the sign symmetries and half-weights at zero are right; Heun draws with additive noise. Non-halved ends carry weight 1, not 1/2, which is immaterial at these edge masses. The solved residual is also below 1e-8 when measured against E|G| (A theta 4 both references, B thermal), so the tail does not fake "solved". It is a box problem: on the unbounded space a least state of this form does not exist at n=6 (finding 1).
2. Outcome: YES, REFERENCE DECIDES. At theta 4 both clauses fire: 58.1 against 19.0 is 60% of the draws, and by the rule only plain has a state. Ignoring the state rule, or applying the theta 1 fallback, gives the same word. ALIVE fails on any reading (plain is 11% low). The one other reading: if plain were also ruled stateless (finding 1), neither clause would have two admissible answers. That is not the frozen rule.
3. Numbers against log: table and bullets agree, apart from findings 7 and 8.
4. "Don't make the answer independent of the reference": supported for these two references, these two three-variable systems, theta 4 (A) and .1 (B), n up to 6, on the boxes used. Theta 1 supports it through n=4 and through box-dependent n=6 values.
5. Consequence: it is the one written beforehand (lines at fdf8265, before the program appears at a3c379b). As a decision to stop, it follows. "Form closed at up to six" is wider than the test: two references, three variables. The claim behind it is rightly left untouched.
6. "Doesn't say": incomplete (findings 1, 3). Missing: that no n=6 density is normalizable off its box, that B's cells are both stateless, and that only two references were tried. "Nothing on many swirls or walls" and the refusal to pick plain are right.

OPEN QUESTIONS
- Box: it matters for what "state" and thermal's numbers mean (findings 1, 2), not for the word as the rule was written.
- Grid and solver stopping: no effect found (findings 4, 5 and the residual check).
- Systems: two, chosen before. Small systems are no evidence on how the reference's weight changes with many swirls.
- Fairness: both references were named before the run. Thermal here is a Gaussian of variance 1 to 4 against energies of order 60 to 660, so it starts very far from the truth, and 4.1's own bound allows it to forget slowly. That is a property of that reference, not a fault in the test. Nothing between the two was tried.

SAFE WORDINGS
- "Screen: on two three-variable systems with all one-time laws up to degree six, solved on a box, flat and thermal-rest references still give very different answers. By the line written before, the reference decides."
- "Neither reference's solution is a state outside its box. Plain's handover changes little when the box is widened; thermal's keeps falling."

MAY NOT BE SAID
- "Thermal rest gives 19.0", or "the two differ by a factor of three", without "on the box".
- "Plain disorder has a state and thermal does not."
- "Finite lists of laws never forget the reference", or anything on n above 6, other references, many swirls or walls.
- "The answers must approach the truth with n, by 4.1."
- That the likeliest-state claim is refuted.

WHAT I RAN (copies of the committed program, one thread, one process at a time; some runs took several minutes, over the minute asked)
- Reproduced A theta 4 plain and thermal base, B plain and thermal base and wide: all 36 solve lines identical to the log.
- Box widening (W) and step (h times 1/Q) by editing that one line of the program; exponent off the box from the saved multipliers; laws on fresh draws; residual against E|G|; thermal theta 1 base and fine.

NOT CHECKED: the other log cells (theta 1 plain and wide, theta 4 fine and wide, controls, the committed draws) were read, not rerun. The unbounded-space infimum for either reference. The papers and the judged entries in page.md section 2. planes.md beyond reading it. No closed file was opened; the worktree was not changed.
