JUDGE REPORT  mode=GATE  item=v5 lines_3 plan  commit=ec07a8f8e1d01e3747a968ce608d97ff5f0c39fa  (Asgerd)

VERDICT: NOT TESTABLE (as the file stands; the gaps can be closed by additions before any program exists)
The forms are nearly well defined and keep energy, but the checks pass with tables that do nothing, one deciding line reads two ways, and no line tests the question asked (linking against trios alone).

THE FOUR CLAIMS
1. Permutations: RIGHT, in these words: "a net of wave trios without rings is exact with any permutations, at any N" (every lift of a tree is copies of the tree; by hand). Blends: OVERSTATED. Two trios joined at one swirl stay exact with an orthogonal table if the swirl has the same role in both: linked in both, or stranger in both (a'=Oa, O^T O=1, so da'_i = -n a'_i + A(b_i c_i + d_i e_i)). The page says so itself. Only "stranger in one, linked in the other" (or a table per trio) is lost, and that rests on argument plus the screen, not a proof.
2. Energy: RIGHT. Each tied trio (a_pi(i), b_i, c_i) and its conjugate keeps it, provided the feedback goes back to a_pi(i) and -k uses k's permutation, as written. "Well defined": up to the forks in finding 4.
3. "Decide whether linking helps": NOT RIGHT (findings 1-3, 5).
4. "Pass and failure mean what the table says": NOT RIGHT (findings 1-3, 6).

FINDINGS (most serious first; all lines refer to push/v5-size-by-size/lines_3.md)
1. [decides] No check can fail for inert or partly applied tables. Check 1 uses identity permutations, so it tries no mixing, no transpose and no choice of stranger. Checks 2 and 3 hold exactly for the plain net. A program that never applies pi gives r_L = r_Lr = r_T = 0 within errors, passes checks 1-5 and earns the first word. Claim 1's own demand (ring-free net, random permutations, exact) is not a check. Twelve-net runs and T have "no word".
2. [decides] The question is "If its gain was only 'each trio exact', it should be gone", but the words compare r_L with pairs only. r_T has "no line". "Linking helps" can be said while T does as well. lines_2 needed exactly this control to undo its own reading (result_2.md).
3. [decides] Line 2, "at least .8 of the pairs', within two standard errors or beyond", forks. Reading A: |r_L|+2s >= .057. Reading B: |r_L|-2s >= .057. At the allowed s=.007 the thresholds are .043 and .071: r_L=.060 is "no use" under A and "open" under B.
4. [limits; must be stated] Other forks.
 a. "Equal |k| are ordered at random": one order of the waves for the whole net, or a fresh draw per trio? Ties for largest are 66 of 774 trios at 94 waves (12 of 44 at 20; my count).
 b. Ties found by integer a^2+g^2 or by float |k|^2 (sums such as 1+64 = 16+49 may differ by rounding and become a fixed order).
 c. T, trio (k,k,q): two permutations for the two k legs, or one? The first changes that trio's push.
 d. Does Lr reuse L's tie order, or reverse it?
 e. "one other copy": any permutation, or none with fixed points (O(1/N), small).
5. [decides] The checks have no consequence and check 4 is mostly noise. No rule says what a failed check or a blow-up does (lines_2 had one). Check 4 does not say which form; at the allowed s=.007 the difference of two runs has error about .010, its own limit, so it fails about 3 times in 10 by chance (twice, about half). N and step are tried at 20 waves only; the word is at 94. Check 1 has no cap on its error.
6. [decides] The line at .8 sits on a value the record already suggests for doing nothing but opening rings. The committed sign-scrambled twin has stress over the flow's by Dx = .034, .032, .057, .048 at 20, 50, 94, 192 (many-waves/run/part1read.log.txt). At 94, .057 = .80 x .071, the line itself. So a form that only opens all rings falls on either side by noise. By the same numbers the author's "I expect the pairs' value" for T looks wrong: expected r_T is near Dx, not .071. At 20 and 50 waves it is .41 and .60 of pairs'. That T behaves like the twin is my argument (both lose ring phases and keep each trio's own exchange), not shown; differences at finite net are possible.
7. [limits] Rival left open: the gain is "some rings are left whole", not "the largest is the right stranger". Structure count, no solve (rings.py beside this report; random rings, unweighted). At 94 waves 79-80 of 94 waves have both roles under L and none is always the stranger. L keeps whole about .34 of 3-trio rings, .26 of 4, .11 of 6. Lr keeps .52, .33, .14. So L is mostly a ring-opened net with a share left exact. Lr differs from it in that share as well as in the stranger, so |r_L - r_Lr| mixes the two.
8. [limits] "Order is a dial": no error rule on |r_L - r_Lr| > .0355, and no word is named when it blocks the first. The words are read at one size whose pair miss is the second highest of four (.053 at 192, .054 at 50). "Where trios are many" may claim 94 waves only.
9. [minor] Choices not listed: tables per wave, not per swirl; "largest" by horizontal |k| alone, although two of the three swirls also vary in y; tables held fixed in time; one tie order for a trio and its mirror; thresholds at one size; independent stirring per copy. No SCREEN or one-hand label is stated.

LIKE ANSWERS KNOWN ALREADY?
Not fully. Pairs and twin are committed. T is largely foreseeable (finding 6). L is not known. A crude guess that the ring effect scales with the share kept puts r_L about .04-.05, in or near "open"; this is a heuristic, not a result, and moves no line.

WHAT HAS TO CHANGE BEFORE IT RUNS
- A check with non-identity tables and a known answer that an inert or wrong-leg program fails.
- A stated rule tying the first word to T, or wording of that word that claims nothing about linking.
- Line 2 written as one inequality.
- Forks 4a-4d fixed.
- Consequences for failed checks and blow-ups; check 4 given its form and an error requirement that lets it discriminate.
- The twin's Dx entered as seen, with what is expected of T.

MAY IT RUN: not as written. With the above added and pushed before any program, the forms themselves give me no reason to stop it.

WHAT A RESULT MAY CLAIM (once mended): r of each form, on model flow S, one gradient, one box shape, at the sizes run, one hand, screen-grade.
WHAT IT MAY NOT CLAIM: a gain of linking from r_L against pairs alone; anything about "many trios" beyond 94 waves; that the largest is the stranger; a usable closure (it is N whole flows, no equations for averages); anything on walls, a ride, ranges of size or a channel.

NOT CHECKED: no form L, Lr or T was run (that would be the test itself); no program of the screen re-run; twelve-net runs not replayed; cost against 15 core hours; literature (from memory only: random lifts of graphs and cavity constructions; no novelty claim); theory_book and SPEC (nothing 1-D or scored here). My rings.py run at 94 waves used 4000 rings per length; a first run of three sizes hit my own time limit after sizes 4 and 10. No closed file opened, nothing refused, worktree not written to; I ran copies of build.py and mw.py in my own folder.
