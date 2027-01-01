JUDGE REPORT  mode=DERIVATION  item="Does a wall's flatness turn with a streak?" (push/turning-at-wall/, Ada-0101-17); brief ruling on push/box-and-wall/page.md (Ada-0101-16)  commit=96c03dce
Judge: Gerberga. [O] my own algebra or run, [R] read in committed files. Heights in 1/k, lives in 1/S.

**VERDICT: SOUND WITH LIMITS as one worked example; nothing to freeze.** The integral is right: a second program with other unknowns gives the same numbers. Three things don't hold as worded: that -<v'w'> is "the push on the roll" beside a wall; that "only the shear-made part can turn"; and the general reading (push per energy, "overrates about twice", sign at every height), which rests on choices that nothing forces.

| Claim | Ruling |
|---|---|
| Turning rule, sign, far from walls | **upheld**, with its known conditions |
| -<v'w'> is the push on the roll, beside a wall | **not upheld** |
| <v'w'> = 0 at birth and at first order in time | **upheld, exact**, for births named in finding 4 |
| Set-up, program, numbers at S T = 4 | **upheld** |
| Reading by the lines (.55, no word) | **upheld** |
| Push keeps its sign at every height and life | **upheld for these births only** |
| "Only the shear-made part can turn" | **as an equation refuted; as the main cause at short life supported; for later lives not separable** |
| "Push per energy hardly knows the wall" | **this streak shape only** |
| "Overrates about twice" | **this case only: 1.1 to 2.8 times elsewhere** |

## FINDINGS, most serious first
1. **DECIDES (words). Beside a wall -<v'w'> isn't the push on the roll.** The roll's vorticity is driven by [O]
   (d2/dz2 - d2/dy2)<v'w'> + d2/dydz(<v'^2> - <w'^2>).
   Only the first piece survives in even free fluid. With this streak the shear varies across as A cos(bz), so the flatness does too, and it changes with y. Both extra pieces are of order b, the kept one of order b^3: **the wider the streak, the less <v'w'> tells.** Work done on a roll V = -y^2 exp(-y/m) cos(bz), which feeds the streak, S T = 4, b = .25, in units of what the full flatness would give by the turning rule [O]:

   | roll's height m | <v'w'>, the page's piece | its y-curvature | slopes of v^2-w^2 | whole |
   |---|---|---|---|---|
   | .5 | +.73 | +2.85 | -4.50 | **-.91** |
   | 1 | +.89 | +.30 | -1.33 | **-.14** |
   | 2 | +.92 | -.21 | -.17 | +.54 |
   | 4 | +.85 | -.32 | +.12 | +.66 |

   At b = .1, m = 1 the whole is -7.9; at b = k, m = 1 it is +.72. So a low roll under a wide streak is pushed *against* feeding it while <v'w'> keeps its sign everywhere. The force pieces were checked exactly: my streak run at b = .01 gives the same changes of <v'^2>, <w'^2>, <u'v'> as changing the wall's shear by 2%, to three digits. The page names neither extra piece. The roll shapes are mine; the point is that the sign isn't settled by <v'w'>.
2. **DECIDES (cause). "Only the shear-made part can turn" isn't what the model does.** There is no production of <v'w'> here: streak and shear enter the u-equation only. All of it comes through pressure, less viscosity; births give none. The same holds for flatness, which is also born. Balance for one crowd at its age, per mean energy [O]:

   | height, age | flatness: born | pressure | viscosity | push: pressure | viscosity | push/flatness, pressure parts |
   |---|---|---|---|---|---|---|
   | 1, age 1 | .46 | .24 | -.04 | .20 | -.02 | .84 |
   | 1, age 4 | .47 | .74 | -.56 | 1.02 | -.43 | **1.38** |
   | .5, age 1 | .84 | .20 | -.22 | .15 | -.02 | .75 |
   | .5, age 4 | 1.24 | .60 | -1.31 | .58 | -.22 | .96 |
   | 4, age 4 | -.01 | 1.00 | -.38 | .96 | -.38 | .96 |

   - *What makes rho small:* at ages near 1, the flatness put in at birth. Shown, not only argued. At age 4, height 1, viscosity has taken off more than was born, and the turned part is **larger** than free turning gives.
   - At viscosity .01 the last column is 1.12 (age 1) and 1.50 (age 4) at height 1, and 2.2 at height .5, age 4. So pressure-made flatness doesn't turn one for one near the wall.
   - Another subtraction, the same births without shear, gives push over the remaining flatness 1.95, 2.1, 2.5, 2.7 at height 1 for S T = 1 to 4 (5.6 at height .5, S T = 4), against .95 far off. Already 1.77 as S T goes to 0. The rule "push = shear-made flatness x g/S" fails on this count too.
   - After birth, which share of the remaining flatness is "the wall's own" depends on how one subtracts. The page is right to say "a reading, not shown".
3. **DECIDES (reach). The ratio and two of the three readings hang on unforced choices.** rho at height 1 over rho far, S T = 4 unless said [O]:

   | changed | ratio | | changed | ratio |
   |---|---|---|---|---|
   | page's case | .55 to .56 | | births that also keep no slip, layer .5 | **.90** |
   | S T = 6; 8 | .67; **.72** | | same, layer 1; 2; 4 | .65; .58; .55 |
   | viscosity .01; .1 | **.69; .42** | | births fading to no crossing, layer .5; 2 | .82; .68 |
   | free-slip wall, viscosity .04 | .68 | | streak of even slope, 1 | **.44** |
   | b = k; 2k | .55; .59 | | streak 1-exp(-y); y exp(-y/2) | .41; **.35** |

   By the page's own lines this spans all three wordings: "the wall's own flatness doesn't turn" (viscosity .1, three other streak shapes), the number, and "the claim is wrong in this form" (births with a thin no-slip layer). Direction (ratio below 1 at height 1) held in every case. At long life the ratio rises but hasn't come back to 1 by S T = 8.
   - *Sign.* With births that keep no slip the push is **negative** near the wall at short life: S T = 1, height .5: -.02 and -.13 per energy (layers 1 and 2), -.29 (layer 4, negative to height 1). Positive again by S T = 4. "Every height and every life" holds only for births that slip along the wall. Real swirls keep no slip.
   - *Push per energy, wall/far, S T = 4.* Height 1: 1.14 (page), .89, .82, .74 for the other three streaks. Height .5: .87 (page), **.34, .54, .49**. So "hardly knows the wall" belongs to a streak growing as y. The even-slope streak isn't a real one (it slips), but the two others keep no slip. Even on the page's own streak it falls to .67 at height .25, which out.txt shows and the page doesn't say.
4. **LIMITS (birth argument). Exact, for births mirror symmetric along x and across z, that ignore the streak.** At first order v and w feel shear and streak only through the pressure of 2S dv/dx and 2g dw/dx, each with one d/dx; wall and viscosity add none, so <v'w'> starts as (S T)^2. "Each shear term brings one d/dx" is wrong for the u-equation, harmless here. rho = 0 needs flatness at birth, and then holds at **every** height where some is left: at S T = 1 rho is .49 at height 2 and about 1.2 at 3, where births leave v^2 above w^2. Births that lean already, as from older swirls in a shear, aren't covered. "1 from the start" in free fluid is the limit of 0/0; the limit is right.
5. **LIMITS (turning rule).** Sign right: <v'w'> = -(<w'^2>-<v'^2>) g/S by turning the axes. Needs swirls small beside the streak, births and history without direction. I checked that the streak y cos(bz) doesn't spoil the wide limit in free fluid: the part of slope changing with y gives no <v'w'> at its own zero, by symmetry. Beside a wall it does count: that is the difference between .44 and .55.
6. **LIMITS (far check).** lines.md asks rho within 10% of the free value. Met at S T = 2 to 4. At S T = 1 out.txt has 1.27, 1.25, .99, .88, 1.19 from height 3 to 8, moving with the lid (.88 to .95 at 6). The page quotes only S T = 4 (".97 to 1.00"; .93 at height 3). The height-1 value isn't touched.
7. **MINOR.** Ledger: "Ratio .12, .29, .46, .54" are rho, not ratios. "Three times at half that height" and "b = k the same" are right. The stake was missed and said so. "Taught" in the ledger is worded as general although the lines gave no word.

## The set-up
Fair and correctly programmed: two directions of motion per wave, both signs of ky, one half of kx by reality, the other neighbour by mirror symmetry (hence Im, and the factor 2 in rho), ride, streak's slope in y and z, pressure by projection. Random birth places make +ky and -ky independent before projection: right. Equal lives under steady births = sum over ages: right. My program: wall-normal velocity and vorticity, cubic elements crowded at the wall, exact stepping, other wave grids.

| S T = 4, height | .5 | 1 | 2 | 3 | 5 |
|---|---|---|---|---|---|
| rho, page's output | .307 | .538 | .860 | .933 | .982 |
| mine, 612 waves (two rules agree) | .304 | .538 | .855 | .919 | .961 |
| flatness, page / mine | -.935/-.937 | -.689/-.690 | -.412/-.412 | -.352/-.354 | -.333/-.337 |

Ratio .55 to .56. At height .25 the page's two y-grids differ by 7% (.219, .205); that height isn't converged to 2%. The author's program replays (.539 on a coarser grid).

## Choices
*Owned:* births, one size, equal lives, b, viscosity .04, streak's shape, height 1/k from the lines. *Not owned as steering the answer:* births that slip along the wall; the streak's shape (it makes the reading on push per energy); -<v'w'> taken for the whole push. *Numbers:* none fitted. *Blind:* lines precede the output in the history (22408bbb, then 96c03dce).

## box-and-wall/page.md (Ada-0101-16), brief
- **"One drag ... falls (a)": the verdict is right near the wall, the reason is wrong.** In even shear with a wall, so without (a), the streak's stress -<u'w'>/g over -<u'v'>/S is 2.0 at height 1, 1.22 at 1.5, 1.05 at 2, .97 to .99 from 3 up (S T = 4, b = .05) [O]. The wall's own direction (b) breaks it. Above about two swirl heights it still held here, so "falls" needs a height.
- **"The exact demands carry over"** contradicts that same row: one of the exact statements falls.
- **"By this number the box is like y+ 30 to 50"** is right for viscosity .04 (about 33). For .02 it is about 21, so the reading covers one box only.
- Rows "holds" for sliding across and for an even ride along the wall: right for an endless flat wall; side walls end the first. Kicks: right as bookkeeping. "Energy kept by every trio" has no meaning beside a wall until the trios in y are named; the whole crowd's energy is kept.
- "Roll braked less, by pressure", scrambled trios, held streak, largest swirls: "open" is right. The ruler's numbers reproduce (9007, 5343, 3147, 2074, 1145, 569; 44). Its source is still missing, as the page says.

## WHAT THE RESULT MAY CLAIM
- "For linear swirls of one size over a no-slip wall in even shear, born by kicks that respect only no-crossing, equal lives S T = 4, viscosity .04 S/k^2, and a weak wide streak growing as y, -<v'w'> is .54 of (<w'^2>-<v'^2>) g/S at height 1/k against about .96 to .98 far off."
- "Births mirror symmetric along the stream give no <v'w'> at birth nor at first order in time, wall or no wall. At short lives this is why <v'w'> falls short of the flatness there."
- "In the variants tried, <v'w'> at height 1/k was .35 to .90 of the far value relative to flatness; the size depends on births, life, viscosity and the streak's shape."

## WHAT IT MAY NOT CLAIM
- That <v'w'> is the push on the roll beside a wall, or that the roll is pushed towards feeding the streak there.
- That only the shear-made part turns, as a rule or beyond birth; that the wall's own share at later lives is known.
- "Overrates about twice", "push per energy hardly knows the wall", "push and stress part ways", or "sign kept at every height", without births, life, viscosity and streak shape named.
- Anything for real near-wall flow, swirls acting on each other, mixed sizes, strong streaks, or any rule's score.

NOT CHECKED: the free value at S T = 8 from two-brakes beyond reading it; mixed sizes (one size only, though viscosity stands in for size in part); births that lean; shear changing with height; strong streaks. Streak shapes, the free-slip wall, viscosities, b = 2k and layers .5 (fading) and 4 were run on one wave grid of 112 waves, where the base case is good to 3%; layers .5, 1 and 2 (no slip), S T = 4 to 8 and the roll's work at b = .25 also on finer ones (b = .1 and 1: 84 waves). Values at a single age on coarse grids scatter more; the cause table was run on one grid (200 waves). `tools/verify_logs.py` doesn't apply (.txt programs). Literature. T0769 and the kicks' proof were not re-derived.
I wrote only in my folder (own.py, bud.py, a to k, u .py with outputs).

Ledger: change Ada-0101-17. judged: "with limits". outcome: "held in part". cause: "this form only". tested, add: "recomputed by a judge with a second program; births, streak shape, viscosity, lives to 8 and the causes varied; work on a roll computed." happened: "rho at height 1/k .12, .29, .46, .54 at lives 1 to 4 (far about 1); ratio .55, .72 at life 8, .42 to .69 for viscosity .1 to .01, .90 to .55 for births that also keep no slip, .35 to .44 for other streak shapes. With no-slip births <v'w'> has the other sign near the wall at short life. Push per energy is near the free value only for a streak growing as y." why: "shown: births bring flatness but no <v'w'>, nor at first order, and this rules at short life. Refuted as an equation: that only shear-made flatness turns; by life 4 pressure gives 1.4 times as much <v'w'> as its own flatness would." taught: "Beside a wall -<v'w'> isn't the whole push on the roll: slopes in y of <v'^2>-<w'^2> count as much or more for wide streaks and can turn the sign for low rolls." open: "the whole push on a roll that is itself a solution; births from older swirls; mixed sizes; shear changing with height; swirls acting on each other." proof: this report.
Ledger: change Ada-0101-16. judged: "with limits". why, add: "one drag falls through the wall's own direction already in even shear (ratio 2.0 at height 1/k, 1.05 at 2/k), not through uneven shear; the .02 box matches y+ about 21, not 30 to 50." Take out "exact demands carry over" as a general sentence. proof: this report.
