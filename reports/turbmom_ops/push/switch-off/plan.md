# Which swirl interactions shape the mean flow near a wall? Plan (Calliope, 2026-12-26; not judged, nothing run for its result)
**Runs:** an exact small channel at Re_tau 150, fixed force. One class of trios at a time gets the weight 0.7, 1.3 or 0. **How long:** grid A about 5 h, grid B about 14 h, 4 cores. **Decides:** a ranking of seven classes by what they do to the mean shear between y+ = 5 and 100, with intervals, or "can't tell". **It sets no number and chooses no form.** No closure is solved and no benchmark row is near (nearest by Re_tau 19.5% off; 150 is also Bertrand's speed). What is published already: [prior_art.md](prior_art.md).

## 1. The switch
    du_k/dt = (all terms with the mean, viscosity, pressure: exact) + P_k sum_{p+q=k} e(p; q,k) (-)(u_p . grad) u_q ,     p carries, q is carried, k is pushed

- **Energy stays exact.** For one carrier p, div u_p = 0 and no slip give an exchange between q and k only: what one gains the other loses. So any e with e(p;q,k) = e(p;k,q) keeps energy, *for each carrier separately*. Pressure does no work. The mean equation always holds the full -uv.
- **This splits carrying from exchange.** In a trio of a long wave L and two short ones, "L carries" moves energy between the short ones only: slow carrying lives here. "A short one carries" is what passes energy between L and the short ones. A uniform speed has no gradient, so taking out the second part leaves carrying by large slow swirls whole. The split goes by the form (u.grad)u; another form would share it out differently: a choice. Bertrand's program (u x omega) can't make it, hence my own.
- **Groups of waves:** 0, streaks and rolls (kx = 0); 1 to 4, waves with kx not 0, by wavelength along the wall 2 pi/|k|: over 140, 140 to 70, 70 to 35, under 35 wall units. Streak spacing (100) lies inside a band.

| Class | Trio | Carrier |
|---|---|---|
| SS | three streaks/rolls | any |
| SWx | streak + two waves | a wave: streak and waves exchange |
| SWc | the same | the streak: bends and carries waves |
| like_long | three waves, bands at most one apart, none under 35 | any |
| like_fine | the same, at least one under 35 | any |
| far_x | three waves, bands two or more apart | a short one: long and short exchange |
| far_c | the same | the longest one: carrying |

Each trio without the mean is in exactly one class. All four wave-only classes at 0 is the published restricted model.

## 2. Reading: strength told from shape
At fixed force -uv + U' = 1 - y exactly, so the stress is nearly pinned and all news is in U'(y+).
- Response of a class: G(y+) = [ln U'(weight 1.3) - ln U'(weight 0.7)] / ln(1.3/0.7), at 25 heights even in log y+, 5 to 100.
- The same with *all* classes weighted is S(y+). That is a pure change of strength: with w = c u' the swirls obey the true equation, and only the mean sees another stress.
- Split G = X S + rest. **X** strength; **Q** = rms(rest)/rms(S) shape; **R** = rms(G)/rms(S), R² = X² + Q². The noise's own share is taken off the squares.
- **Sum check:** to first order the seven G add up to S.
- Weight 0: ln(U' without/U' base), told beside it and not ranked, since a flow can die or change its kind.

**Marks, for each class, on grid A and on grid B, 95% intervals (blocks of 5 time units h/u_tau, 2000 redraws):**
| Word | Needs, on both grids |
|---|---|
| shapes the flow near the wall | Q wholly above 0.15 |
| changes strength only | Q wholly below 0.15, and X wholly above 0.15 in size |
| small here | R wholly below 0.15 |
| **first** in shape | "shapes", and Q's difference from every other class wholly above 0 |
| can't tell | all else |

Two classes are ranked only if their difference excludes 0 on both grids, same sign. 0.15 is about one seventh, the share each of seven equal classes would have: my choice, before any number.
**No mark at all if:** S isn't above 0.1 in rms, or its rms isn't at least five times its error; the base mean U+ differs by over 2% between grids at 5 < y+ < 100; the stress balance of a run is off by more than 0.03 (that run only). **If the sum check's R is wholly above 0.3,** responses aren't additive: words stand for these weights only and no shares are quoted.
**Told beside it, no mark:** base U+ against Bertrand's large-box average at the same speed (another program), expected within 3% for y+ < 60. A larger miss is reported; the words then hold "in this small box", and I look for its cause before the report. If theirs isn't ready: "not checked".

## 3. Runs
Box 1.2 pi x 2 x 0.72 pi (565 x 339 wall units; healthy to about y+ 100 by the 0.3-width rule, from memory).
| | waves kx, kz | heights | step | thrown away | averaged | start |
|---|---|---|---|---|---|---|
| A | 0..15, -17..17 | 73 | 0.003 | 15 | 80 (base 160) | seed 1, 40 units |
| B | 0..23, -23..23 | 97 | 0.002 | 12 | 50 (base 100) | seed 2, 40 units |

2/3 rule in x and z, single precision for products, double elsewhere. On both grids, in this order: base; all x 0.7, 1.3; seven classes x 0.7, 1.3; seven x 0; then restricted model, far_x and far_c both 0, finest band held at zero.
**On A only, controls:** like_long and far_x with band edges 1.5 times longer; box twice as long with SS and SWx (kx = 0 is then a narrower set).
Averages are fixed; nothing is extended after a look. "Died" (swirl energy under 0.02) ends a run and is told. No reading before a grid's marked runs are all done. Stop at 27 December 05:00 UTC: what isn't done then is "not run".

## 4. What else could give the same picture
| Rival | How it is told apart |
|---|---|
| Change of strength | X against Q |
| Broken carrying | far_x against far_c, SWx against SWc; far_x = 0 against both = 0 |
| The class was only the drain of energy | finest band held at zero against like_fine = 0 and far_x = 0. If these agree, the word "drain" goes with it |
| Flow died or changed kind | small weights carry the ranking, not removal |
| A class is large, not special | the ranking is of the whole class; the number of trios isn't divided out. Said in the report |
| Where I drew the bands | edges x 1.5. If a class's word changes, the word gets "for these bands" |
| Box: "kx = 0" is all that is longer than 565 | the longer box. If SS or SWx changes its word there, "for this box" |
| Slow drift | stress balance |
| Program | trio sums against a double loop; energy class by class; growth of known waves; order in time; resume ([log](check_program.log)) |
| Chance | blocks, other seed on B |

## 5. What each outcome means
- **An exchange class first (SWx, like_long, like_fine, far_x):** an equation must get this exchange right before the others. Idea teams test there first.
- **A carrying class first (SWc, far_c):** the shape hangs on how swirls are bent and moved. A form that treats carrying as a mere phase would miss it.
- **like_long small, SWx large:** near this wall like-sized waves aren't the hard part, against our present leaning. Not so for higher speeds.
- **Several share it, or can't tell:** no class may be left out by appeal to this test.

**May not be said, whatever comes:** anything on the log slope (there is no log layer at 150); that a form is right or wrong; that a class is "the cause" of the shape (a response is not a cause); a value for any equation; higher speeds.
