# Plan: does the scattered part come back where the exact answer dies? (Gudrun, design, second version; 27 December 2026)
Claim: `push/next-form/page.md` at 9e3086d7, (3) to (8), which Eberhard judged right as printed; with full answers it is a closure. For the judge's gate; the test isn't run. **14.7 at S = 8 isn't the premise:** there the partners' energy grew 27 times; held, the last value is .2 to .64. Line sizes are our choice, not physics, made with section 8 in view.

## 1. The exact problem
Partners v = sum a_q(t) exp(i q(t).x), a_q(0) Gaussian and round, a_q(t) = g(t) Y_q(t) a_q(0): linear motion under U = (S y, 0, 0) with viscosity, times one known g(t) that **holds the partners' total energy at its start value**. A nudge b of wave k enters at t = 0:

    db/dt + U.grad b + b.grad U + v.grad b + b.grad v = -grad p + nu lap b,    div b = 0

**In words:** the full small answer of a flow U + v kept on its course by a given force. The nudge bends the partners too, so it isn't a passive dye; only the force doesn't feel it. With g = 1 it is the real equations at second order in v, not from fourth on (C2).
**Reading,** the form's own G: G(t) = P_k(t) < e^{-i k.a} [ b + (d.grad) v ] >, a = place at birth, d = shift of the path by the nudge. b at places moving with U is read too. Every v is also run as -v. The energy history, total and by component, held and not, is printed with every table.

## 2. The form for exactly this problem
- (3) to (8) over the same waves, C_q(t,r) = g(t) g(r) Y_q(t) R_q(0) Y_q(r)^T, no made-up fading. **Holding the energy changes one term: B_q becomes B_q + g'/g.** Without that the second order is wrong by 13%, with it right to 1e-6 (checked).
- G_m is *solved* for all births and box waves |n_i| <= 5 (again with 4); beyond, linear motion.
- **"This choice"** = as printed: G_k and G_m full inside. It is run with C_q as given and with C_q = G_q R_q (the page's (2)); on paths neither is exact past second order, so both must miss.
- **"The other choices":** all are equally exact at second order, and there is no end of them. Run: every mix of full or linear for G_k inside, G_m in S, G_m in j, partners in S and Z (16 with the printed one); G_k carried back without history; fixed places, against the fixed-place reading. "Every choice" can't be shown by running choices. Only C3 speaks for all.
- **Cap: the main line speaks of the form without it.** "Nothing bounds it" is true only there. The form with 1c's cap is run beside it with words of its own. It needs the nudged wave's own average, so each draw of the main run carries one more field, random on all waves, read on paths; that average is handed to the cap exactly, which favours it. The exact G must obey the same bound: a check.
- *Beside it:* 1c's h, h from (5), linear motion.

## 3. Setting
k = (1,0,1), 40 partner pairs (all n² up to 6), equal energy, nu = .02. **One strength:** summed first loss without shear = 2, so 1/e near t = 1. tau0 = where half the trace of the exact S = 0 answer is 1/e, read first; then S = 1, 2, 4, 8 over tau0, never changed. S times the run's *own* lifetime is printed, and words about walls use that. Ages to 2 tau0 count; 3 tau0 is shown.

## 4. The one main line: S tau0 = 8, energy held, no cap, this choice
**E = largest stretch of (G_form - G_exact) over ages .25 to 2 tau0, divided by the largest stretch of G_exact from age 0 on.** Bars 95%, by redrawing pairs, noise's upward push taken off.

| E | Fixed words |
|---|---|
| lower end >= .5 with both partner averages | "This choice, without cap, is dead for strong shear." |
| upper end <= .25 with both | "Not killed here." Never "right", "bounded" or "serves at walls" |
| else, or a failed check, a bar above .15, a control that says so | "No decision." |

*Added after "dead", never instead:* another choice has its upper end <= .25: "only this choice is dead; that one is a hint and needs a fresh test". All others lower end >= .5: "so are the 17 others tried". Else: "choice or core not decided". With cap the upper end <= .25: "the cap saves it here"; lower end >= .5: "the cap doesn't save it". 1c's h has the smaller E: "the scattered part makes it worse here".
Shown only: E for S tau0 = 0 to 4 and k = (0,0,1), largest stretch, half the trace, single directions. Linear motion is no bound. Nothing follows for weak shear.

## 5. Known answers first (a miss stops the run)
1. Exact program, one weak pair, with and without g: second order to 1e-4. Form program, all pairs at 1/16 strength, S tau0 = 8: second-order part to 1%, for every choice.
2. No partners: linear motion, 1e-6. Uniform random wind: path answer 1, fixed-place answer exp(-(k u t)²/2).
3. S = 0, nu = 0: dG/dt = -h G. S t³: the judge's three shells. *Kaneda's settled constant can't be had with given partners.*
4. Exact, 24³ against 32³ on 20 pairs: mean within .05; half the step: .01 on every draw. Form, 40 against 80 ages, both wave cuts: .05.

## 6. Rivals of a miss, one control each
| Rival | Control | "No decision" if |
|---|---|---|
| C0 the set-up: partners' energy | g = 1, energy free | never; it is reported, and no words rest on it |
| C1 few waves: one pair met again and again | 13 pairs (n² up to 3), same first loss | from 13 to 40 pairs E falls by more than half its height above .25 |
| C2 given partners, a force blind to the nudge | same starts, v from the full equations with the same total energy held | this exact answer lies nearer to the form than the first exact one does |
| C3 pair averages can't know it | same R, amplitudes of fixed size, only phases and directions drawn | the exact answers differ by >= .25: then **no** pair form, in any choice, serves here |
| C4 cut of ages | last age 1.5 and 3 tau0 | the word changes |
| C5 rare draws | below | less than 1 tau0 of ages is left |

**Fat tails.** b grows like exp(strength x time) with Gaussian strength, so rare draws may rule late ages. Signs: halves apart beyond their bars; bars not falling as 1/sqrt(draws); the strongest 1% of pairs making more than .1 of the average. Then only earlier ages count. C3 has thin tails. **Trap, seen:** too long a step blows up and looks the same, so a wild draw is rerun at half the step. None is dropped. *Recurrence:* sheared waves don't return; at S = 0 they can, which is only shown.

## 7. Predictions for the main line, and cost
| If true | form | 1c's h | exact largest stretch | seen in |
|---|---|---|---|---|
| scattered part comes back, flow doesn't (45%) | .9 (.5 to 2) | .3 (.1 to .6) | 1.3 (1 to 2) | C1 to C3 change little |
| comes back a little (25%) | .25 to .5 | .3 | 1.3 | "no decision" |
| dies as the flow does (20%) | below .25 | .2 to .5 | 1.3 | "not killed" |
| growth is real (10%) | .3 ± .2 | above .7 | above 2 | C2 grows too |
| few waves; given partners; rare draws | above .5; any; bar above .15 | any | any | C1; C2; C3 |

Bars about .05 to .1: they part the first line from the third, hardly the second from its neighbours. Holding the energy makes the test fairer and weaker.

| Minutes on 4 cores (measured 4.5 s a draw at 24³, 1.3 s at 16³ for 60 steps; 150 assumed) | |
|---|---|
| Known answers; S = 0; fix S | 6 |
| **Main, 24³, 200 pairs, with the field for the cap**; net and step | 28 + 9 |
| Form, all choices, cap, all S (counted, not timed; program in C) | 25 |
| C0 to C3, 80 pairs each at 24³ | 32 |
| S tau0 = 1, 2, 4 and k = (0,0,1), 16³, 100 pairs, hint-grade | 14 |
| **Sum** | **114** |

**Only half an hour:** S = 0, main with 150 pairs without the cap's field, this choice, 1c's h. A hint, not a verdict, but it tells most. If time runs over, the last line goes first, then C0. Programs, seeds and lines are committed before the first S = 8 draw; saved every 20 pairs.
**Not separated by any run here:** partners already sheared at the nudge, their birth and forgetting, no slip, curved U. A kill is a warning for walls, not a proof. Nudges in our own channel A above y+ 30 would tell.

## 8. Seen
- Eberhard, S = 8, page's wave, partners' energy held, made-up fading: last value .20 or .64, peaks 1.41 and 1.38; h .00. LRA-T 9.10 to 9.13: answers diverged by age 1 to 2, partly wall-edge numerics, one growing direction inside.
- **Mine, a neighbour** (S = 3, k = (1,1,1), 6 pairs, nu .03), largest stretch at t = .5, 1, 1.5, 2; exact from 30 pairs, bars .04, .1, .11, .11; G_m *given* a made-up fading, not solved:

| | energy free (grows 2.75 times) | energy held |
|---|---|---|
| exact | 1.24 .46 .23 .10 | 1.26 .57 .31 .17 |
| form, fade time 1 | 1.22 .40 1.06 .98 | 1.24 .49 .82 .91 |
| form, fade time .6 | 1.22 .41 .51 .46 | 1.24 .51 .35 .38 |
| h from (5) | 1.26 .64 .34 .17 | 1.28 .71 .39 .21 |

- Held, the distance from exact over the exact peak is .68 or .29 by the fading put in, .33 for h. So the comeback isn't only the energy's doing, and it hangs on the bent swirl's answer, which must be solved. **A hint, no evidence.**
- Exact program against second order: 3e-7 to 9e-6. 16³ to 24³: means .04 to .05 apart from t = 1; 24³ with 60 steps blew up at t = 2. Spread .6 a pair. S = 0: 1/e near t = 1.07. Nothing was run at S = 1, 2, 4, 8 or for k = (1,0,1). Programs: `truth.py`, `weak.py`, `feas.py`, `near.py`, `held.py`.

## 9. The next two by power to kill (not designed)
**Round steady box with its own fading.** Solve (1) to (8) without shear, stirring given, viscosity lowered.
Kills if there is no steady state, averages go negative beyond the net's error, or Kaneda's constant doesn't return.
Nothing is made up there; but shear, the form's new part, is silent.

**Weak shear with exchange.** First order in S on that box, partners' own change included: memory readings, then momentum.
Kills if the turning reading isn't above zero, or momentum misses .44 to .76 (1c gave .243 and .385).
The xy and direction readings were known to the author and can't count; momentum rests on one simulation.

## 10. Conditions of the gate, in exact words (Osgood, `judge/push_strong_shear_gate.md`, 4429c099). Entered by Gislind before the first draw with shear at this wave. Where they differ from sections 1 to 9, they hold.
1. "C_q = G_q R_q is run as C_q(t,r) = [g(t)/g(r)] G_q(t,r) R_q(r) for t >= r. A pair with m = 0 contributes nothing; the zero wave moves by exp(-A t) and has no scattered part."
2. "E is read at ages .25, .375, ... 2 tau0; stretch is the largest singular value of the real part. *Plain* reading: from all pairs. *Two-half* reading: age and the two directions of the largest miss are picked on one half of the pairs and read on the other, then swapped, and averaged. Lower end of E: two-half miss over plain exact peak. Upper end: plain miss over two-half exact peak. Ends are the 2.5% and 97.5% points of 2000 redraws of (v, -v) pairs within each half. The bar is half the distance between the ends."
3. "20 pairs are run at 24³ and 32³ with the same draws. The 95% upper end of the mean difference, over the exact peak, is the net error; it is printed apart and must not change the word when E's ends are moved by it either way. Ages where it exceeds .15 don't count." This replaces "mean within .05".
4. "The strong-shear word needs E at S = 0, same strength, upper end <= .25. Otherwise a miss is called: 'misses at this strength; shear not shown to be the cause'."
5. "C0 to C3 never change the main word; each adds its own sentence. C4 may cancel only 'not killed here', never a miss. C3's sentence needs a lower end >= .5 for the difference of the two exact answers over the exact peak: 'No rule that sees only pair averages comes within .25 of both kinds of partners.'"
6. "Fat tails: an age stops counting, with all later ones, if leaving out the two strongest of 200 pairs moves the mean by more than .1 of the exact peak, or if the two halves differ there by more than twice the bar of their difference. If less than 1 tau0 is left: no decision. A draw is rerun at half the step if its stretch exceeds 5 or isn't finite, until two steps agree within .01; the number of reruns is printed."
7. "tau0 is the first crossing of 1/e, straight line between ages .05 apart, from one S = 0 run of 100 pairs with a committed seed. tau0, S and strength are committed before the first draw with shear at this wave."
8. "The form program must first give the reference case below to .001, all entries, both averages."
9. "Beside every word stands: 'The lines .5 and .25 are our choice, made after a neighbouring case had been seen.'"

**Cut by the coordinator (Ada, 27 December, 03:35 UTC):** the cap and its field, S tau0 = 1, 2, 4, k = (0,0,1), C0, ages to 3 tau0. **Order:** S = 0, main line, net check, C3, C1, then C2 and the other choices only if time is left. S tau0 = 8 is run once.

## 11. Details decided by Gislind, fixed before the first draw with shear at this wave
- **Programs** in `run/`, written from the equations: `exact.c` with `exact.py`, `form.c` with `form.py`, `base.py`; runner `run_exact.py`; reading `verdict.py`; known answers `ka_*.py`, logs in `run/logs/`.
- **Path reading.** The nudged shift is followed along true fluid paths from a grid of 16³ birthplaces, whose origin is drawn afresh for every draw. What the grid can't hold then averages to zero instead of leaning. A reading by undamped fields on the box's net (as in `truth.py`, and in my first version) isn't converged for single draws beyond age 1.
- **Draws.** Pair i of a run uses the seed [seed, i]. Net 24³, waves |n_i| <= 10 kept, no aliasing. Main line: 200 pairs, seed 8001, 96 steps to 2 tau0. S = 0 for tau0: 100 pairs, seed 20261227, 100 steps to 2.5. C3: 200 pairs, amplitudes of fixed size, seed 8003. C1: 200 pairs, seed 8013. Net check: pairs 0 to 19 of the main line again at 32³ with 24³ birthplaces, same origins. (The plan had 80 pairs for each control; the program is faster than counted.)
- **S = 0, condition 4:** E from the same 100 pairs, ages by cubic spline between ages .05 apart.
- **tau0 = 1.1261** (95% 1.098 to 1.154), first crossing in the S = 0 run; so S = 7.1042 and the last age is 2.2522. Strength e = .030604 a wave. A first S = 0 run, with the unconverged field reading, was thrown away unread. The committed S = 0 run used a 6-point interpolation kernel (error about 1e-5); all later runs use 8 points (1e-6).
- **Form.** Waves |n_i| <= 5 and 80 ages to 2 tau0; against 48 ages and against |n_i| <= 4, each within .05 of the exact peak.
- **Known answers, before the first sheared draw:** all met. First try of the weak-strength check at S tau0 = 8: 1.3% for every choice alike, line 1%; the cause was the extrapolation from amplitudes .3, .2, .1; from .1, .05, .025 it is .01%. "Carried back without history" is right for one wave alone but not finite in the coupled net, so it can give no E.
- **Half the step:** pairs 0 to 7 of the main line at 192 steps, line .01 on every draw.
- **Reading.** Halves: pairs 0 to 99 and 100 to 199. "Two strongest pairs": the largest stretch of the pair's own answer at that age. "Bar of their difference": the 95% point of the stretch of the redrawn difference about its mean. Peaks of the exact answer are taken from age 0 on, at the ages of the reading and at every eighth of tau0 before. Net error: 95% point of the stretch of the mean difference over 2000 redraws of the 20 pairs. A bar above .15 gives "no decision", as in section 4.
- The word needs both partner averages. E is printed for all ages that count.
