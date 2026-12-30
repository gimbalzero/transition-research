# Fresh triangles: the result (Oddny, 30 December 2026)
**JUDGED: UPHELD WITH LIMITS** (Gudbjorg, [report](../../judge/v9_fresh_triangles_audit.md)); corrected as asked, section 5. Plan: [fresh_lines.md](fresh_lines.md), two gates. Numbers: [fresh.log.txt](fresh.log.txt), read by [fresh_read.py.txt](fresh_read.py.txt), output [fresh_read.log.txt](fresh_read.log.txt). .33 core hours; with the earlier runs about 4.95 of Ada's 5, eight nets there estimated.

**In short.** All 30 nets ran and count, and all three lines read as the loop says. Alone the share is right. With a fourth corner *picked for a large loop number* it is wrong in all six A, all six D and four of six B, with the loop's sign each time. At D, where the two readings disagree, that is six of six, but in one orientation only: "negative in any net" passes D too. Where the loop is near zero sigma is small (at most .063) in five of six by the line.

*Holds only for:* six hand-picked triangles, corners at extremes, the triangle's own R = .5, x and its opposite at F = .5 with x's loss the mean of y's and z's. In the earlier *strong x* no wrong share was seen at R = .5 and four of five resolved signs went against the loop. Nothing about slow waves, other R, typical corners or flows.

## 1. The lines
| line | reads | numbers |
|---|---|---|
| 1 where | **from the net** | pattern in 6 of 6 |
| 2 signs at D | **the loop's signs, not feeding's** | 6 resolved, 6 negative; all six are wrong shares |
| 3 N small | **small, as the loop says** | 5 of 6; triangle 3 isn't |

Signs at B: six resolved, all positive, as the loop says.

| sigma | alone | A | B | D | N |
|---|---|---|---|---|---|
| 1 (0,2,3) | -.001 | -.183 | +.164 | -.070 | -.019 |
| 2 (-1,1,4) | -.003 | -.193 | +.100 | -.134 | -.022 |
| 3 (-2,0,4) | -.003 | -.180 | +.016 | -.151 | **-.063** |
| 4 (-4,1,3) | -.003 | -.232 | +.058 | -.231 | +.005 |
| 5 (0,0,5) | -.002 | -.240 | +.210 | -.087 | -.012 |
| 6 (-1,0,7) | -.003 | -.241 | +.243 | -.221 | +.009 |

The largest e is .011 (4, D); 4 in A and D still move by 2.3 to 2.4% between rungs, inside the frozen 3% but over the project's 2%. N in 4 and 6 and all alone aren't resolved. At B a wrong share in four of six (3 and 4 are below .06).
**The one that isn't small:** triangle 3 at N, -.063, 35% of A's against a limit of a third. It is the triangle whose N has the largest loop number, 21% of A's, and the sign is the loop's; it is also feeding's.

## 2. After the numbers, no verdict ([fresh_sizes.log.txt](fresh_sizes.log.txt))
- **Size:** at A, B and D the formula is several times too large, sigma being .09 to .34 of it. It is not an amount. At N sigma doesn't follow it at all (in 2 it is some 28 times larger than a formula near zero).
- Over the 24 nets the ranks of sigma and of the loop number agree to .97, of sigma and minus feeding to .24. The corners were picked by these numbers, mostly at the extremes, which helps the first figure.
- In A and B the loop's sign is right 12 of 12, feeding's 10 of 12.

## 3. The judge's own tests (after the numbers, not frozen, not part of the result)
Programs: [judge_programs](judge_programs/), `gudbjorg_*`.
- **One sign turned.** The couplings of one face that isn't read are negated. The closure, the feeding and R don't change at all; every term that goes once through all four faces changes sign. At A, B and D nearly all of sigma turns with it; what doesn't turn is at most .023. At N the two parts are comparable.
- *Six new corners the other way round* (loop positive, feeding negative): the five with |sigma| >= .01 go with the loop.
- *24 corners drawn at random:* of 20 with |sigma| >= .01 the loop's sign is right in 20, minus feeding in 14, "always negative" in 17. **Only 5 of 24 reach .06:** a typical corner gives a small error.
- Closure and exact side by the judge's own programs agree on the nets tried (three and four); both first-order numbers agree on seven corners.

## 4. What may be said (the judge's wording)
1. On six hand-picked triangles, R = .5, this setting, the lines read "from the net", at corners picked for a large loop number. All 30 nets count.
2. Line 2 reads the loop's signs, not feeding's: six of six negative; only that orientation was tried. At B all six resolved signs are positive, as the loop says.
3. At A, B and D the formula is several times too large. It is not an amount. Line 3 reads small in five of six.
4. The share is right when the trio is alone; with a corner picked for a large loop number it is wrong in all six A and D and four of six B, with the loop's sign. Near zero loop the error is small.
5. *An argument, examined by no line:* a closure of pairs alone misses here a coupling correction running through the four trios. A correction made from one trio's own couplings and pair functions would not get it on these nets. Over the many fourth corners of a flow it is open.

**Not:** that a fourth corner in general spoils the share; amount; *strong x* (its contrary signs stay unexplained), *hole*, slow waves, other R, other triangles, flows; that the lowest loop is the whole cause at R = .5; anything that sets or mends a form.

## 5. What was too wide before the judge
"Wrongly when the other three trios are there" (only at picked corners); "far too large" said of all nets (not N); "a sum over trios one at a time can't hold it" (an argument, for one kind of correction); six of six at D without saying that all six expect the same sign.

## 6. Entry for the lab book (Ada enters it)
*Question.* The pair closure shares a trio's transfer wrongly: is that in the trio, or in the net round it? *Reasoning.* Expand in the exchange: the first drawing the closure lacks joins four couplings, one on each face of a tetrahedron; a trio alone has none. *Outcome.* Judged, with limits, on made-up nets at R = .5 with a large wave that is stirred and lossy: alone right, at picked corners wrong, with the loop's sign; turning the sign of one distant coupling turns the error and leaves the closure unmoved. With a slow unstirred wave: not examined, the exact side doesn't settle. *What broke:* my belief that the wrong share is made by carrying inside the trio. *What it taught:* a pair closure is blind to the *product of the signs* of four couplings round a tetrahedron, and the truth isn't. *Left open:* whether these errors cancel over the many corners of a flow; why a strongly stirred slow wave shows contrary signs.
