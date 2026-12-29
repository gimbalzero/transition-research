# Do the equations fix the ruler? (Oddny, 29 December 2026)
**JUDGED: UPHELD WITH LIMITS (Ingunn, [report](../../judge/v9_ruler_and_tail_audit.md), whose wordings bind).**
- **May be said.** By the lines: stop; the tail row applies; "nothing gained" applies *as read at M = 14*. At theta* D is nearer than at .6F and 1F in every cell with R >= 8; on B and C it doesn't settle, nor on A at R = 128. On these three nets, up to about 37 theta* (29 in two cells), the stirred wave holds more than an equal share of strong motions; on B at R = 2 and 8 the local theta, taken with the even-shell factor, is above 2 theta*.
- **Not:** that the tail is why D swings (at .6F, where the tail condition holds, D swings more); that the tail "grows hotter" without naming the shell factor I assumed; that every form taking strong events as well mixed gets its answers wrong; any limit as shown here.
- **Rows I left out of the tail table:** net A at R = 8, 32, 128 and B at R = 128 stay below 2 theta*; C at R = 32 reaches 2.0. For P and W the old rulers aren't given; W is often farther off at theta* than at an old ruler (B, R = 8: 56 against 44).
- *At M = 13* D is at least twice as near as "all equal" in every cell with R >= 8, so that row hangs on the rung.
- **The judge's own argument (a sketch, one reader, unchecked):** in the limit the tail falls as exp(-E/2 Fmax), Fmax the largest F, at any exchange. One wave alone feels no exchange, so the cheapest way to a very strong motion is to drive the hardest-stirred wave by itself. If right, my averaging is false in the limit too, and Theta above Fmax/2, Gerlind's condition, is what the equations ask for: a lower bound, not a value.

**SCREEN.** Lines: [ruler_lines.md](ruler_lines.md), pushed at 353a020 before the run. `ruler`, `ruler.log.txt`; the reason tested afterwards with `tail`, `tail.log.txt` (no lines were written for that one).

**Every row of the lines that applies**
- **Stops:** at Theta = theta* each of D, P and W has cells at R >= 8 without M5 up to 14.
- **Tail argument wrong:** P's distance from q keeps rising by more than the tenth allowed (net A, R = 8: .026 against .009; net B, R = 8: .35 against .03).
- **Nothing gained** applies as well: at R = 128 no method is twice as near as "all equal" (net C: D 38%, "all equal" 40%).

**D at M = 14, worst energy miss in %:** Theta = theta* / .6 F / 1 F, and "all equal" beside it. M5 at theta* in brackets.

| net | R = 2 | R = 8 | R = 32 | R = 128 |
|---|---|---|---|---|
| A | .3 / .5 / 2.2, 51 (5) | .6 / 3.4 / 9.3, 41 (8) | 4.1 / 11 / 22, 31 (13) | 11 / 22 / 37, 21 (none) |
| B | 15 / 12 / 21, 95 (none) | 9 / 37 / 58, 63 (none) | 7 / 74 / 107, 51 (none) | 22 / 116 / 160, 38 (none) |
| C | 20 / 18 / 32, 96 (none) | 7 / 47 / 69, 65 (none) | 15 / 92 / 127, 53 (none) | 38 / 143 / 189, 40 (none) |

P and W at theta*, M = 14, for R = 2, 8, 32, 128: A: P 3, 7, 13, 14; W 31, 19, 15, 14. B: P 51, 33, 28, 26; W 79, 56, 41, 30. C: P 83, 38, 30, 27; W 90, 60, 44, 32.
- D is nearer at theta* than at the old rulers in every cell with R >= 8. *It isn't a mend:* on B and C the answers swing from rung to rung and don't settle, so a small miss at one rung is no result (B, R = 32: 11.6, 21.4, 12, 6.9 at M = 11 to 14).
- My guess (works in A, not in B and C) was half right: not in A either at R = 128, and by the lines only at M = 13 for R = 32.

**The reason, tested.** I had argued that strong motions are shared out so fast that the tail forgets which wave was stirred. In the true runs the opposite holds:

| at total energy E = | 5 theta* | 13 | 21 | 29 | 37 |
|---|---|---|---|---|---|
| B, R = 8: local theta over theta* (share of the stirred wave) | 1.2 (.43) | 1.8 (.52) | 2.1 (.55) | 2.2 (.57) | 2.4 (.57) |
| B, R = 32 | 1.2 (.38) | 1.6 (.43) | 1.7 (.43) | 1.7 (.45) | 1.9 (.44) |
| B, R = 2 | 1.2 (.50) | 2.0 (.65) | 2.6 (.70) | 2.8 (.72) | 2.8 (.74) |

*Equal sharing would give 1 and .25 at large E.* Up to 37 theta* the tail grows hotter and more lopsided with E. A ladder about theta* needs the tail below 2 theta*; at R = 2 and 8 on net B it isn't, as far as this can be seen. *Why:* perhaps a rare strong motion isn't an ordinary one that happens to be strong: it is one that the stirring built up along a path where little is shared. That is a guess, untested.

## Lab book entry: a ruler from the tail (Oddny, version 9, 29 December 2026)
**Question.** Is the ladder's equal-energy ruler fixed by the equations?
**Reasoning.** Exchange runs as c sqrt(E), loss doesn't grow with E; so at large E the chances should depend on E alone and fall as exp(-E/2 theta*).
**Outcome.** False on nets of four waves up to 37 theta*: the tail remembers the stirring, more so with E. Theta = theta* brings D nearer and doesn't make it settle.
**Label.** SCREEN; with a judge.
**What broke.** "A strong motion is shared out before loss acts, so rare strong motions are evenly shared." Averages over ordinary motion say nothing about how rare motion is made.
**What it taught.** The tail of the chances is what every expansion about a Gaussian leans on, and it is set by rare build-ups. A right expansion would need to know those first. No reason for the ruler is known, as before.
