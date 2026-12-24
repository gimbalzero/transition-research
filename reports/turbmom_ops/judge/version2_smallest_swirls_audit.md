JUDGE REPORT  mode=AUDIT  item=reports/turbmom_ops/ideas/v2_smallest_swirls.md  commit=8f475da
VERDICT: SOUND WITH LIMITS. The miss is real, reproduces, and is larger than the page says. What it points to is narrower than the page says.
Reason: my own program gives the same number; the source's own table puts the measured value at 0.52 to 0.57; but the miss hangs on one ingredient (viscosity inside the fading rate's own memory), which the page does not identify.

RULINGS
1. Same equation: YES. T, theta = 1/(sum of h + k^2) and h follow from steps 2 and 4 of the page without walls or shear; k^2 ln^2(q/k)(1-mu^2)E(p)/(4 pi p^2) rederived from C[a], viscosity in the memory included. Added and only partly said: a stirring shape (log-normal, width 0.3) that puts nothing into the memory. Harmless (ruling 2).
2. Numbers: RIGHT. Own program (angle instead of second leg, other panels, analytic Jacobian):
   | case | R_lambda | -S |
   |---|---|---|
   | 50 and 70 sizes | 263.5 | 0.6824, 0.6824 |
   | stirring size 0.03 to 0.0001 | 92 to 5505 | 0.6823 to 0.6826 |
   | stirring twice as wide; other shape; range ended at 5 or 12; start 2.5 times lower; quintic interpolation | 248 to 288 | 0.6823 to 0.6825 |
   - Balance 0.04% or better. -S from the transfer itself, without the steady-state formula: 0.6821; the neglected stirring term is 0.0003. The formulas for S and R_lambda are the source's (its 4.1, 6.1, table 1).
   - Lopsided trios: fine. Known limit rederived: h -> (1/30)/k^2 far down; found 0.0331 at k = 6.
   - Steady state: five very different starts reach the same state within 2e-11, and it is linearly stable. For a given E, h is unique (short argument: decreasing map, viscosity makes it a contraction). For E this is strong evidence, not proof.
3. Like with like: YES in definition, stirring at the large end and R_lambda. The band is TOO WIDE at the bottom and generous at the top.
4. Changes after the demands: both count as repairs. No demand was changed.
5. "No one strength mends both": HOLDS for one number on h, not for the reading attached to it (findings 2, 3).
6. Claims: at the end.

FINDINGS
1. [decides] The page used three fits and missed the source's table 2: -S = 0.519 at R_lambda 257 (k_max eta 1) and 0.569 at 268 (k_max eta 2, better resolved). The form is 20% above the second, 31% above the first. Eq. 4.2 (0.48) was fitted to data above R_lambda 400. The top, 0.63, takes the factor's error alone, though the source ties it to an opposite error of the power. Even 0.34 x 268^0.12 = 0.665 stays below 0.682. The failure doesn't depend on the band.
2. [limits] The size of the miss depends on R_lambda, because the form is flat and the measured value grows. Against table 2: about 11 to 13% at 429 to 446, 5 to 6% at 675, 14% at 1131 (coarser run). Fit 4.4 reaches 0.682 near R_lambda 970. "Too lopsided" is shown for R_lambda up to about 700; beyond that the lack of growth is the miss. The page reports the lack of growth but not this.
3. [limits] Where the miss comes from. In my runs h falls as 1/k^2 below the viscous size, because viscosity shortens the memory over which size change is gathered. At k = 1, h is 0.027 against 1 for viscosity. Leaving viscosity out of h's own memory only (diagnosis, not a repair, chosen after seeing the answer) gives -S = 0.596, inside the frozen band but still 5 to 15% above table 2. So "too slowly at the viscous end" is right, but the test hits this ingredient first, not the size-change idea as a whole.
4. [limits] No baseline is shown. The classical closure of the same type (h = 0.45 sqrt(int_0^k p^2 E), one fitted number; own run) gives -S = 0.510 with Ko 1.62: both inside. With 0.355: 0.564 and 1.38. So the miss can't be blamed on this type of closure or on missing bursts; it belongs to the form's fading rate. The baseline has a fitted number, the form has none.
5. [limits] The probe. Reproduced: 0.747, 0.682, 0.599. I extended it to factors 0.1 to 4: -S falls steadily from 0.83 to 0.50. -S <= 0.63 needs a factor of about 1.6 or more, Ko <= 1.7 needs 0.59 or less: no overlap. But:
   - "the whole fading law" is wrong: only h is multiplied, not the viscous part. Multiplying both by 0.5 and 2 gives 0.965 and 0.483, same conclusion;
   - Ko in the table is from the c^(1/3) rule, not from these runs, and the rows sit at R_lambda 212, 263 and 327. The page doesn't say so;
   - it is not in a committed log, so it can't be cited as a result.
6. [supports] Comparing Ko of the endless range is fair here: at R_lambda 5505 my k^(5/3)E is 2.03 at k = 0.003 and 1.98 at 0.01. It must not be read off at R_lambda 263, where there is no flat range; there it falls from about 2 to 1.5 by k = 0.1. The measured 1.5 to 1.7 carries no source on the page.
7. [minor] The missing k^2: the equation requires it, and check (0) would catch it. The stirring size: the demand fixed the R_lambda range, and -S is the same at 154, 263 and 438. The first program and its 0.11 are not committed, so the story can't be checked.
8. [minor] "Pushed before the program": commit order agrees (04:35:24, then 04:39:35), but the four minutes in between can't prove when the program was written. The page itself says it isn't blind.
9. [minor] Demand 3 is nearly empty: -S can't depend on stirring size once the ranges are apart. The committed "lowest k^(5/3)E" column (nan, 1.71) is no Ko and shouldn't be quoted.

MAY BE CLAIMED
- Fifth form: "In steady box turbulence at R_lambda 263 the fifth form gives -S = 0.68. Simulations give 0.52 to 0.57 there. It fails its own pass mark, by 20% or more against the source's table. With Ko = 2.03 against about 1.5 to 1.7 this is its second miss in the flow it was built from." The form as written is REFUTED as a quantitatively right equation for box turbulence.
- One strength: "No single factor between 0.1 and 4 on h brings both -S and Ko into their bands" (screen-grade, once logged).
- Main idea (an eddy is forgotten at the rate at which being carried changes its size): WEAKENED, NOT REFUTED. "In the one version tested, with viscosity shortening the memory in which size change is gathered, it fades the smallest swirls too slowly and the middle range too fast."
- Walls: UNTOUCHED by measurement. "A form that misses in box turbulence can't be the final equation; how it does between walls is unknown."
MAY NOT BE CLAIMED
- That the idea is dead, that every size-change rate fails, or that missing bursts explain the miss.
- That the form is too lopsided at every R_lambda.
- Anything about friction, slope, momentum, shear, rotation or walls, for or against.
- That finding 3's variant is a repair or a pass: it was found after the answer was known, and its Ko is still 2.03.

RAN: verify_logs on the script (OK); ss2.py at 0.5, 1, 2; own.py with a.py to f.py in this directory.
NOT CHECKED: figure 6's single points; sources for Ko; other simulations; the fourth form; uniqueness of E by proof; any wall flow.
