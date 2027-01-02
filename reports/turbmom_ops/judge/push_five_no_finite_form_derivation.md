JUDGE REPORT (Saethryth)  mode=DERIVATION  item="push five, why a finite form can't be exact beyond pairs and stay possible"  commit=34af5b23b3b152b9e36bb831d77fc29e7abca538

VERDICT: **SOUND WITH LIMITS for the theorem under (S). UNSOUND as titled and as claimed in the page's first paragraph.**
One sentence: with (S) the steps hold once two conditions are written in, but "demands (1) and (2) alone do it" is false (a simple counterexample below), and (S) leaves out a class this project has itself tried: one-time averages of three and four waves.

Marks: [H] my algebra, [K] my own program, [R] replay or reading. Programs, outputs and the lines written before the first three runs: /tmp/claude-0/s/755704392552/scratchpad/judge_nogo/ (lines.txt, a.py, b.py, c.py, d.py with .out files). d.py was added after a and b, without a line.

| Claim | Ruling |
|---|---|
| 1. Smallest case | UPHELD, every number |
| 2. (S) forces every weight to 1 | UPHELD WITH LIMITS: for 4 leaves on ordinary nets; beyond that only if the form also holds cross averages between waves with the same leaves |
| 3. 4a, 4b | UPHELD under (S) and the repaired step 2; NOT UPHELD as "no finite form" |
| 4. The list of gaps is complete | NOT UPHELD |
| 5. No small number; loss no cure | UPHELD WITH LIMITS: -.30 is for free corners; real corners reach only -.02 |
| 6. Old papers | UPHELD WITH LIMITS: fair, with one omission and one parallel not reconciled |

FINDINGS

1. **[decides] "Demands (1) and (2) alone do it" is false.** page.md, Claim. [H] Write the amplitude as its bare series b0 + g b1 + ... + g^4 b4, stop there and square it. The mean is a finite list of diagrams in starting energies. It is exact through g^4 and can't be negative on any net from any start. [K, c.py] One trio and five random seven-wave nets with four empty waves: no difference through g^4, no negative energy.
   It is a poor form (bare lines, energy not kept at g^6, runs away late), but it meets (1) and (2). So (S) does the work, not (1) and (2). The notes name "bare lines" as an escape; the page's first paragraph, title and ledger line (Tetta-0102-1, "No finite set of equations ...") don't.

2. **[decides] (S) is stronger than "exact through g^4", and the widest proposed class beyond pairs doesn't have it.**
   - *What gives (S)* [H]: brakes and kicks as a list of skeletons in full two-time lines with bare corners, none with a line insertion inside. Exactness through g^4 then fixes the first two terms, and later skeletons can't touch diagrams already held. Solved corners (one bare, one full corner) and two-time ladder equations also have it, if nothing is counted twice.
   - *What doesn't*: a term of g^6 or higher that contains a line insertion.
   - *And one-time averages of up to r waves with the next cumulant dropped.* There a diagram counts only in those time orders in which no connected group has more than r waves. [K, b.py] With r = 4 the form is exact through g^4 (weights all 1 for 3 leaves), but for 4 leaves the weight on **T = T' is .9, not 1**, and the others are 0 to .9. So steps 1 to 3 don't start. T0782 ("closed set without fives") is of this kind.
   - That one form fails anyway: its 4-leaf table reaches -.66 of pairs [K]. That is a separate calculation for r = 4, no theorem for every r. Step 4b therefore doesn't reach "averages of any fixed order" in the sense most readers would take.

3. **[limits] Step 2 needs a condition the page doesn't state.**
   - *Four leaves: no extra waves needed* [H]. Each caterpillar has its own corner (ij,k) and each balanced tree its own (ij,kl), so all 15 v_T are free on the ordinary 15-wave net, and the corners of each trio can still sum to zero. There the forcing is complete: any form with (S) must hold all 150 dropped tree pairs at full weight.
   - *Five leaves and more*: corners are shared, so "give every tree its own waves" is used. As an abstract net this is allowed, each trio closing its energy. But different waves with the same leaves are then correlated, and the form must hold their **cross averages** in matrix lines. A form with only one energy per wave gives no cross terms there and is never negative on such a net. "Waves may carry several components" hints at this; it isn't named as a demand.
   - Three trees at a time suffice: T, T' (overlap known to be 1), T'' (one move from T'). The determinant is -(1-x)^2, so x = 1. That needs three waves with the same leaves; a fluid wave has two polarisations. So the all-depth statement isn't proved for Navier-Stokes, as the page says in its last "not covered" line.
   - Evidence beyond the proof [K, d.py], five leaves, ordinary nets, shared corners: negative share with random corners / Navier-Stokes corners: loops to four trios 2.4% / 0.7%; **all skeletons to six trios 9.5% / 4.5%**. The next list fails too, on real corners.

4. **[holds] The weight is well defined** [H]. With filled Gaussian leaves and no loss, each leaf joins T to T' once, so time integrals factor into 1/(tree factorials). Self-loops, brakes and answers of m cost more powers of time. Labels are distinct, so no symmetry factor is left. Corners enter only through v_T v_T'. If a form weighs time orders differently, M is still one number per tree pair (only t^(2n-2) is possible); step 2 then fixes the sum over orders, not each order. Only the sum of TT' and T'T matters. Terms with ratios or global factors have no such weight.

5. **[holds] Positivity at leading order is a fair demand** [H]. An empty wave has E = c t^(2n-2) + higher; c < 0 makes it negative soon after the start. By continuity it stays so for slightly filled waves. It needs the form's solution to follow its own series at small t, true for a finite net and a finite system.

6. **[holds] Step 3.** [K] Moves join all 15, 105 and 945 trees for 4, 5 and 6 leaves. In general [H]: moves turn any tree into a caterpillar and swap neighbouring leaves. The theorem quoted is the right one.

7. **[holds, under (S)] Step 4b, and 4a through it.** [H] The K(k,k) construction is right: each stretch shrinks to a point and every pair of stretches shares one leaf. The width theorem says what is needed and has a short proof: a finite polynomial system whose unknowns carry at most r labels builds each diagram by nested replacement, and the derivation tree with one bag per rule is a tree decomposition of bounded width. K(k,k) has width k. Two-time ladders, solved corners and two-time equations for three- and four-wave functions do fall under it, also as endless iterations. Algebraic roots defined by a polynomial system do as well.
   4a's "at every size" is only checked to 14 trios; 4b makes it unnecessary.

8. **[limits] The list of gaps is incomplete.** Missing: (a) one-time hierarchies (finding 2), the important one; (b) the cross averages (finding 3); (c) ratios and inverses of unknowns, such as answer = C(t,s)/C(s,s), which have no series at an empty wave; (d) forms exact through g^4 only nearly, or only on average over nets. "Forms without (S)" is listed, but as a side case with one example. It is the main door.

9. **[holds] Claim 1** [K, a.py, own code]. 15 trees, 25 trios, M = 1 exactly on equal trees and trees one move apart (15 and 60), 0 on 150 (120 and 30). Eigenvalues -1 (five), 0 (four), 3 (five), 5. By a recursion in the closure's own lines, with no trees in it: pairs 2/3, pairs plus loops **-5/9**, exact fractions; truth 1/9 by tree sum. All 2^15 sign choices: 5.8% negative, lowest -.83 of pairs. Navier-Stokes corners, 40,000 fresh draws: 1.7% negative, lowest -.60 (page 1.8%, -.63). [R] march3, lead, checks, loss, kinds and ladder replay with the same numbers. The march tends to the right values.

10. **[limits] Claim 5.**
   - Steady table worked out exactly by time orders: lowest **-.2969** of pairs with free corners; with unit corners lowest +.125, none negative. Agrees with the page's sampled table.
   - **With Navier-Stokes corners the steady, lossy, stirred state is negative in 2 of 40,000 draws, lowest -.023** [K]. The page doesn't say that it didn't try this. So "loss doesn't save (2)" is right as a statement about all nets. For real corners loss removes nearly all of it at this depth.
   - It also needs m and all waves between to be unstirred, and weak exchange. Nothing is shown for a filled flow.
   - "No small number": an order-of-size estimate at pairs' own forgetting rate, not a proof. If loss or wave beating sets the forgetting instead, n A^2 C / loss^2 is a small number and the loops are small in filled waves. "Free corners" and "pairs' steady state" belong in any sentence.

11. **[limits] Section 4.** [R] Stefanucci et al.: the words on negative spectra, perfect squares and "exceptional" are in the text. Kraichnan 1961 matches our held report. Pawula is right from memory.
   - Left out: Kraichnan's second model (solved corners), which he thought likely realisable (stored v9 judge report). The page's own table speaks to it. Keeping every corner insertion and dropping only the 30 K33 pairs gives lowest eigenvalue **-2 (four times)**, against -1 for the loop alone. With Navier-Stokes corners 9.2% negative at 4 leaves and 16% at 5 [K; weights by shrinking triangles and bubbles, not by solving that equation]. His case is an oscillator, not an empty wave in a net.
   - Stefanucci's positive sets can be finite and in dressed lines. The page calls it "the same idea" and doesn't say why it is no counterexample. I rely on steps 1 to 3 here and didn't work out the translation.

12. **[limits] New beside T1011 and T0988?** Partly. T1011 and its judge's sketch, and T0988, already have the core: full weight on the loop plus an inner product forces all rings, by Cauchy-Schwarz. They assume *copies*. New here: no model is assumed, only non-negative energies of an equation; the 15-wave case with numbers; the width argument. The notes say "No line states a no-go of this kind" and cite none of T1011, T0988, T0960. That is wrong and should not stand as a novelty remark. In the literature: not found in a shallow search, no more.

13. [minor] Choices. No fitted number. The class and (S) are choices, and the page owns (S). The corners found by sign search are fairly called existence only. The first wrong march is reported.

HOW WIDE, ONCE REPAIRED: every closure written as a finite polynomial system in two-time averages, answers and corner or few-wave functions, with cross averages between waves, that holds pairs and the four-trio loop once each in its own full lines. Such a form gives a negative energy on some net from some Gaussian start with empty waves. That holds most "next terms in full lines" and solved-corner proposals. It doesn't hold one-time hierarchies, bare or re-weighted series, ratios, clipping, drawn amplitudes or whole distributions.

MAY BE SAID
- "On a 15-wave net pairs plus every four-trio loop gives -5/9 where the truth is 1/9 and pairs 2/3; two hands. With random Navier-Stokes corners under 2% of draws go negative."
- "On that net, any form that holds pairs and the loop in its own full lines must hold all other four-leaf diagrams at full weight, or some corners make an energy negative."
- "A finite closed system in two-time averages that holds both in full lines, cross averages included, can't be non-negative on every net."
- "Adding all skeletons to six trios fails too, also with Navier-Stokes corners (five leaves, 4.5% of draws, start from empty waves)."
- "Loss doesn't cure it on every net: -.30 of pairs in a steady, stirred state with free corners; with Navier-Stokes corners it was rare and small (-.02)."

MAY NOT BE SAID
- "A finite form can't be exact beyond pairs and stay possible", or that (1) and (2) alone forbid it.
- "No finite closed system of averages of any fixed order" without (S); that three- and four-wave one-time averages are covered.
- That the goal of one equation is impossible, or that a rival's form is ruled out without checking (S) for it.
- That it is proved for Navier-Stokes at every depth, or for a filled, fed flow.
- That the list of gaps is complete; that no earlier line here said anything of the kind; that it is new in the literature.
- That Kraichnan's second model is shown unsafe for his oscillator.

NOT CHECKED: one-time hierarchies beyond r = 4; the solved-corner equation itself; steady states by marching, unequal losses; five leaves with loss; a general proof on ordinary nets beyond four leaves; Kraichnan 1961, Robinson and Courcelle in the original; the rest of Stefanucci; literature search; tools/verify_logs.py (files end in .txt, no registered script; I ran copies).
My slips: d.py crashed once (wrong tree list) and was mended before it gave numbers. One replay passed the tool's time limit and went to the background, so two one-thread jobs may have overlapped briefly. I didn't open its task-output file; I read the log in my own folder. One public arXiv page was fetched. Nothing committed.

Ledger: change Tetta-0102-1. idea: "A closed finite system in two-time averages that holds pairs and the four-trio loop once each in its own full lines can't be non-negative on every net." outcome: held in part. judged: "with limits" (Saethryth). tested: "Paper; 15-wave net by two hands; judge's 5-leaf nets and Navier-Stokes corners." why: "shown: squares force every tree pair to full weight once equal and one-move pairs have it; finite systems build only diagrams of bounded width." happened: "-5/9 against 1/9 (truth) and 2/3 (pairs). Skeletons to six trios fail too (4.5% of draws, real corners, 5 leaves). Steady with loss: -.30 free corners, -.02 real corners." taught: "The assumption that bites is 'in its own full lines, once each', not exactness through g^4: the bare series cut and squared is exact through g^4 and never negative." open: "One-time averages of few waves (weight .9 on equal trees at r = 4, so not covered; that form goes negative by a separate count); re-weighted terms; ratios; drawn amplitudes; real corners at every depth; filled, fed flows." Related: T1011, T0988, T0960, T0782, Ada-0101-24.
