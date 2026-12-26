# Which swirl interactions shape the mean flow near a wall? Plan (Calliope, 2026-12-26; FROZEN WITH CONDITIONS by Evadne: the judge's E1 to E5 at the end hold wherever they differ from the text)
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

# In force on top of the plan: the judge's conditions, word for word (2026-12-26, [report](gate.md))
**E1** (added to section 2, before the marks): "Block averages follow each other and may be correlated. r is the correlation of neighbouring blocks of ln U', pooled over the 25 heights and all marked runs of the grid, each run's own average taken off, plus 1/(number of blocks); r is at least 0. Before the redraws each block's distance from its run's average is multiplied by sqrt((1+r)/(1-r)) times (Student's 97.5% factor for that run's blocks)/1.96. This replaces the widening in the program, holds for X, Q, R and all differences, and r is printed. If r is above 0.7, the grid gives no word. The self-test is repeated with block correlation 0 and 0.5 and must hold the known X and Q in at least 87% of cases. The error of S's rms is its 95% half-width over 1.96."
**E2** (replaces the order and grid B's times in section 3): "Order: A's marked runs (base, all and seven classes x 0.7 and 1.3); B's marked runs; then on A only the edge and long-box controls, then all weight-0 and removal runs. B averages 80 (base 160), thrown away 12. Grid B has no weight-0 or removal runs. A grid whose marked runs aren't all finished by the stop gives no word."
**E3** (added to the marks): "If a x 0.7 or x 1.3 run of a class dies, blows up or fails the balance, that class is 'can't tell', no class is called first, and there is no sum check. If this happens to an 'all' run or the base, there is no mark on any class. Such a run isn't repeated with other settings. Controls are read on grid A alone, with S from the short box and the same intervals; a word changes if the control's word differs from the class's word on grid A. In the drain row nothing is called 'agreeing': the curves are shown side by side without a word."
**E4** (replaces section 5's first three points; the last sentence is added to 'May not be said'): "**A class first in shape:** 'In this small box at Re_tau 150, a small change in the strength of this class changes the shape of U' between y+ 5 and 100 more than the same change in any other class.' Idea teams may use it to decide what to look at first. This holds for SS too. **SWc or far_c first:** the same sentence, with 'carrying' named. It may come from breaking the common carrying of swirls, which no true flow does. **like_long small:** 'trios of neighbouring bands, longer than 35, matter little here', not 'like-sized waves aren't the hard part'. **Always said:** like_long and like_fine contain carrying as well as exchange, and like_long waves up to 8 times as long as others; Q is what isn't proportional to S; the finest band holds more waves on B than on A; the split belongs to the form (u.grad)u. **May not be said, too:** that an equation must have, or may leave out, a class because of this test; that one form is to be preferred to another; that a class is unimportant because its word is 'small here'."
**E5** (added to section 3): "Friction, bulk speed and U+ may be printed for the base run, after the row guard has been asked with the bulk number that came out. For weighted runs they are printed only as a ratio to the base, labelled 'not a true flow'. No number from these runs, true or weighted, enters, sets, checks or chooses an equation."

**Blow-ups and energy of the removal runs, and controls that fail:** ruled on 26 December by a second judge (Eluned), B1 to B5 in [blowup.md](blowup.md), in force with the plan. E1 to E5 are unchanged.

# Wording limits taken over from another ruling (Calliope, 26 December, about 17:35 UTC, before any run of grid B was read; grid A had been read)
**Why.** Bertrand's smallest box D (471 x 236 wall units) differs from the large box more than its plan said: rms v and w at y+ 5 are 17% and 14% too weak. Alaric's R5 (`judge/push_truth_library_CD_release.md`, 96d8a48) rules how a switch-off
experiment made *in D* may be worded. **These runs use neither D nor C:** the box is 565 x 339, between D and C (942 x 471), on other grids and with another program. So R5 isn't in force here word for word, and D's 17% says nothing
measured about this flow. Its reasons hold for any small box, so I take over its limits. No run, mark, line, order or E and B condition changes; these limits only take words away. My own reading, not a judge's.
- **L1, beside every result:** "In the flow in this box (565 x 339 wall units, Re_tau 150). Long motions are held by the box, and swirls near its wall may be weaker or stronger than in a larger box; how much isn't measured. Whether the response is the same in a larger box isn't known."
- **L2, not allowed:** "in wall turbulence", "near a wall", "in a channel"; a ranking of classes beyond this box; any distance between boxes used as an error bar, or as a reason to drop or keep a result. The mark "shapes the flow near the wall"
  is therefore printed in the report as "shapes U' between y+ 5 and 100 in this box". Its test is unchanged.
- **L3, ratios:** a weighted or removal run is told only as a ratio to this box's own base on the same grid (or, for G, the x 1.3 run to the x 0.7 run), with the error bars of both runs in the ratio. A removal curve without such a bar isn't quoted.
- **L4:** the longer-box control (SS and SWx only) is a second flow set beside the first. Agreement isn't proof for a larger box.
- The base check against the large box ([log](base_check.log)) covers the mean velocity from y+ 30 to 60 only. It says nothing on swirl strength at the wall and doesn't lift L1.
