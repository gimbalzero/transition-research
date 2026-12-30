# Where the pair closure's share leaves the truth, by hand at weak exchange (Oddny, 30 December 2026)
**JUDGED: SOUND WITH LIMITS** (Thorgerd, [report](../../judge/v9_loop_and_lines.md)): the formula and the rule of signs hold in an independent calculation on six nets, to 1e-4 or better. *About weak exchange only.* Ada's first condition for the new hours: a prediction before the triangles. Lines for the test: [carrier_lines.md](carrier_lines.md).

**In short.** At weak exchange the first thing the pair closure leaves out *isn't carrying by the slow wave inside its own trio.* It is a loop that needs three more trios: on the tetrahedron it visits each of the four faces once. A triangle alone has no such loop. Whether that still rules at the exchange where the hint was seen is what the test asks.

## 1. Set-up (exact)
Waves u_a(m), signed, u(-m) = u(m)*. du_a(m)/dt = -i sum S_abc(m; s,t) u_b(s) u_c(t) - nu(m) u_a(m) + white stirring that alone holds F(m) per direction. A trio's transfer to its wave m is 2 Re of u(m)* times its term. Expand in the exchange: without it, C = F exp(-nu |t|), G = exp(-nu t). Everything below is this expansion; nothing is assumed.

## 2. What the closure holds and what it misses (exact, term by term)
Draw each term as points (couplings; one of them is the reading) joined by lines (C or G), three lines at a point. The closure sums all drawings in which a line gets corrected by itself, and none in which a *coupling* is corrected. This is textbook (Kraichnan 1959, 1961; Martin, Siggia and Rose 1973; quoted from memory, not looked up).
- **First order in the transfer** (two points): both agree. Push and share are right.
- **Second order** (four points): the only drawing the closure lacks joins every point to every other, once: the smallest correction of a coupling. Call it *the loop*.

**The rule of signs.** A line joins u(w) at one end to u(-w) at the other. At every point the three waves add to zero.
- *One triangle alone:* the only closed triples are (a,b,c) and (-a,-b,-c). Every line joins a point of one kind to a point of the other, so points fall in two classes with lines only between them. Four points all joined to each other can't be split so. **The loop is absent.** The first drawing missing has six points, two orders in the coupling later. *So a triangle alone has the right share through second order; its miss, as a part of its transfer, starts no earlier than R².* (That it doesn't vanish at R² too is seen in the numbers of section 4, not proved.)
- *Tetrahedron:* give the four faces the orientation of a surface: neighbours meet each edge in opposite senses. Then four points, one per face, joined along the six edges, is exactly the loop, each wave once. **The loop is there, and its miss, as a part of the transfer, grows as R.** What a face misses depends on the other three faces, not on itself alone.

## 3. The loop's size (exact at this order)
For the face that is read, with the other three faces each making one of their waves (27 ways, those that repeat a wave drop out):

    missing transfer = 2 Re S(read) . sum over ways [ product of the three S ] x [ product of F over the three lines that are C ] x I,

I = the integral over the three earlier times of exp(-sum of nu |time between ends|), each made wave later than what made it. With order fixed the integral is a product of three 1/rates, so I is a sum of six fractions. No free number. Program: [loop.py.txt](loop.py.txt).
**Sign.** No general sign: it depends on the other three waves. For a given trio it can be turned round by moving the fourth corner ([apex.log.txt](apex.log.txt)).

## 4. Checks ([loop.log.txt](loop.log.txt)); exact by ladder, closure on its own feet, both to R -> 0
Difference exact - closure, times nubar³, for the long face (waves k² 1, 10, 11) of S, *holes 1*, equal losses:

| | slow | fast 10 | fast 11 |
|---|---|---|---|
| loop, formula | .492 | -4.856 | 4.363 |
| computed, from R = .04 and .08 to 0 | .486 | -4.791 | 4.305 |
| the same face *alone*, R = .04 | -.027 | .067 | -.040 |
| alone, .08 | -.052 | .129 | -.077 |
| alone, .16 | -.096 | .241 | -.145 |

Alone it halves with R, so it goes to 0, as section 2 says. On L (*uneven 2*) the approach is steep: straight-line extrapolation still misses by a fifth, and more in the smaller numbers (by up to two thirds); the judge's own expansion agrees with the formula there to 1e-8. On S, *uneven 1*, the straight line misses in the smaller numbers too. The exact side uses rung 6 only.
**The hint itself** (S viscous, *holes 1*, R = 1, own feet): exact - closure on that face is (+.002, -.041, +.040); the formula with undamped answers gives (+.024, -.253, +.229). *Same signs and same pattern, six times too large on the fast waves, twelve on the slow one:* ([slow2.log.txt](slow2.log.txt), end of [loop.log.txt](loop.log.txt)) at R = 1 the series is no longer short. Seen before this page: the hint. The formula has nothing in it chosen after it.

## 5. What is not shown
That the loop still rules at R = 1 to 4; that it doesn't matter, or does, in a flow, where a trio has endlessly many fourth corners that may cancel or add. Eydis's judged result (very many *random* partners: the pair closure is exact) is the case where they cancel; real waves have fixed signs. Choices: closure on its own feet; the lone triangle and the tetrahedron as nets.
