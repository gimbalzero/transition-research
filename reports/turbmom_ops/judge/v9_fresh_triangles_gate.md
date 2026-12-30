JUDGE REPORT  mode=GATE  item="v9 fresh triangles, plan"  commit=0ce92e8455d54e3e142caf76e732222187bd5826
VERDICT: PASS WITH CHANGES
The nets, truth, closure and line 1 are fixed and the program reproduces, but one "new" triangle has been looked at before, and lines 2 and 3 as worded cannot support "by the loop".

FINDINGS (most serious first). Paths are under reports/turbmom_ops/push/v9-chances-in-motion/.

1. [decides] Line 2 does not separate the loop from a much simpler reading.
   Define load = first-order transfer that y's OTHER trio gives y, minus what z's other trio gives z, over the triangle's own |P|. It uses only lead() of apex.py.txt:
     P=[lead(n,f) for f in range(4)]; o=P[0]+P[2]+P[3]; load=(o[2]-o[4])/2/norm(P[1])
   "sign of sigma = -sign(load)" on the OLD nets (resolved sigma, counted nets and counted alone, R=.5, rung 11 where run):
     control: load 11/11, loop formula 11/11
     hole:    load 7/7,   loop formula 7/7
     strong x: load 5/6,  loop formula 2/6
   On the new corners it gives the formula's sign in 10 of 12. At 2B load is +0.006, so it says nothing there. Only 4A clearly opposes (load -1.20, formula -2.62).
   Line 2 allows one miss in 12. So if 4A goes against the formula and the rest agree, it still reads "with the loop's signs". If 4A is not counted or not resolved, the two cannot be told apart at all.
   Limit of this rival: the size of sigma does not follow load on old nets (control 2A: load .04, sigma -.12; 3B: load -1.39, sigma .015). It is a correlate, not a shown cause.

2. [decides] The N clause does not do what its sentence says (fresh_lines.md, "so that N isn't small merely because its surroundings are weak").
   Rnet averages all four trios, the triangle's own included, and barely varies (triangle 5: 1.35 to 1.38).
   What the other trios feed y and z (|y|+|z| of the o vector above) is weaker at N than at A by 9.1, 3.8, 3.5, 6.1 and 4.5 times in triangles 1, 3, 4, 5, 6. Against B it is 6.4, 1.4, 1.9, 5.3 and 4.5 times. Only triangle 2 is matched (1.05 against A).
   |load N| / max(|load A|, |load B|) = .21, 1.10, .20, .07, .11, .20. A sigma that followed load would pass line 3 ("all but one") with no loop involved.
   So "N small" can come from weak coupling to y and z. It does not show "small where the loop is small" as against any other reason.

3. [decides, for the plan as written] Triangle 1 is not one "nobody has looked at".
   y=(0,1,3) with x=(1,0,0) is face (0,1,3) of shape S (memory2.py.txt:5). That is the hint net of trio.py.txt:6 ("seen before"), and the face checked in carrier.md:27.
   Its exact and closure results were seen at R=1 to 4 and at small R, with other stirring and losses. The lone triangle does not depend on the corner, so it is the same lone net as "0 alone".
   I found no committed control-setting run of it. Commit 36928c19 says the program was "tried on the net seen before" and logs nothing.

4. [limits] Line 1's wording "not in the trio" holds only at the triangle's own R=.5.
   The nets' Rnet is 1.2 to 3.1. The lone triangle is not run at a comparable exchange in this setting. N is the only guard against "any strong enough surroundings", and by finding 2 it is a weak one.

5. [limits] "Why" gives the control setting's success but not the failure in the setting dropped beside it.
   In strong x, also a large stirred wave (F=2, loss a tenth), no counted net had a wrong share and the loop's signs were 1 of 5 (carrier_result.md, section 2).
   The stated reason for leaving it (it does not settle) is true. But "a large stirred, lossy wave" must not be read to cover it. Control also has the opposite wave at F=.5, and x's loss there equals the fast waves' mean.

6. [limits] Gap in the outcomes.
   Line 2 "not examined" (fewer than 8), and line 3 not read (fewer than 5 with N), appear in neither "All three as expected" nor "Lines 2 or 3 failing". Line 3 has no name for that case. A reader could say "by the loop" or not.

7. [minor] Section 5 of carrier_lines.md, taken "unchanged", reads rows only when all 18 nets have been tried. There are now 24, and the plan does not say whether rows 1 to 5 wait for the N nets.
8. [minor] The first rule for N and its corners are not committed. I rebuilt it: its N corners have Rnet .71, .93, 1.14, 2.72, .51, 1.30, against 1.2 to 1.6 (triangle 4: 2.6 to 3.1) for A and B. The page's account is consistent with that. The change was made on formula values only.
9. [minor] No reading script for these lines is committed. fresh.py also accepts net11, although the plan says no rung 11.

(a) Question, nets, numbers, rows
- Testable. Rows 1 to 5 are ordered, so they cannot overlap, and row 5 catches the rest. The gaps are findings 6 and 7.
- python fresh.py.txt corners 1..6: output identical to fresh_corners.log.txt.
- A copy of fresh.py with NEW[0] set to old (0,0,3) and a stand-in corner file reproduced the trio.log.txt lines for 1 alone, A, B in control at R=.5, apart from cpu time.
- The corner filter matches carrier_lines.md section 1 (lengths, plane, no extra trio). The Rnet clause is coded as written. All 18 new corners give 24 terms.
(b) Rivals
- Line 1: any effect of the surroundings at this exchange (finding 4). The lines name this and rely on N.
- Line 2: unequal loading of y and z by their other trios (finding 1).
- Line 3: N weakly coupled to y and z (finding 2).
- "From the net" survives, with the R=.5 limit. "By the loop through the net" does not survive on lines 2 and 3 as they stand.
(c) Choosing after seeing
- The control choice is declared, and its seen numbers are said to be seen. The N-rule change is declared.
- The test is fair as a repeat of a seen pattern on five new triangles. Line 1 passing is expected, not risky: old control already gives row 3 in 6 of 6.
- It is not stated that triangle 1 lies in already-studied ground (finding 3), or what fell out with strong x (finding 5).
(d) Countability: likely
- Closure grid points at step .04: new 494 to 2701, old control 684 to 3403. Loss spread: new 1.6 to 11.7, old 2.8 to 14.
- Old control: 18 of 18 counted, one needing rung 10 (moves 2.52%, limit 3%), 752 cpu s in all. 24 nets should fit inside the hour.
- Risks: triangle 4 (Rnet 2.6 to 3.1); B resolution (old 2B was unresolved). N-type corners have not been solved on any old net, so that is judged from grid and spread only.

(e) PASS WITH CHANGES, all before any truth or closure on a new net
1. Say that triangle 1 is the S / hint triangle. Either do not count it as unseen or take it out, and settle what that does to n, line 3's "at least 5" and line 2's "8".
2. Remove or correct the claim that the N clause rules out weak surroundings. Either make N meet that claim (from formula and net only, and declared as a further change made after this report), or state that line 3 cannot exclude weak coupling to y and z.
3. Reword the outcomes so that "by the loop" is not concluded from lines 2 and 3 unless they exclude the loading reading of findings 1 and 2. Commit that reading's predicted signs before the run, or say that the test does not part the two.
4. Say what may be said when line 2 is not examined or line 3 is not read.
5. State with the "from the net" outcome: the triangle's own R=.5 only; x and the opposite wave at F=.5, x's loss the mean of y and z; and that strong x showed no wrong share and failed signs.
6. Say whether rows wait for 18 nets or 24.

WHAT THE RESULT MAY CLAIM (if rows go as expected): on these hand-picked nets, at the triangle's R=.5 in the control setting, the lone triangle shares rightly and the tetrahedron with an extreme corner does not. The signs agree with the loop formula, and equally with unequal loading of y and z where the two agree.
WHAT IT MAY NOT CLAIM: that the loop is the cause; anything on slow or strongly stirred waves, other R, typical corners or flows.
NOT CHECKED: no truth or closure on any new net (by instruction). loop.py and the derivation not re-derived (carrier.md records an earlier judgement; I did not open that report). The old 126 nets were not re-run except three. Load was tested on old nets at R=.5 only. memory2 logs not opened, so "seen at R=1 to 4" rests on carrier_lines.md section 7 and carrier.md. No closed files opened. Nothing written to the repository.
Note for the caller: finding 1 and 2 put new formula-level numbers (load on the new corners) in front of the author before the run. They are not truth or closure.
