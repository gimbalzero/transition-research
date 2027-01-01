JUDGE REPORT (Liutgund)  mode=DERIVATION  item=push/one-pace (Ada-0101-20)  commit=47617505 (lines 8e5bd544)
VERDICT: SOUND WITH LIMITS for the exchange formula, the record and the split. The page's conclusion ("the ruler is weak, no word may rest on it", ledger "no decision") is NOT upheld.
One sentence: X(k) is right and reproduces by a second route, but the page gives a wrong reason for the weak ruler, a B error bar that is rounding noise and a wrong chance level for the angles, and it misses that the same numbers already contradict the claim as a statement about every wave in this box.

My programs: j1 to j5.py in /tmp/claude-0/s/755704392552/scratchpad/judge_onepace/. Own route: each wave followed along its own ride from phase to phase, phases kept apart, linear motion taken out with the exact propagator, second and fourth order. The author's three outputs also replay bit for bit.

FINDINGS

1. [decides] The claim as Ermengild wrote it ("the two arrows point exactly against each other in every wave") is already contradicted here, in two independent ways. The page says only "the numbers".
 a. By hand, no derivative: waves (0,ky,0) have v = 0, so shear and pressure give them nothing, and the balance is X = 2 nu k^2 R exactly (record: ratio 1.000000). With g P - l R and l not negative they would have to be even, uu = ww. Measured uu/ww:
    ky = .5: 12.5 (.0694 +- .0018 against .0056 +- .0003); ky = 1: 4.0; 1.5: 2.0; 2: 1.4.
    All that lean comes from the exchange. This goes straight against "all lean comes from shear" (lines.md).
 b. Waves with kx and kz both not 0 (Ermengild asked for waves with kx not 0). Arrow-weighted:
    | k^2 | median angle off | within 20 deg | more than 20 deg off by 4 errors | left over, signed, over X_uv |
    | up to 2 | 34 | .06 | .87 | -.72 |
    | 2 to 5 | 16 | .72 | .19 | -.10 |
    | 5 to 10 | 16 | .58 | .20 | -.01 |
    Example (1/3,-.5,1): 34 +- 1 degrees. Same to .02 for three derivative schemes, except the small g < 0 share (.003 to .004).
 Ermengild expected "only roughly true" and worst at the largest sizes; that is what is seen. So the exact form is refuted in this box; a rough form at smaller waves is not.

2. [decides] The angle table mixes in waves that cannot be off the line. For kz = 0 mirror symmetry leaves the arrow one component, so the angle is 0 or 180 by symmetry (largest sine found 1e-4). They hold .38 of the energy and .23 of the arrow length for k^2 up to 10 (.49 and .28 up to 2). Their chance of "within 20 degrees" is .5, not .11; for the mixed shells chance is about .22, .19, .17.
 Without them (kx = 0, kz not 0 kept): within 20 degrees .10 +- .01, .68 +- .02, .57 +- .01; not against at all .01, .05, .05.
 So in the largest shell the page's .21 is no excess: its free waves are at .10, chance .11. They are nearly all on the "against" side, but mostly more than 20 degrees off (the big ones I printed: 24 to 43). "Much less" understates it.

3. [decides] B +- .012 is not a draw error. On (0,ky,0) g is zero exactly, and the author's code gives them +-1e-19, so the sign is rounding. They carry .08 of the energy. In the 8 groups B runs from .078 to .160, and the full record's .078 is about the smallest value. It also makes the kx = 0 line "0.000 +- .055".
 Without those waves B = .085 (groups .084 to .104), by my route .086. It stays between the lines (.05, .33), so the reading by the lines stands. Nearly all of B is waves with kz = 0 and kx not 0; where kx and kz are both not 0 it is .004.

4. [decides] "Most of X_uv comes with the even part itself" is false. Even part: sum of sizes .37 of |X_uv|, signed -.042 in a total of +.216. The arrow alone has 1.09.
 The real reason A is weak: R's arrow points mostly along uv, so the direction across it hardly shows there. A unit arrow has mean |uv| .44 along R and .14 across (.21, .10, .05 by shell). A is blind to what lies across.

5. [limits] How weak the ruler is:
 - Against "exactly true" A is strong: a true claim gives 0, the noise floor is .01, the flow gives .21.
 - Against "no relation at all" it is weak. Every wave turned by itself gives .27 +- .02. Neighbours along ky are one ride, though, so whole rides must be turned together: .29 +- .12. Then .21 is not distinguishable from chance. By shell .44 +- .24, .21 +- .08, .09 +- .02 against .39, .09, .05: only the last stands out, by about two spreads.
 - Every arrow square across R would give about .8 to .95, so .33 was reachable; random directions would have been read "the numbers".
 - B is not weak in that sense: random turning gives .44 +- .12 (rides together) against .08 to .10. The page shows no chance level for B and says "no word may rest on it" of the whole.

6. [limits] How chance should be counted. Shells hold 11, 21 and 36 separate rides, effectively 4.0, 6.4 and 15.5 by arrow length. Rides turned as wholes, page's measure: .21 in the largest shell has p = .23 (nothing shown); .67 and .62 in the others have p below .001.
 And "random" is a soft rival. In a settled flow the exchange must on the whole remove the lean that shear makes: summed over k^2 up to 10, R-lean times (shear and pressure) +.061, viscosity -.010, exchange -.051. Being against the lean on average is what the balance asks, not evidence for the claim. What could count for it is only how close to straight the arrows are.

7. [limits] Weights and steps. Share within 20 degrees by arrow length / energy / count: .21/.29/.33, .67/.48/.28, .62/.50/.37. So "most of the exchange" holds for arrow length only. Cut at 10 degrees: .18, .24, .33; at 30: .56, .82, .82. Draw errors from 8 groups: +- .008, .012, .010. Derivative scheme: under .01; between the author's grid step and my ride route .58 against .62 in the last shell. The page gives no errors for this table.

8. [limits] Is the test fair to the claim? Inversion and mirror symmetry leave three real numbers a wave. Two are fitted wave by wave, so the claim forbids ONE number a wave (the part across), plus signs. For kz = 0 (.38 of the energy) it forbids only signs.
 The sign of l was left out. "Against each other" and "loses" need l not negative; the split takes either sign and A counts l < 0 as agreement. Waves with l < 0 hold .27 of the energy (.15 beyond 4 errors); with kx and kz not 0, .13. Ermengild excuses waves with little lean; I didn't separate them, but (0,.5,0) leans strongly (.85 of its energy).
 lines.md also replaced the measure Ermengild named (the angle, wave by wave, with its error stated beforehand) by a uv share. Her second measure, the signed part off the line, is reported.

9. [limits] The idea had a record the page doesn't name. lines.md says "never tested"; ledger T0954 (30 December, judged, CLOSED, sources include Ermengild's page) has "what is handed on has no lean, and a swirl loses everything at one rate" failing at low speed (1.34 to 1.73 where 1 is asked). By its ledger line that was a relation for one streak wave, so "never tested wave by wave" would be right.

10. [holds] X(k). dR/dt along the ride = L R + R L^T + X and dky/dt = -S kx give the stated formula; signs, pressure term (+2 k kx/k^2) and viscosity match the flow program. X includes the exchange's own pressure.
 "R depends on k only" is not exact in a moving net: the set of waves differs from phase to phase, and only repetition after one shear period is given. Following each wave avoids the assumption and gives the same A (.212 against .217). Where the same k occurs at two phases, R differs by 1.0 to 1.3% rms, close to noise.
 Settled: the balance closes (finding 11). The window and storage wave by wave are not in the record.

11. [holds] Energy. Feed .5471, loss .4776, difference .0695 +- .0020. Waves leaving the net's edge carry .0699 by my count. That is the whole difference within error; the page may say so. They leave at k^2 of 17 to 20, so the bookkeeping of X up to 10 is untouched. What the cut at 20 does to the true exchange of waves below 10 is not known from one net.

12. [minor] All waves with kx = 5/3 are dropped silently: ten phases give them a ky spacing of .25, the code looks for .05. 178 of 4890 waves, 2.4% of the energy. My route keeps them; A hardly moves. Not stated.
13. [minor] A for kx = 0 and kx not 0 (.291, .200) was promised in lines.md and is in the output, but not on the page. Also missing: left over as a share of the whole arrow, .31.
14. [minor] Freeze order is right in git (lines 21:32:42, numbers 21:35:47). The control and angles are honestly marked as later. That nothing was summed before the lines can't be checked.

CHOICES. Owned: real parts, mirror average, square sum, shells, phase weights. By inversion symmetry the real part is no choice. Not owned: l by projection along R; uv as the yardstick; l < 0 allowed; kz = 0 and (0,ky,0) kept in; arrow-length weight and 20 degrees; lines at .10/.33/.05; groups over draws only. No fitted number found. Nothing suggests a choice made for a wanted result: the stake was lost and said so.

WHAT MAY BE SAID
- "In this settled box the exchange of each wave follows from one-time averages; a second route gives the same. Feed, viscous loss and waves leaving the edge balance within .002."
- "By the lines: the numbers (A .217, B between .08 and .10)."
- "In this box, at this viscosity and net, the claim is false as a statement about every wave. Waves (0,ky,0) get no lean from shear and lean strongly (uu/ww 12.5 at ky = .5). In the largest waves varying along and across the stream the exchange is typically 34 degrees off, far beyond draw error." With: "read after the lines, from the angle Ermengild had named beforehand."
- "For k^2 from 2 to 10, over half of the exchange, by arrow length, lies within 20 degrees of straight against the lean; chance .11 where the angle is free. Where kx and kz are both not 0, half is more than about 16 degrees off."
- "A can't tell the flow from random directions when whole rides are turned together."

WHAT MAY NOT BE SAID
- "No decision", "the test couldn't have told", "no word may rest on it", of the claim as written.
- "Most of X_uv comes with the even part"; B "+- .012"; chance .11 for shells that include kz = 0.
- That .21 in the largest shell is above chance; that pointing against the lean on average supports the claim.
- That the claim holds at small waves, or within a tenth; that it is dead for waves much smaller than those that carry the stress, other viscosities, larger nets or boxes, or flows with walls.
- "All lean comes from shear"; "never tested" without T0954.
- That A .222 in pairs confirms anything about the true flow.

NOT CHECKED: net or viscosity dependence; the run itself, its start, window and time step; storage by wave; angles and random control for the pairs' state (I only replayed its output); the waves (0,0,n), left out by the lines; the proof behind T0954 (ledger line only); Ermengild's claim 2 and programs/streak.py.
No file in the checkout was changed. One command's output was too long and the system saved a copy of it outside my folder; I didn't open that copy.

Ledger: change Ada-0101-20. outcome: failed as a statement about every wave, in this box (k^2 up to 10, viscosity .04, net 20); open in a rough form for smaller waves. cause: claim contradicted. why: shown, judged (Liutgund): (0,ky,0) waves get no lean from shear, yet uu/ww = 12.5, 4.0, 2.0, 1.4 at ky = .5 to 2; oblique waves up to k^2 = 2 have the exchange a median 34 degrees off, .87 of it more than 20 off by 4 errors. happened: A .217 (rides turned at random .29 +- .12), B .085 without waves whose g is zero by identity; off-angle about 16 degrees for k^2 from 2 to 10. taught: take out waves whose angle symmetry fixes, and count rides, not waves, before naming a chance level. open: whether the misfit goes on shrinking at smaller waves, lower viscosity, larger net; why the largest waves differ. Related: T0954. Judged: yes, with limits.
