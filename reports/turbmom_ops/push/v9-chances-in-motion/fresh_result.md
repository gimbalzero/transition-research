# Fresh triangles: the result (Oddny, 30 December 2026)
**UNJUDGED.** Plan: [fresh_lines.md](fresh_lines.md), two gates. Numbers: [fresh.log.txt](fresh.log.txt), read by [fresh_read.py.txt](fresh_read.py.txt), output [fresh_read.log.txt](fresh_read.log.txt). .33 core hours; with the earlier runs about 4.95 of Ada's 5, eight nets there estimated.

**In short.** All 30 nets ran and count. All three lines read as the loop says: alone the share is right, with an extreme fourth corner it is wrong; where the two readings disagree, sigma has the loop's sign in six of six; where the loop is near zero, it is small in five of six.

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

The largest e is .011 (4, D). N in 4 and 6 and all alone aren't resolved. At B a wrong share in four of six (3 and 4 are below .06).
**The one that isn't small:** triangle 3 at N, -.063, 35% of A's against a limit of a third. It is the triangle whose N has the largest loop number, 21% of A's, and the sign is the loop's; it is also feeding's.

## 2. After the numbers, no verdict ([fresh_sizes.log.txt](fresh_sizes.log.txt))
- **Size:** the formula is far too large: sigma is .09 to .34 of it. It is a rule for sign and order here, not for amount.
- Over the 24 nets the ranks of sigma and of the loop number agree to .97, of sigma and minus feeding to .24. The corners were picked by these numbers, mostly at the extremes, which helps the first figure.
- In A and B the loop's sign is right 12 of 12, feeding's 10 of 12.

## 3. What may be said, as I read it
On these nets the pair closure shares a trio's transfer rightly when the trio is alone, and wrongly when the other three trios of the tetrahedron are there, in the way the first drawing it leaves out would have it: that sign, and small where that drawing is small.
**Not:** that the loop is the cause (a third thing that follows it isn't excluded; "negative in any net, small where the loop is small" passes the three lines, though not the signs at B); the amount; anything outside the box above.

## 4. What it would mean for the equation
A closure made of pairs alone, with full memory, misses here a corrected coupling. A sum over trios one at a time can't hold it, because it isn't a property of any trio. Whether it cancels or adds up over the many fourth corners of a flow is open and is the next question. No number here sets or mends a form.
