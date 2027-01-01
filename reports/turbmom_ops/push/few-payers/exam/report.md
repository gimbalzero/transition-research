EXAMINER REPORT  mode=EXAMINE  commit=52500681  (Engelburg, 1 January 2027)

**In plain words.**
- Payers that neither act on each other nor move by themselves do give back what they take, for real and for complex waves, with 1 to 100 payers. But "lasting drag needs payer-payer action" is false as a general sentence: many payers that each turn at their own rate also take for good, and averages over copies forget without any payer action.
- Kicks do fade as the purse empties. Energy conservation alone forces that. But under equal likelihood the size <U'^2> fades as the **square** (1-U^2/2E)^2, not the first power both pages use. A second conserved sum moves the edge of the purse, copy by copy.
- The riding-frame join misses more than the plain join at the line's time. It cannot do otherwise than give the answer without any ride.
- h is slower than its partner only where a wave has few trios. The gain is 1+4/(k-1) for k trios per wave, so the test's word is set by the net one draws.
- Without viscosity a visit never ends.

| Test | Line fit to decide? | Result | Verdict |
|---|---|---|---|
| P purse | **No** | neither word; numbers below | fading ALIVE (but an identity); first power as law for the size of kicks FORM DEAD; as law for the noise strength PARKED |
| S spring | Yes, for payers without own motion | "(a) holds here" | spring ALIVE; the general drag sentence is false as worded |
| R ride | Weak: word depends on spread and time | "no help for uneven turning" | FORM DEAD on this net; core not hit |
| H trio's number | **No**: word set by trios per wave | 1.9, 1.4, 1.2, 1.1 for k = 3, 6, 12, 27 | NO DECISION, PARKED |
| V visit | Yes, for "no viscosity" only | "no visit without viscosity" | inviscid form DEAD; with viscosity ALIVE |

Marks: [H] by hand, [K] my program.
## P, the purse, and claim (b)
**Is the line fit? No, for three reasons.**
1. Every point with equal energy equally likely is an exact steady state of this net (each rate lacks its own variable). An even start therefore tests a formula of geometry, not the net.
2. |x1y1+x2y2| <= (2E-U^2)/2 always, so no net of this kind can be flat up to the edge. "Flat" could only come from tenths that stay far from it.
3. The line asks for the first power in <U'^2>. The true equal-likelihood law is the square, so **a right idea fails this line**. [H]: with 5 payer numbers on a sphere of radius^2 r = 2E-U^2, <x1^2y1^2> = r^2/35, so <U'^2|U> = 2(2E-U^2)^2/35.

**Numbers** [K; 100000 draws, t = 20 to 40; also 60000 at step .04 and 40000 at .02 with new seeds, the same to about .01]:
| start, all at one energy | top/bottom tenth: net | first power | square | net / first power, tenth by tenth |
|---|---|---|---|---|
| even on the sphere | .178 | .407 | .178 | 1.14 1.13 1.12 1.10 1.05 1.01 .94 .86 **.72 .50** |
| U = 0, rest even | .381 | .466 | .233 | .85 .93 .99 1.04 1.08 1.11 1.12 1.08 .97 **.70** |

Neither start stays within 25% at every tenth; neither is flat (.8). So: numbers. From U = 0 only the top tenth misses (.69 to .70; line .75).

**Ruling on (b).**
- *Right* [H]: P(U) ~ (1-U^2/2E)^((m-3)/2). Form A's drag and noise keep exactly this law. K(0) = ne/(2n+3), .6 for one pair, and the factor (m+2)/m are right.
- *Not forced* [H]: any noise D = D0(1-U^2/2E)^p with its matching drag keeps the same law. Only p = 1 makes the drag linear. Equal likelihood gives p = 2 for <U'^2>. It says nothing about the strength of a memoryless noise, which also needs a time.
- *No short memory here* [K]: the kick's memory crosses zero near t = 1.0, U's own near 1.45, and both swing negative (-.48, -.46). Form A can only decay without swinging. Its separation of times is missing on this net.
- *The other conserved sum.* Net I also keeps h = (6.5U^2+6x1^2+7y1^2+13x2^2+3z^2)/2E [H; kept to 1e-6, K]. Then U^2/2E <= h/6.5 for h < 6.5 and <= (13-h)/6.5 above [H]: **the purse that limits U is smaller than 2E unless h = 6.5.** Top/bottom kicks run from .08 (h near 6.5) to .39 (h < 4), even start.
- A star keeps x_i^2-y_i^2 for each pair. A lone trio has U'^2 = (X0-U^2/2)(Y0-U^2/2): two purses, the smaller one stops U [H]. Equal likelihood on energy alone is false for both.
- *Gisla's own kill test:* from U = 0, <U^2>/2E is .130 (t 20-40) and .134 (t 160-300). Even sharing at fixed energy gives .167, with both sums .153 [K]. Not reached by t = 300; whether slow or never is open.

**Verdict.** Fading: ALIVE, but not shown to be more than conservation. First power for <U'^2>: FORM DEAD (exact). Form A as a forgetful law: PARKED; on this net its short memory doesn't hold. *Worth another look if* the noise strength is got from a memory, the other sums are in, and the net really forgets faster than U.

## S, the spring, and claim (a)
**Fit?** Yes for the star as written: "stays" and "returns" could both have happened. It can't judge payers with a motion of their own, and its "over copies" half doesn't separate anything (below). I read "correlation" as its modulus. Time in units of 1/(sum g^2)^(1/2).

**One copy, time average** [K; 8 to 32 copies, length 1200 to 30000]:
| net | max of correlation at lags 200-400, median (lowest) |
|---|---|
| complex star, 8 unlike pairs | **1.00** (1.00); still 1.00 at lags 1000-3000 |
| the same: U four times stronger / strengths spread .1 to 3 | 1.00 (.99) / 1.00 (.97) |
| complex star, 1, 2, 3, 32, 100 pairs (1 and 3: lags 100-200; 100: 150-300) | 1.00 each |
| real star, 8 pairs | 1.00 |
| complex, payer trios on, strength 1 (three per payer) | **.05**; below .2 for good after about 10 (second net 7) |
| real, payer trios on | .06, after about 11 |

Half step agrees; energy drift at most 1e-2 (worst at payer strength 2). The line says "(a) holds here", margin 1.00 against .5.
**By hand.**
- *Real:* both pages' formulas agree and are exact: Th'' = -V'(Th), V = the payers' energy. One coordinate, any number of payers, any strengths; periodic in every copy.
- *Complex, equal strengths:* exact too, in a plane. U'' = -(g^2/2)U W with |U|^2+W constant: a ball in a round hollow, quadratic less quartic.
- *Complex, unlike strengths:* **not a ball in a hollow of U's path alone.** x and y* turn by matrices that don't commute, so the payers' energy depends on the order of the path: one matrix per strength. Still U' = -(slope of the payers' energy along the path), and Im(U* U') is conserved, for any strengths. U always returned, but I have no proof that it must.

**"Lasting drag needs payer-payer action": false as a general sentence.**
- *Averages over copies.* With no payer action, 4000 copies of 8 pairs lose the correlation with their start: below .04 by t = 20 to 40, real and complex (64 pairs: .11 by 40 to 80). Copies swing at different rates. So an average shows forgetting that no copy has.
- *Payers with own turning rates* (spread 2, no action on each other). One copy's largest return at lags 100-300: **.67 with 8 payers, .60 and .63 with 40, .34 with 200.** The return shrinks with the number, as for any bath of independent swings. Here few and many do differ. Shear and riding give payers such rates.
- *What stands:* "in one copy, payers that neither act on each other nor have a motion of their own give no lasting drag" (real: proved; complex: seen).
- Hadewig's "loss rate scales with crowd action": last time above .2 is 34, 39, 45, 10, 3 for payer strength .1, .2, .5, 1, 2. Faster above .5, no clear scaling below.

**Verdict.** Spring ALIVE (proved real; complex on these nets). The wide drag sentence is contradicted; the narrow one ALIVE. *Worth another look if* the complex star is shown to be always recurrent, or a case is found where it isn't.

## R, the ride
**Fit? Weakly.** At equal turning the form is right by construction. At uneven turning it has no U left in it at all (the turns are off, the coupling is N), so it returns the no-ride answer for every spread [H]. The test therefore measures one thing: how far the flow's <z^2> moves from .44. One time and one spread then decide the word.

<z^2>, spread 2, second pair twice as fast [K; miss = join less flow]:
| | t = .5 | **t = 1** | t = 1.5 |
|---|---|---|---|
| flow (200000 draws) | .705 | **.687** | .558 |
| plain join, 50 copies x 48, step .01 | +.01 | **+.128 +- .027** | +.23 |
| riding join, same | +.09 | **-.239 +- .014** | -.08 |

Other runs at t = 1: plain +.095 and +.091 (90 copies), riding -.229 and -.271. Miss about twice the plain join's or more; the line's "no help" starts at two thirds. **But at t = 1.5 it is two to three times nearer than the plain join**, and at t = 1 the word changes with the spread: riding against plain is .060/.083 at spread .5 and .025/.199 at spread 6 (that would read "helps"). Ratios 3 and -1 at spread 2: .13 against .23 and .20.

**Verdict.** FORM DEAD on this net: what broke is "join with N unturned when the ride isn't a symmetry", the choice the page itself marks as forced by nothing. Core not hit. *Worth another look if* something fixes the coupling that joins when the ride is uneven.

## H, the trio's number
**Fit? No.** A trio's own action never changes h, but does change r1r2r3 cos [H: right]. So h must be the slower one in any net; only the size is open, and trios per wave set it. [H]: in the equal-sharing state, with trios of like strength and k per wave, the early rates obey (cos/h)^2 = 1+4/(k-1). That crosses 1.5 at k = 4.2 and 1.2 at k = 10.1. "8 to 12 waves" allows both words.

| trios per wave | waves/trios | h time over cos time, median trio (1/e) | by hand, early |
|---|---|---|---|
| 2 | 12/8 | 2.35 | 2.24 |
| 3 | 12/12, 12/12, 9/9 (three nets) | 1.91, 1.83, 1.84 (half step 1.91) | 1.73 |
| 6 | 12/24 | 1.44 | 1.34 |
| 12 | 12/48 | 1.23 | 1.17 |
| 27.5 | 12/110 | **1.09** | 1.07 |

[K; 4000 to 20000 draws, equal-sharing start.] **Verdict.** NO DECISION by the line; PARKED. With few trios per wave h is slower; with many of like strength it is nothing special. *Worth another look if* a real wave's trade is shown to run through about four trios or fewer, or under shear (h moves there, not tested).

## V, the visit
**Fit?** Yes for the claim without viscosity. It can't hit "passes through" in a real fluid: Gisla's form A lets viscosity end the visit.

**By hand.** Late in the shear v dies as 1/t^2, but u and w go to constants. To first order a held streak cos(bz) turns the wave's phase, so its neighbours grow like t. The streak's own lift of u (-w dU/dz) is cancelled by the v it induces. So with **one** neighbour the trade rate grows like t (taken ~ t^2); with **both** neighbours k+-b those parts cancel and the rate tends to a constant (taken ~ t).

Taken, per streak strength squared, all wave shapes even, a = b = kz = S = 1, start at St = -3 [K]:
| St | 20 | 40 | 80 | 160 | 320 |
|---|---|---|---|---|---|
| one pair | -578 | -2197 | -8525 | -33522 | -132875 |
| both neighbours | -131 | -274 | -561 | -1140 | -2299 (rate -7.20, -7.23, -7.25) |

Second way: the full linear set with seven waves gives -561.41 at St = 80 against -561.42 (all eight pairings of wave shape and start time keep growing). Negative means the pair **gives** to the streak; the sign changes with kz. With viscosity .01 and .0001 it settles, at -13.8 and -141 (both neighbours): the visit ends, and what it took depends on viscosity. Second order holds only while (streak strength) x t is small.

**Verdict.** "A visit settles without viscosity": FORM DEAD. "Payers pass through": ALIVE with viscosity. *Worth another look if* visits are summed over all start angles and sizes, the streak is of finite strength, or other swirls end the visit.

## Not checked
Any flow; shear in P, S, R, H; Gisla's and Hadewig's forms with memory; the noise strength as a function of U; a proof for the complex star; R with the coupling turned; V for streaks varying in y, finite streaks, or summed over k; the literature; the pages' searches. hadewig/check.py was read, not rerun. Lines and ideas share one commit history; I didn't check their order. A few batches ran 1.5 to 2 minutes, over the "about a minute" asked. Wall-flow solves: 0. Nothing committed, nothing closed opened.
Programs and logs: P.py, P3.py, S.py, S2.py, S3.py, R.py, H.py, V.py, *.log in /tmp/claude-0/s/755704392552/scratchpad/exam_few/ (kept, because asked for; P3 printed to screen only).

Ledger: Gisla-0101-1, change: tested "Ride net with the second pair turned twice as fast, 50 and 90 copies, against exact draws (Engelburg)"; outcome "failed as built"; why "shown: with the turns off and the plain coupling kept, the join holds no streak at all and always gives the no-ride answer (.45) where the flow has .69"; happened "At t = 1 misses by .24, plain join by .13; at t = 1.5 by .08 against .23; the word changes with the spread"; open "which coupling joins when the ride isn't a symmetry; streak varying across the span"; reopen "something that fixes that coupling"; reason_checked "in full".
Ledger: Gisla-0101-2, change: tested "Real and complex stars of 1 to 100 pairs, with and without payer trios, by hand and exact draws (Engelburg)"; outcome "held in part"; why "shown: real payers make an exact one-coordinate hollow; complex ones of equal strength a round one in a plane; complex unlike ones depend on the order of the path, yet U returned fully in every copy (1.00; with payer trios .05)"; happened "Without payer action averages over copies still forget by t = 20 to 40, and payers with own turning rates drain one copy too, returns .67, .6, .34 for 8, 40, 200"; taught "Lasting drag comes from payer action or from payers' own unlike rates if they are many"; open "proof for the complex star; shear"; reason_checked "in part".
Ledger: Gisla-0101-3, change: tested "Six-variable net at one fixed energy, exact draws and by hand (Engelburg)"; outcome "held in part"; why "shown: at equal likelihood the kicks' mean square fades as (1-U^2/2E) squared, not to the first power; the fading itself follows from energy alone"; happened "top tenth .50 of the first-power curve; second conserved sum makes the purse smaller than 2E; kick memory is as long as U's; from U = 0 <U^2>/2E is .134 at t = 300, even sharing .167"; open "noise strength as a function of U with memory; which sums count; fed flows"; reopen "a strength derived from the memory"; reason_checked "in full".
Ledger: Gisla-0101-4, change: tested "One sheared wave with one or both neighbours on a held weak streak, second order, by hand and integral (Engelburg)"; outcome "failed as built"; why "shown: without viscosity u and w persist, so what is traded grows like t^2 (one neighbour) or t (both)"; happened "With viscosity it settles, at an amount that grows as viscosity falls (13.8 to 141)"; open "sum over all visits; finite streak; visits ended by other swirls"; reopen "a reason other than bare shear that ends the visit"; reason_checked "in full".
Ledger: Hadewig-0101-1, change: tested "Nets of 9 and 12 complex waves with 2 to 27 trios per wave, exact draws, and early rates by hand (Engelburg)"; outcome "held in part"; why "shown: a trio's own action spares h, so h is slower by sqrt(1+4/(k-1)) early on, k trios per wave"; happened "time ratio 2.35, 1.9, 1.44, 1.23, 1.09 for k = 2, 3, 6, 12, 27"; taught "h is special only where few trios carry a wave's trade"; open "how many trios count for a real wave; shear; unlike strengths"; reopen "a count showing about four or fewer"; reason_checked "in full".
