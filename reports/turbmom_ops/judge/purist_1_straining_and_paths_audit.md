JUDGE REPORT  mode=AUDIT  item=purist-1 straining and paths  commit=6f6f2ce7 (claim H: c85c6012)
Judge: Berengaria. Paths are under reports/turbmom_ops/push/purist-1/ unless given in full.

**VERDICT: UPHELD WITH LIMITS as algebra and draws about a passive swirl. NOT UPHELD as a test of the path theory (Kaneda, version 2.2).**
The algebra and the blind draws are right. The yardstick called "2.2" on these pages isn't 2.2: in this limit Kaneda's equation has c = 8 and follows another quantity. So C and E fall as worded, and D loses its comparison with the theory.

| Claim | Ruling |
|---|---|
| A | stands with limits; false as worded if the other trios are kept |
| B | the numbers stand; "nearly as large as in the ride" and "what random signs destroy" need limits |
| C | does not stand |
| D | stands with limits against its own first-order rate; does not stand against the path theory |
| E | does not stand as worded; the draws stand |
| F | the order is true, but it follows from growth; the link to the stirred box does not stand |
| G | stands; K alone is not enough |
| H | stands with limits; "late" is too strong for the moved particle, and the result is partly on record already |

## FINDINGS
**1. [decides C, D, E] Wrong yardstick and wrong quantity** (paths_answer.md steps 1-2; claim.md step 2; page.md, every "over that of 2.2").
- I derived this before opening the new page. Kaneda's theory follows the velocity of a marked particle. A nudge u also moves the particle by dx, so what fades is dv = u + G dx. At second order with steady strain, u has c = 6 and dv has c = 8 (appendix 1).
- The project's own kernel (push/memory-measured/theory.py) gives 8 for much larger partners: (8/15) x 15.
- The lab book already said it, line 1382: the un-nudged loss "is 3/4 of it for slow partners". 6/8 = 3/4.

**2. [decides D, E] "6 tau" doesn't follow for a partner whose memory is exp(-t/tau).** The theory gives 8 tau. True late fading is 6 tau - 159 tau^3. The ratio is .75 (1 - 4.42 K^2) and doesn't go to 1 as K goes to 0. "A strain that is always new leaves no gap" (claim.md step 4, and the ledger) is wrong for the theory with an imposed strain.

**3. [decides the reading of C and D] The crossed pairing isn't the main part of the gap.**
- Measured from the pages' own yardstick (36 for each pairing), the excess is 224 from the nested pairing A B B A and 94 from the crossed one: 70% and 30%.
- Without any crossed term the gap would still be 2.61 of 4.42. So "the path theory doesn't hold that term" doesn't explain the gap. The theory puts one value in place of all the pairings.

**4. [limits D] 4.42 rests on the shape of the strain's memory and on its being Gaussian.**
- With the same area under the memory: exp(-s) gives 4.42, (1+s)exp(-s) gives 3.20, exp(-s^2) gives 2.61. The last equals the page's "crossed pairing missing" number by coincidence.
- The shape is declared as a free choice. That Gaussian statistics matter isn't. A strain with a third-order average, as real turbulence has, would in general bring a correction of first order in K, ahead of K^2.

**5. [limits A] The relabelling is exact only when every trio kept holds the long wave.**
- If the trios among tilted waves stay, with their true signs, relabelling them away fails. On the 62-wave net only 2 of the 2^48 sign patterns are then harmless: all plus and all minus. signs.md says this under Limits; claim A drops it.
- It also needs one sign per whole trio, the same for (k,p,q) and (-k,-p,-q). Separate signs for the spiral parts of a wave would close loops even with one long wave.
- "Not even a single run" changes holds only if the start and any stirring are relabelled too.

**6. [limits A] "In either order" covers most loops, not all.** With two long waves (0,0,1) and (0,1,0), squares of the page's kind give 34 of the 36 independent loops on the net N = 2, and 116 of 120 at N = 3. With long waves K and 2K they give 24 of 35. That signs destroy "places" is a reading of this, not a theorem.

**7. [limits B] Q = .88 depends on the measure.**
- 36, 260, 130 are right by my own route. The mean of the two others was fixed in lines.md, but nothing forces it. A A B B = 36 is only c2 squared. Against the nested pairing alone the crossed one is .50, exactly on the line for "much is left". Against c2 squared it is 3.6, where the ride has 1. Read for dv, Q is 1.44 (48, 276, 234).
- For random signs themselves the value assumes many long waves; a single wave's own crossed part survives. It also assumes that the ride can be taken out of the scrambled twin. Scrambled trios no longer carry a small swirl as a whole, so nobody has shown that "seen from the moving fluid" means anything there. .88 is the size of a pairing, not a measured loss in a twin.

**8. [limits F] The order is built in.** "Own average" here is the answer divided by sqrt<a^2>. Since <a^2> grows, it is smaller than the answer at every time. Before dividing, the two are identical. In the settled box nothing grows on average, and the earlier audit traced the difference there to the non-Gaussian start field. The shared order is no evidence of a shared cause.

**9. [limits D] Error and window.**
- Report 4.33 +- .05 (scatter) +- .1 (form of the fit), 1.6 standard errors below 4.42 on scatter alone. The straight line fails its own test (chi^2 36 for 2), so 4.04 is no estimate. It must still be shown, because both fits were named beforehand and nothing said which decides. It lies 9% off, inside the 10% line. The parabola was preferred after chi^2 was seen; the page says so.
- "Late" at K = .1 means 8 to 16 tau, while the memory falls only from about .93 to .86. That is fair for a rate that has settled.
- Dominance by grown swirls is no fault for the average answer, which is the quantity defined. It does forbid reading it as how a typical swirl forgets.

**10. [minor] Order of work.**
- D: prediction, lines and task are commit 7c42592e (00:05:17, fetched here at 00:05:42). The first production run ended at 00:12:13; the page came at 00:25. Both fits are in the task. I found no change afterwards. An 80,000-draw pilot was seen before the window was set, as declared; its time isn't logged.
- B: the lines (23:55:10) and the result with a 79-line program (23:57:44) are 2.5 minutes apart. I can't confirm a separate push, nor that the program was unrun.
- C and H had no lines, as they say: screen-grade only.

**11. [minor] Records.**
- paths_whole.py.txt has no committed output. The runner's batch files aren't committed, so numbers.txt can't be rebuilt without new draws.
- "Predicted by hand" should read "by exact algebra, done by program".
- Not in the free-choice lists: Gaussian statistics, the choice of u instead of dv, and the late rate as the thing read.

## CLAIM H
**Stands with limits.**
- c = 8 for dv and for the theory is right at order t^2. "Exact at the start" means that order only: at t^4 dv has 558 and the theory 192.
- Under an imposed strain the second-order rate of dv is -6R - 2t rho, against the theory's -8R. I get the same.
- "Both true memories fade late at 6 tau" holds only for K to 0. At K = .1 both are about .96 to .97 of it. For dv it isn't the last word at any fixed K: in this model <dx> itself grows at 20 tau^3, so dv finally stops fading. With steady strain my dv memory turns up after t = .55 and reaches 1.5 at t = 1. That growth belongs to the imposed Gaussian strain. In a homogeneous flow without divergence the mean stretching of a marked line is exactly 1.
- **Not wholly new:** push/kaneda-shear/page.md section 2.1 on claude/kaneda-shear already has this lost term (f_m) for partners that forget by their own loss.
- "A third too fast" says nothing of a fluid. There the strain's change follows from the flow's own equation, and the lost term isn't present at second order without viscosity.

**Would the theory ever be in this limit?** Not in its own inertial range as a whole: there most of the damping comes from partners of like size, and partner memories start flat, not as exp(-t/tau). The nearest real case is swirls far below the viscous size, with viscosity added. So this is a probe of the equation, not a regime the theory claims.

## WHAT THE RESULT MAY CLAIM
- **A.** "Keep only the trios that hold one long wave, with one random sign per trio: the signs can all be relabelled away, exactly. With two long waves closed loops remain, mostly squares in which the two act in either order. If trios among the tilted waves are kept, loops close with one long wave too."
- **B.** "For a small swirl's own velocity under steady, Gaussian, much larger strain, the three pairings at fourth order are 36, 260 and 130. The crossed one is .88 of the mean of the others and half of the nested one; for carrying all three are equal."
- **C.** "Checked afterwards, with no line set: for steady, much larger partners Kaneda's memory is exp(-4t^2), exact at order t^2 for a moved particle's velocity change. At order t^4 it has 192 against 558. At t = .5 it is .37 against .60 under an imposed steady strain." The pair .47 against .65 may be kept only as "exp(-c2 t^2/2) against the swirl's own velocity".
- **D.** "Under an imposed Gaussian strain with memory exp(-t/tau), the average answer of a small swirl's own velocity fades at 6 tau (1 - 4.42 K^2) and its energy grows at 8 tau (1 - 2.75 K^2), to this order. Stated before a blind draw, which gave 4.33 +- .05 (scatter) +- .1 (fit) and 2.77 +- .07 (scatter) +- .1 (fit)."
- **E.** "At K = .1, .2, .3 that answer fades 4, 13 and 23% more slowly than its own first-order rate 6 tau." Against the theory's 8 tau the same draws are 28, 35 and 43% slower. That may be said only with "imposed strain", and with the note that a quarter is there already at K to 0.
- **F.** "Divided by the root of its growing energy, the answer is shorter, as it must be."
- **G.** As worded, adding: "and until back-reaction, like-sized swirls, viscosity and non-Gaussian strain are dealt with."

## WHAT IT MAY NOT CLAIM
- That 4.42 K^2, or 4, 13 and 23%, is the miss of Kaneda's theory or of version 2.2.
- That the gap is the crossed term, or is what random signs destroy.
- That an always-new strain leaves the path theory exact.
- Any likeness of cause with the stirred box. There the answer matched the theory within 15%, which none of this explains.
- That version 2.2 is refuted, or anything on stress, rolls, shear or walls.

## TEXTBOOK (from memory, unchecked)
- Time-ordered cumulant expansions beyond white noise: Kubo, van Kampen, Terwiel.
- Passive vectors and waves in random strain: Batchelor, Kraichnan, Kazantsev, Cocke; finite memory time: Schekochihin and Kulsrud.
- The equal pairings of the ride against pair closure: Kraichnan's random oscillator.
- Relabelling signs and closed loops: Mattis and Toulouse, on magnets with random signs.

The particular numbers may be new to this project. The methods aren't.

## NOT CHECKED
- The runner's full production run: I read the program and made my own smaller draws. What the runner had read.
- Version 2.2's own program (settle.cpp). The printed kernel v2_lra_box.md: not at the path I was given, so I derived the kernel and used theory.py.
- The literature. K above .3. K = .15 and .2 by my own draws.
- tools/verify_logs.py was not used, since the programs are stored as .txt. I ran copies: signs, strain and rates are identical byte for byte, and paths_whole reproduces the page's table.

One program of mine was moved to the background by the tool; I stopped it by its process id and ran it again in my folder, without opening its task output. The worktree is unchanged.

## APPENDIX
**1. c = 6 and c = 8.** p along 3, a0 along 1, <G_13 G_31> = -1, <G_31^2> = 4, <GG> = 0.
- u: u' = -G u + 2p(p.Gu)/p^2. The part along a0 has rate 2(a0.p)(p.Ga0) = -2t G_31^2, giving -8t, and -a0.G 2p(p.Ga0) t = -2t G_13 G_31, giving +2t. Sum -6t.
- dv = u + G dx, dx' = dv: dv' = 2p(p.Gu)/p^2 + (G' + G^2)dx. Steady: -8t + 0.
- Changing strain with memory rho and R its integral: <G dx> at second order is -2 int (t-s) rho(t-s) ds. So <dv>' = -6R - 2t rho.
- Kernel in theory.py for p << k: sum p^2 (1-m^2)^2 U_p. <G_31^2> = (4/15) sum U_p p^2 = 4, so the sum is 15; times <(1-m^2)^2> = 8/15 this is 8.

**2. Pairings, own route** (alg.py: exact derivatives of polynomials in p, a, 1/p^2, dx; no expansion about a point), in the order A A B B, A B B A, A B A B:
| | second order | three pairings |
|---|---|---|
| a.a0 | -6 | 36, 260, 130 |
| a.a | 8 | 64, -128, -8 |
| dv.a0, steady | -8 | 48, 276, 234 |

**3. Order tau^3.** I_n = int rho(g1+g2+g3) rho(g2), I_x = int rho(g1+g2) rho(g2+g3), in units of (int rho)^3.
- A A B B less its disconnected part gives -36 (I_n + I_x). The rate correction is 224 I_n + 94 I_x. For exp(-s) both are 1/2: 159, and 159/36 = 4.417.
- Growth: -(192 I_n + 72 I_x) = -132, and 132/48 = 2.75.
- No crossed term: (130 - 36)/36 = 2.61.
- exp(-s^2): I_n = .264, I_x = .373. (1+s)exp(-s): .344, .406.

**4. Own draws** (mc.c; 220,000 pairs of +G and -G; step tau/8), window 8 to 16 tau, rate/(6 tau):
| K | u | dv | runner's u |
|---|---|---|---|
| .1 | .966 | .957 | .959 |
| .3 | .761 | .675 (error about .05) | .766 |

Steady strain, 100,000 pairs:
| t | u | dv | exp(-4t^2) |
|---|---|---|---|
| .3 | .816 | .759 | .698 |
| .5 | .653 | .603 | .368 |
| .7 | .513 | .647 | .141 |
| 1.0 | .335 | 1.490 | .018 |

**5. Growth of <dx>.** With <GG> = 0 the nested pairing of <GGGG> is 0 and the crossed one is 40, so the rate is 40 tau^3/2 = 20 tau^3.

**6. Loops** (sq.py, last.py). One long wave: 0 loops for five choices of wave on each of the nets N = 1, 2, 3. Two long waves: finding 6. All other trios kept with true signs: 2 harmless patterns (N = 1 and 2).

Ledger:
- **Vivienne-1231-3:** judged "with limits". *idea:* "straining by two long waves has a crossed pairing of like size to the ride's"; drop "is lost nearly as much" as a fact about random signs. *happened:* add "pairings 36, 260, 130; crossed is half of the nested one; 1.44 by the same measure for a moved particle's velocity". *why:* add "that the ride can be taken out of a scrambled twin isn't shown". *taught:* "Reading along paths takes out the ride; what a path closure keeps of straining must be read against its own quantity, dv." *reason_checked:* in part.
- **Vivienne-0101-1:** judged "with limits". *idea:* "A strain that lasts slows the fading of a small swirl's own answer below its first-order rate." *happened:* "4, 13 and 23% slower than 6 tau, its own first-order rate, not version 2.2's, which is 8 tau." *why:* add "holds for exp(-t/tau) and Gaussian strain; 2.6 to 4.4 for three memory shapes; 70% of the excess is the nested pairing, 30% the crossed". *taught:* strike "leaves no gap" as a statement on the path theory. *open:* remove the stirred-box order as a hint.
- **Ada-0101-1:** judged "with limits"; outcome stays failed, this form only. *happened:* "For its own quantity (a moved particle's velocity) fourth-order start 192 against 558, .37 against .60 at t = .5, steady imposed strain; exact at order t^2. The earlier 108 against 426 and .47 against .65 used c = 6 and the swirl's own velocity: wrong yardstick." *why:* add "the crossed pairing isn't the main part". *open:* add "a large motion that obeys its own equation".
- **Vivienne-0101-2** (claim H): judged "with limits". Add: "both fade at 6 tau only for K to 0; at fixed K the moved particle's memory finally stops fading, an artefact of the imposed strain; the lost term was already on claude/kaneda-shear, page.md 2.1."
