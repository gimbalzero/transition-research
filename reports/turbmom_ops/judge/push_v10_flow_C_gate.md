JUDGE REPORT  mode=GATE  item=v10 flow C, weak sudden shear  commit=6b14ec0e59e0c82255a2d4114d39895223226b4e (addendum: 563c8333a4d1398f6c3cb01ffb690689eb065e14, with a652e0e)  Judge: Steinvor
VERDICT: CLEARED WITH CONDITIONS, for making the bed only. Not cleared as it stands for passing or failing any closure or rule.
Reason: the program solves what the plan says and the bed is cheap and resolved, but one check is unlikely to be passable, the run is not fully specified, the reason given for dropping flow B is wrong at these settings, and no pass/fail line exists for a closure.

"Mine" = read-only runs in my own directory on a copy of flow_C.py.txt, seeds 1-4, nu .03, 64^3 (one draw also 80^3), dt .02, to t=1.6, plus my own exact linear average over the waves |k|<21 and over an endless box, and a 2-D linear round average. Screen-grade. About 11 core minutes.

FINDINGS (most serious first)

1. [decides] Check 3 (S=.15 against .3, 8 draws, sigma within 1%) will probably fail at the later times, and not because of first order. The linear part differs by 0.0, 0.0, 0.1, 0.5% (mine, exact), so it is fine. With swirl on swirl the per-draw difference at t=1.6 is +0.7, +2.6, +21, -4.9% (mean of 4: 4.2%); at 1.2 it is -1.7, +2.3, +7.3, -2.2% (mean 1.4%). Scatter of this size leaves about 4% standard error at 1.6 and 1.5% at 1.2 for 8 draws, above the 1% line. A likely cause, not tested: the +S and -S runs of a chaotic flow drift apart, so the difference per draw is not a derivative. The plan's "stops the use" would then fire on noise. The line states no error and no rule for a result inside the noise.

2. [decides what may be said about B] "For flat round swirls the first-order flux of a sudden weak shear is zero ... So B is nearly blind" (plan_C.md:2). The algebra is right for the initial rate and for all times without viscosity: d/dt(k_x k_y/k^4) = -S(k_x^2/k^4 - 4 k_x^2 k_y^2/k^6), round average 1/2 - 4/8 = 0, any radial spectrum. It is not right at later times with viscosity: the shear changes each wave's decay, which gives sigma = (1/4) nu t^2 <om^2> times a decay factor. At nu=.03, k=3 I get linear flat sigma .017, .056, .102, .146 at t = .4 to 1.6 (first order in S; nu=0 gives 0). At 1.6 that is about half the 3-D linear answer. Swirl on swirl was not computed. So B is blind to the initial flux, not "nearly blind" at these times and nu.
   The 3-D start is right: S<v^2> - (3/5)S<u^2> = .4 S u^2 at isotropy. It is a t->0 statement; <u'^2> is not constant (it falls to about a quarter by t=1.6).

3. [decides for use] There is no criterion for a closure: no band on sigma at any time, no statement of which times count, and two readings ("as it is and with the exact E(k,t) put in") with none named as deciding. The only closure line is the ride's "2%": of what, at which times, is not said. Two judges could reach opposite verdicts from the same numbers. Also not said: whether a closure computes the first-order answer in S or solves at S=.3; bare or noisy paths is fixed only as "bare".

4. [decides for the ride row] The ride is not a fair test as written.
   Reading A: the random speed c is part of the fluctuating field the closure averages over; then an Eulerian memory moves (random Galilean invariance).
   Reading B: c is a given uniform stream and the closure is solved for each c; then any closure that carries a mean velocity rightly is unchanged and passes trivially.
   Reading C: an endless-box closure with no zero wave has nowhere to put c.
   A ride along z only also makes the S=0 base anisotropic, which an isotropic-base first-order closure may be unable to solve. The first customer's list (addendum) does not include the ride.
   The exact identity holds numerically: mine, one draw, c=1 and c=3, sigma changes by under .01% and <u'^2> by under .006%. "Checked on 4 draws" has no committed program or log.

5. [limits] The table does not show "which wrong memory it exposes". "No swirl on swirl" and "dye, no pressure" are not memory errors. The row "too strong or weak by a share e" is about the net effect of swirl on swirl, not about a memory time or shape; no closure or model memory was run to show how a wrong memory moves sigma. Only the ride row concerns memory (finding 4).
   The first three shifts do follow from the pilot log: .049/.195/.355/.475 gives +5, 24, 55, 90%, and e*D/sigma = .55e and .90e. "1.0 S t" is a hand result, not from the pilot, and correct at first order.
   The pilot was at nu=.02 on 64^3 with edge share .156 (not resolved). "At nu=.03 it will be less" is not borne out: my 4 draws at .03 give effects as large as the pilot's, within about 2 points.
   "1 to 1.5%" for 100 draws rests on 4 draws at the other nu. My 4 give a per-draw scatter of 19, 19, 21, 24% (pilot 7 to 14%), i.e. 1.9 to 2.4% for 100. Then the detectable e at three errors is about 11% at 1.2 and 8% at 1.6, not 8 and 5, before numerical, box and S allowances. Four draws fix a scatter only roughly either way.

6. [limits] Check 6 (standard error below 2%, 100 draws) can fail at t=1.6 on my scatter (2.4%). Draw count is fixed; nothing says what happens then.

7. [decides for launch] The run is not specified enough to be run twice alike. No time step for production (flow_C.py.txt has no default; only pilot and edge scripts carry .02). No production seeds, and no statement that pilot seeds 9000-9003 are left out. No committed production driver, save/resume, exact linear program for check 4, ride, E(k) or sigma by shells, two-time path averages, or long box. pilot_C and edge_C import "flowC" but the file is flow_C.py.txt; tools/verify_logs.py cannot replay them (AGENTS rule 7).

8. [limits] The checks. 1 (80 vs 96) is reachable: mine, 64 vs 80 on one draw, sigma within .02%; edge share at 1.6 is .079 at 64 and .032 at 80. 2 is reachable in all likelihood (not run). 4 can fail only for a coding error in the linear terms, is read at t=.4 only, and needs a program that does not exist. None of the checks compares the swirl-on-swirl term under shear with anything independent; I read it (moving wave vectors, pressure term 2 S k_x v k/k^2, shear term, dealiasing for S t <= .48) and found no error. Nothing sets an accuracy line for E(k,t), sigma by size, or the two-time path averages. Waves that the shear carries past the cut are frozen, not removed, and still counted in F and <u'^2> (flow_C.py.txt, "return r*m"); not listed; check 1 would catch a large effect. Cost: about 1 core minute a draw at 80^3, as stated.

9. [limits] Box, at 6b14ec0: about two swirls across and no box check. See the addendum ruling. Linear part only, mine: this box and an endless one differ by .4 to .65% at first order.

10. [limits] Low Reynolds number: Taylor-scale Reynolds number about 22 at the start by the spectrum, falling. Not stated in the plan.

SEAL (question 5). From public files only. The sealed sheared-box work is read by me as the stationary, strong uniform shear runs at R=0 and -1 (b1d/v2_hst_plan.md: long-time stresses and pressure split). The sealed small-box records are the twin boxes (push/twin-box/report.md; ideas/round_4/twin_box/plan.md: stirred, settled, box B at S=.25, sign-scrambled twins). Flow C is unstirred, decaying, short, with isotropic start, in a different box, at S t < .5. Its settings, runs and results cannot reproduce or stand in for either, as far as those public plans show. The S values .3 and .25 are close but the units and flows differ. I could not tell: what the sealed records or claude/hst-pilots-sealed hold, whether "sealed" covers runs I did not find, or whether the plan's author had seen any of them (the plan's "not opened" cannot be verified from the repository). A later extension to long or strong shear would need this ruled again.

NUMBERS ENTERING A RULE (question 6). Yes, there are ways.
 (a) Exact E(k,t) "put in" is a simulation number inside a closure run (AGENTS: no number from our own simulations in the equation). As a diagnostic it is harmless; as the pass, or as something a form is chosen by, it is not.
 (b) The repository is public and the pilot's effect sizes are already in the plan and log. Any form written afterwards can be shaped to them.
 (c) "A rule that is finished" is not defined; "tried forms are counted" names no ledger or counter; "one comparison a form" does not say when a variant is a new form, so variants are unlimited.
 What would prevent it is in conditions C7-C9.

CHOICES NOT LISTED (question 7, rule 11): the time step; production seeds; reading the answer as an odd difference at finite S=.3 rather than a first-order solve; the sharp round cut on moving waves at N/3 with frozen waves outside; 80^3; the check thresholds' relation to their noise; the ride's direction, size and Gaussian law and how a closure is to take it; which of the two E(k,t) readings counts; bare (not noisy) paths; dropping B (on finding 2's argument). Listed ones (start, k0, nu, S, times, decaying, 100 draws, lines) belong to the bed; none is forced, and t was chosen from the pilot's size of effect.

ADDENDUM (563c833), ruled separately: CLEARED WITH CONDITIONS.
 A1 [decides] Check 7's switch line, "above 3% at any time", is about the size of its own noise: unpaired boxes, small box 100 draws (about 2%), large box 8 to 12 draws (on the order of 2% if per-draw scatter falls by sqrt 8 from mine; not measured). A difference of 3% is about one standard error, so which box becomes the bed can be decided by chance. "8 to 12" lets the count be chosen after looking.
 A2 [decides] "Smaller than that says nothing": the difference alone, or with its error? Two forks. A measured difference near zero with a 3% error must not read as a box known to 0%.
 A3 [decides for use] The order "answer pushed, then values named" contradicts "with the exact E(k,t) put in", which needs E(k,t), an exact value of this flow, before that answer. Also a pushed file in a public repository is not closed by being unnamed; the closed-file list does not hold it.
 A4 [limits] The long box needs a new program (wave numbers in halves, start and normalisation); none is committed. If it becomes the bed, nothing says checks 1-6 are repeated on it, or what happens to the already made draws.
 A5 [limits] Blindness rests on the customer's own statement. The "What is read" section they read carries a pilot figure (scatter only), and the effect sizes sit one section below and in pilot_C.log.txt. Call it "declared not to have read", not proven blind. Other versions have no such statement.
 A6 [limits] An endless-box closure against this box: fine for the linear part (finding 9); for swirl on swirl only check 7 speaks. C = G R is an assumption of the closure, so a miss in two-time path averages may be its and not the memory's. Paths are read at S=0, t=1.6 only, with no accuracy line.
 A7 [minor] Cost "eight times a small draw" is consistent with point count; not timed.

CONDITIONS (each checkable)
Before any production draw:
 C1 Time step, production seeds (below any reserved range, pilot's excluded) and draw count are in the committed plan.
 C2 Every program the plan names (driver with resume shown bit-identical, check 4's exact linear answer, ride, shells, paths, long box) is committed, and its log replays by tools/verify_logs.py.
 C3 Check 3 is restated before its runs with a line it can meet at its own stated statistical error, saying what "inside the noise" means; or kept as it is and then honoured when it fails.
 C4 Checks 6 and 7 say in advance what happens if the error is above the line, and check 7's draw count is one number with an error on the difference in its rule.
 C5 The sentence on B is narrowed to the initial rate and the inviscid case.
Before any closure is set beside it:
 C6 Lines per quantity and time, one deciding reading, first order or finite S, bare paths, the ride's reading (A or B) and its line, committed, with the bed's numerical, statistical, box and S uncertainties kept apart.
 C7 The values stay outside the public repository (hash committed) until the closure's lines, program and answer are pushed; or every later form is marked SEEN and no pass on flow C is claimed for it.
 C8 One committed ledger across all versions lists every form and variant compared, with its commit, misses included.
 C9 No form, term, cutoff or choice is added or changed because of a flow C number; a form changed after its comparison is SEEN. The run with exact E(k,t) is labelled diagnostic and never the pass.

WHAT THE RESULT MAY CLAIM (after the bed's checks and an audit): the first-order flux, to the stated accuracy, of one weak sudden shear on one decaying, low-Reynolds, periodic flow from one start, to t=1.6; how much swirl on swirl changes it there.
After a closure "passes": that this form, frozen before it saw the values, gives sigma within the committed lines in this flow, with its own E(k,t) (or, labelled, with the exact one put in).
WHAT IT MAY NOT CLAIM: that its memory is right (sigma at four correlated times of one history can be met by compensating errors); anything about strong or lasting shear, settled turbulence, high Reynolds number, walls, the way from u back to v beyond first order; a pass from the ride if reading B was used; "blind" for any form written after the values or the pilot figures were public; anything about flow B's flux at these times; any 1-D benchmark row.

NOT CHECKED: pilot_C.log.txt and edge_C.log.txt were not replayed (their seeds are 9000+, barred to me, and verify_logs cannot take them); 96^3; half step; 100-draw scatter; sigma at nu .02; any closure; two-time and shell outputs (no program); the long box; literature; sealed, scores, exam, final-check and CLOSED files and claude/hst-pilots-sealed were not opened. I changed nothing in the checkout or repository and removed only my own directory. My exact values of flow C are deliberately not quoted here.
