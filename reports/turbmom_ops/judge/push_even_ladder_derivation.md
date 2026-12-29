JUDGE REPORT  mode=DERIVATION (with audit of the screen)  item=push/even-ladder  commit=0646dad0
(Wunna)

VERDICT PER PART
1. Equations and program: SOUND WITH LIMITS. The numbers are right. "Always solvable" is unproved, and form R can give negative energies.
2. STOP, table, caveats: SOUND WITH LIMITS. STOP is right. "At each M it misses less than dropping" holds for these three nets only.
3. "Can the equations fix theta? No": UNSOUND as written. Step 2 is false, and the statement in step 3 has a counterexample. A narrower statement survives.
4. Free choices: INCOMPLETE.

FINDINGS ("own" = my programs; F = largest energy alone)

A. Step 2 is false (page.md, section "Can the equations fix theta", step 2) [decides part 3]
 - A pure swap asks for sum_i A_i/theta_i = 0. That is ONE equation for three unknowns. With A_i+A_j+A_k = 0 it leaves two free directions, not one.
 - Net b (A = 1, -.3, -.7): theta = (1, .5, 1.75) gives a swap antisymmetric to 7e-16 (entries up to 3.2). The ladder about it settles on the same answer (T = -.1236 at M = 10, form R; reference -.1233).
 - Net c: four trios that all hang together, and still two free directions. An example with 1/theta from .06 to 1.45 is antisymmetric to 2e-15.
 - So "one theta for every net whose trios hang together" fails on all three nets of this very page. It needs a net with no second conserved quadratic quantity. Real flows can have one (helicity; enstrophy in a plane), so it isn't safe there unshown.

B. The statement in step 3 has a counterexample as worded [decides part 3]
 - "One theta for all nets has no scale to be made of" overlooks zero, which needs no scale. As theta -> 0, form R has a finite limit: raw averages of degree M+2 dropped. That one rule meets (i) and (ii), and (iii) wherever the limit system can be solved.
 - Run: two trios with energies 20 times apart, link e = .3, .03, .003, 0; theta = .01 and .001. As e -> 0 both nets go to their answers alone at the same theta (T of the strong net at M = 4: -.1444 both ways).
 - It isn't a good ending in general: at theta = .05 F in 43 of 684 random trios (M = 4) the determinant passes zero as c grows from zero, so there is no answer at some c. It is a counterexample, not a cure.

C. The proof lacks conditions [limits]
 - "Answers that move with theta" isn't enough: two thetas may give the same answer. Net b, M = 3, form R: T = -.1187 at .4, -.1152 at .75, -.1181 at 1. The two nets' answers must not both return at one shared theta.
 - (i) is put in as an assumption. With A gone, nothing on the page forces it.
 - What I could prove: if rulers are positive and finite, the swap is exactly pure, links may have any coefficients, and answers pin the rulers down, then (ii) and (iii) force one ruler for all nets, which has no scale. (Link a(w_i-w_k)+b(w_j-w_k) = 0 for all a, b gives w_i = w_j = w_k, w = 1/theta.)
 - Escape the page half names under "Not covered": a separate ruler per net, impure only through the weak link. The impurity is of the size of e, while losses stay finite, so at small e the sign isn't in danger. The heading "No, not at a finite rung" is therefore too wide.

D. Step 4 [limits]
 - Its worry is real. My linked trios, M = 4, e -> 0: with theta = F of the strong net, the weak net's energies are .0796, .0350, .0149; true .0832, .0275, .0198; with its own F .0830, .0279, .0196.
 - But the label is wrong. F taken over the linked net breaks (iii), not (ii); it breaks (ii) only if F is taken over unlinked swirls too.
 - "Between walls ... just the bad case" is an assertion. Nothing here tests it.

E. Form R can give negative energies [limits, serious]
 - "No energy was negative" is true of the logs, for three nets. In random trios with losses .5 to 2, c = .3 to 2, theta = F, M = 4, form R gave one in 16 of 500 nets with one swirl unstirred and in 379 of 500 with two unstirred. Dropping at M = 4: none in either set. Net a is a mild case.
 - Checked with the author's own program: one trio with two swirls unstirred, where rest is the settled answer (dropping, M = 40: energies 1, 0, 0). Form R gives .831, -.060, .115.
 - The loss having the right sign doesn't protect the energies.

F. "So the system is always solvable" (lines.md, form R) doesn't follow [limits]
 - The push D and its carry through the ending have no sign. The determinant passes zero as c grows from zero in 60, 20 and 1 of 684 random trios (theta = .05, .2, .45 F; M = 3), so at some c there is no answer. At F and 1.5 F I found no such case in 684; that isn't a proof. The page's "always had an answer" is fine as an observation.

G. What is confirmed (part 1)
 - Swirl on swirl about equal energies is an exact antisymmetric swap between neighbouring rungs (by hand, and to 1e-15 by own operator). The three-rung tie cancels by A_i+A_j+A_k = 0.
 - The ending's loss: Y' has one positive solution, and the term put back is minus a positive matrix. Right sign, always. The author's program solves the lines as written.
 - Own program (full basis from ladder operators, ending written without the polar step) gives the same numbers as the logs in 112 solves (all of nets a and b, net c at M = 3 and 4), to the printed digits.
 - Random draws, own: net b, c = 1: energies 1.3770, .5303, .6073 (+-.0006, .0003, .0003), T -.1237 +-.0003 (log 1.3767, .5308, .6079, -.1233). Net c, c = 2: energies .8297 .7765 .5058 .4966 .4951 .0710; T -.0587 .0377 -.0812 .0418. All within 1% of the log. The references hold.

H. STOP and the table (part 2)
 - STOP is right and not close: net b has a converged reference (.07%) and misses T by 19.8% and 40.8% against 15%. All 32 entries of the table recompute from the logs.
 - Case by case: largest T and worst energy miss less than with dropping in every row, c = 3 and 4 included, apart from three ties at rounding (net a, c = .3). [confirmed]
 - Swirl by swirl it isn't so: 5 of 240 single energies are worse than with dropping by more than .25 points, all in net c, c = 2 (swirl 3, M = 4, 1.5 F: -3.0% against 0.0%; reference uncertain by about 2%). Single T's: none of 112 by more than .5 points. [minor]
 - It doesn't carry over: on 260 random stirred trios, form R was worse than dropping at M = 4 in 44 (theta = F) and 66 (1.5 F); at M = 3 in 8 and 9. [limits]
 - Form R at M solves rung M+1 inside its ending. Against dropping at M+1 it still wins in most rows, not all (net a, c = 1, F, M = 3: 1.7% against .6%). Page silent on this. [limits]
 - "At M = 3 better than at M = 4" is true of the worst case only. On net a at F, M = 4 is better at every c. [minor]
 - "Largest T" hides larger misses: net c, c = 2, 1.5 F, M = 4: 17% on the largest T, 26% on another. [minor]
 - The lines asked for the reference to move under .1%; net c, c = 1 moves .26% and net b, c = 4 moves .15%, not said (2% at c = 2 is said). The promised comparison with "all energies equal" is missing from the page. [minor]
 - Commits: lines 13:15:39, logs 13:18:26. The order fits "lines first"; that no program existed before can't be verified. The "seen afterwards" label is honest.

I. Choices not owned (part 4, rule 11) [limits]
 1. The rung above the ending (M+2) is also driven from rung M by D. Form R leaves this out without a word.
 2. One theta for all swirls: not forced (A).
 3. Onward loss built from the swap coming in (X X^T), not the one going out. "Strength 1" is named; the shape isn't. "Forced high up" is stated, not shown.
 4. The worth of a net judged by its largest T; M = 4 as the deciding rung; 10, 15, 5%: no reason given.
 Owned: theta, strength 1, polar step. (In Y the polar step cancels, Y = X (L_M+Y')^-1 X^T; it matters only inside Y'.)

WHAT MAY BE SAID
 - "On three made-up nets the ending about equal energies missed its line at rung four, by 20% and 41% in the largest exchange. The try is stopped."
 - "On those nets it missed less than dropping, in the largest T and the worst energy of every case."
 - "At a low rung the answer depends on theta, and we know no reason in the equations for its value."
 - "With one ruler per linked net, taken from the strongest swirl, a weak net's answer is spoilt by a link however weak (shown on one pair of trios)."
WHAT MAY NOT BE SAID
 - "The equations can't fix theta", "no rule for theta exists", "proved", "QED".
 - "A pure swap forces one theta for a linked net."
 - "Form R beats dropping" without "on these three nets"; "it can't give negative energies"; "always solvable".
 - "Odd rungs are better", or M = 3 with theta = F as a result; anything about walls or any flow.

FOR THE OWNER: The new way of ending the ladder was tested on three small made-up nets and wasn't good enough, so it is stopped; the added proof that its free number can never be fixed has a mistake in it and must not be used, though nobody has found what would fix that number either.

NOT CHECKED: the author's programs were not rerun in full, nor by tools/verify_logs.py (they are .txt screens); net c at M = 5 and 6 by my own program; the reading notes and claims of push/rungs beyond what is used here; real waves, shear, rides; whether helicity frees the rulers for our swirls between walls; that theta fades as M grows. My random nets are three-swirl nets of my choosing, one program each, screen-grade. Nothing was refused; no closed file opened; repository untouched. My programs and this report are in /tmp/claude-0/s/755704392552/scratchpad/wunna.e1 (left in place, since the report is asked for there).
