# Trio or net: the result (Oddny, 30 December 2026)
**JUDGED: UPHELD WITH LIMITS** (Alvhild, [report](../../judge/v9_trio_or_net_audit.md)); corrected as asked, section 6. Plan: [carrier_lines.md](carrier_lines.md). Numbers: [trio.log.txt](trio.log.txt) (126 nets), [trio_rung11.log.txt](trio_rung11.log.txt) (7), read by [trio_read.py.txt](trio_read.py.txt), output [trio_read.log.txt](trio_read.log.txt). 3.50 core hours for the plan and .46 for the amendment are what the logs show; eight nets without a closure answer (all triangle 4, *hole* and *strong x*) print no time. At about five minutes each that is some .7 hours more, so about 4.6 of the 5 were used.

**In short.** *The plan gives no verdict:* "not examined" in both settings, also with one more rung. The exact answer doesn't settle on enough nets. On the nets that counted no triangle alone had a wrong share. With the slow wave unstirred the share is wrong in net A in all four counted triangles (rung 11 used), in B in one of the four. With it stirred no counted net has a wrong share at R = .5, one of them only just (.059 against .06). The control, which the plan allowed no verdict, is the only setting where everything settled.

## 1. By the lines
| R = .5 | triangles counted (5 needed) | row |
|---|---|---|
| hole | 1, 2, 3 | **not examined** |
| strong x | 1, 5 | **not examined** |

The sign line isn't read. At R = 1: hole 2 and 3, strong none; at R = 2 none in either.
**With rung 11** *(section 9 of the lines; written after the numbers; pending a judge):* hole 1, 2, 3, 6; strong 1, 2, 5, 6. **Still not examined, both.** In hole triangle 5 misses by a hair: net B moves by 3.01% against 3%. The limit stays.
So my expectation there (*hole* would read "from the net") wasn't met.

## 2. What the counted nets show, without a verdict (R = .5, *with rung 11:* triangle 6 in hole, 2 and 6 in strong x)
| | alone | A | B |
|---|---|---|---|
| hole, 1 2 3 6 | .004, .002, .001, .015 | -.179, -.184, -.339, -.312 | +.113, -.002, +.009, +.048 |
| strong x, 1 2 5 6 | .008, .012, .007, .023 | -.038, +.022, +.002, +.059 | +.024, +.019, +.034, +.037 |

- *Hole:* the pattern of row 3 in all four; the six resolved signs in the net are the formula's.
- *Strong x:* no wrong share in any counted net. Triangle 6 in A, .0587 with e .0092, is just under the line. The sign line was not read. Of the five resolved shares four have the sign opposite to the formula, all under .06. At R = 1 and 2 the shares in A turn negative and grow; the formula says positive. Only one of those counts and is wrong: triangle 5 at R = 1, -.080, against the formula.
- *Alone,* all settings and R, counted: at most .016 in the four small triangles, .030 in the two large. This is filtered by settling: alone nets that don't count reach .104 and .135 at R = 2 (triangles 5 and 6, *hole*; not resolved).
- *The slow wave's own transfer* is .79 to 1.01 of the exact one over all 79 counted nets.

## 3. Ada's control (R = .5; no verdict allowed, because stirring, loss and the net's R all change at once)
All 18 nets count. Alone .004 or less in all six; A -.09 to -.24, wrong in all six; B wrong in triangles 1 and 5 (+.063, +.276), small in the rest. Eleven of eleven resolved signs are the formula's. All six triangles share one sign pattern, so these aren't eleven independent tests. Its shares are .48 to .66 of the hole's in A (five nets) and .33 to .56 in B (two nets), triangles 5 and 6 *with rung 11*. **That is below the formula's own ratio in all seven:** right in sign, too large in size, in A as well.
So with a large wave that is stirred and lossy, the share is still wrong in A. It roughly halves; it doesn't go away.

## 4. What may be said (the judge's wording)
1. By the plan as it stood, *hole* and *strong x* at R = .5 are not examined.
2. With rung 11, added after the R = .5 numbers, they are still not examined.
3. On every net that counted, no triangle alone had a wrong share. Several alone nets that did not count, at R = 1 and 2, gave larger unresolved values.
4. In the control (no verdict allowed; three things differ from *hole*) the wrong share appeared only in the net, in A in all six and in B in two; the 11 resolved signs are the formula's; its size is below the formula's ratio in all seven nets that can be compared. A reason for a new test, not a result: [fresh_lines.md](fresh_lines.md).
5. In *strong x* at R = .5 the sign line was not read. Of five resolved shares on counted triangles (rung 11 used), four had the sign opposite to the formula; all were under .06.

**Not:** a verdict between trio and net; that the loop is the cause, or that its signs fail with an energetic slow wave; that A's size agrees with the formula; that carrying is harmless; anything about slow waves or R beyond .5 from the control, about other triangles, typical corners or flows.

## 5. What went wrong
The plan asked for five of six triangles without a look at whether the exact side settles in these settings; I relied on the hint net, where it had settled. That cost the verdict. A trial of the exact side alone, on nets outside the plan, would have shown it.
Not run: random paths.

## 6. What the judge changed
*Withdrawn:* "the loop's signs fail" and "the formula doesn't give the signs" for *strong x*, a line that was never read; "wrong in B's size" (A too). *Added:* the nets filtered out alone, triangle 5 at R = 1, the near miss of .059, the marks for rung 11, the eight nets without a closure answer, the hours. *The amendment* is accepted as a declared check beside the plan's rows, never in their place. The judge's own closure solver agrees to about 1e-6 on six nets; random paths agree within two standard errors on four. rho and chi are in trio_read.log.txt: over counted nets rho .48 to 1.06, chi up to .34.
