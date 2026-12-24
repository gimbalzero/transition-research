JUDGE REPORT  mode=DERIVATION  item=reports/turbmom_ops/ideas/v2_equation_3.md  commit=323aac36e123
VERDICT: UNSOUND as a derivation ready to freeze or to solve. Usable as a labelled, unsolved candidate.
Reason: conservation, positivity, and the rule that streaks never feed the cross-flow motion all hold. But two people could code this page and differ by a factor 2 in the exchange, and by about 20% in the fading rate at a wall. One exact demand about streaks is also violated and not listed.

RULINGS
1. One defined equation: UNSOUND.
2. Conservation, positivity, closed averages: SOUND, with conditions.
3. Streaks passive: "u can't feed v, w" is SOUND for the block rule. "Streaks are passive: holds" is UNSOUND as a whole.
4. Transposed receiver excludes shear plus turning: UNSOUND as a general claim. SOUND for the exact shear operator placed in the exponent.
5. y^2 too strong as an admission test: SOUND. The size of the error: OPEN.
6. Ko = 2.070: arithmetic SOUND, free of data SOUND, conditional on finding 1. Choice of time: honestly told, not derived.
7. Further violated demands and points to settle first: yes (findings 1-4, 7-9).
8. Claims: see the end.

FINDINGS

1. [decides] Step 2, noise strength. The covariance of xi is never given.
 - The squared exchange gives 2 * int exp(-2sm) ds = 1/m. A memory exp(-mt) needs 2/m (derived; a simulated example gave 0.98 against 1.0 for m = 2).
 - So the page is classical only if <xi xi'> = 2 delta(t-t'). With the usual unit noise the exchange is half as strong and Ko = 3.29, not 2.07.
 - The previous ruling (its finding 3) already named the missing normalisation.

2. [decides] Step 4, time T. The three memories act on three different things: the swirl (right of C), the stirrer (on R), the result (between C^T and C). The page doesn't say where each goes.
 - Reading A: half on each side of H and of R. H is symmetric and non-negative.
 - Reading B: all on one side. H is not symmetric.
 - One pair of waves between walls, viscosity only in T: the two H differ by 20% in norm, and B is 28% asymmetric. The symmetric part of B has a negative eigenvalue (-1.3% of the largest).
 - In isotropic turbulence the readings agree, so Ko can't tell them apart.
 - H also stands inside T. That a solution exists and is unique isn't shown.

3. [decides, for "streaks are passive: holds"] When nothing varies along the flow, the equation for u is linear in u. Streaks can't change each other's fate. Here they do.
 - In M_a u = P(curl u x a), a stirring streak a_x turns another streak into cross-flow motion. That enters the streak's own fading rate, which the block rule keeps.
 - Made-up state (uu 4, vv 1, ww 2; T constant): 3.96 of the streak rate 5.32 comes from other streaks; exact is 0. Doubling uu raises the rate to 9.28. The cross-flow rate stays at 0.869.
 - The error grows with streak strength, so it is largest where near-wall streaks are strong. The plain memory has the same fault whenever its rate depends on uu.

4. [limits] The page says "1-D flows with smooth walls", but only plane walls are defined.
 - Waves (kx, kz) and the wall-normal vorticity split are plane. In pipe, annulus, rotating pipe and curved channel (39 rows by the SPEC list), viscosity itself couples the two blocks, and the page gives no form.
 - Conditions at a free surface (open channel, 6 rows) and for unbounded layers (free shear 5, sink flow 6) are also missing.
 - The page counts only 20 rows as not contained.

5. [limits] The passive test.
 - The exact statement needs no rotation about an axis across the flow and no streamline curvature. "Exact for any shear" is right; the page omits these two exceptions.
 - The script never tests the block rule. It tests one triad, without walls, with T constant. Its 0.0007 is sampling noise.
 - My check with the block rule, three wall-parallel directions, three random triads each: feed below 1e-15; without it, up to 0.10.
 - For the full averaged equation between plane walls the feed is zero by structure: V, the blocked H and hence A are block-diagonal for these waves, and the cross-flow rate contains neither uu nor uv. The block rule also keeps H non-negative in reading A.
 - The shear failure (0.90) is real: the transpose of "v feeds u" is "u feeds v".

6. [limits] The impossibility claim (item 4).
 - What is shown: with A = exp(s(L - H)) and shear in L, streaks feed v, w.
 - The Coriolis part alone meets both demands (streaks passive at zero rotation, spin slows a round state). A third demand is what rules it out: equal answers in the lab and the rotating frame. The page only hints at this.
 - Even then, a memory that depends on shear and rotation through a frame-independent number is not excluded. For waves that don't vary along the flow, the squared drift of L is 2W(2W - S)kz^2/k^2 (W rotation, S shear). It is zero without rotation and nonzero for spin alone. This is a counterexample to the general wording for those waves, not a proposal.

7. [limits] Exact demands not listed as violated:
 - weak exchange under shear: to second order the exact memory contains the mean shear; (j) removes it. The page lists only spin;
 - helicity without walls and enstrophy of plane motion: conserved only if A commutes with the curl. Named in the last ruling, missing here;
 - finding 3.

8. [limits] y^2.
 - Exact: the source of wall-normal vorticity goes as y^2, so its second derivative vanishes at the wall. A source ~ y changes the next coefficient.
 - Because V is in the exponent, A returns no-slip solenoidal fields. So u ~ y, v ~ y^2 and -uv ~ y^3 survive, which is what requirement R7 asks.
 - The violated demand therefore doesn't disqualify the form for smooth walls. The same holds for the spin demand in flows without rotation; in rotating channels it is an error of principle whose size is unmeasured.
 - "Only a higher coefficient" is a statement about the expansion at the wall. It doesn't show that the error is small: the leading coefficients follow from the whole solution.

9. [limits] Before a channel solution would mean something:
 - findings 1 and 2 fixed in the text, finding 3 faced;
 - R = 0 is always a solution, so the starting state and the test for a second steady state must be stated;
 - the rate misses its own 2% demand (7.6%, and 6% more from 160 to 320 modes for that swirl);
 - earlier conserving forms had wall memories several times too short. Nothing on paper shows this one doesn't.

10. [limits] Ko.
 - Own flux from the textbook transfer: 0.19036 (script 0.19039, hard-coded). Own rate from vectors, without the closed formula: Ko = 2.0707 on two grids.
 - No number from data enters. But it follows the choices: area instead of length gives 3.29; the time rule gives 2.07 to 5.08; the last form gave 1.34.
 - Joint memory is consistent with choice (c), and the page trail admits that the measured value was known and that 2.07 is the closest of the three. Under goal.md it is "chosen", not "derived": the condition wasn't committed before its value was known.

11. [minor] Eleven choices are listed. The goal asks for assumptions in words, which is met, but "one idea" is not. Not listed: the stirrer is independent of the swirl it stirs, and the noise strength.

12. [minor] "Two independent formulas" for Ko share one flux number.

MAY BE CLAIMED
 - An unsolved candidate for plane smooth walls, with no number from data and eleven or more stated choices.
 - For any such memory the exchange conserves energy and the averages stay non-negative (Stratonovich noise, shared by the triad, conjugate waves treated alike, infinitely many copies, convergent integrals).
 - With the block rule, streaks never feed the cross-flow motion.
 - Ko = 2.070 without walls, if the noise has covariance 2 delta; not blind.
MAY NOT BE CLAIMED
 - "One completely defined equation"; "streaks are passive" without qualification; "can't have both" as a theorem.
 - Ko as a prediction or a derived constant.
 - Coverage of pipe, annulus, curved or free-surface flows; anything about friction, slope constant or rotation; first-principles; success over version 1.

RAN: verify_logs on the three scripts (all OK); own ko.py, noise.py, streak.py, place.py, bin.py (same directory as this report).
NOT CHECKED: H with its real, self-consistent time between walls; the self-feeding of streaks between walls; helicity and enstrophy numerically; literature; any flow. Demands "written first" can't be verified, since page, script and log share a commit.
