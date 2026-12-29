JUDGE REPORT  mode=AUDIT  item=v5 linked form screen  commit=ec07a8f8e1d01e3747a968ce608d97ff5f0c39fa

VERDICT: UPHELD WITH LIMITS. The words by the lines and the reading of control T stand, and my own program reproduces them; some printed check sentences are false or too wide (statement 5 is not upheld as printed), and "a reason that fades" is not shown for the linked form.

FINDINGS (each marked decides / limits / minor; "programs/" = reports/turbmom_ops/push/v5-size-by-size/programs/)

1. [limits; decides statement 5] result_2.md "Checks": "One copy gives the exact flow within 1% (3 nets)" is false. linked_check.log against exact_1.log (dt .02) is off by 1.62% of |X| on net 0, .39% on net 5, .80% on net 9. lines_2.md, second version, check 1, already said "done, within 1%" before the runs. Net 0 is inside three combined standard errors (2.2%), the clause of the replaced first version. I read this as noise, not a wrong program: the log lines I re-ran are identical and my own code agrees with theirs.

2. [limits; statement 5] "Copies doubled and step halved move spread and median miss by at most .006" holds for O only. linked_read_R.log: net 9 spread .204 to .193 (.011), net 0 median miss .113 to .122 (.009). The sentence has no table label. Check 4 still passes for R (.015 allowed).

3. [limits; statement 3 and the page's headline] Title "for a reason that fades" and "our judged record says that this gain fades when there are many weak trios": nothing here measures it. The judged trio-in-sea ruling is that form T (whole trios, strangers answering) tends to pairs when trios are many and weak. That speaks for control T. The 48 linked assignments keep two legs together in one copy on edges where T scrambles them; agreeing with T on six swirls does not show they agree with many trios. lines_3.md exists to test exactly this. Only "I expect" is supported.

4. [supports statement 3, with limits] Control T: its line compares only sizes of miss, so I compared the answers as vectors. |T - mean of the 48| is .004 to .009 of |X| on 11 nets (cosine of the two misses .95 to 1.00); net 0 is .026 (cosine .76). So on these nets T gives nearly the same answer, not merely an equally wrong one. My own T, with a table of its own on each side of every swirl, agrees. "Explained by exact trios alone" therefore means: a form holding only whole trios reproduces it, within orthogonal tables and on six swirls. "These nets say nothing for many swirls" is right, but would be true without T (there is no many-swirl data). T was written after O and R were read; this is declared.

5. [limits; statement 1, O] The word follows the line (worst of 51 below pairs on 12 of 12, 9 needed). Net 10 is not resolved: worst .042 against pairs .047, with median standard error .009 on the form and .010 on the exact answer; with my longer exact run (8 x 120000) it is .041 against .045. Say "11 of 12 resolved, one level". The word does not depend on it.

6. [limits; statement 1, R] The word follows (spread above p). But R does not solve even a lone trio, and its three "exact-flow-by-roles" assignments miss .103 (median over nets) against .083 for the other 48 (linked_read_R.log). The R spread is therefore not evidence that the roles matter in a linked form that solves a trio; it is mostly the table. Statement 2 ("3 are the exact flow under other names") holds for O only. The page does not say so next to statement 2's sentence.

7. [minor; check 5] R nets 6 and 10 (se .013, .015) were not given more tables, though check 5 says "else more tables for that net, up to 16"; O's were. The text then says R "10 of 10" while the table prints 12 of 12 and medians over 12. The word is unchanged either way. O's 16-table reruns reuse the first four seeds (an extension, not a fresh draw).

8. [minor] "(miss .006, noise)" for the three: the log says .005 (median of medians) and .007 (of the largest). Check 4 used nine assignments (STR[::6] of 51), not the eight fixed. Check 2's "standard error below 1%" holds for the run's own error; the printed combined one on net 5 is 1.1 to 1.4%. Every net and assignment uses the same seeds 87000+s, so the 51 answers are not independent draws.

RULINGS ON THE QUESTIONS
- Run as fixed? Yes for forms, N, step, run length, the 51, lines and bands, apart from 1, 7, 8.
- Lines changed after seeing? git log/diff of lines_2.md: the second version (5190bcd) precedes the first linked log (5594208); the only later change is the appended control section (33da071), which moves no line. The first version was replaced after the one-copy check and timings only, as declared. The orthogonal-table code first appears in 5594208, after the lines that fix it. Whether unpushed runs existed cannot be known from git.
- Independent program? Yes. My mine.c (Heun, xoshiro, polar-method Gaussians, Haar tables by Gram-Schmidt of my own draws, per-trio-and-leg tables) with my seeds, all 12 nets, 8 linked settings each (O: 0055, 0012, 2452, that net's worst; T; R: 0012, 2452, 0055) plus the exact flow. Against their logs, 96 comparisons: median rms difference .9 standard errors, largest 2.7; largest difference .020 of |X|. Medians over nets, mine against their exact: pairs .097, O .036/.038, worst .042, T .033, exact-by-roles .007, R .08 to .10. Exact flow mine against theirs differs by .4 to 2.7% (net 10 largest; with 120000-long runs 1.2%), so the reference itself carries about 1%.
- Program against section 9? linked.c: the stranger sees a'_i = sum_m J_mi a_m and swirl a receives sum_i J_mi of the product (the transpose pair of (7)); one table per swirl; stranger = first leg in an order; T tables a swirl from its second trio on, which is equivalent by relabelling to a table per side. Noise variance and energy read-out are right. I found no error.
- Own reruns: linked_read O and R and linked_control reproduce their logs exactly; four solver lines (O net 0, O net 9, R net 5, O net 0 at dt .02) are bit-identical with today's linked.c, so the T edit left the O and R path unchanged for those.
- Something else producing the outcome? For O I found none. For R see finding 6.

WHAT THE RESULT MAY CLAIM (SCREEN; twelve made-up six-swirl nets, c = 1, N = 64)
- O: nearer than pairs for all 51 assignments on these nets (11 resolved, net 10 level). Medians .036 against .097.
- R: the spread over assignments exceeds the pairs' miss.
- With O, a lone trio is exact (by algebra, and within .8% in the runs). With independent entries it was off by up to 20% in nine cases on three trios at N = 64.
- With O, 3 of the 51 are the exact flow by relabelling; the other 48 mix two swirls.
- Control T, holding only whole trios, gives nearly the same answers, so these nets show no gain that needs linking.

WHAT IT MAY NOT CLAIM
- That the linked form's gain fades, or goes to pairs, with many weak trios.
- Anything for many swirls, a ride, shear, walls or a flow.
- "One copy within 1% on 3 nets", or "at most .006" for both tables.
- That R's spread shows the choice of stranger matters in an exact-trio linked form.
- That the three-are-exact statement holds for table R.

NOT CHECKED
- The pair closure and exact_1.log's own solver (I used their pair values; I redid the exact flow with my own code).
- tools/verify_logs.py was not used: the programs are .py.txt / .c.txt; I ran the committed readers and solver directly instead.
- Full reruns of all 51, of N = 128, of the trio log and of cut1.
- page.md section 9's by-hand claims (second order, ride, rings); lines_3.md; the one-partner ruling beyond its head.
- No closed file opened, no benchmark flow solved, worktree unchanged. At most two processes of mine at once; no command over about a minute. My programs and logs are left in scratchpad/ragnheid/ (compiled binaries removed).
