JUDGE REPORT  mode=DERIVATION (claims 1-6) + GATE (claim 7)  item=v4 loss and copies  commit=87fe7db9e16a3a35e6b7e122975f0c46f81167b0
VERDICT: DERIVATION = UNSOUND. GATE = NOT TESTABLE (the runs with copies should not start under lines.md as written).
Reason: the copy equations and their energy and two-flow identities are right, but claims 2 and 5 are false as stated, the choice list is incomplete, and the test can report "the form lives" for what is only a pair of full simulations.
Paths below are under reports/turbmom_ops/push/v4-mean-and-swirls/. Marks: [D] decides, [L] limits, [m] minor.

RULINGS
1 (what dropping N_k removes): the balances follow; "three things, all of it" does not.
2 ("fixes sum T_k = 0 and nothing else; nothing puts N_k back"): false as stated.
3 (share of x-uniform motion): conditional on assumptions not stated; the half about the model is unshown.
4 (mean over copies): positivity, energy and M=1 identity stand; "M can only fall" is wrong as stated; the name "mean over copies" carries an unstated assumption.
5 (three ends): not exhaustive; "decided by a sign" is wrong.
6 (choices): not complete.
7 (gate): may not start yet.

FINDINGS, most serious first

1 [D, gate] The reading cannot tell the closure from the full flow. live = count of g > 1e-6*g[0] (programs/copies.py main), relative to the largest motion. A second motion holding 1e-5 of the spread, or one still dying at t=600, counts as "several left". The run is then, to that accuracy, the two flows U+c and U-c (page s.3), d is one full simulation against another, and lines.md's row "several left, |d| < 5%" says "the form lives". No line asks how large the second motion is or whether it is steady or falling.
   The count is also blind to the whole spread dying: with all of C scaled to EC = 8e-40 it still reports M_live = 8 (run below). C -> 0 leaves U a full simulation, so d = 0 by construction. This is unlikely while U is chaotic, but no line excludes it (EC is logged and used by no rule).

2 [D, gate] Outcomes are missing or undefined (lines.md, table):
   - one motion at M=8 and several at M=16, or the two seeds differing: no row;
   - "one motion is left": at the end, throughout t>100, or ever? read.py prints min..max;
   - "bars": one or two standard errors, of d or of each A, seeds pooled or not? "|d|<5% with bars" reads as |d|+bar<5% or as |d|<5% with any bar. read.py gives about 5 blocks in 100-600 while lines.md says the mean swings by about a sixth over tens of units;
   - M=8 and 16 "agree within 3%" is judged with the same undefined bars;
   - "runs are made longer" has no stopping rule, so the stopping time is free;
   - "U settles" has no tolerance, overlaps the other rows with no precedence, and "same state within 2%" does not say whether states shifted in x or z (the force sin y allows it) are the same;
   - "undecided" a second time has no consequence.

3 [D, gate] Numerical error is as large as the pass band. Check 4 accepts 5% between 24^3 and 32^3 for the full run; "lives" needs |d|<5%. Rule 7 asks 2%. The copies model has no net or step check at all, although its c_m have no self-interaction and need not resolve like the full flow. Check 2 ("less than 1e-6 over 1 unit") passes only at dt=.01 (5.7e-7); at the largest production step .04 it is 4.3e-4 (logs/checks.log.txt, reproduced; no force, no viscosity, so this shows convergence, not production accuracy). advance() subdivides only when the speed requires it.

4 [D] Claim 2 is false as stated (page.md s.2).
   (a) The retained set has a second exact constraint on N. Swirl-on-swirl also conserves fluctuation helicity (periodic box; also no-slip walls, where normal vorticity vanishes): sum over k of <w_k . N_k> = 0, w = curl u. Checked on the committed Box: energy sum 1.4e-17 (sum of magnitudes .15), helicity sum -4.9e-17 (sum of magnitudes .33). So "sum T_k = 0 and nothing else" is wrong.
   (b) If the second averages C_k are known in time, then <N_k u_k*> + <u_k N_k*> = dC_k/dt - L_k C_k - C_k L_k^H, so every T_k is fixed, not only their sum. The claim can only mean "without knowing dC_k/dt", which is not what it says.
   (c) "Nothing puts N_k back ... except a closure of the swirls' own exchange" is true by definition: any rule giving N from U and C is such a closure. It is not a result, and no argument excludes exact relations of higher order.
   May be said: "U and C do not by themselves determine the three-way averages; no closure-free way is known to us."

5 [D] Claim 5 (page.md s.3).
   Missing ends: all motions die (C=0, U a full flow); U periodic, or travelling or drifting (the force allows x and z shifts), which needs no more of a moving-flow run than U steady in another frame and is none of (i)-(iii); U settled with one motion or with C still moving. "Only (iii) would give a usable equation" is not shown.
   Not stated, and it follows from the equations: for U and C both steady, L C + C L^T = 0 with C>=0 puts the range of C on exactly neutral modes of L[U]. So (iii) with several motions needs several exactly neutral modes at once. More generally, in a bounded state the surviving motions must all have zero growth rate. The page gives this no mention.
   "Which one is decided by a sign: whether a second motion grows on the half-sum of two flows": a test of the second motion bears on whether the one-motion state is stable. It says nothing about (ii) against (iii), and in a bounded state the question is whether the second rate is zero or negative.

6 [D] "Mean over copies" is not what the model's U is shown to be. If the flow forgets its start, the true mean over many copies ends steady and with the force's symmetries: here U = U(y). A U that keeps moving, or varies in x and z, at long times (ends ii, iii) is not that mean; it is the common part of a particular starting ensemble, and reading it so is an unstated assumption. The M=1 case shows it: (a+b)/2 of two independent flows is not their mean over copies. The equations also admit the symmetric state (U(y), C uniform in x and z), so "which state counts" is open between that, laminar and others, not only laminar. Comparing "<UU>+C averaged over time" adds a second average that the claim "one mean, needs no direction, box or border" does not mention. The test itself has a box.

7 [D, derivation] The one physical claim, "the spread carries no three-way averages", has no physics justification and no expected failure (AGENTS rules; page s.3-4). There is no prediction with a falsifying outcome on the page; lines.md holds only a guess. About a symmetric mean this is the known second-order truncation, in which swirls have no exchange among themselves. The page does not say where that should fail. It calls M "numerical" (s.4), but the end depends on rank: C keeps the starting rank, and runs have M = 8 or 16 against several thousand degrees of freedom on 24^3, not "full rank". M is therefore a choice unless independence is shown.

8 [L] Claim 6: missing from the table: the starting ensemble (split between U and C, spread .5, spectrum exp(-k^2/8), U's start 2 sin y plus random, seeds); that C is real-field rank M; the comparison quantity and its time average; the 1e-6 count; the 3%, 5% and 20% lines; the viscosity, chosen by whether swirls live; 1500 against 600 time units. "Mean over copies is the only mean that needs no direction, box or border" is asserted, not shown.

9 [L] "The number of motions M can only fall" (s.3) is wrong as stated. The rank of C is constant at any finite time (the linear propagator is invertible on the net). The thresholded count can go down and up again, since a motion under 1e-6 can regrow. Only "rank cannot rise" follows; motions can become negligible only asymptotically.

10 [L] Claim 1 (s.2). N_k = 0 removes N_k; the split into three is neither complete nor disjoint as worded. "Only one number per k, and the sum is zero" describes the volume-integrated energy only: the transfer also has a distribution over height, span and components, and the second exact constraint of finding 4 concerns helicity, which the list omits. Item 3 (one motion per k) is not a third thing N_k does; it is a long-time consequence that needs a bounded U and a simple leading rate (degenerate pairs keep more), and for moving U it is the leading Lyapunov direction, not "the one that grows fastest on U(t)". Its "rate exactly zero" is the average rate of a living, bounded k.

11 [L] Claim 3 (s.2). The l/L fall (2l/L for exponential correlation: .095 against .100 at L/l=20) needs correlations in x to be integrable with a non-zero integral; that is an assumption about the flow (very long structures or slow decay would change it). "The model goes on making such motion in any box" is not shown by any run or argument on the page; a restricted model that stays turbulent in a long box is plausible to need it, but that is not on the page. "The choice of direction" follows trivially; "stands for a statement which isn't true at large L" does not yet.

12 [L] Freeze and record. The additions to lines.md (c245bbf) are declared and come before any copy run; the 3/5/20% lines are unchanged. But the two facts they rest on (swirls die at .08; fixed steps broke down) have no committed log at this commit, so the choice of viscosity cannot be checked. The runs save to scratch; resume is not shown bit-identical (no check); the lines' readings have no .log that verify_logs can reproduce. There is no baseline (restricted x-mean, or anything else) on this flow, so it is not shown that a 5% line on A can tell a wrong closure from a right one at this low speed.

13 [m] "Carrying ... exact" (s.3) holds only for carriage by U; carriage of swirls by swirls inside C is what is dropped.
14 [m] s.1's "correction": 26.9/22.7 - 1 = 18.5%, so "18 rather than 19" is rounding, not an error in the brief.

WHAT FOLLOWS FROM THE EQUATIONS (checked): the exact split and fixed-k balances (in a statistically steady state); sum T_k = 0; C stays positive; U and c_m energy changes only by force and viscosity (re-derived; check 2); M=1 is exactly two flows (re-derived; check 1, 3e-16); the program's right-hand side is the equations of s.3 (U with div(UU + sum cc), c_m with div(Uc + cU), projection, 2/3 dealiasing, RK4 with exact viscosity, force, sin-y amplitude read, rotation leaving C unchanged). I found no error in the solver itself.
ASSUMED AND NOT SAID: that the starting ensemble's mean stands for "the mean over copies"; that M=8/16 stands for full rank; integrable correlations (claim 3); a simple leading rate (claim 1, item 3); that no closure-free relation exists beyond energy (claim 2).

WHAT MUST BE FIXED IN lines.md BEFORE LAUNCH (GATE): (a) a rule that tells a genuinely several-motion state from a dominant one-plus-negligible state and from a vanishing C (findings 1); (b) a row for every combination of M, seed and end, one definition of the bars, a settling tolerance, precedence, and a stopping rule (2); (c) net and step error of both the full and the copies runs, well below the 5% line (3); (d) the starting ensemble recorded as a choice the result depends on (6, 8). The consequences "plain no for this road" (end i) and "the form is stopped" (|d|>20%) may at most speak for this forced flow, this speed, these M and starts.

WHAT THE PAGE MAY CLAIM: a second-order truncation about a 3-D, time-varying common motion keeps energies possible, keeps the energy budget, and with one motion is two copies of the flow; nothing fitted. A screen on one forced periodic flow, once the lines are repaired.
WHAT IT MAY NOT CLAIM: that N_k's loss is fully listed; that energy conservation is all that constrains N; that nothing can put it back; that the three ends are all; that M falls; that the model has no choices beyond those tabled; that U is the mean over copies of the flow; anything about walls or rows.

WHAT I RAN (one thread; worktree left clean): python programs/checks.py (output equals logs/checks.log.txt); and on the committed Box(16,.05,0.): u = random field with kx=0 removed, N = s.div(u_i u_j) with kx=0 removed, sums of s.w*Re(conj(u).N) and s.w*Re(conj(i k x u).N) over ky,kz and components; 8 random motions scaled by 1e-20 then counted with the program's 1e-6 rule. tools/verify_logs.py was not used: the committed log is a .log.txt and I compared the output directly.
NOT CHECKED: the published numbers and abstracts in s.1 and s.3 (no paper opened); novelty; the running full runs and anything they output (closed); net_check.sh's result; large-exact and walls-by-copies beyond the parts needed; walls; sealed, vault, score, exam and CLOSED files (not opened).
