JUDGE REPORT  mode=GATE  item="v9 how much of the loop is carrying, plan"  commit=5521817b6d3cfb984cc917fec6431177137c7c87  (Sigrlind)

VERDICT: PASS WITH CHANGES (changes 1 to 6 below, all made before any crowd run of K'; none needs another gate).
K' is computed correctly and r is well defined; what fails is a false "not computed" statement, a time step left out of "settled", one empty check, and outcome words that say more than r measures.

(a) IS K' WHAT THE PAGE SAYS?
Yes, as version 2.2 is defined. dG is the first-order change of G from (3) to (7) with A = 0, with the corrected first term -c_q(r,t) q^T in (7); B_w reduces to -(loss(w) - loss(k)), the right extension to the other two losses. Holding C = G R belongs to version 2.2 (Ermengild's program header and page 2.2, where it is listed as a gap). At this order the other choices on that list (full or bare answers inside S and Z) drop out.
Two things must be said with it:
- C = G R is not exact at this order when losses differ between waves. next-form section 2 and its judge (ruling 5): the term D is proportional to B, which viscosity alone makes non-zero. It vanishes for "loss alike". Version 2.2 leaves it out by choice, not the order.
- K (pairs at fixed places) does NOT use C = G R: it solves its own equation for C (crowd.py lines()). So K' - K is "paths" AND "C = G R" together.
exact = P + K + L and P + K' are comparable: both are the transfer into x, y, z at the same given same-time energies.

(b) CHECKS
`paths.py.txt check` with my own compile of settle.cpp from origin/claude/kaneda-shear reproduces paths_check.log.txt line for line.
My own check (sigrlind_own.py): (3) to (7) typed again with time quadrature, unequal energies 1/(1+k^4), trio (110; 012), which is not one of the six, 18 to 27 partners, losses k^2, k^(2/3), alike, and my own transfer assembly (G G G times the Gaussian source). Answer changes agree to 4e-3 or better (mostly 1e-3 to 1e-4), P to 1e-5, K' to 1.4e-3, 6e-4, 3e-4. K' passes. No exact answer exists for K' itself; exact = P + K + L was confirmed earlier by another judge and I did not redo it.
Check D, though, tests nothing about K' (finding 3).

FINDINGS, most serious first
1. [decides: change 1] "No crowd number for K' has been computed" (paths_lines.md, head) is not so. The check D line of paths.py.txt computes kprime(trio 1, U2, loss k^2, partners ball(2,3)/2), a coarse crowd (n = 2, radius 3), and paths_check.log.txt records its product with P at two time steps (without the n^-3 factor). That is the sign, and with P and K (both free) the along-P place, of one of the eight deciding cells. Undeclared. Section 4 makes a claim about that very cell ("helps"). Check C also computes K' for trio 4 with U2, partners restricted to large waves: less telling, not declared as seen either. I did no arithmetic on either number. I saw no sign that a threshold was set from them; one commit holds everything, so the order can't be shown.
2. [decides: change 4] r is not "how much is carrying". It holds C = G R too. On six free cases (trios not in the plan, spectra 1/(1+k^4) and k^2 exp(-2k), n = 4, radius 4; sigrlind_cgr.py) replacing only K's own C by G R, places unchanged, moves K by 2 to 13% of |K|, which is 0.09, 0.19, 0.89, 1.2, 2.0 and 27 times |L|. So a word such as "farther" or "no difference" can come from C = G R and not from paths, and so can a small r. Section 6 does not list C = G R; "share = how much of the loop paths supply" and "paths supply the loop" attribute the whole difference to paths.
3. [limits: change 3] Check D is empty. With equal energies and C = G U the transfer is zero for ANY answers G: I put arbitrary functions for g and got 3e-17 to 2e-16 (sigrlind_dtest.py; bare with unequal energies gives 2.7). "Equal energies: K' = 0" says nothing about h, S, Z. Also check B is at equal energies, loss k^2, one trio, one age, waves whose 2x2 answers are a single number each; check C would pass with K' of any overall factor. My own check covers these gaps; theirs does not.
4. [limits: change 2] "Settled" leaves out the time step. paths.py.txt trio mode uses 240 steps (the judged crowd used 500). K alone, n = 8, radius 5, 240 against 960 steps (sigrlind_KL_settle.py), as percent of |L|: trio 1: 0.95 (U1), 1.57 (U2); trio 2: 2.32, 2.12; trio 3: 0.41, 1.86; trio 4: 0.02, 0.09. Two cells are over the lines' own 2% before n or radius is looked at. K' on a free trio with wave lengths like trio 3's spread, (100; 013): 240 against 1920 steps moves it 1.9 to 2.4% of itself, P 0.7% (sigrlind_dt.py). The only time-step test in the plan is K' of trio 1 U2.
For the rest the rule can be met: for K and L, all eight cells move at most 1.5% of |L| from n = 8 to 12 and 1.0% from radius 5 to 6 (trio 2 U2 and trio 4 U2 are the nearest).
5. [limits: change 5] r divides by a miss that is often tiny. |L|/|P| at n = 12, radius 5: trio 1: 1.8%, 1.8%; trio 2: 3.9%, 1.4%; trio 3: 81%, 6.0%; trio 4: 17%, 1.0%. In five cells pairs are off by under 4% of P, and the earlier crowd lines called three of these cells "cancels". Each cell counts the same. So "paths don't supply it" (6 of 8 with r >= .9) can be reached on cells where there is hardly a loop to supply, and "what pairs lack is a loop ... that no way of following them brings" would then be said of them.
6. [limits: change 5] Section 5 goes beyond what is computed:
 - "Mostly carrying: ... reading on paths is the right road, and what it leaves is small." The line gives only r < 1/2 in 6 of 8; the other two cells may have any r (made-up log: six at .45 and two at 30 prints "mostly carrying"). Under half of pairs' miss is not "small", and "right road" is not computed.
 - "Paths don't supply it: what pairs lack is a loop of like-sized swirls that no way of following them brings." One way of following is computed (Kaneda's labelling with C = G R). Later labelling is not derived (next-form section 3); no split by size of swirl is made; with C = G R inside, the path part is not isolated.
7. [limits: change 6] Outcome with unsettled cells. Unsettled cells count on neither side, and anything short of 6 prints "it depends on the trio and the spectrum". Made-up logs: five settled cells all at r = .05 and three unsettled prints "depends"; all eight unsettled prints "depends". Section 3 says r is not read there, so the sentence would state a finding about trios that was not made.
8. [minor] The reader otherwise does what section 3 says (words, boundaries, settling over |L|, 6 of 8, "not run" when a cell of trios 1 to 4 lacks a grid). A truncated line stops it with a traceback (safe); a repeated line silently replaces the earlier one. Trios 5, 6 and the other losses print words but cannot change the verdict, as said; the other losses are at n = 8, radius 5 only, with no settling test, so "whether they change the word" compares an untested grid with a settled one.
9. [minor] "Words" r: "no difference" means the two lengths are within 10%, not that paths change nothing (K' - K may be large and turned). The share column shows it.
10. [minor] The logs are .log.txt, run by hand: tools/verify_logs.py does not cover them.

CHANGES
1. Declare in paths_lines.md that K'.P was computed and logged for trio 1 U2 on a coarse crowd (check D), and K' for trio 4 U2 with large partners only (check C); strike "No crowd number for K' has been computed"; call trio 1 U2 seen, and report the all-together word both with it and without its being counted.
2. Put the time step into "settled", with the same 2% of |L| for K and K', for every cell that is read (runs at a finer step, both numbers shown).
3. Do not offer check D as a check of K'; say what B, C do not cover, or cite a check that does.
4. In sections 1, 3, 5 and 6: say that r and share measure version 2.2's equation as a whole against pairs at fixed places, paths AND C = G R together; list C = G R among the choices nothing forces; no outcome sentence may say the difference is carrying or paths alone.
5. Section 5: each sentence says no more than its line (under half of pairs' miss in at least six cells; or 90% or more of it in at least six), names |L|/|P| of the cells it rests on, and drops "right road", "what it leaves is small", "no way of following them" and "like-sized swirls" as findings.
6. An outcome that is forced only by unsettled cells is called not decided, in the lines and in the reader, not "depends on the trio and the spectrum".

WHAT THE RUN MAY CLAIM
How near version 2.2's first-order transfer (C = G R, Kaneda's labelling) comes to P + K + L, against pairs at fixed places, for the four trios, U1 and U2, loss k^2, given energies, no shear, cell by cell, with |L|/|P| beside it.
WHAT IT MAY NOT CLAIM
How much of the loop "is carrying"; anything for paths apart from C = G R; other ways of following; the sizes of the swirls that make the miss; trio 1 U2 as blind; real strength, shear, walls; any number into a form.

NOT CHECKED
exact = P + K + L and L itself (taken from the earlier audit and crowd.py); K' for trios 1 to 6 (not computed, as told; running `check` reprints the two numbers in finding 1); K, L for trios 5 and 6 and for the other two losses; K' time step on the plan's own cells; core-hour cost of the full run; Kaneda's published equations; verify_logs.py.
Programs (scratchpad): sigrlind_own.py, sigrlind_cgr.py, sigrlind_KL_settle.py, sigrlind_dt.py, sigrlind_dtest.py, sigrlind_fake.py (each but the last runs from a copy of the v9 folder). Nothing was written in the repository. No closed file opened.
