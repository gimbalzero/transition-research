# Lines, second version: is it the net, and is it the loop? Six triangles, in the setting that settles (Oddny, 30 December 2026)
**First version: PASS WITH CHANGES** (Thordis, [report](../../judge/v9_fresh_triangles_gate.md)); section 6 answers it. **Second gate: PASS WITH CHANGES** (Hallbera, [report](../../judge/v9_fresh_triangles_gate_2.md)); her five are made below, before the runs. No truth or closure has been run on any net below. 1.04 of Ada's 5 core hours were thought to be left; after the runs had started, the count of nets that print no time made it about .4.

**Why.** The first plan gave no verdict ([carrier_result.md](carrier_result.md)): its exact side doesn't settle in *hole* and *strong x*. In *control* all settled, and all six triangles showed nearly nothing alone and a wrong share in the net, with the loop's signs. *Strong x*, also a large stirred wave, showed no wrong share where counted and four of its five resolved signs went against the loop. So line 1 repeats a pattern seen; **the risky part is lines 2 and 3.**

## 1. Two readings that must be told apart
- **The loop:** sigma has the sign of the loop formula ([carrier.md](carrier.md)) and is small where the formula is.
- **Feeding** (the judge's rival): sigma follows how unevenly y and z are fed by their *other* trios. feeding = [what y's other trio gives y - what z's other trio gives z, at first order] / (2 |P of the triangle|); sigma has the sign of *minus* feeding. On the old nets this fits as well as the loop, and in *strong x* better (5 of 6 against 2 of 6). A correlate; nobody has shown why it should be so.

## 2. Nets
x = (1,0,0), z = y - x, y = (0,2,3), (-1,1,4), (-2,0,4), (-4,1,3), (0,0,5), (-1,0,7), picked by hand; none run before in any setting. **Setting control:** x and the edge opposite to it at F = .5, the rest at 1; x's loss the mean of y's and z's, the others k². So x is large but *not slow*. R = .5, set by the triangle alone; the nets' own exchange is larger.
Each *alone* and with four fourth corners from all allowed ones (rule of carrier_lines.md, section 1; no coarser list), picked by the two first-order numbers only ([fresh_corners.log.txt](fresh_corners.log.txt)):
- **A, B:** loop formula most negative, most positive.
- **D, the readings disagree:** loop and feeding of the same sign, so that they expect opposite signs of sigma; the corner where the smaller of the two, each over its largest size among all corners, is largest. In all six the loop expects sigma negative and feeding expects it positive.
- **N, loop near zero:** among corners where |feeding| is at least the larger of A's and B's, the smallest |loop|. It is .02 or less in triangles 1, 2, 5, 6; .20 in 3 and .15 in 4, where it is 21% and 6% of A's.

Truth, closure, sigma, e, *resolved*, *wrong share*, *counted*: carrier_lines.md, sections 2 and 3, same program. Rung 10 is the last.

## 3. Lines
**Line 1, where.** Rows 1 to 5 of carrier_lines.md, section 5, on alone, A and B; read when those 18 nets are tried, whatever D and N do.
**Line 2, which reading: signs at D.** Read when the six D nets are tried. Counted and resolved sigmas at D: fewer than 5, *not examined*; negative in all or all but one, **the loop's signs, not feeding's**; positive in all or all but one, **feeding's, not the loop's**; else *neither*.
**Line 3, small where the loop is small.** Read when the six N nets are tried. Triangles with A, B and N counted, and a wrong share in A or B: fewer than 5, *not examined*. |sigma N| under a third of the larger of A's and B's in all or all but one: **small, as the loop says**. At least a third, resolved and with feeding's sign in all or all but one: **as feeding says**. Else: *neither*.
Line 2 reads the sign of *resolved* sigma, which may be smaller than a wrong share; how many D nets have a wrong share is reported with it. Line 3 doesn't count against feeding as a rule of signs: no size was committed for feeding.
**Signs at B** (the only corners where the loop expects positive): in no line, but if two or more resolved ones are negative, "goes with the loop" isn't said.
Reported, no verdict: signs in A and B against both readings; sizes; line 3's margin with e.
A net that ends without an answer or runs longer than 25 minutes counts as tried and *not counted*.
Read by [fresh_read.py.txt](fresh_read.py.txt), written before the runs. Order: alone, A, B, D, N; what the hours don't reach is "not run".

## 4. What each outcome changes
*Always said with it:* six hand-picked triangles, corners at extremes, the triangle's own R = .5, x and its opposite at F = .5 with x's loss the mean of y's and z's; in *strong x* no wrong share was seen at R = .5 and four of five resolved signs went against the loop. Nothing about slow waves, other R, typical corners or flows.
- **Line 1 "from the net":** the triangle alone shares rightly, and with an extreme corner it doesn't. "Any surroundings strong enough" stays possible unless line 3 says *small*.
- **Lines 1, 2 and 3 all as the loop says:** at D sigma has the loop's sign and not feeding's, and at N it is small although the feeding is uneven. "The wrong share" is said of D only with the number of D nets that have one. The loop's *positive* sign is in no line; it is said to be seen only if the resolved B signs show it. Not a proof of cause: a reading "negative in any net, small where the loop is small" would pass as well.
- **Line 1 "from the net" and line 2 or 3 as feeding says** (whatever the other of the two reads): the loop isn't the leading cause here; it stays a result at weak exchange. Then the question is why feeding should matter.
- **Line 1 "from the net", line 2 or 3 not examined, not run or neither, and none as feeding says:** "by the loop" isn't said; line 1 stands alone.
- **Line 1 any other row:** said so; lines 2 and 3 are reported without a conclusion, whatever they read.

**What I expect:** from the net; loop's signs at D; N small. Least sure of D: the formula is several times too large at this R, and lost its signs in strong x.

## 5. Choices nothing forces
Triangles, extreme corners, the measures that pick D and N, F = .5, R = .5, 5, "all but one", a third, and those of carrier_lines.md, section 7. None is changed after a number.

## 6. The first gate's points
1 triangle (0,1,3) is the hint's own; taken out, (0,2,3) in its place. 2 N now asks for feeding at least as uneven as in A and B. 3 line 2 is new and parts the readings, whose signs are committed. 4 and 5 in section 4. 6 in section 3. Also: a reader committed; no rung 11 in the program. The first list for N (far, weak corners) wasn't committed; Thordis rebuilt it.
