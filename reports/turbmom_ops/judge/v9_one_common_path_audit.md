JUDGE REPORT  mode=AUDIT (hand derivation included)  item="v9 one common path"  commit=a697c31c30ef5dea7db6a5df59a103f06b305cf0   (Hildibjorg)

VERDICT: UPHELD WITH LIMITS.
The hand step and the numbers hold and the word "not small" follows from the lines; section 2.4's account of where the ride cancels is wrong for a given trio, and two other sentences go further than anything computed.

FINDINGS (most serious first)
1. [limits claim 4] onepath_result.md section 2, point 4: "The cancelling happens near it, through averages of two different waves ... drop them and the ride comes back twice." Not so for a trio of given waves. There the ride cancels through an exchange BETWEEN TWO LEGS, both fed by the marker's velocity w(0):
   <e^{i(k+p+q).rho}> = 1 - 1/2 Sum<(k.rho)^2> - Sum_{pairs of legs}<(k.rho)(p.rho)> = 1.
   The pair sum equals +1/2 Sum<(k.rho)^2>. It is the frame's vertex on two legs, uses ordinary one-wave averages of w(0)'s swirls at leading order, is summed over all partners (not 1/n^3), and is the "-ride" inside L'. Nor is the doubled ride in a box-averaged line an effect of dropping anything: (2) is what the exact one-wave average is at this order. Two-wave averages matter for reading at or near a point, which was not computed.
2. [limits claim 5] The same page says "there the frame does what it promises" ("In short") and, under "Not", "anything about the reading near the marker". The first is uncomputed. It rests on a hand remark and the published argument (prior-art note: an approximation at the marker; the Kraichnan remark against one special point).
3. [limits claim 4] Section 2, point 2, "That page found it in a flow; here it is the term itself; small swirls too weak": not shown. from-one-particle is 2-D, 20 waves all within a factor 2.2, finite strength, two-wave averages present, and measures energies. This is a 3-D endless-box trio coefficient and computes no energy. Same direction only.
4. [limits claim 3] All eight "vectors of three" carry one number each: ride = -lambda P exactly, and for loss k^2
   lambda = (8 pi/3) Int q^2 U/(q^2+N) dq,  N = sum of the trio's three losses
   (my formula; matches -ride/P in all eight cells to 0.1% or better). So L' = L + lambda P with lambda > 0. "1.3 to 37 times" comes from small L (the large ratios have L/|P| = .010 to .018) and should not travel. The word does not rest on the division: |L'| exceeds |L| by .09 to .90 of |P| in the seven cells.
5. [limits claims 3, 4; supports the word] Cells. paths.log holds L for 36 cells (trios 1-6; losses k^2, k^(2/3), equal). My run: |L'|/|L| > 1.1 in 35; the only exception is the committed one (4, U1, k^2). The choice of cells does not carry the word. The ride is up to .90 of |P| in the eight and about 9 |P| with equal losses: these are first-order coefficients, not accuracy at any real strength.
6. [minor] "Its lines hold the marker's ride twice" is literal only for swirls much larger than the trio. There it checks out: on crowd.py's check D net L'/L = 2.069 (n=8) and 2.004 (n=32). For like-sized swirls the fixed line's forgetting is not simply that ride.
7. [minor] Too cautious: "single waves ... each is 1/n^3" and "six-wave nets ... (2) says nothing there". For ONE line at second order those cross terms vanish identically in any box (k.u_{+-k}=0 kills rho paired with the line's own wave; homogeneity kills the three-wave term). The many-waves form is needed for the trio statements, not for (2).
8. [minor] "Their approximation reads the lines at the marker" is the prior-art reader's interpretation ("her reading of 2.7 and 2.8"), stated as fact in the result.
9. [minor] The lines' "settled" rule covers the ride only; L is taken at n=8. I checked L: n 8 to 12 moves <= 1.54%, radius 5 to 6 <= 1.0%. onepath.py was committed with the lines, and the log two minutes later. That ride was unseen rests on the author's word; with L seen, ride is one integral.

(a) DERIVATION
(1) correct; trio at one time unchanged, so exact and P are unchanged. Correct.
(2) sign, size and the factor on average and answer correct: the path covariance Int Int e^{-n|a-b|} = 2[t/n - (1-e^{-nt})/n^2] with all signed waves, and the factor -1/2. Terms odd in rho vanish (mean u at k=0 is zero); rho's second-order part (rho.grad)u drops out by incompressibility; the response of rho to a force at k is along k.u_k = 0. Marker label time is immaterial here.
Inside the trio integral: the frame vertex as a direct source needs two-wave averages, 1/n^3 for a given trio; its self-energy on a leg is the ride; mixed Eulerian x frame self-energy cannot close with one-wave lines (momentum). Its exchange between legs does NOT vanish: it is not a pair-closure term and sits in L' (finding 1). So "lines(one path) = K + ride" is what one-wave pair lines written in that frame hold at this order, and L' = L - ride is right.
Two-wave averages: droppable for a given trio; at this order also in the box-averaged transfer into a wave (each trio's error is 1/n^3 of itself, so the sum's is too; one-time two-wave averages of w vanish exactly). Not droppable for any reading at a point, where n^3 of them add to order one. That last is by argument, not computed.
(b) OWN CHECKS
- Closed form above (hildibjorg_cells.py, part A).
- True marker path through Gaussian swirls, my code, no project code (hildibjorg_line.py): measured change of the one-wave average over -X/2: 6 waves .993+-.013; 122 waves .996+-.033; 32 waves .918+-.022 with one seed, 1.005+-.023 with another, 1.009+-.025 at a quarter of the strength (the first is an unexplained 3.7-sigma run). Kinematic field: it tests rho's term, not dynamics.
- Large slow swirls (hildibjorg_large.py): finding 6.
- Replay: six onepath runs (1 1 8; 2 1 8; 3 2 8; 4 1 8; 1 2 12; 3 1 8 at 960 steps) match the log to every printed digit; the reader's output is identical to onepath_read.log.txt.
(c) Lines followed: thresholds, "settled" rule and count as written; 7 larger, 1 smaller, hence "not small". See 4 and 5. The box average is what carries the word; it was declared.
(d) The advice is fair only as written with "box average, this order": a box-averaged pair equation on one marked path leaves a larger first-order remainder than fixed places. It says nothing about the printed use, lines read at the marker.

WHAT THE RESULT MAY CLAIM
1. "Seen from one marked particle each wave gets exp(i k.rho); a trio at one time is unchanged, so exact and P are unchanged and only the split into lines and remainder changes."
2. "In the box average, to second order, a one-wave average and answer each get an added -1/2<(k.rho)^2> times the bare decay. A given trio's three lines so hold an added 'ride'; the exact trio gets it back through an exchange between legs, inside L'."
3. "On paper, first order beyond pairs, given energies, no shear, box average: L' = L - ride exceeds 1.1 |L| in seven of eight loss-k^2 crowds and is .77 of it in one."
4. "On these numbers, a box-averaged pair equation on one marked path starts with a larger first-order remainder than at fixed places. A uniform ride given from outside drops out of each line; a ride made of the swirls does not. This points the same way as from-one-particle."
5. The "Not" list as written, plus: "nothing here computes or confirms what happens at the marker."
WHAT IT MAY NOT CLAIM: that the frame works near the marker (computed here); that the cancelling in a given trio is by two-wave averages; a factor "up to 37" as a measure of harm; that from-one-particle's loss is this term; anything about closures read at the marker, real strength, shear, walls, energies.

ONE SENTENCE SAFE TO PASS ON
"On paper only, at first order beyond pairs and averaged over the whole box, reading a trio along one marked particle's path puts the particle's own ride into each of the three lines and leaves a larger remainder than at fixed places in seven of eight test crowds; reading at the marker itself has not been computed."

NOT CHECKED: tools/verify_logs.py (programs run directly and compared); loss.py and paths.py's formulas for K, L, K' and D (used as committed, earlier judged); the published papers (only the prior-art note read); any reading at the marker; dynamics in my path draws; runs other than the six replayed. No closed file opened. Nothing written in the repository. One stray `cat` of mine, waiting on input, was stopped by process id; nothing else touched.
PROGRAMS (beside this file; run in a copy of the folder's *.py.txt and *.log.txt files): hildibjorg_cells.py, hildibjorg_line.py, hildibjorg_large.py, hildibjorg_last.py.
