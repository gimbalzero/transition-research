JUDGE REPORT  mode=DERIVATION  item=v5 statement 4  commit=d6f53ea6923988293bd953991d6611dcf573103d

VERDICT: UNSOUND (claim 3 as written, and claim 7; claims 1, 2, 4, 5, 6 hold with limits)
(7), (8) don't follow from the table conditions the page states and leave K open to a reading that loses energy, and lines_2.md holds a duplicate order and a word it can't support.

FINDINGS (most serious first). "own" = my programs toy.py and orders.py in scratchpad/sigbjorg/. File lines are page.md unless said.

1. [decides, claim 3] The table conditions don't give (7), (8). Line 151 asks only J_mij = J_mi for i = j, and sum_i J_mi^2 = sum_m J_mi^2 = 1. Every orthogonal table meets this, including entries all +-1/sqrt N (Hadamard). Put a'_i = sum_m J_mi a_m. With equal losses and independent equal stirring, da'_i = A_a b_i c_i and db_i = A_b a'_i c_i: these are whole trios, the exact flow, at every N. So the many-copy limit is the linked form only for a table of independent random entries. How the table is drawn (its singular values) is a choice that moves the answer from the linked form to the exact flow. It isn't on the page's list.

2. [decides, claim 3] (8), line 154: "K = A_a d<bc(t)>/d phi(s)" is ambiguous, and G_a in (7) is never defined. Reading A: the response of bc to a nudge of the stranger field eta, with the reaction inside phi responding too, and G_a the full answer of (8). Reading B: the derivative with the course phi given, which is what the words say ("move together under one course phi"). Own test, static linear analogue of (6) with an iid +-1/sqrt N table, N = 2000:
     exact table:  answer of a = .67344, C_a = .14734
     reading A:    .67345, .14736; a gains .14736, the pairs pay .14736
     reading B:    .58140, .11775; a gains .11775, the pairs pay .14277
   Only A is right. B breaks "gain is loss" by about a fifth here. The two agree at second order and part at the next. With A, and Gaussian integration by parts, a's gain equals what b and c pay. So (7), (8) are consistent under A only.
   Also: losses and stirring are left out of (7), (8) (stated for (6) only), and no step from the copies to (7), (8) is written and no program checks one.

3. [decides, claim 7] Two of the eight orders are the same form. With rng.permutation(6), seed 86000, the third random order is [0,1,2,4,5,3]. On EDGE = (012)(034)(135)(245) it picks strangers (0,0,1,2), exactly as the drawn order does. So there are 7 distinct forms, and the size order counts twice in "median miss over the eight orders". The numpy call isn't named: rng.choice(6,6,replace=False) gives 8 distinct and different orders. Two implementers would run different tests.

4. [decides, claim 7] "Nearer than pairs, whoever is the stranger" (lines_2.md:21) can be wrong. It needs only the median below pairs' miss, with spread not above pairs' miss, on 9 nets. Example with pairs' miss p: five orders with error vector .9p u and three with 1.9p u. Spread = p (not "larger"), median = .9p, and three orders miss by 1.9 p. Also only 7 assignments are tried, of 81 (51 can come from an order at all).

5. [limits, claim 7] lines_2.md is not frozen enough to run.
   - The N used for the 12-net table isn't given (32, 64, 128 are listed for three nets; the step is judged 64 to 128). Nor are run count, run length, settling time, time step, or the norm of the "standard error of e".
   - No word is given if a check under "Before the answers count" fails, or a run blows up.
   - Check 2 is empty as defined: sum_a c sum_t A_a T_t = 0 because the A of a trio sum to zero, so it can't catch a wrong table transpose.
   - Check 1 (N = 1, table 1) never exercises the mixing, and "three standard errors if larger" has no cap.
   - The thresholds are relative to pairs' miss, .047 to .17 on these nets (read_1.log.txt). "Leans on the order" therefore means "more than pairs' error", not "large".
   - It can speak only for iid tables (finding 1). It has no ride, so it says nothing on claim 4.
   - Choices not listed: seed; strangers assigned by one global order; random iid table (not orthogonal or other); fresh per run; copies of the whole net.

6. [limits, claim 2] The counting is correct, in the copy labels and on these unstated assumptions:
   - a fixed table, scalar, the same for all components;
   - energy held in every draw by one table in all three equations;
   - copies Gaussian and independent at leading order, with equal mean energies;
   - eps independent of N.
   Coverage asked for:
   - Spread of shares: covered.
   - Unequal copy energy weights: covered, but not argued on the page. With J^b = (w_a/w_b) J^a, asking push and loss right for every copy forces, by Cauchy-Schwarz, N_a = N_b and equal weights.
   - Tables per component: not covered. A norm count likely survives, but a finite-norm entry is not a whole trio.
   - Tables varying in time: not covered. A table that re-deals whole partners has finite entries at each instant but no lasting trio. White-in-time couplings are outside altogether.
   Two overstatements:
   - "At least one entry stays finite" gives a trio with a finite share, not a whole one.
   - "Held" depends on labels (finding 1: all entries 1/sqrt N, yet whole trios in rotated labels). The statement is true for swirls in the labelling where they are held. Small entries do not show that no whole trio exists.

7. [limits] "What is left between the two" (line 151) is not shown to be all that is left. J_mij = sqrt(f) delta_mij + sqrt(1-f) R_mij, with R an iid random table over all three indices and sum R^2 = 1 over two indices, keeps energy, is right at second order, and holds a partly (share f) for both partners. f is free. Block or other tables with different spectra are further cases.

8. [limits, claim 1] Right per copy. But "their averages don't depend on a's course" is false for the cross average <b_i c_i>, which moves by order 1/sqrt N and is exactly what gives a its loss. "Their energies are wrong" means per copy; the summed energy still balances. "Pair closure comes back" needs independent random entries (Kraichnan's random coupling, from memory).

9. [limits, claim 4] The factor 2 k_a^2 over (k_a^2+k_b^2+k_c^2) is right for a Gaussian uniform ride. Two thirds is the largest value only if a is the largest swirl. If the stranger is the smallest of an obtuse trio the ratio exceeds 1, up to 4/3: worse than pairs. That matters because lines_2 tries other strangers. In a net the result also needs one table per swirl: with one per trio, b and c would draw different rides.

10. [limits, claim 5] By construction (the transposed table in the stranger's equation), energy in every draw, possible averages and equal energies at rest hold for a net. Second order right: I find no cross term, by hand only. But the net equations are not written. A swirl that is stranger in one trio and linked in another appears as a mixture and as a local copy, and its noise and reaction are not given by (7), (8). So "(7), (8) for the net" do not exist on this page. Each copy is a whole connected family, so for many waves the "course" average is an ensemble of near-whole flows (my reading, no count).

11. [minor, claim 3] "Energy closes in every draw" is a property of the copy system. (7), (8) close it on average, and only under reading A.

12. [minor] Claim 6 is right: no equation picks the stranger. It isn't the only unforced choice (findings 1, 7 and 10). Section 9 has no list of choices as rule 11 asks, and no lab book entry yet.

NOVELTY. My search of the record found no linked form with one stranger leg. Near neighbours: the passengers of average-last section 4, form A of followed-swirls, and forms T and K and "ride against strangers" in trio-in-sea (the last not named on the page). From memory, unchecked: it is an ordinary large-N cavity (mean-field) construction with a random rectangular coupling. I don't know this turbulence closure in print; no search made.

WHAT THE RESULT MAY CLAIM
- "With one a and many copies of (b,c) at strength 1/sqrt N, a gets a Gaussian push and its loss; each single b and c is unaffected in the limit, so their energies miss the exchange."
- "With a fixed scalar table and push and loss right for every copy, a swirl held for both partners in the copy labels needs at least one finite entry: some trio keeps a finite share."
- "With a table of independent random entries linking b and c copy by copy, the many-copy equations are (7), (8), K being the pairs' response to the stranger field and G_a the answer of (8)", as a cavity argument, not a proof, checked by me only in a linear analogue.
- "In a uniform ride the linked trio's harm is 2 k_a^2 against pairs' sum: two thirds or less when a is the largest."
- "No equation we have says which leg is the stranger."

WHAT IT MAY NOT CLAIM
- That the stated table conditions define the linked form.
- That the linked form is the only thing between pairs and whole trios, or has no choice beyond the stranger.
- That (7), (8) cover nets.
- That claim 2 covers time-varying or component tables.
- That a pass under lines_2.md would mean "nearer than pairs, whoever is the stranger".
- Anything on flows, shear or walls.

NOT CHECKED: a nonlinear many-copy run against (7), (8) (only the linear analogue and the integration-by-parts identity); second order for a full net by program; the next-order "like-sized corrections" row; "ring signs"; literature; the audits of section 8's background. No section 9 script exists to run through verify_logs.py, and no program for lines_2 exists. I opened no closed file. Some of my recursive text searches scanned whole folders; they may have read closed files by program, filtering them from the output by name, and no closed content was shown. No benchmark flow solved, nothing in the worktree changed. My programs and this report are left in scratchpad/sigbjorg/.
