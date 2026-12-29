JUDGE REPORT (Bertrada)  item=v4 loss and copies, second reading  mode=DERIVATION (claims 1-4) + GATE (claim 5)  commit=5dc16116688859e76bb41960fcddddf1757c5254
VERDICT: DERIVATION = SOUND WITH LIMITS. GATE = OPEN WITH NAMED CHANGES (commit them before any run; as written, lines.md and verdict.py are not testable).
Reason: the page's equations and identities now hold as worded, but verdict.py prints "LIVES HERE" in cases where the truncation was hardly tested, or where a numerical check decides nothing.
Paths are under reports/turbmom_ops/push/v4-mean-and-swirls/. [D] decides, [L] limits, [m] minor.

RULINGS
1 Section 2: holds. N and helicity re-derived (periodic box: (u'.grad)u' = w' x u' + grad). The 2l/L share re-derived. What N_k = 0 removes is now worded as "includes".
2 Section 3: equations, energy, rank, the one-motion identity and the steady-end condition hold. Steady case re-derived: L C + C L^T = 0 with C >= 0 makes the range of C invariant, with a purely imaginary, semisimple spectrum on it. Limits in findings 7-9.
3 Section 4: honest about the closure and "which state counts", not complete (finding 10).
4 First reading: not all answered (list below).
5 Gate: open with the changes below. run_copies.sh and copies.py need no change.

GATE FINDINGS (tested with made-up rows files; dry run of run_copies.sh with a stand-in interpreter lists the 8 runs of the table)
1 [D] "Lives" can come from a spread that hardly matters. "Dead" means C under .1% of ALL energy (mean flow included), s is a share inside C, and no rule reads the trend of C. Both of these gave VERDICT: LIVES HERE: (a) spread's share of energy falling 5% to .18% with s steady at .3; (b) share .12%, s .021. U is then nearly one full flow and d is near 0 by construction. A state with s just over 2% is likewise nearly the two-flow identity.
2 [D] The numerical check can decide nothing, or the wrong thing.
  - Tolerance is max(2%, hypot of the bars), with no limit on the numerical run's own bar: a half-step run with d_A = .145 +- .223 against pooled 0 passed ("LIVES HERE").
  - It compares with the pooled d_A of four runs, not with c8_1, the run it varies: a half-step run identical to c8_1 gave UNCONVERGED because c8_1 sat 3% from the pool. lines.md ("leave d_A within ...") doesn't say which. "The bars" (hypot in code; larger of them is another reading) is also open.
  - Only d_A is checked, though "lives" also needs d_E: a 32^3 run with E 2.5 times the reference passed.
3 [D] The states of c8_1_half and c8_1_32 are printed and ignored: one "dead" and one "one motion" still gave LIVES HERE. lines.md says "any run is not clear" and "the runs end in different states", and both are candidate runs in its table.
4 [D] The truth has no convergence rule in the edition that decides. Full A on 32^3 20% above 24^3 gave LIVES HERE. The first edition's net line (5%) was dropped; net_check.sh still applies it and is not part of "this part". Research rule 7 asks two resolutions within 2%.
5 [L] Outcomes not covered or not applied: a blown-up or unfinished run is read as it stands (two candidate runs ending at t = 450 gave LIVES HERE, on 2 blocks); missing numerical runs only add a suffix to a verdict; a mix of "dead" and "one" fires row 2 (STOPPED), while row 3 reads "all dead or one motion", so it can never cover the mix although both are called the flow itself.
6 [L] logs/checks.log.txt ends "check 8: resumed run equal bit for bit: True". No committed program prints it: checks.py, re-run, stops at check 7 (the other lines are equal apart from timings). lines.md gates on this check. I tested resume myself (N=12, M=2 and x-mean, T 60 then 100 against 100 straight): X and rows identical, so the statement holds, but the log doesn't reproduce.

NAMED CHANGES (before launch; where I reuse a mark already in the file, the reuse is not forced by anything and belongs in the choice list)
 A. "Lives here" also requires, in every candidate run and over the same windows, the spread's share of E (all energy less A^2/4) to be over 2% and at least half its mean over the 200 units before. Otherwise "undecided". s, that share and the effective number are written beside the verdict.
 B. Each numerical run is compared with its own partner: c8_1_half with c8_1 (same full 24 reference), c8_1_32 (against full 32) with c8_1. Both d_A and d_E must agree within the larger of 2% and the two runs' bars added in squares; if either bar is over 5%, the check is not passed ("unconverged"). A pass wider than 2% is written as "not converged to 2%".
 C. c8_1_half and c8_1_32 must be in the same state as the four main runs, else "unconverged".
 D. Full 32 against full 24: A and E within the larger of 2% and their bars, bars no more than 5%, else "unconverged".
 E. verdict.py gives no verdict unless all eight candidate and baseline files and four full files exist and reach their length (full 1500; baseline 1000; candidate 1000, or 2000 after "go on"). A run that blows up is "not run".
 F. Row 2 counts "dead" and "one" as the same state.
 G. checks.py gets the code that prints check 8, and the log is its output.

DO THE CONCLUSIONS FOLLOW
"Form stopped" and "claim fails here": for this forced box, speed, starts and M only. "The flow itself": yes, same scope. "Stopped as an equation" when M = 8 and 16 differ: does not follow; that shows the M used is not converged (or that the end depends on the starting ensemble's rank), not that no equation is there. "Lives here": not until A-D; even then only agreement of A and E on one flow. Starts are compared on state and A only, so two ends with equal A and different E or M count as the same.

DERIVATION FINDINGS
7 [L] "Where it should fail: where the spread holds most of the energy" is incomplete. With one motion the page's own identity is exact however much energy the spread holds, so failure depends on how many motions share it, not on energy alone.
8 [L] "A U that goes on moving is ... held together by the truncation" is not shown. The mean of a finite ensemble of exact flows also goes on moving (M = 1: (a+b)/2), with no truncation at all.
9 [m] "Several motions then need several neutral ones at once": right, but a neutral wave and its shift along x is already two (rank 2) from one symmetry, so it is less demanding than it reads. "Repeats" is still a moving flow, against "an answer without following a moving flow".
10 [L] Section 4 omits or overstates: "full rank" as the thing M = 8, 16 stand for is itself unforced (rank is part of the starting ensemble); "tested by different starts" covers two seeds and one spread size, never the spectrum exp(-k^2/8) or U's 2 sin y. The state thresholds and verdict marks appear only as "marks".
11 [m] Section 2: "the pressure part of the last row above" points at no clear row; "the part of u that varies over the plane" doesn't name the plane.

FIRST READING'S FINDINGS, one by one
1 live count, vanishing C: PARTLY. Count replaced by s and a dead line; size and trend of C still open (finding 1).
2 missing outcomes: MOSTLY. Bars, precedence, stopping, settling now defined; residue in findings 3, 5.
3 net and step error: NOT ANSWERED in substance. Runs added, but findings 2, 4; rule 7's 2% not enforced.
4 claim 2 (helicity, "fixes", "nothing puts it back"): answered.
5 ends: answered; zero average growth in a bounded moving state is said only for the restricted model (section 2), not for section 3.
6 "mean over copies": answered.
7 basis and failure: answered ("nothing yet"), with finding 7.
8 choices: partly (finding 10).
9 "M can only fall": answered.
10 claim 1: answered.
11 l/L: answered.
12 freeze and record: NOT ANSWERED except the baseline. No committed log of the full runs or of the deaths at .08 that chose .0533, and no committed command that starts the full runs; check 8 has no code (finding 6).
13 "carrying exact": answered.
14 18 against 19%: answered.
From its "must be fixed" list: (a) partly, (b) mostly, (c) no, (d) yes.

WHAT THE PAGE MAY CLAIM: a truncation (no three-way averages) about a common three-dimensional moving flow that keeps C positive and the energy budget, is exact with one motion, and has steady ends only on neutral motions; no fitted number in the equations.
WHAT IT MAY NOT CLAIM: any physical support for the truncation; that U is the flow's mean; that a moving U is an effect of the truncation; anything on walls, rows, other forces, speeds or starts; and after the runs, "lives" as a test of the truncation beyond the spread weight actually reached.
NOT CHECKED: published numbers and abstracts (no paper opened); novelty; section 6's search; the running full runs, their output and launch (closed); net_check.sh's result; the cost estimate; tools/verify_logs.py not used (the log is a .log.txt; I ran checks.py and diffed); whether any candidate run exists outside the repository. No closed, sealed, vault, score or exam file opened; worktree left clean; no process of others touched.
