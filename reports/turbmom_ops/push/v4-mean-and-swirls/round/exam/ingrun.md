EXAMINER REPORT  mode=EXAMINE  commit=75e12a4d0
Ingrun. Paper stage, eleven seeds, graded against D1-D10 only. No measured number was used and no wall-flow solve was run (solve count 0). One small script covered algebra, quadrature and journeys (1.7 s, one core). Text only; no repository files written.

Marks: P passes (p = passes on the seed's words, no formula behind it). F fails as written. R = the closure is written as if c were 1; with c kept the swirl speed or amplitude becomes /c, the stress /c^2, so kappa/c. The placement of c is my reading, not derived in the seed. ? can't tell.

| seed | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 (open choices) | D10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 5.2 journeys | F | P | P | F | ? | ? | R | P | 8 | P |
| 5.1 span tension | F | P | P | F | ? | ? | R | P | 6 | P |
| 4.D touching eyes | ? | F | P | ? | ? | ? | R | P | 6 | P |
| 4.C balls | P | F | P | ? | ? | ? | R | P | 5 (+1 blank constant) | P |
| 3.4 ledger | ? | p | P | ? | ? | ? | R | P | 5 | P |
| 3.2 stacked eyes | ? | F | P | F | ? | ? | R | ? | 6 | P |
| 2.4 full capacity | ? | ? | P | F | ? | ? | R | P | 5 | P |
| 2.3 matrix | P | ? | F | P | P | P | P | P | 3 | P |
| 2.2 drift speed | ? | F | P | ? | ? | ? | ? | ? | most (equations missing) | P |
| 1.4 invariants | ? | p | P | ? | ? | ? | ? | P | 4 | P |
| 1.3 kicks and drag | ? | p | P | ? | ? | ? | ? | P | 4 | P |

**Failures. None contradicts a core; each is of the wording or form.**

- **5.1, D4.** The stress is linear in y at the wall, not y^3. For any mean profile, sigma_xy -> y <|n_x|^5|n_y|> integral_0^2H (U(z)/z)^2 dz. It comes from spans with a short end at the wall and a long one far away. The seed's own local formula, S^2 y(2H-y)<...>, is already linear.
  - Checked two ways: by the formula (integral 2.6667 for U = y(2-y)) and by the full double integral (sigma/y = 2.607, 2.661, 2.666 at y = 1e-2, 1e-3, 1e-4).
  - Repair: the weight must suppress lopsided spans, and viscosity must enter. Without nu, spans no longer than y still give S^2 y^2. Both are new choices.
- **5.1, D1.** sigma contains no nu and is nonzero in Poiseuille flow (the addendum says so). Repair: a viscous cost per span, a new choice. The core does not forbid it.
- **5.2, D4.** Near the wall w = Sy/(1+sqrt 2) and -<uv> = (w^2/2)<|n_y| sqrt(1+n_x^2)>, so y^2. Coefficient 0.2783 by quadrature over directions, 0.2785 by sampled journeys.
- **5.2, D1.** Journeys end at any shear, so there is no onset.
  - Repair for D1 and D4: viscosity has to act on the thrown momentum. That rewrites "coasts under the mean forces only".
  - I don't call the core dead: an added damping leaves "a thrown parcel whose journey ends" intact. It is the closest of the failures to the core.
- **3.2, D4.** psi = S y^2/4 with k ~ 1/y gives u, v ~ Sy, so -<uv> ~ y^2. The repair is no-slip and viscosity in the eye.
- **2.4, D4.** All sizes up to y full gives (S y)^2. The capacity condition is stated to be instantaneous and geometric, with no nu.
- **3.2 and 4.D, D2.** The half-width 2 sqrt(v/(kU')) and the flux condition contain no Omega. For spanwise-uniform waves, uniform rotation is only a pressure gradient. 4.D's "spin changes the vorticity that makes the eye" does not follow. Repair: oblique waves with their Coriolis dispersion, which is new machinery.
- **4.C, D2.** "Fully mixing the mean momentum inside it" contains no Omega, although the puzzle line claims an effect. Repair: say what a ball mixes in turning axes.
- **2.2, D2.** In a plane channel, uniform Omega leaves the gradient of absolute vorticity, against which pseudomomentum is measured, unchanged. Repair: rotation must enter the equation for c, which is not written.
- **2.3, D3.** The top eigenvector of <(u+W)(u+W)> is not U+W unless R(U+W) is parallel to U+W. In a 2x2 example the mean (1, 0.2) has top mode (1.12, 0.39), and shifting by W changes the discrepancy.
  - With the constant 1 in the moment list the shift is a congruence, so positivity and the "edge" survive.
  - Repair: take the first moment as the mean. This gives up "the mean is not chosen beforehand", which is half of the core sentence.

**Checked and correct**

- 5.1: kappa^2 = 16I/(105 pi), since <|n_x|^5|n_y|> = 16/(105 pi) (0.04850; sampled 0.04841). sigma_xy/k = 32/(21 pi). h under rotation and sigma(Omega) = sigma(S - Omega). The pipe chord product. The log substitution and convergence of I.
- 5.2: the flat-wall rule U(2y)-U(y) = (1+sqrt 2) w. k = (11/18) w^2 (sampled 0.61114). The window -1/2 < Omega/S < 1: flights give no endings at -0.6 and 1.1, and some at -0.4 and 0.9.
- 5.1 note: in plane shear its sigma has zero normal components. Read as -<u_i u_j> it needs an isotropic part from k. That is allowed in the log region (0.485 < 2/3), and I did not check it elsewhere.
- 5.2 note: w jumps at y = H/2, as the seed says.

**The main "can't tell" items**

- **4.C, D4** hangs on one unstated thing, what a ball's flux at a point is. The number of large balls containing a point at height y goes as r y^2.
  - If it is the product of the ball's own velocities (normal part proportional to depth), the sum goes as y^3.
  - If mixed momentum is spread uniformly through the ball, it goes as y^2.
- **4.C, D1** passes only if the viscous cost is taken at the released-energy speed. If it is taken at the ball's own speed V, then V > 0 at every shear and there is no onset.
- **1.3 and 1.4, D7 and D1.** If the level comes from a nonlinear exchange or grain, the term to carry c is not written. If gain and loss are both linear in the level, the level drops out, the rule fixes the mean alone, the stress is what momentum leaves over, and kappa does not move with c (D7 would fail). For 1.3, a grain level not made by the swirls would also break D1.
- **2.3, D1.** Laminar flow is an exact point of the edge at every speed, so nothing selects turbulence. This is the closed line "adding more steady averaged identities". The seed escapes it only if "which point of the edge" gets a rule, and it has none.

**Form verdicts**

- **5.1 and 5.2: FORM DEAD** (D4, D1). Worth another look if viscosity acts inside the span or journey with nothing chosen by hand, and, for 5.1, the lopsided-span term goes.
- **The other nine: PARKED.** None has an equation that could be tested whole. The F entries above apply to their written formulas or conditions.
- **No core is dead.**

**Fewest unforced choices, no core failure (all eleven qualify)**

The counts are my judgement. For seeds in words they are lower bounds, so the order is rough.

1. **2.3 (3):** truncation, definition of the mean, which edge point. The third is the whole theory.
2. **1.4 (4) and 1.3 (4):** few items, but each is a large one (gain and loss; noise grain and order of truncation).
3. **4.C, 2.4, 3.4 (5):** 4.C is nearest to an equation (count constant, ball motion, flux spreading, viscous cost, what is mixed).
4. **5.1, 4.D, 3.2 (6).** 5.1 does have an equation, so its six are fully visible: weight, power of h, Delta|Delta|, straight segments all counted, angle measure, factor in k.
5. **5.2 (8):** thrown-energy distribution, factor 2 in energy, factor 2 in distance, "largest", averaging over ending journeys, wall strike, clause (i), no pressure in flight.
6. **2.2:** the equation for c, the amount of pseudomomentum and the exchange law are all missing.

**Two that would teach most if grown, for difference**

- **2.3.** No closure at all. It gets D4-D7 from exact identities, so growing it asks one sharp question: what, apart from averaged identities, picks the turbulent point.
- **4.C.** No dynamics, pure geometry. It has a near-equation and an onset, and its D4 and D2 each hang on one definable thing, so it can be tested quickly and could fail cleanly.

**Not checked**

- No mean profile was solved.
- 4.C's y^3 and y^2 counting is by hand, with no Hill-vortex calculation.
- No pipe or curvature algebra beyond 5.1's chord product.
- 5.2's D1 and D2 were not tried on curved walls.
- The seeders' literature statements.
- The judge pages round_4_proofs and v4_strength_test: I used only the theory book's section 2 and 3 summaries.
- The other examiner's work (not looked for).
- There was no separate LINE step, so D1-D10 as given were the lines.

My scratch directory is removed; nothing else was touched. The seeds are in /home/user/transition-research/reports/turbmom_ops/push/v4-mean-and-swirls/round/seeds/.
