JUDGE REPORT  mode=GATE  item="v9 examiner of memory"  commit=d7c5eba   (Steinvor)
VERDICT: NOT READY
The number to be compared, m_t, has two different values on the exact side (22 to 64% apart on one trio, more than the 25% bound), several nets and marks cannot be built as written, and the marks are tied together. All of it can be mended on paper.

"Own" = my programs in steinvor/: geo.py, lad.py, run1.py, run2.py (log run2_R48.log), pol.py, mc.py. lad.py is an exact ladder for ONE Euler trio, both spins, T2 face k=(1,0,0),(0,2,0),(-1,-2,0), all F=1, rulers 1. Its couplings keep energy and helicity to rounding.
My R: theta*=1, squared couplings summed over ordered pairs, mean loss of the three waves.

FINDINGS
1. [decides] m_t has no single value (memory_lines.md s.2). eps may be real or imaginary. Parity splits the two exactly (mix 0), and they differ. Mean over the 8 spin entries, rung 10:
     R=1  .1572 against .1289 (1.22)
     R=2  .2010 against .1510 (1.33)
     R=4  .2510 against .1707 (1.47)
     R=8  .3075 against .1872 (1.64)
   Only the imaginary kick changes energies at first order (largest dE .18 to .35 per unit eps; real kick 0). "With feedback" therefore means something for one and nothing for the other. With helical spins the basis phase is arbitrary and turns one kick into the other. The text names neither. Reading A (real), B (imaginary), C (their half sum) give different verdicts.
   "a kick changes no energy at first order at R -> 0" holds only as a limit and checks nothing at R>=1. sum nu k^2 dE=0 does hold.
2. [decides] The closure is not specified.
   (a) Each wave's two spins need a 2x2 C and G. Trios of one wave lie in different planes, and the second-order emission matrix is far from a multiple of the unit matrix (pol.py: eigenvalue ratios 1.4 to 4 on T2, 4 on three waves of T1). A closure diagonal in spins is another closure and depends on the basis. The text says neither. pairs.py.txt has one real variable a wave.
   (b) The direct-interaction equations have no "trio equation". eps may enter only the equal-time transfer, or also every two-time C(t,t') through the third cumulant of the forcing. These give different m_t.
3. [decides] Nets that cannot be built (geo.py).
   - "long (only the two longest waves)": T1 has three waves at |k|=1 and three at 1.414. It is a tie under either sense of "longest".
   - T2 "holes": three inequivalent pairs share no trio (|k| 1/3.32, 2.24/3.32, 3.16/2). Which one is not said.
   - "carrier" needs "the longest wave". Every T1 trio has a tie for it.
   - The equal-loss net: neither its stirring nor the value of the loss is given.
4. [decides] The marks cannot give separate verdicts.
   - With loss nu k^2, "k ratio >=2" and "loss ratio >=4" are the same condition. The one net meant to part them has 2 long trios, fewer than the 4 needed. "Long" and "lossy" then differ by 2 trios of 8 and cannot be parted.
   - "unstirred" is the same set as the long and holes nets. In each, every trio has an unstirred leg. "Stirred" is the same set as the even nets, and there the exact state is equipartition (E=F, Gaussian, no transfer; my E=1.000). So "stirred against unstirred" is also "equilibrium against driven".
   - "long partner" exists only on T2, 2 trios a net.
5. [decides] "Checked by random paths ... kicks with a finite eps" cannot be done as worded. No random forcing has a third cumulant alone (Pawula). A jump with a third cumulant also has a second, which is extra stirring, and higher ones. In holes every trio has an unstirred leg, so white stirring cannot be lowered there to offset it. A with/without difference then contains a response of order eps/a (a = jump size), which need not be small against the signal. The jump law, the difference used and which kick of finding 1 is checked are all missing. It is one net at R=2 only, the only independent check of the exact side.
6. [decides] Closure with unstirred waves. judge/push_real_waves_audit.md found answers before the nudge, broken balance and other solutions. The plan discards such a net's closure numbers and declares no other route. All unstirred trios sit in those nets, so that kind may get no verdict, and no row says what then follows. Where the three starts give different answers they are "all reported", but which r enters the verdict is not said.
7. [limits] An outcome claims more than the test. The closure is Eulerian direct interaction at fixed places. "Right for every kind" would tell versions 2 and 7 to stop mending memory, but 2.2 works with Kaneda's form, which the plan says it does not examine. "Fixed places meets no choice between readings" holds inside this closure. Using this closure is itself a choice (Osthild: true paths and fixed places are equally exact at second order). Also only a trio's answer to its own kick is read. Answers of other trios, and other spin entries, are dropped, so "memory isn't the gap" cannot follow.
8. [limits] Settling. One trio, largest move of any spin entry, rung 9 to 10: R=1 .1%, R=4 2.3%, R=8 7.8% (mean 2.5%), with odd-even swinging. The net has 219,562 functions at rung 9, against 10,958 for my trio at rung 10. A net wave sits in two trios, so its trios are probably weaker than mine at the same R. Still, R=8 at 2% per entry is doubtful. It is not said whether "no m_t moves by 2%" means the entries or the mean. An R=8 failure has its own row, which is good. The 2% and 10% bounds are otherwise workable once finding 1 is settled. 25% is smaller than the gap between the two kicks.
9. [limits] "28 trios" are fewer distinct numbers. T1 even has 2 distinct trios of 4 (three faces are copies). T1 holes, and T1 long with any choice of pair, have 3 of 4 (by hand, from the axis swaps). So "at least 4" and "three quarters" can be met by copies. "Carrier" (energy ratio >=3) seems reachable only in long nets on trios with one stirred leg, so it may never reach 4. I did not solve those energies.
10. [limits] Undefined terms. "theta*" is not in the plan (hard_lines.md has sum(nu F)/sum(nu)). "Sum of squared couplings to a wave" does not say ordered or unordered pairs, or how spins are summed (factor 2 in R). "r ... (mean over spins)" may be a ratio of means or a mean of ratios. "most kinds" is undefined. Mixed outcomes (some kinds right, some can't tell) have no row. If few kinds have 4 settled trios, "right for every kind" passes almost empty.
11. [limits] The equation as written. Six half waves cannot be oriented so that all four trios sum to zero with each wave unconjugated (at most 2 of 4, geo.py, T1 and T2). "u_b* u_d*" is right only if a, b, d run over the 12 signed waves (then with 1/2 for ordered pairs), and that is not said. No check of the couplings is planned. The energy and helicity laws are not listed among the checks, only a balance of the answer.
12. [minor] Missing from "Free choices": kick phase, spin basis, matrix or diagonal closure, where eps enters, the holes pair, the tie rules, the equal-loss value, the jump law, the closure's handling of unstirred waves. I see nothing forbidden by the research rules. Hand-set equal losses and "a number names a fault, never mends it" are fine.

ANSWERS TO THE SEVEN QUESTIONS
1. Not well defined (1, 2). A third-order term is a legitimate linear solve, not a physical kick. It adds nothing directly to one- or two-wave averages. As "memory", it is the answer to one chosen third-order push, with feedback, so energy response and lifetime are mixed. The bare area beside it decides nothing.
2. Net right in intent. Conjugates are unstated (11). Exact Euler couplings do keep both laws (my trio).
3. R=1 to 4 plausible on my trio. R=8 doubtful (8). Net solve times not tried.
4. A legitimate closure of the cut equations, underspecified (2), one of several (7).
5. No (3, 4, 9).
6. Unstirred and carrier verdicts may be unreachable. It can be fooled by the kick phase, copies, and feedback through energies.
7. See 12.

WHAT MUST BE FIXED IN THE FILE BEFORE A PROGRAM (then a fresh gate)
1. State m_t fully: kick phase or combination, spin basis, which entries, and how r is averaged.
2. State the closure: matrix or not, where eps enters, unstirred handling, and which of several answers counts.
3. Make every net unique (long, T2 holes, equal losses) and every mark defined under ties.
4. Either make the marks separable or name the tied ones together, including size with loss, and unstirred with driven. Say how copies count.
5. State a random-path check that can be carried out, or name another independent check.
6. Define theta*, R, "most", and the missing outcome rows. State the net equation's index set and add coupling checks.
7. Limit the "what changes" rows to this closure and to own-trio answers.

WHAT THE RESULT MAY CLAIM: nothing yet; no result exists.
WHAT IT MAY NOT CLAIM: that the quantity or the kinds are fixed by this file; that a result on direct interaction speaks for Kaneda's form, many partners, a flow or walls.

NOT CHECKED: the six-wave net's ladder (size, time, convergence); any pair-closure solve or r; random paths; energies on long and holes nets; lab_book and the librarian's search; novelty. memory_count.py.txt up to rung 10 reproduces 6991, 219,562, 617,194. memory_lines.md has a single commit (d7c5eba) and I found no program for this test in the folder. No closed file was opened and nothing was changed in the worktree.
Files: /tmp/claude-0/s/982888984227/scratchpad/steinvor_report.md ; programs in /tmp/claude-0/s/982888984227/scratchpad/steinvor/
