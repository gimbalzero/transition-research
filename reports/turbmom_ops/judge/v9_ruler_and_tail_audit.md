JUDGE REPORT  mode=AUDIT  item="v9 ruler and tail"  commit=477444c
VERDICT: UPHELD WITH LIMITS
The numbers reproduce and the three line rows apply as written, but "nothing gained" hangs on reading rung 14, the tail condition is not why D swings, and claim 5 is not supported.

CLAIM BY CLAIM
1. Right by the letter of the lines, read as written; "nothing gained" is fragile (finding 2).
2. Right, and wider than said (finding 9). "Not a mend" stands.
3. Right that the tail keeps the stirring on the cells run; "hotter" depends on an assumed factor; reach narrower than worded (3, 4, 7).
4. Second half holds as an observation; "needs" is narrower than said, and it is not why D swings (1, 4, 5).
5. Not supported (6).
The local theta is well defined only once a shell factor is assumed (3); bins, step, samples and settling are adequate.

CHECKS RUN
- ruler.py.txt, all 12 cells to M = 14: all 48 rows equal to ruler.log.txt.
- tail.py.txt B 8: line identical to tail.log.txt.
- Own program (other code, step factor .04 against .1, 2.5 times smaller, 3 seeds x 10000, errors by leaving out blocks), B R=8, at E/theta* = 5, 13, 21, 29, 37: 1.21, 1.82, 2.09(.03), 2.21(.06), 2.23(.10); share .43, .52, .55, .56, .58. A second start (stirring energies F, not equal theta*): 1.21, 1.82, 2.10, 2.30, 2.51(.09). Also B R=32 (step .05, T=9) and A R=8 (step .05, T=12): agree with the log within errors.
- Order: lines 353a020 (15:59), results 477444c (16:02). Only Theta was changed; nets, couplings, R, M, truths and solver are the old ones.

FINDINGS (most serious first)
1. [decides claim 4 as a reason] The tail condition does not explain the swinging. Committed pace.log.txt, Theta = .6F (which is above F/2, so the condition holds even in the limit of finding 4): net B R=32, D, M=2..14: 195 46 165 41 139 37 117 34 100 31 85 29 73. It swings more than at theta*. At theta* the swing is also larger where the measured tail is cooler (B R=128 local theta about 1.4-1.7, D goes 271, 33, 155 ...; B R=2 about 2.8, D goes 73, 40, 29 ...). On net A the measured tail stays below 2 and D still swings at R=128. ruler.md does not say in words that the tail is why D swings; it may not be added.
2. [limits claim 1] "Nothing gained" is a matter of rung parity. At M=13, D at theta* is at least twice as near as "all equal" in EVERY cell with R >= 8, R=128 included (A 8.15 v 21.3; B 15.8 v 38.1; C 16.6 v 39.9). At M=14: A 10.7 v 21.3 (1.99 times), B 22.3, C 38.2 v 39.9. The lines fix M=14 and "in some cell", so the row does apply. It does not show that theta* gains nothing: B R=8 gives 9.5 v 63, A R=8 .6 v 41. The lines also leave open whether "the method" means any method or one; for P and W many cells miss the factor 2 at either rung.
3. [limits claim 3] "Hotter with E" leans on the assumed shell factor. The local theta takes P(E) ~ E exp(-E/2theta), the form for evenly shared four waves, which is the thing found false. With E^-1/2 (all on one wave) instead, the same B R=8 data give 5.3, 3.4, 3.1, 3.0, 3.0, 3.0, 2.9, 3.1, 2.7 (E=5, 9, ... 37): high and then about flat. A R=8 then falls from 4.5 to 1.7. "Above 2 theta*" on B R=8 from E=21 survives both factors; "grows" does not. The share of the stirred wave needs no such factor: it rises at B R=2 and 8, only .38 to .45 at B R=32, .33 to .38 at B R=128. Its values at E=5 theta* are also BELOW the run's ordinary share of that wave for B R=2 and R=8 (.50 v .59, .43 v .47, from the truth energies).
4. [limits claims 3, 4 and the lines' tail row; my own argument, not checked numerically, one reader] The limit can be said, though the page does not say it. Upper bound: exchange drops out of dE, so LV/V for V=exp(lambda E/2) is sum nu u^2 (lambda^2 F - lambda) + const, negative for lambda < 1/Fmax: the tail falls at least as fast as exp(-E/2Fmax). Lower bound (sketch): one wave alone is a fixed set of exchange here; drive it to energy X at cost X/2Fmax, and holding the other waves down against any instability costs only order sqrt(X) log X. So the limiting theta is Fmax = 6 theta* (B), 6.5 (C), 3 (A), at every R > 0 tried. If right: the author's averaging argument is false in the limit, not only up to 37; theta < 2 theta* fails on all three nets, including net A and B R=32/128, where the measured range looks below 2. The pilot alone cannot decide the limit either way: the local values are still moving or too noisy.
5. [limits claim 4] "Needs" is a condition for the expansion to converge in the weighted square sense (p^2/q finite; what P's distance measures). It is not shown to be necessary for the energies: D at theta* gets net A within 5% at R=2, 8, 32.
6. [decides claim 5] "Any form that takes strong events as well mixed is wrong there" (page.md, 16:55 note; passed on as useful to others) goes too far. Shown: the chances at large total energy are not evenly shared. Not shown: that any form's energies or averages come out wrong because of this. No form was tested for it, and states above 30 theta* are rare (about 1 in 1000 at B R=8). Exchange also makes strong events far better mixed than without it (share would go to 1).
7. [limits] Rows left out. ruler.md's tail table shows only B at R=2, 8, 32. The log also has A at R=8, 32, 128 (1.1 to 1.57, all below 2), B R=128 (below 2) and C R=32 (2.01 at E=37). These are the cells that do not show what claim 4 says. A R=32 and R=128 reach only 29, not 37. No tail run for C at R=2, 8, 128. One set of couplings only ("couplings", plural, is too wide).
8. [limits] The lines ask for "the two old rulers ... and every method in every table". For P and W the old rulers are not given, and their M5 is not listed. From pace.log.txt, W is often FARTHER at theta* than at an old ruler (B R=8 56 v 44; C R=8 60 v 52; A R=2 31 v 17), and P is at A R=2.
9. [minor] Claim 2 is right, and holds at every M=2..14, not only 14. At R=2, B and C, .6F is nearer at M=14. Theta* lies below both old rulers and no value between was run, so this shows "lower is nearer for D", not that theta* is singled out.
10. [minor] The tail row's test ("last step more than a tenth of the first") would also fire for a slowly converging sequence.
11. [minor] No error bars in tail.log.txt, and no lines for tail.py (declared). The step is adequate (checked). The start time of 3 is adequate (two starts agree). The log is eight runs put together. ruler.md's lab entry "doesn't make it settle" is true of B and C, not of A at R <= 32.

MAY BE SAID
- By the lines: stop; the tail-argument row applies; nothing gained applies as read at M=14.
- At theta*, D is nearer than at .6F and 1F in every cell with R >= 8; on B and C it does not settle, nor on A at R=128.
- On these three nets, up to about 37 theta* (29 in two cells), the stirred wave holds more than an equal share of strong motions; on B at R=2 and 8 the local theta, taken with the even-shell factor, is above 2 theta*.
MAY NOT BE SAID
- That theta* gains nothing, without "at rung 14".
- That the tail is why D swings, or that bringing it under 2 theta* would stop it.
- That the tail "grows hotter" without naming the assumed shell factor.
- That every form assuming well-mixed strong events gets its answers wrong.
- A limit statement as the author's result: the page has measurements over a finite range only.

FOR THE OWNER: Picking the yardstick from the equations did not fix the method; rare strong motions do stay tilted toward the stirred wave, but that has not been shown to be why the answers jump around.

NOT CHECKED: finding 4's lower bound by any computation or second reader; the truths in bridge_truth.log.txt afresh; pace.log.txt by rerun (read only); tail cells other than B8, B32, A8; verify_logs.py (the files are .py.txt and were run directly); sealed, vault, final-check and score files (not opened).
