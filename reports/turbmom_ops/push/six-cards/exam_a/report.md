EXAMINER REPORT  six cards  part=a  commit=3cfe122  (Hildigunn)
STATUS 00:00 UTC: done. All numbers screen-grade. No wall flow, benchmark flow, measured flow or homogeneous-shear data was used; no closed file was opened.

After the replies, the section "Final word" at the end replaces the carrier-test grounds below; A's claim changes to **no decision**.

## Verdicts
| | Forms | Claim |
|---|---|---|
| A | A, B, C parked | **alive** (its one test does not stop it) |
| B | A, A2, B, C, G form dead | **dead** |
| C | F1 form dead; F3, F4 parked | **parked** |
| D | F1, F2, F3 form dead | **parked** |
| E | A, B, C form dead | **dead** |
| F | A, B, C parked | **parked** |
| V (seventh, by hand) | no form | **dead** as worded ("restores none") |

## Common test (carrying)
748 couplings on the 128 waves with 25<=|k|^2<=64; 4 nets x 16384 draws; steps .01 and .005 give the same digits (largest change .002); batch error of s_F <= .021; spread between nets small.
Checks passed first: couplings agree with a grid computation to 1e-14; energy and enstrophy kept by the couplings alone; two steps; a uniform ride gives s_F = 1.000.
s_F = share of the no-carrier energy flux across |k|=6.5 that is left (ages .5,.75,1,2 pooled).

| carrier | S=3: s_F (tri) | S=1: s_F (tri) | S=1 by age .25 / .5 / .75 / 1 / 2 |
|---|---|---|---|
| P size 1, lasting | -.00 (-.01) | .18 (.03) | .60 .35 .12 .11 .11 |
| R reversed every .25 | .32 (.24) | .80 (.67) | .60 .86 .74 .81 .79 |
| N new phases every .25 | .02 (.00) | .41 (.20) | .60 .50 .42 .39 .35 |
| Q size 2, lasting | .02 (.03) | .48 (.25) | .88 .70 .53 .40 .29 |
| Q' size 2, twice the gradient | .01 (.01) | .09 (.05) | .58 .18 .05 .07 .07 |

Differences from P (error .004-.010): at S=3, R differs (-.32); N, Q, Q' same (under .03). At S=1: R -.62, N -.24, Q -.31 differ; Q' +.085, between.
**At S=3 the exchange is gone under every lasting or renewed carrier, so that level can't separate P, N, Q, Q'. S/3 carries the result.**

| Claim | Said beforehand (lines.md) | Came out |
|---|---|---|
| A | R and N keep more than P; Q about as P. Against: R same as P | R and N keep more: not stopped. **Q is not about as P** (.48 against .18); the lines list no stop for that |
| B | nothing about which carrier costs more | not tried: stopped before (section B) |
| C | loss(Q)/loss(P) well above 1 (towards 4). Against: within 1.25 | loss(Q)/loss(P) = .63 at S=1 (.97 at S=3): **the other way round**. A hint only (see C) |
| D | losses follow the sum of give-away rates. Against: ordered the other way | R: rate 2.84 against P 1.27 (S=3), yet loses less (.68 against 1.00). S=1: Q .32 < R .59, loss Q .52 > R .20. **Ordered the other way** |
| E | P, R, N, Q the same; Q' loses more. Against: P and R differ | **P and R differ** (.32 and .62); at S=1, Q and N differ from P too |
| F | nothing | nothing |

Small partners only, the give-away sum is .001-.005 and also misorders (P .001 < R .002, R loses less). The sum follows each run's own T, so it falls when T does.

## By card
**A.** A, B, C parked as the line says (no positions; no coefficient). The line's "with x_i apart, a uniform sweep hurts" is **wrong**: Phi = V.(k+p+q) = 0 wherever the x_i are. Harm needs a speed that differs between the places.
Claim alive: the reversed carrier keeps far more (.86 against .35 at age .5). At exact return it does not keep all (.79-.86; .37-.54 at S=3); the card says so itself (.19 lost), and sharing born mid-excursion allows it.
The Q result is a hint against "net separations" (equal gradient, loss .52 against .82), not a stop: fixed waves have no positions, so equal net separations isn't established.

**B.** Lone trio, exact (Hermite series; table of the card reproduced to 3 digits; second way, by draws at d=2: .723 against .714). B theta/T for d = 16, 8, 4, 3, 2, 1, .5: .993 .973 .902 .841 .714 .431 .204; one stirred swirl with losses (5,1,1): .71 .66 .71.
The line's test (many alike partners, its pair equations; energies held / stirring-only energies give the same): R = area over mean age = **1.007, 1.028, 1.095, 1.234** at d = 4, 2, 1, .5. Line .05; halving the step moves R by .001, doubling the end time by nothing. **Stopped** at d=1 and .5.
The one direct many-copy draw (30 copies, 4000 draws, d=1) gives T -.128 against -.134, and the reversed couplings' curve -.02, -.10, -.13 at s = .24, .5, 1 against -.04, -.11, -.13. It confirms the equations, not R to its digits.
Broken assumption, lone trio and many partners alike: lifetimes scatter as much as their mean. G uses a mean age too, so it falls with it (besides M2). So every way the card allows: claim dead.
The waves' factor 1-(w/d)^2 checked by hand. Run on the common net: not reached, as the line orders.

**C.** F1 form dead: the card's own statement that it charges finer carriers nothing, a border (taken from card and line, not re-derived). Checked by hand: .35 (d/k)^4 (I get 12/35) and w(1) .044 against 1.5.
F3, F4 parked, claim parked as the line says. The common test's ratio .63 goes against "finer costs more", which F1 and F3 share, but the flux measure counts relabelling as loss, which C denies, and the losses are not small. **No verdict rests on it.**

**D.** F1 form dead, **but not by the route the line gives.** In a settled stirred state the energy balance holds T at the size of d, so T cannot go as the root of the departure: on a lone trio F1's T stays proportional to it, 1.25 times exact (neareq.log).
What does fail is the memory. Against the exact many-partner flow, stirring 2d(1.4,1,.6), d = .4, .2, .1, .05: exact T/S = .41, .44, .40, .32 (same size, falling slowly); F1 = .76, 1.47, 2.91, 5.80, doubling at each halving. F1 keeps T near (8 to 22% high) by pushing the energies to where S nearly vanishes: S 17 times too small at d=.05 (f1copies.log).
F3 form dead as settled (it is F1 there). From a start on the lone trio it is as close as no loss at all (step0.log); that does not save it.
F2 form dead on M2: the ride couples a wave's two quadratures, (-A_x A_y)_+ R_z > 0. The card's "passes M2" contradicts its own "F2 counts all of it". F2 also gives P = R by build (A enters as A_x A_y), against .32-.62.
Claim parked: the three fail for two or three different reasons, and no gross transfer is defined. The net give-away rate, as a measure of the carried loss, is stopped by the line's test.

**E.** All forms dead on M5, by hand, exact: newcomers with mean zero, independent, pushing nothing add only A<w w' u u> = 0 to dT/dt, while Gamma^2 gains sum g_p R_p at once. The card's "M5: yes" tests that T does not jump; the row asks that dT/dt does not.
The common test says the same apart from M5: P and R have the same carrier gradient at every instant and keep .18 and .80. On the lone trio Gamma = 0 (no outsiders): the form is then quasi-normal.
Claim dead: "at that moment" is the claim's own wording, so no form escapes. Assumption broken: carriers act on the exchange's rate at once, not through what they have built up.
Fairness: M5 also fails eddy-damped closures that work tolerably. It is still an identity, the claim says "exactly", and the second test does not depend on it.

**F.** A, B, C parked; claim parked. dT/dt = L T + S + D is exact (identity held in exact draws: miss .012, .006, .004 as the step is quartered, in the hardest case; ident.log). No rule moves D, so nothing is predicted.
The claim says "a further pair"; the forms also count the trio's own two members as a pushing pair (the card's M6). On a lone trio the words and the forms part.

**V.md.** M4 decides against it: no walls, homogeneous, uniform gradient out and back, total deformation fixed, duration to zero, viscosity and stirring negligible meanwhile. Linear motion returns every average, so folding back restores all, not none. The same for given large swirls reversed fast.
Outside M4: that part of a slow excursion cannot be had back. Untouched, and the common test fits it (R ends below 1). The test also contradicts "none" at a finite duration: the largest pull of R at age .5 is that of age .25, yet s_F goes .60 to .86 (S=1) and -.02 to .54 (S=3); relabelling caveat applies.

## Step 0 (one trio, losses 5,1,1, each swirl stirred in turn, exact draws, t 0-6)
| form | rms error of T, three cases | fourth averages |
|---|---|---|
| E (no outsiders: quasi-normal) | .0009 .0019 .0017 | not supplied |
| D F1 | .0036 .0071 .0074 | not supplied |
| D F3 | .0008 .0016 .0015 | not supplied |
| D F2 | .0020 .0026 .0028 | not supplied |
| T = 0 | .0107 .0170 .0180 | |
The unstirred swirls die by t=4, so this is a short transient and tells little. A, C: no number without positions or carriers. F: exact by build. B: theta only from the exact reversal.

## Where lines.md does not hold, or leaves a gap
1. A, form A: the uniform-sweep sentence (above).
2. C: section 0 calls P "finer-grained" (it is the coarser) and stops C only for losses within 1.25, so a reversed order passes; section 3 calls the pair a hint only. I followed section 3.
3. D, F1: the root-of-departure route needs energies held off balance. Same result by another route; I did not replace the line, I added the run.
4. D, give-away row: partners and ages not stated; carriers counted here, both ways printed.
5. S=3 saturates (above). The decision ages were not stated.

## Not checked
Card A's, C's and D's own runs and net tables; the card's "pairs with whole memory" columns; C's F1 and F4 by computation; no 3-D, no walls. D's F1 in a finite net of different trios (only alike partners). Rows M1-M8 only where a verdict or a card's entry depended on them. One direct many-copy draw only. No closeness figure decides anything here, so "all energies equal" and "pairs" stand only where named.

## Programs (copy *.py.txt to *.py in one directory; net.c.txt builds with gcc -O3 -march=native -ffast-math -x c)
mknet, net.c, rd, an (common test: common_dt010, common_dt005 logs), check (code checks), lone_reversal, step0, ident, dia, diacurve, copies, neareq, f1copies.

## Choices where lines.md leaves the set-up open (written before any run)
- Common test waves: every whole-number wave with 25<=|k|^2<=64. Stirred: 25<=|k|^2<=36, equal white power per wave, one level for all, set from a pilot so that carrier-free rms vorticity is 1.
- Time step: two-stage (Heun) with the viscous factor taken exactly; stirring added as the exact damped increment; the .01 run uses the sum of two .005 increments.
- Carrier: stream function a[cos(Kx+f1)+cos(Ky+f2)], a=S/K^2, so rms carrier vorticity = S (taken as "rms velocity gradient"). Phases uniform per draw; N draws new ones every .25.
- Flux: energy passed by small-small trios from |k|<6.5 to |k|>6.5, mean over draws.
- Decision number per net: s_F = sum of flux (carrier on) / sum of flux (off) over ages .5,.75,1,2 (.25 is left out: there R and N are P by build). Each age is printed. e = standard error over 8 batches. e<=.025 asked per net.
- s_tri: sum over small trios and the same ages of Re(T_on conj T_0), the two from independent halves of the draws, over the same with T_0 in both.
- sigma (claim D): per wave, sum over its partner pairs (carrier partners included) of max(0, -energy rate to it)/(2 its energy); "Sum sigma" = mean over small waves, over the same ages. Small-partner part printed too.
- Differ/same: judged on P against R, N, Q, Q' at both strengths, mean over nets, error = spread of nets/sqrt(nets) and batch error, the larger.
- Step 0: start Gaussian, unit energies; the stirred swirl gets noise power 2d (energy 1 uncoupled), the others none; exact = draws.

## Final word
00:32 UTC, 30 December. The key is open; I read the four replies and Valgerd's program and logs, not the other examiner's folder. Screen-grade.

### 1. Does the common test measure forgetting? No.
**Yes, the flux rises.** My triad code (not the grid code Valgerd used), 708 waves 1<=|k|<=15, 4 nets x 2048 draws, S=1, ages .5-2; couplings agree with a grid computation to 2e-13; steps .01 and .005 agree to .002.

| share against no carrier | P | R | Q |
|---|---|---|---|
| flux across 6.5 (error .003-.022) | **1.27** | **1.08** | **2.10** |
| Valgerd, |k|<=15, 512 draws | 1.18 | 1.10 | 2.09 |
| flux across 9 | 4.51 | 1.23 | 3.96 |
| same trio's exchange, s_tri, all trios (+-.02) | .15 | .74 | .28 |
| s_tri, trios inside 5-8 (+-.05) | .10 | .71 | .21 |
| shell net of my first run: s_tri / s_F | .03 / .18 | .67 / .80 | .25 / .48 |

A loss cannot read 1.3 or 2.1. With the set open, the carrier drives energy into new waves and changes what feeds the small-small flux; in the shell the cut hid that. **The flux measure gets no weight**, and the shell numbers are not a measure of loss either.
s_tri behaves much the same in both sets (it is unchanged by a uniform ride). But lines.md did not let it decide, it counts passing between trios as loss, and the source moves too (energy in 5-8: .76 under P, .93 under R). It is a hint, no more.

**So every verdict of mine that rested on the carrier test loses that ground.**
- A (O2): "alive" rested on it alone. Now **no decision**.
- D (S2): the give-away-rate stop rested on it. **Withdrawn.** F1, F3 stay dead on the many-partner memory, F2 on M2: none used the test.
- E: dead on M5, exact. The second ground (P against R) is withdrawn as a ground.
- V2: dead on M4, exact. My finite-duration remark (.60 to .86) is withdrawn as a ground.
- B (T2), C, F: never rested on it.

### 2. Per idea
| Idea | Forms | Claim | Ground that carries it |
|---|---|---|---|
| O2 (card A) | A, B, C parked | **no decision** | no positions, no coefficient; no sound test of the claim yet |
| T2 (card B) | A, A2, B, C, G dead | **dead** | exact lone trio; many-partner pair equations (1.095, 1.234) |
| S2 (card D) | F1, F2, F3 dead | **parked** | F1/F3 memory grows as 1/d; F2 fails M2; no third definition |
| A (card C) | F1 dead; F3, F4 parked | **parked** | F1 has a border; nothing closes F3, F4 |
| V2 | none | **dead** as worded | M4 |

- **T2's two readings.** The card wrote the mean-age one ("theta ... is g's mean age, equals int g"): that says something and is false. Read as the area it is T/B by definition and says nothing; that would be another claim, adding no equation. Dead stands. Arnora's lifetime-scatter figures I did not recompute.
- **F1's route under S2.** Svala and I agree: T = O(d), energies move to where S nearly vanishes, memory 1/d. Their d T/S -> .2896; my logs give .290. The line should be reworded so; no verdict moves.
- **The size pair, for A and for O2.** It decides neither. For given carriers the paths scale exactly (K x(t) depends on S t only), so a reading along paths gives P = Q: my "Q about as P failed" and my hint against net separation were read off a flux that is no loss measure. s_tri still splits them (.15, .28): finite size, passing between trios, or a different source, not separated. Hallbera's averaged local reading (84%) I did not rerun.
- **Valgerd's "no positions".** Agreed: form A stays parked.

### 3. What a sound test of "lost to carrying" must hold fixed
1. The source: the same feeding, age by age, with and without carrier, or its change taken out and shown.
2. The waves: nothing the carrier moves may leave the set; the answer must stop moving as the set grows.
3. What counts as the same trio (paths, places, or an invariant sum), said before the run.
4. Zero cases: a uniform ride, and a uniform deformation run out and back, must read no loss.
5. A reading that can exceed "nothing lost" is not a loss reading.
6. Compare carriers with equal history along paths, or against that local reading on the same net, not by size alone.
7. Small swirls' energies and own couplings: held, or reported beside.

Not checked: |k|<=21; S=3; N and Q' with all waves; settle longer than 10; one code of mine for point 1.
Programs and logs: mkfull, fan, fcheck (.py.txt); full_dt010, full_dt005, fcheck (.log.txt); net.c.txt as before (run mask 705).
