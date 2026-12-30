# What does the loss do in version 2.2's first correction? The result (Oddny, 30 December 2026)
**UNJUDGED.** Plan: [loss_lines.md](loss_lines.md), gated. Numbers: [loss.log.txt](loss.log.txt), read by [loss_read.py.txt](loss_read.py.txt), output [loss_read.log.txt](loss_read.log.txt); [loss_free.log.txt](loss_free.log.txt), written after the numbers. 1.21 core hours here, about 2.4 of Ada's 3 in all. Not read: what versions 3 and 2.2 find in exact runs.

**In short.** By the lines: **not decided.** Four cells read "the rest", three aren't settled, one has no loss part. *What holds in all eight cells without any choice of an equal loss:* **D, the piece 2.2 drops in C = G R, is 6 to 26% of 2.2's miss, and putting it in helps in three cells and hurts in five, by 14% at most.** So C = G R isn't what makes 2.2 miss here. What does isn't named: it is among the other things 2.2 assumes, which this test doesn't part.

## 1. By the lines (n = 8; lengths in parts of |P|)
| trio | energy | 2.2's miss | at equal losses | loss part | D | everything else | word |
|---|---|---|---|---|---|---|---|
| 1 | U1 | .028 | .043 | .036 | .002 | .034 | the rest |
| | U2 | .014 | .034 | .020 | .004 | .022 | *not settled* |
| 2 | U1 | .279 | .834 | .555 | .017 | .572 | the rest |
| | U2 | .020 | .016 | .004 | .003 | .007 | *not settled* |
| 3 | U1 | .918 | .265 | .652 | .053 | .695 | the rest |
| | U2 | .021 | .016 | .035 | .003 | .036 | the rest |
| 4 | U1 | .226 | .212 | .014 | .019 | .005 | *no loss part* |
| | U2 | .044 | .044 | .001 | .005 | .004 | *not settled* |

"The rest" needed six. *Not settled* in all three because of the crowd with equal losses: its miss still moves by 2 to 25% from radius 5 to 6. The misses with loss k² (1.4% at most) and D (.02%) are settled in all eight.
*At half and twice the mean loss* fifteen of the sixteen words are "the rest", one "both" (1, U2). *D in all three memories instead:* 2.2's miss gets smaller in trios 1 U2 and 4 and larger in the other five.

**The first reading failed:** D overflowed in trios 1 to 3 (lines, section 7). It was mended and run again after I had seen trio 4 and the misses, but not D in the others. Trio 4 came out identical.

## 2. Free of the equal loss
| trio | energy | D / miss | miss with D put in / miss |
|---|---|---|---|
| 1 | U1, U2 | .09, .26 | 1.04, 1.03 |
| 2 | U1, U2 | .06, .14 | .94, 1.14 |
| 3 | U1, U2 | .06, .15 | 1.05, 1.04 |
| 4 | U1, U2 | .09, .10 | .91, .90 |

No line was written for this table; it was announced as a report.

## 3. After the numbers: the question may be turned the wrong way round
Ada asked why 2.2's help is gone with loss k². At the same first-order transfer P, from equal losses to k² (parts of |P|):

| trio | energy | pairs' miss | 2.2's miss |
|---|---|---|---|
| 1 | U1 | .082 -> .018 | .043 -> .028 |
| | U2 | .043 -> .018 | *.034 -> .014* |
| 2 | U1 | .615 -> .039 | .834 -> .279 |
| | U2 | .070 -> .014 | *.016 -> .020* |
| 3 | U1 | .311 -> .814 | .265 -> .918 |
| | U2 | .033 -> .060 | .016 -> .021 |
| 4 | U1 | .078 -> .171 | .212 -> .226 |
| | U2 | .007 -> .010 | *.044 -> .044* |

*(Italic: 2.2's equal-loss value isn't settled in radius.)* In trios 1 and 2, whose waves are alike in size, **it is the pairs' miss that shrinks,** 2 to 16 times, while 2.2's shrinks less or not. In trio 3 both grow. So the loss needn't do anything special *to 2.2*; it can also make the loop that pairs lack small. The equal loss here is the trio's mean, a choice.

## 4. What may be said, as I read it
1. By the lines the question isn't decided.
2. For these eight cells D is at most about a quarter of 2.2's miss, and putting it into the two C lines doesn't bring 2.2 materially nearer. C = G R isn't the assumption behind most of that miss.
3. Exact two-time averages on paths equal G R + D at this order (26 waves, by draws).

**Not:** which assumption breaks; that the product of answers is it; anything at real strength, in shear or at walls; whole waves.

## 5. What I expected
"The rest": in four cells, not six.
