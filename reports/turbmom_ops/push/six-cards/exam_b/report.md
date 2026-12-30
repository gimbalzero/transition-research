EXAMINER REPORT  six cards  part=b  commit=3cfe122  (Salbjorg)
STATUS 2026-12-30T00:25:47Z: finished, with a "Final word" at the end that withdraws every verdict's reliance on the common test. Numbers are screen-grade. No wall, homogeneous-shear, benchmark or measured flow used.

## In short
| Card | Forms | Claim |
|---|---|---|
| A net separations | A, B, C parked | **alive** (its one line didn't stop it; thinly tested) |
| B answer to a reversal | A, A2, B, C, G form dead | **dead** |
| C only bending leaks | F1 form dead (as a full rule); F3, F4 parked | **parked** |
| D loses as members give energy | F1, F2, F3 form dead | **parked** (net give-away dropped) |
| E present gradient sets the rate | A, B, C form dead | **dead** |
| F only the tie with a further pair | A, B, C parked | **parked** |
| V (seventh) | no forms | contradicted by M4 under the conditions below |

**The common test has a fault (mine to report, not to mend):** its deciding number hangs on how many waves are kept. Read its verdicts with the section on that.

## Order and checks
- By hand, then the common test, then the rest. **Departure:** step 0 (one trio) was run after the common test, not before. It passed.
- Common test program: right-hand side equals a separate spectral product to 4e-7; couplings alone keep energy and enstrophy to 2e-7 at dt .01 and .005;
  couplings off gives the linear variance; dt .005 and .01 agree to .001 in every s_F; uniform ride gives s_F = 1.000 (.005). Choices: setup.log.txt (pushed first).
- Step 0 (lone.log.txt, 600,000 draws): change of T equals L T + sum A<u2u2> within noise, each swirl stirred in turn. Table of averages up to four for
  F1, F2, F3, E there: R and T only, fours "not supplied". E on a lone trio has no outside swirl, so it is the quasi-normal closure.
- The pair-equation solver (card B) failed its known answer (equal energies, C = E G) twice and was mended before any read: now 3.5e-4, 9e-5, 2e-5 as the step halves.

## Common test (8 nets of 4096 draws; common_test.log.txt). Largest e of a deciding s_F: .005
s_F = flux across 6.5 with the carrier over without (1 = nothing lost).
| run | 0 | P | R | N | Q | Q' | ride |
|---|---|---|---|---|---|---|---|
| S=3 (Q' 6) | 1 | -.006 | .313 | .016 | .024 | .011 | 1.000 |
| S/3 | 1 | .168 | .798 | .422 | .488 | .090 | |
| s_tri, S=3 | 1 | -.008 | .247 | .001 | .033 | .012 | .995 |
| s_tri, S/3 | | .050 | .676 | .183 | .251 | .051 | |

Age .25, where P, R, N are still one run: -.035 each (S=3), .609 each (S/3), as they should be.

| Claim | Said beforehand (lines.md) | Came out | Reading |
|---|---|---|---|
| A | R and N keep more than P; Q about as P | R-P +.32 and +.63; N-P +.02 ("same") and +.25; Q-P +.03 and **+.32** | line (R same as P) not met: not stopped. "Q about as P" fails at S/3 |
| B | nothing on which carrier costs more | - | see card B below |
| C | loss(Q)/loss(P) well above 1 (towards 4) | **.97** (S=3, both all but lost) and **.62** (S/3): the other way round | against the claim's forecast; a hint only (lines, section 3) |
| D | order of losses follows order of sum sigma | ordered the other way (table below) | stopped: drop net give-away |
| E | P, R, N, Q same; Q' loses more | R-P +.32, +.63; N-P +.25 and Q-P +.32 at S/3; Q' loses more | contradicted |
| F | nothing: any result agrees | - | says nothing |

Card D's row. Without carrier trios, sum sigma falls with the exchange itself (P .024, R .077, run 0 .295), so the least lost has the most.
F1 sums over all of a swirl's trios, so I also counted the carrier trios (lines.md leaves it open), which is fairer to D:
| run | P | R | N | Q | Q' | P/3 | R/3 | N/3 | Q/3 | Q'/3 |
|---|---|---|---|---|---|---|---|---|---|---|
| share lost 1-s_F | 1.01 | .69 | .98 | .98 | .99 | .83 | .20 | .58 | .51 | .91 |
| sum sigma, all trios | 79 | 177 | 110 | 39 | 41 | 57 | 37 | 43 | 20 | 32 |
R loses least at S=3 with the largest sum; Q/3 has a smaller sum than R/3 and loses more. Either way the order fails.
Card D's F2, and card E, say R = P exactly (F2's (-A A)+ doesn't see the carrier's sign). The run separates R from P.

## The fault: the number depends on the kept set (not in lines.md; decides nothing)
| kept set (couplings among / carried waves) | R-P, S=3 and S/3 | N-P | Q-P | loss Q / loss P, S=3 |
|---|---|---|---|---|
| 5-8 / 5-8 (the line's) | +.32, +.63 | +.02, +.25 | +.03, +.32 | .97 |
| 5-8 / 3-11 | +.25, +.60 | -.01, +.19 | +.03, +.27 | .97 |
| 4-10 / 4-10 (2048 draws) | +.45, **+.03** | +.16, +.24 | +.43, +.17 | .43 |
| 3-12 / 3-12 (512 draws) | +.26, **-.18** | .00, +.17 | +.23, +.62 | .57 |
In the two wider sets s_F goes above 1 at S/3 (P/3 up to 1.21, Q/3 1.83): the carrier changes what feeds the flux, so 1-s is no share of memory lost.
In the line's set, at age .25, Q' (P's speed, twice its gradient) loses about as P, and Q (P's gradient, half its speed) far less (.58, .61, .88 at S/3):
my reading, not proved, is that a sweeping carrier leaks through the edge of the kept shell, which a uniform ride can't show.
Sturdy through all four sets: R keeps more than P at S=3 (also in flux over the flux's own source, at both strengths); Q never costs "well above" P at S=3.
Not sturdy: everything at S/3 in size, the sign of R-P there on s_F, Q against P. A later test needs a number that is converged in the kept set.

## Card by card
**A.** Form A: by hand, x1=x2=x3 gives Phi = V.(k+p+q) = 0 and nothing gives the positions: parked. B: exact only for given carriers of short memory, else a
chosen shape: parked. C: coefficient empty, no T: parked. Claim alive on its line. What would still break it: the failed "Q about as P", which a converged test must settle.

**B.** Lone stirred trio, equal losses (lone.log.txt, Hermite moments, own code). B theta/T: .993 .973 .902 .841 .714 .431 .204 at d = 16 8 4 3 2 1 .5; end value
-T to 1e-5. The card's table holds. So A, A2, B: form dead (16% short at d=3). C: same theta, and its rate jumps when a sea is added (M5): form dead.
G: single memories averaged one by one damp as exp(-(k2+p2+q2)V2 s2/2) under a ride and don't cancel (M2): form dead.
The claim's line (many copies; dia.log.txt): R = (int g)^2/int s g
| d | 4 | 2 | 1 | .5 |
|---|---|---|---|---|
| stirring 2 d E fixed | 1.022 (1.011) | 1.032 (1.029) | **1.097** (1.096) | **1.232** (1.231) |
| energies (1,2,.5) held | 1.022 (1.011) | 1.032 (1.029) | **1.096** (1.095) | **1.235** (1.234) |
(brackets: half step; doubling the end time changes nothing shown). Stopped at d=1 and .5: |R-1| is .10 and .23 against changes under .002.
Direct draws at d=1: C(s) agrees to .01; T = -.0801, -.0743, -.0797 (M = 20, 40, 80; each about .0017) against -.0802; the middle one is 3.5 errors off, the other two agree.
**Claim dead.** Assumption broken: that the reversal's lifetimes scatter as much as their mean (mean age = area). The card's own "core" condition, a sea whose
reversal has no such tail, is met. The run on the common net was therefore not made. Worth another look if the theta meant is the area, with a source for it other than T/B.

**C.** F1: the card says it charges finer carriers nothing and needs d<<k: a border, so form dead as a full rule (its .02 and 5e-6 not rechecked).
F3: w(1) = .0444 and 1.500 at |r| = 1/k and pi/k, confirmed; nothing forces either: parked. F4: exact, not closed: parked.
The leak .35 (d/k)^4 holds (by hand, small d, gives .343). Claim parked: the carried-label loss it speaks of is not what the common test reads.
lines.md's row "contradicted if losses differ by less than 1.25" doesn't foresee the reverse order (.62): taken literally not met at S/3, met at S=3.

**D.** F1: near equal energies, losses and departure of order delta, T(nu + c|T|) = S gives T as sqrt(delta), where exact T goes as delta. At equilibrium F1 forgets nothing;
three made-up nets of six (mine) give <X(t)X(0)>/<X2> = .16, -.10, -.01 at t=1 (small.log.txt). Form dead. F3 settles to F1: form dead.
F2: a ride enters sigma. One stirred trio, losses 1, k.V = 1, 3, 10: T over T without ride = .73, .37, .13; exact 1. Form dead (M2).
The card's M2 entry "passes, can't fail" for F2 doesn't hold, and contradicts its own "F2 counts all of it, divergent".
Claim parked: net give-away fails the common test, F2 fails M2 for another reason, a gross transfer in the fluid's coordinates isn't on the card.

**E.** M5: newcomers with sum g R > 0 enter Gamma at once, so dT/dt jumps by -(change of Gamma) T; the exact flow's doesn't. A, B, C form dead; the card's M5 "Yes" doesn't hold.
The line is strict: it also fails eddy-damped closures that read the rate off the present spectrum, which are in working use. I keep it (it is an identity of the
exact flow); the verdict doesn't hang on it, since the card's own "what would count against it" is met: same gradient, different life, different loss
(share lost P, N, R at S/3: .83, .58, .20). **Claim dead.** Assumption broken: carriers act on the rate at once, not through what they build up.
Worth another look as a different claim: a rate built up from nothing for newcomers, with history.

**F.** M1 to M5 and M7 pass by build; M6 is the exact next equation. D has no rule of motion, so there is no T to test: A, B, C parked, claim parked.
"D is all the forgetting" is a name: D has either sign (judge's lone trio: +.387 against a source -.277). On a lone trio there is no "further pair": D is then the members' own
fourth average, which the claim's wording leaves out. Worth another look with a rule for W - W0.

**V.** By hand. In M4's limit (no walls, homogeneous, fixed total deformation, duration to zero, viscosity nil on the squeezed waves) the linear flow is reversed exactly
(t -> -t with G -> -G), so every average, T included, returns, while "the most ever pulled" stays: **contradicted**. It also is for pulling by large swirls reversed fast,
and by continuity for short finite times. Outside M4: whether part of a slow excursion is lost (likely); a pull that doesn't count the mean's gradient. Also outside it,
and against "as much as the most": repeated small pulls with couplings acting are not the same as one (by hand, not run).

## Card numbers not checked
A's carried-wave table and drift curve; B's made-up nets and many-partner ratios (mine agree in size: 1/R = .91 at d=1 against the card's .89); C's shear-run misses and F1 ratios; D's
constants and nets; anything from a wall. I looked for no card's origin, opened no closed file, and used no other branch.

Programs: ct.c.txt (and ctb.c.txt for wider sets), an.py.txt, chk.py.txt, dia.py.txt, many.py.txt, lone.py.txt, small.py.txt. Logs beside them.

## Final word (2026-12-30T00:25:47Z; asked by the parent session, after the key was opened)
I fetched claude/v7-kept-and-dropped by name and read its round2 pages (final word, replies, verdicts, choice, librarian, Valgerd's program and first log).
Not the other examiner's folder. Where this section and the text above differ, this section holds.

### 1. Does the common test measure forgetting? No.
**Yes, the flux is raised with the edge gone.** My own code (full15.c.txt: the exam's, with every wave 1<=|k|<=15 and all couplings among them; right-hand
side equals the separate spectral product to 2e-6; rms vorticity 1.00 carrier-free; settle 10; random carrier phases). Share of the no-carrier flux across 6.5:
| S=1, ages .5-2 | P | R | N | Q | Q' |
|---|---|---|---|---|---|
| mine, 4096 draws, dt .005 and .01 alike (e .006-.030) | **1.28** | **1.08** | 1.45 | **2.14** | 2.38 |
| Valgerd, 512 draws | 1.18 | 1.10 | | 2.09 | 2.24 |
| the line's shell 5-8, above | .17 | .80 | .42 | .49 | .09 |
S=3, same set, 2048 draws (full15_S3.log.txt; full15.c with runs 1-5): P .87, R .89, N .70, Q 2.19, Q' 2.58 (e .02-.15); at age .25 P, R, N are -.10.
Not run: |k|<=21. At S=3 content reaches the edge at 15 by the later ages, so those are the least sound.
So 1-s is no share of memory lost: the carrier changes what feeds the flux, and in the shell most of the "loss" was the shell's edge. **The common test gets no weight.**
My statement "sturdy through all four sets: R keeps more than P at S=3" is withdrawn: on the whole set R-P is +.01 at S=3 and -.19 at S=1.
Which verdicts leaned on it:
- Claim A (net separations, O2): "alive" leaned wholly. Now **no decision**: its one line can't be applied.
- Card D (S2): "net give-away dropped" leaned (the sum sigma row). Claim stays parked; see S2 below.
- Card E: its second ground leaned. It now stands on M5 alone.
- Card C: the hint about size leaned. Claim stays parked.
- Untouched: B; C's F1; D's F1, F2, F3; E's forms; F; V.

### 2. Final word per idea
| Idea | Forms | Claim | Carried by |
|---|---|---|---|
| O2 net separations (card A) | A, B, C parked | **no decision** | no sound test has been applied |
| T2 reversal (card B) | A, A2, B, C, G dead | **dead** | lone trio and many partners: mean age is not the area; C on M5, G on M2 |
| S2 give-away (card D) | F1, F2, F3 dead | **parked** | equilibrium (F1, F3), a ride (F2) |
| A bending (card C) | F1 dead; F3, F4 parked | **parked** | a border (F1); nothing forces r (F3); not closed (F4) |
| V2 the most ever pulled (V.md) | none | **dead** | bend and unbend: an exact result against "restores none" |

**T2's two readings** (Arnora is right that there are two). The card writes the mean-age one and says so: "the claim adds that theta, as g's mean age, equals
int g". That is the claim, and it is contradicted. The area reading is T = B times area, an identity of the exact flow: it adds nothing and isn't a second claim to
park beside it. So dead. It may be kept as a yardstick for a closure's trio memory, as Arnora says; a yardstick is no rule.

**F1 under S2** (Svala is right about settled states, and I was wrong there). With losses of order d, the route I kept (T as sqrt of the departure) needs energies held
that no positive stirring can hold: T > d R would be needed. With stirring held, T = O(d), the energies go where S = O(d^2), and T/S grows as 1/d. My own solve
(f1_settled.log.txt; stirring 1.4, 1, .6): d T/S = .300, .291, .290, .290, .290 at d = .4 to .025. The verdict is the same, and so is the equilibrium ground.
"Net give-away" is still out as a reading of S2's claim: at equilibrium it says nothing is ever forgotten, and exact nets forget (card's .014; my .16, -.10, -.01).
Gross transfer isn't defined, so parked, not dead. For F2 and M2 the grower accepts, with my three numbers.

**The size pair, for O2 and for A.** It shows nothing about loss either way. For these carriers the deformation histories along paths are the same at both sizes (the
flows are scaled copies; Hallbera's and Valgerd's argument, which I accept), so net separations of a small trio are nearly the same and so is straining at its own
place. The measured difference is in a number that isn't a loss: .17 against .49 in the shell, 1.28 against 2.14 on the whole set. So "Q about as P failed" (O2) and
"Q costs less, against bending" (A) are both withdrawn as evidence.

**Card E** (the control): dead on M5 alone now. I say again that M5 is strict: it also fails eddy-damped closures in use. I keep it because the claim says "exactly"
and "at that moment", and the identity is exact. **Card F:** parked, as before.

### 3. What a sound test of "lost to carrying" must hold fixed
1. The source: what newly feeds the shared quantity, age by age, the same with and without the carrier, or its change counted apart.
2. The pair energies the source is built from.
3. Which trio is which: the comparison follows what the carrier moves, not a fixed wave.
4. What is counted: nothing the carrier moves may leave it, and the answer must not move when the kept set grows.
5. Zero for carrying that only shifts, also when the shift differs from place to place.
6. The deformation met along paths, when size or speed is varied; one of them at a time.
7. Step, kept set and draws converged, on the same noise.

Not checked: Valgerd's particle-pair statistics, Hallbera's local reading, Arnora's figures, |k|<=21, S=3 beyond |k|=15.
Added programs and logs: full15.c.txt, anf.py.txt (S=3: the same reading with rows 1-5), full15.log.txt, full15_S3.log.txt, f1.py.txt, f1_settled.log.txt.
