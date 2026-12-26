EXAMINER REPORT  mode=LINE  commit=4a42809
# Rings computed: the lines (Drusilla, 2026-12-26). Written before any form was seen and before any new net was solved.

**Known to me, so not blind:** the results on nets 1 to 40 (median twin gap 3.7%, an Edwards type estimate about 12% high, gaps that seem to grow with pushing). I have not seen any form.
**Words.** x: swirl strength, E = <x²>, T = <xyz> of a trio, n loss, F feeding, all as in the brief. h = sum over weakly fed swirls of n(E - F). d = ln(h+/h-), exact gap of the twins; d_f the form's gap.
M = mean of the form's two errors ln(h_f/h). **W = larger error of the two = |M| + |d_f - d|/2** (identity). A squares-only form has d_f = 0, so W is at least |d|/2 whatever it does.
*Theta*: memory of the busiest trio over its weak value, mean of the twins, exact answer. *Between* = no decision, goes on with that word.

## 0. Handed in before anything runs
The complete equations for **any** net of the class (any number of swirls and trios, any A with zero sum), one formula for all trios; every carried number; every number's origin; how the steady answer is reached (default: from E = F, T = 0, c switched on). A form that needs to be told "this is a ring of four" or "this swirl only carries" says so; that is a choice.

## 1. The lines
| # | Test | Pass | Kill (form) | No decision |
|---|---|---|---|---|
| **A0** weak pushing | six-swirl nets 2001 to 2060; d_f/c² as c -> 0 (0.02 and 0.01 of the strength scale) against the c⁴ algebra (no spread) | within 5% on all | wrong sign or off by over 50% on half the nets; or off by over 5% if the card claims the first ring order exact | between |
| **A1** sign | same nets, theta = 1/2 and 1/3; counted nets (section 2) | sign of d_f right on 90% | right on under 75% | under 12 counted nets |
| **A2** amount | same | error of d_f at most half of d, on 75% | error at least d on half the nets: seeing the sign hurts as often as it helps (d_f = 0 lands here) | between |
| **A3** each twin right | same; bar = better (smaller median W) of two squares-only forms, Edwards type and direct interaction | W < d/2 on over half: does what **no** squares-only form can | W at least the bar's on half the nets, or worse than the bar in **both** twins on a third | between: "better than the forms tried; sign not shown to be the reason" |
| **B1** possible averages | search of section 3 | none found, **and** a reason on paper (a model behind the form, or a sum of squares) | one violation that stays when step and tolerance are cut by 4 | none found, no reason: "none found in N tries" |
| **B2** a floor, exact | steady: sum n(1 - F/E) >= 0, so E_a >= F_a n_a / sum n | holds everywhere in the search | broken by over 1e-6 of sum n, on a converged answer | - |
| **C1** energy | each trio's three gains, at 200 random *unsteady* states | sum below 1e-10 of the largest gain | above 1e-8 | in between: rounding is looked at |
| **C2** rest states, exact | F = 1/(p + q m_a), m the signed wave numbers, so energy and helicity are shared; 20 nets, q not 0, c up to 10 scales, both twins | E = F, T = 0 to 1e-6 | off by over 1e-3 | in between |
| **D1** large slow swirl | section 4 | h, all E and T move by at most 0.1%, U-energy 1 to 1000 | any moves by over 5% | in between; or the form's own h or d_f there is zero |
| **E1** many rings, level | six larger nets (section 5), three sign patterns each, theta = 1/2 and 1/3 | W (largest of three) below the bar's on 5 of 6 | not below on 3 of 6 | in between |
| **E2** many rings, sign | same nets, gap between loudest and quietest pattern | sign right and error below d on all counted | wrong sign, or error at least d, on half of the counted | under 3 counted nets |
| **E3** one ring only? | median W on larger nets over median W on six swirls, same theta | at most 1.5 | over 3 **and** E1 not passed | in between |
| **F1** no number from outside | (a) origin of every number; (b) n and c times 7: same E; F times 7², c over 7: E times 7²; (c) x -> -x, relabelling, and moving the origin on complex waves (section 4) | (b), (c) to 1e-8 | a number fitted, measured, picked or read off a net; (b) or (c) off by over 1e-6 | a *choice* the card declares: moved by 1.5 up and down; kill if it moves h by over d/2 on half the counted nets |
| **G1** cost, net | P = carried numbers, against the plain cut set (section 6) | W below the plain cut set with at least P numbers, on over half the nets | not below: the form is a worse way of carrying everything | - |
| **G2** cost, fluid | paper count (section 6) | no more than pair averages, at most 30 core hours at Re_tau 180 | never a kill: **"parked, too dear"** | estimate within 3 times of the line |

**Where the numbers come from.** Exact demands (A0, B2, C, D1, F1) have no spread; tolerances are rounding or solver error. A: a sign guessed blindly is right on half the nets; with 25 counted nets 75% is out of its reach (chance about 1%), and a form right 95% of the time falls below it less than once in a thousand. The amounts are the identity for W: a form does better than its own sign-blind average exactly when its error in d is below d. D1's 5% is the card's "one per cent in the memory is one per cent in the slope", at the outer edge of a few per cent; 0.1% is solver error. The 60, 90%, 75%, thirds and halves are my choices.
**Both strengths count.** A kill at either kills the form; a pass needs both. If only 1/3 fails, the report says "fails at stronger pushing". Nobody knows which strength a cascade sits at, and no validity window is allowed.
**The absolute error is always printed** (median and 90% mark of W), so that "beats the bar" is never read as "right": W above 0.10 is outside a few per cent.
**What a miss reaches.** Every line kills the form only. Exceptions: if the claim *is* "the sign can be carried by averages the size of pair averages", G1/G2 speak to it but don't kill it; three forms built differently that fail C1, B or D for one reason kill that way of building.

## 2. Nets, strengths, counting
- **Six swirls:** the recipe of the earlier test (three random corners in a cube, all six waves within a ratio 2, random spins, F = 1 on the two longest and 0.1 on the rest, n = k^(2/3)), seeds 2001 to 2060. Twin: busiest trio flipped. c: first crossing of theta = 1/2 and 1/3 in the exact answer; the same c is given to the form.
- **Counted** in A1, A2: exact answer settled; |d| >= 0.02 and >= 4 times its error; h at least 5% of the weak swirls' own feeding (else d is a ratio of two nothings). A3 and G1 count all settled nets that meet the last condition. Numbers left out are reported by reason.
- **Settled:** degrees 14 and 18 agree within 0.005 in d *and* within 0.01 in ln h, second width likewise where solved. Else a long random run takes its place if its standard error is below 0.005 in d; else the net is not counted.
- **A form without a steady answer** (blows up, runs in circles, negative E) at a counted net: that net is a miss in A1 to A3, and a try in B1. A bar form without an answer on over a quarter of the nets is no bar; the other one is used.

## 3. How a violation is looked for
Easy cases prove nothing. The form is run **in time**, and the smallest E ever reached is recorded, not only the last.
1. *Starts:* averages taken over K = 2, 3, 5, 20 real draws of the net (so all of them are possible by construction), one swirl empty (exactly zero) in a third of the starts, trio averages large and of the sign that drains the weakest swirl. What the form carries beyond E and T is filled from the same draws; if it can't be, from the card's rule.
2. *Pushing:* c from 0.3 to 100 scales, even in the logarithm. *Feeding:* one swirl at 1, the others at 1, 0.1, 1e-3, or 0 (no feeding: decay). *Loss:* k^(2/3), k², and one swirl with a hundredth of its loss.
3. 2000 random tries on six swirls, 200 on a larger net; then 20 walks downhill (Nelder-Mead on the smallest E/F or E/start) from the 20 worst.
4. *Violation:* E below -1e-8 of the total; a correlation above 1 + 1e-8 between any two carried things (two times, or fourth averages: T² <= E_a <x_b² x_c²>); B2 broken; a sudden infinity while the total energy is bounded. Growth from real draws can't be excused by "unusual start".
B2 is exact: steady flow of probability gives sum n F <(d ln P/dx)²> = sum n, and <(d ln P/dx)²> >= 1/E. It is stronger than the old sign rule for h. I check it on the exact answers.

## 4. Large slow swirl, posed so that it can fail
Six **complex** waves (12 real swirls, built from cosine and sine of the six edges; waves of each face add to zero) plus one real swirl U with A_U = 0: it turns cosine into sine at rate c (k_a . e) U and takes no energy. Every trio still has zero sum, so this is a net of the class. **Exact:** the turning drops out of every one-time average of the complex net, for any energy of U and any loss of U, though each U-trio's square is large. Rings of two U-trios and two others must cancel the own losses.
Runs: rms turning rate 1, 10, 30 times the mean loss (energy 1 to 1000); U's loss 1/100 of and equal to the mean loss; 5 nets (seeds 2301 to 2305), both signs of the ring, theta about 1/2. The form gets the net as a plain list of trios: no hint which one is U.
*Not marked:* a stirrer of finite size (left-over should grow as (size ratio)², judged elsewhere). The card says what its form does.

## 5. Many rings
Corners in space, every pair a wave, every triple a trio: six corners (15 swirls, 20 trios, 15 rings of four, each trio in 3), seeds 2101 to 2104; seven corners (21, 35, 35, each trio in 4), seeds 2201, 2202. Waves within a ratio 2.5; F = 1 on the longest third.
Sign patterns: as built; and the two that make the first ring term (c⁴ algebra, linear in the ring signs) largest and smallest among all patterns with the same squares. All three share one c. Counted in E2: |d| >= 0.02 and >= 4 errors. Exact answer: long random runs at two time steps.

## 6. Cost
*Net:* plain cut set = all averages up to a degree, the next ones dropped (bell curve of the net's own E). It is the honest rival of a form that wins by carrying a lot. P is reported as a law in swirls, trios and rings.
*Fluid:* round box with m sizes: pairs m, trios m³/6, rings of four m⁶/24 (six side lengths). Channel with p plane waves and y heights: pairs p y², trios p² y³, rings p³ y⁴; each times the ages kept. Trios alone were counted at about 10 TB per age. Work is counted beside storage.

## 7. Controls, run through the same program before any form's word is given
| Line | Must fail | Must hold | If a control goes wrong |
|---|---|---|---|
| A, E | Edwards type (blind: A2, E2) | the exact answer by its second route | line void |
| A0 | the ring term with its sign turned | the algebra from a second program | line void |
| B1 | fourth-order rest dropped (Ogura): must be *caught* by the search | squares-only form with memory 1/(sum of losses) | search void: no decision for all |
| B2, C2 | a feeding term 10% too small in one trio | same fixed-memory form; exact answers | line void |
| C1 | own loss kept, return feeding dropped | same fixed-memory form | line void |
| D1 | Edwards type (memory grows short with U) | fixed memory; a random run of the exact net | line void |
| G1 | the plain cut set itself | exact answer's first four degrees | line void |

## 8. Would a line kill something that works?
- **Direct interaction** is right where couplings are random. It fails A2 and D1 here: rightly, since it is blind to the sign and known to be spoiled by slow carrying. On a larger net whose rings cancel, |d| falls below 0.02 and E2 gives no decision instead of a kill.
- **Changed for this reason:** I first had "W < d/2" as the kill line of A3. It would kill a form 2% off everywhere, since d/2 is mostly smaller than that. It is now the pass line, and the bar's own error is the kill line.
- **Changed:** cost can't kill. The exact equations fail it too.
- **Changed:** a form with a small level error could lose E3 by luck; it is a kill only together with E1.
- A good form for weak pushing only can die at theta 1/3. I keep that: like sizes push about as fast as they lose.
- B1 asks a reason for a *pass*, not for survival, because a search can't prove absence.
**Limits:** a net has no walls, no shear, no cascade. Passing all of this is a ticket to a fluid, not evidence there.
