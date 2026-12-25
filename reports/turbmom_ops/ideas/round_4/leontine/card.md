GROWER REPORT  idea=standing-copies (one family, copied to every size)  commit=c75e53c

# Standing copies: Leontine's card, round four (2026-12-25, paper only, unjudged)

No turbulence number was computed. Algebra: `check_ladder.py`, output `check_ladder.txt`, under a second; it uses random sideways fields with M = 3 and 4 sizes, no wall direction. I looked at three search summaries for prior art; none of those papers was read in full.

## 1. The core
**Swirls of one size, standing side by side, are alike enough that one of them can stand for all its neighbours. Their differences carry no net momentum.** So each size needs one real swirl pattern, repeated side by side, and all sizes live together in the shear they make together.

*Picture.* A street of houses, each with four rooms, each room with four tiles. Build one house, one room, one tile, and repeat. *Carried:* the real, moving pattern of each size. *Given up:* a big swirl treating the small ones under its left foot differently from those under its right.

*What must be true in nature:* force all swirls of one size to move in step, size by size, and the mean flow hardly changes.

**An exact fact that shapes everything.** A field that repeats sideways with one period and is also an exact copy of itself under shrinking is flat: the periods L, L/2, L/4... leave no variation. So exact copying of *one* pattern to every size is impossible in a flow with sideways sameness.
What survives is (a) a sum of patterns, each with its own period, or (b) copies that are alike only on average. Forms 1 and 2 use (a) and (b).
Therefore sameness is not put in as a closure in form 1. It is what the equation should settle into where nothing breaks it.

**How this differs from closed things**
- *Summed ladder:* its rungs were deeper and deeper averages of products. Here the rungs are sizes of real motion, and no average is carried.
- *Bounds:* nothing is maximised. All of the retained motion's equations are used, not one energy balance.
- *Marginal stability:* no profile is asked to be neutral. The motion is unsteady and nonlinear, and the mean is what it leaves.
- *Restricted nonlinear model:* it separates motions by whether they vary along the flow, and drops how varying waves act on each other. Here streaks and waves are treated alike; what is dropped is the uneven action of a swirl on swirls far smaller than itself.

## 2. Form 1 (best): the ladder of standing copies
Directions x (along) and z (across) are the ones in which the flow is the same on average; y is solved in full. Size n has a tile of L_n by B_n, with L_n = L_0/2^n and B_n = B_0/2^n. The kept waves are

    K = { 2^n (2 pi i/L_0 , 2 pi j/B_0) :  |i|, |j| <= M ,  n = 0, 1, 2, ... }

**One equation, for the whole velocity u (mean included, wave (0,0)):**

    du/dt + P[ (u.grad)u ] + 2 Omega x u + grad p = nu lap u + f ,    div u = 0 ,    u = wall velocity on walls,    u in K.

P keeps the waves in K and drops the others. f is the driving force. Nothing else is in the rule.

**Exact steps (E), checked (C)**
- E1. The dropped waves are, apart from ends of the ladder, exactly the ones that would make copies of one size differ. So "drop them" *is* the core, and the only physical assumption.
- E2 (C). *Energy:* u is in K, so the work of P[(u.grad)u] equals that of the whole term: none, apart from the walls and driving. Error in the check 1e-17.
- E3 (C). *Uniform carrying:* adding a constant velocity along x or z only carries the pattern. Exact, 5e-16.
- E4. *Turning:* the turning force is linear, stays wave by wave, does no work, and for motion that doesn't vary along the axis it is a pure pressure. All as in the full equations.
- E5. *No-slip, continuity, wall powers:* P acts only sideways, so it commutes with grad, lap and the wall condition. Shear stress falls as y^3 at least.
- E6. *Pure viscosity:* with the swirls gone, the laminar flow is left untouched. Low speed: swirls die by themselves.
- E7. *Stress always possible:* it is the stress of a real field, so energies can't be negative.
- E8 (C). In any three-wave exchange the two waves with the lowest level share that level, and all three lie within 2M of it. So the exchanges can be computed tile by tile, exactly (last check: levels summed against direct).
- E9 (C). In a small box with no more than M waves each way, **nothing is dropped: the rule is the exact equation.** Any small-box mark is then met by identity, which is no evidence for the core.

**Assumption (one).** Copies of one size carry no net momentum through their differences.

**Choices (three), with the 1.5 test for each**

| Choice | Value | Why there | Moved by 1.5 | What should happen (words) |
|---|---|---|---|---|
| step between sizes | 2 | smallest whole number; only whole steps let small tiles fit large ones | 3 | sizes thinner; slope moves a little, more than for M |
| waves per tile, M | 8 to start | resolution of a tile | 12, 16 | slope settles; errors fall roughly as 1/M |
| tile shape L_0/B_0 | 2 | none derived | 3 | matters at small M, fades with M |

M is a **choice whose effect must vanish**: as M grows the rule becomes the full equations. It may not be stopped where the answer looks good. If the slope still moves between M = 8 and 16, the form has a hidden number and the core loses its use.
*Not choices:* the largest tile and the smallest one. Tiles are added at both ends until the mean stops moving. Small tiles are killed by viscosity; tiles much wider than the flow should find nothing to feed on (expected, not shown; Couette rolls may need several).

**What fixes a family's width and length?** Nothing is picked. Every size has a packet of widths and lengths and the flow decides which are strong. A single-width family would need a law for its width, and I have none (form 3).

**How sizes act on each other.** Three ways, all from the equation: through the mean; through waves shared by neighbouring tiles (an even wave of one tile is a wave of the next smaller one); and through exchanges within a factor 2M. Dropped: a big swirl acting on swirls more than about M times smaller, other than through the mean, and their uneven push back.
- Carrying by a far bigger swirl is dropped *whole* (check: 1e-17 is kept), so it causes no false loss of memory. That is the fault that spoils many averaged closures.
- Its straining is dropped as well. In a log layer, a swirl M times larger shears at about 1/M of the small one's own rate, hence "roughly 1/M". This is a size estimate, not a proof.
- Waves near the edge of a tile are carried only partly by the tile's own largest swirls. This is a false effect, a share of order 1/M.

**How the 1-D mean follows.** The (0,0) wave of the same equation, averaged in time, no extra step:

    nu dU/dy - <u v> = (total stress set by the driving),     <u v> = sum over kept waves of  Re( u_k* v_k ).

**What replaces sameness where there is none.** Nothing has to: the equation never uses it.
- *Low speed:* few tiles, all touched by viscosity. *Channel middle:* tiles as large as the gap. *Unequal walls:* both walls are in the same tiles. *Turning:* linear term. *Pipe:* waves around the axis are whole numbers already.
- *Log layer:* K shrinks onto itself by a factor 2, so when neither viscosity nor the outer size is in reach, the equation has the exact symmetry x to 2x, t to 2t. Sameness, and with it the log law, is its natural state. The slope is output.
- *Jets, wakes, boundary layers:* they are not the same along x. In 1-D, x is stretched with the layer and its slow growth put in as known linear terms (as in Spalart's growing-layer simulations, from memory). That is a **second assumption**, small growth angle, and it isn't exact.
- *2-D and 3-D:* copies are used only in directions with sideways sameness. A 2-D mean flow keeps copies along the span; a fully 3-D one has none left, and the rule becomes the full equations at full cost.

**Cost of one wall solve at friction Reynolds number 180.** Channel 4 pi by 2 pi half-heights, smallest waves 35 and 12 wall units, 129 heights.
- M = 8: 5 tiles, 36 x 36 points each, 0.84 million points. The full simulation has about 7 million.
- Assumed: 30 turnover times (three times the usual, since one tile gives fewer samples), step 0.1 wall units (54,000 steps), 2.5 products per tile, 2 microseconds per point per step.
- **About 65 core hours at M = 8, 115 at 12, 200 at 16. A full simulation: about 70. So at low speed it saves nothing.**
- At 5200: 20 million points against about 200 billion; about 40,000 core hours against some 60 million. The saving is the count of copies: tiles grow with the logarithm of speed, copies with its square. The heights and steps are not saved.
- Good to a factor of 3 or so: the time per point, the averaging and the step are estimates.

**Prediction that would surprise.** Force the swirls of each size to move in step, and the known marking of small near-wall swirls by large outer ones (stronger under fast patches, weaker under slow ones) is *exactly zero*. Yet the near-wall streamwise energy still grows with speed, and friction and log slope hardly change. Many believe that marking to be part of how the outer flow sets friction.
*Other predictions in words.* (i) Small-box and weak-shear behaviour: that of the exact equations wherever M covers the box. (ii) At small M swirls have fewer partners to lose energy to, so they carry too much momentum and the slope constant is too high, coming down as M grows. It errs the same way as the restricted model.
(iii) The log slope has small ripples repeating at each doubling of height, a mark of the step 2; they shrink with M.

**Weakest point.** The core is assumed, not derived, and M hides its test: at M large enough the rule is right because it is the full simulation. It earns something only if a *small, fixed* M is already enough at every speed. And it is a thinned simulation: one equation, nothing fitted, but the mean comes from a long unsteady run, not from a formula.
**Kills the form:** the slope still moving at M = 16, or moving by more than the error band between steps 2 and 3. **Kills the core:** in a full simulation, filtering out only the differences between copies changes the mean stress at fixed driving.

## 3. Form 2: one tile fed by its own record
Made differently: sameness is put in, one size is solved, and the slope comes from a balance over sizes. Log layer only. One tile holds only its own ring of waves (those not in the next larger tile). With Y = y/L, T = t u_tau/L, velocity in units of u_tau:

    dw/dT + Q[ (V.grad)V ]' + grad p = 0 ,   V = ( 1/kappa ln Y ) ex + sum over m of w_m
    w_0 = w ;   w_m(X, T) = w( X/2^m , T/2^m + s_m )   for m not 0
    condition:   integral from 0 to infinity of  -<w_x w_y>(Y) dY/Y = ln 2

Q keeps the tile's own ring; the prime takes off the mean. s_m picks a stretch of the tile's own record at random. *The condition:* all sizes together carry the wall stress, sum over n of T(y/2^n) = 1; its average over one doubling of height is the integral. kappa is the one unknown that condition fixes.
- **Exact:** the sum rule, the scaling, the uniform carrying, and that far up the tile (Y large) the same family is the small-scale cascade, so attached swirls and cascade are one function.
- **Assumptions (three):** copies in step; the neighbour's record is unrelated to this tile's present; one state only.
- **Choices:** step, M, shape, and where to stop at large Y (at infinite speed the cascade has no end). Four.
- **Broken:** neighbours don't feel the tile, so energy given is not energy received at each moment. Only a matched average could mend that. **Weakest point.** No wall, viscosity or middle: it is only the limit that form 1 should approach.
- *Turning, pure viscosity, no-slip:* turning enters linearly but breaks the sameness. No viscosity and no true wall (w tends to a slip flow as Y goes to 0). It can't serve every flow.
- **Cost:** a low-speed wall solve can't be done with it. The log-layer tile: roughly 0.1 to 0.5 million points; hours to days, times about 10 for the search in kappa.
- **Surprising prediction:** the slope is the same whatever is done to the swirls touching the wall.
- **Kills it:** no kappa meets the condition, or a range does.

## 4. Form 3: one exact repeating swirl, summed over sizes
Made differently again: an integral law, no unsteady run. Take one steady or time-repeating solution w of the full equations in the mean shear, in a tile of width B, with its stress T_B(Y; S, nu/(u_tau B)). Fill every size with it:

    nu dU/dy + u_tau^2 * integral over sizes of  T_B( y/B ; dU/dy , nu/(u_tau B) ) n(B) dB/B = total stress(y)

- **Exact:** w itself (energy, no-slip, viscosity, turning, uniform carrying are those of the full equations), the mean balance.
- **Assumptions:** sizes meet only through the mean; one solution stands for the unsteady motion. **Choices:** which solution, its shape, and n(B), how tightly sizes are packed.
- **PARKED. Missing:** a condition that fixes shape and packing. The solutions come in continuous families, and the stress balance is one condition. Natural candidates (most stress, neutral) are bounds and marginal stability, closed here. "Sizes meet only through the mean" is the dropped interaction the brief calls a hidden number.
- **Cost:** 1 to 10 core hours per solution at low speed, times 100 or more for the family. An estimate without a count behind it.
- **Surprising prediction:** removing the unsteadiness leaves the log law in place and changes only its slope. **Weakest point:** the packing n(B).

## 5. Form 4: the copied floor
Made in real space: solve the full equations above a floor at height a; the floor's velocity is a shrunk copy of the plane at 2a, `u'(x, a, z, t) = u'(2x, 2a, 2z, t)`, with the mean shifted to match.
- One flow period on the upper plane becomes 4 equal copies on the floor, so floor and tile meet exactly.
- **Known:** Mizuno & Jimenez 2013 did this. By the abstract, a log layer forms and most quantities come within 5 to 10%, with a shifted origin; an earlier talk reports quite different slopes in some runs.
- **Open faults:** energy passes through the floor unbalanced; it copies upward only; time should run twice as fast on the floor, which needs a future record; no real wall, so it needs a switch at low speed. **Choices:** a, the factor, the box, the origin. **Cost:** that of a full simulation above a.
- **Surprising prediction:** a log layer without any wall (already reported). **PARKED** as a rule for every flow; useful as published evidence that sameness carries much of the slope.

## 6. Every form tried: 7
1. Ladder of standing copies: kept, best. 2. One tile and its record: kept as the limit. 3. One exact swirl summed over sizes: parked. 4. Copied floor: parked.
5. *One pattern copied exactly to all sizes:* dropped, it is flat (section 1). Failed assumption: one period for all sizes. Repair: one period per size, which is form 1.
6. *Box that zooms out steadily, refilled by tiling:* dropped. The zoom speed is a new number, and when it is slow the rule is only the full simulation.
7. *One line of descent:* each small tile rides at one place in the big swirl, feels its local shear and pushes back there. It would restore the dropped straining. PARKED: how far around that place the push is spread must be derived; spread evenly it is form 1 again.

## 7. Prior art seen, and questions for the librarian
Close neighbours, so I claim no novelty: thinned wave sets repeated by octaves for uniform turbulence (Grossmann & Lohse; Eggers & Grossmann from memory), which they warn may alter the statistics; [log lattices](https://arxiv.org/abs/2405.04112);
a 2025 meeting abstract on log-spaced waves in a channel up to about 200 ([APS](https://meetings-archive.aps.org/dfd/2025/z18/9), seen in search only, page refused); nested large and small boxes ([Tang et al.](https://archive.aps.org/dfd/2015/e20/1)); [Mizuno & Jimenez](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/wall-turbulence-without-walls/D90021F1F39A135761428C917CAA7E6B); [thinned sets, Grossmann & Lohse](https://arxiv.org/abs/chao-dyn/9608004).
1. Has a thinned set of waves with the wall direction in full been run here or elsewhere above 200, and how did the slope move with the count of waves?
2. Is there a published full simulation with the differences between neighbouring copies filtered out?
3. Did the 2025 work find the mean converging with waves per octave?
