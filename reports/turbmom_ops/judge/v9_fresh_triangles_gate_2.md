JUDGE REPORT  mode=GATE  item="v9 fresh triangles, plan, second version"  commit=3c22484d5896f97dc1e5312972eb06ca52bd67a2
VERDICT: PASS WITH CHANGES
Nets, lines and programs are fixed and reproduce, and the first gate's six changes are met, but the strongest outcome in section 4 ("goes with the loop") says more than lines 2 and 3 test.

Paths are under reports/turbmom_ops/push/v9-chances-in-motion/. No truth or closure was run on any new net.

(a) THE FIRST GATE'S CHANGES
1 (triangle 1): met. (0,2,3) replaces the S/hint face. By edge lengths, (|y|^2,|z|^2) = (13,14),(18,21),(20,25),(26,35),(25,26),(50,53) repeat no old triangle and no face of S.
2 (N): met by changing N. |what the other trios give y| + |same for z| at N over the larger of A, B is .30, .95, .47, .44, .61, .82 (my computation with apex.py's lead), so a sigma that merely followed the strength of the surroundings would read "small" in one net of six. Limit in finding 3.
3 (outcomes and rival's signs): met in the letter: feeding is committed with numbers and section 4 is conditional. See findings 1-3.
4 (not examined / not read): met. 5 (R, stirring, strong x): met. 6 (rows wait for 18): met.

FINDINGS (most serious first)
1. [decides] No scored outcome needs sigma to be positive anywhere, although the loop predicts positive at B. fresh_lines.md section 3: "Reported, no verdict: signs in A and B". Line 1's rows do not look at the loop's sign. All six D corners have a negative loop, and N is a zero. On a made-up log with every B sign opposite to the loop, fresh_read.py still printed FROM THE NET, "the loop's signs, not feeding's" and "small, as the loop says" (with "A and B resolved 12, loop right 6"). Section 4 would then say "the wrong share goes with the loop". A reading "in a net sigma is negative (y, the shorter wave in all six, loses), by an amount that is small where the loop is small" gives every scored outcome. Older nets had positive B signs as the loop says (carrier_result.md section 3), but the fresh test does not have to repeat them.
2. [decides] Line 2 counts resolved sigmas, not wrong shares (resolved is |sigma| >= .01; wrong share >= .06, carrier_lines.md section 3). Made-up D values of -.012 gave "the loop's signs, not feeding's". Section 4 turns that into a statement about "the wrong share".
3. [limits] Line 3 does not part the loop from feeding as section 1 commits it for prediction, a rule of signs. No size is committed for feeding, and on old nets the size does not follow it (first gate, finding 1: control 2A, load .04, sigma -.12; I did not recompute). So a small sigma at N counts against "size follows feeding" only. Line 2 is the one line that parts the two readings. Also, N nets' own exchange (Rnet) is lower than A's in five of six: N/A = .45, 1.02, .59, .50, .65, .80.
4. [limits] Section 4 has two bullets for one case: "Line 1 any other row: ... lines 2 and 3 are reported without a conclusion" and "Line 2 or 3 as feeding says: the loop isn't the leading cause here". With another row and D positive, one reader draws a conclusion and another does not. The "as feeding says" and "not examined ... line 1 stands alone" bullets can also both apply (one line each).
5. [limits] A net that dies without printing a line makes the reader print "not run" for the whole line (made-up log with 6 D missing: "line 2: not run; resolved 5, negative 5"). Section 2 takes over "Anything else: not counted, listed with its reason". Fork: reading A counts the net out and reads the line, reading B reads nothing.
6. [minor] Line 3 counts |sigma N| under a third as "small" whatever its e (a made-up .02 with e .1 counted). In triangle 3 the loop itself puts N at .21 of the larger, against the threshold of .33, so that net has little margin.
7. [minor] The reader silently ignores a log whose R was typed "0.5" instead of ".5" (all "not run").

(b) THE TWO READINGS
Computed as described: feeding in fresh.py is (y from the other three trios - z from the other three) / (2 |P| of the triangle), sigma predicted with the opposite sign; the loop share is apex.py's. On old counted resolved nets at R = .5 I get loop/feeding right 11/11 and 11/11 (control), 7/7 and 7/7 (hole), 2/6 and 5/6 (strong x), as the page says. Line 2 does part them: in all six D nets the loop says negative and feeding positive. Line 3 parts them only as in finding 3. Another reading that survives all three "as the loop says": finding 1. Section 4's "goes with the loop, not with uneven feeding" survives it only for negative signs and for small values, not as "the loop's signs". Its own rider (no proof of cause) is right.

(c) FIXED, AND THE PROGRAMS
- `fresh.py.txt corners 1..6`: identical to fresh_corners.log.txt. The corner filter matches carrier_lines.md section 1 without the coarser list; A, B, D, N are chosen as section 2 says; ties are broken deterministically. All 24 extreme nets build with 24 terms; closure grid 781 to 2869 points at step .04 (old control up to 3403), loss spread 3.5 to 12.8.
- A copy with NEW[0] = (0,0,3) and stand-in corners reproduced trio.log.txt's alone and A lines (control, R .5) except cpu time. The D route there was given the A corner and reproduced A.
- Reader: tried good, wrong-B, tiny-D, noisy-N, missing, no-answer, all-A-failed, "0.5" and all-zero logs. Apart from findings 5-7 it does what section 3 says; "fewer than 5" and "all but one" cannot give two verdicts in one line.
- No fresh.log.txt is committed; the second version's script, corners and reader are in the one commit.

(d) CHANGES (all are text in fresh_lines.md, to be made before any truth or closure on a new net; none needs another gate)
1. Limit "the wrong share goes with the loop" to what is scored (negative at D, small at N), say that the loop's positive sign is in no verdict, and say what is said if resolved B signs go against it.
2. Say that line 2 reads the sign of resolved sigma, which may be below a wrong share, and that the number of D nets with a wrong share is reported with it; do not call a D outcome about "the wrong share" without them.
3. Say that line 3 does not count against feeding as a rule of signs.
4. Say which bullet of section 4 governs when line 1 is another row, or one of lines 2 and 3 is not examined, and the other says feeding.
5. Say how a net that prints no line is treated.

WHAT THE RESULT MAY CLAIM (if all goes as expected): on these six hand-picked triangles, control setting, the triangle's R = .5: alone shares rightly and with an extreme corner it does not; at D corners the sign of sigma is the loop formula's and not minus feeding's; at N corners sigma is small although feeding there is uneven.
WHAT IT MAY NOT CLAIM: that the loop is the cause; that the loop's signs in general are confirmed (positive signs are unscored); anything on slow or strongly stirred waves, other R, typical corners or flows.
NOT CHECKED: no truth or closure on any new net (by instruction), so countability and run time are unknown; old-net count of 752 cpu s not re-added; carrier.md's formula and loop.py not re-derived (stated as judged earlier; I did not open that report); R = 1, 2 and alone nets not used in the feeding check; "none run before" checked by edge lengths against the nets I saw, not against every program in the repository. No closed files opened. Nothing written to the repository.
