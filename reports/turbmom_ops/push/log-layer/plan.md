# Plan: form 1c solved once, in the layer without a size (Honorine, 26 December 2026)
Paper behind it: [derivation.md](derivation.md), [nogo.md](nogo.md), check: [check.md](check.md). Nothing about a closure's slope was computed when this was written.

**Frozen with conditions, 26 December** ([ruling](../../judge/push_log_layer_gate.md), Octavian, on cdb7eda). The conditions C1 to C8 at the end are copied word for word. **Where they differ from the text above them, they win.** Struck by them: the straight-line limit, every pass or kill by marks.md 3.1, the words "dies" and "memory doesn't end", the row "c'(0) < 0", the even net in ln y at the viscous end.

## The question
Does form 1c have a steady state that is the same at every height up to scale, and which slope constant kappa comes out of it in the limit of endless speed? Unknown to us: any value of it for 1c. Known: the measured constant; an earlier closure of ours gave 1.4 to 1.9 in such a problem.

## The problem solved
Half space, U' = V/y, viscosity nu = y V/B, wall at y = 0 that stops v and holds nothing else (y du/dy -> 0). Velocities in V. E1 to E3 of `bench.md` with the cap; R_k = k^-2 r(theta; ky, ky'). **The mean flow is given, so nothing in it moves.** After the solve kappa² = I(B) + 1/B, I = -<uv>.
B is numerics: the wanted number is the limit B -> infinity, approached as B^-0.91 to B^-1 (estimate).

## Method
- One shell |k| = 1, directions theta from 0 to pi/2 (the rest by symmetry), heights on an even net in ln y from ky = 0.02 or less to where viscosity has emptied the wave. Below the net: constant slip plus its first correction, zero flux.
- Partners are the same table, stretched, so eddies of size y are there at every height. Gain and loss use the same partners and weights. Partners with py below a cut are left out of both; that cut is numerics (error about its square).
- Rounds: hold only the memory, solve gain and loss together (Fitzwilliam's way); first without the cap, then with it. No step may make energy or force R to be positive: a negative R is reported, not mended.
- **Cost, counted:** 14 directions, 100 to 210 heights, 36 ages, about 1500 partners: 5 to 30 core minutes an evaluation without the cap, up to twice that with it; 10 to 25 evaluations a solve. 1 to 25 core hours for each B, **and no speed in it.** Timed on one evaluation first. Over 40 core hours for B = 200: stop, "too dear".

## Checks, all before 1c is solved. A miss stops the plan until its cause is found
| | Check | Line |
|---|---|---|
| K1 | **Known answer, linear part and loop.** A toy: L exact, exchange replaced by an eddy viscosity c sqrt(I) y and a push of fixed shape ([made_up.md](made_up.md)). I follows from a second program (another hand, another method) | 1% in I, at two values of c |
| K2 | **Known answer, whole exchange.** (a) Gain, loss and h at chosen waves, heights and ages for made-up averages and memories given as formulas ([made_up.md](made_up.md)), against brute-force sums by the second hand. (b) A made-up positive state r*, made steady under 1c by a push computed once: started 30% off, the rounds must come back to r* | (a) 1% of the net, (b) 1% in I, 2% in each energy |
| K3 | Uniform slip: exchange and h on it | under 1e-3 of the single terms |
| K4 | Round field far from the wall: gain, loss and h against a one-dimensional program for round turbulence | 1% |
| K5 | Energy: sum of the exchange over waves at each height against its flux through heights | 1% of the production |
| K6 | Must fail: with u = 0 at the bottom, and with loss and gain on different partners, K3 or K5 must miss | misses |

## The run
B = 100, 200, 400 (V y/nu). Each with the cap; without it as a by-product, never called form 1c.
- **Two starts** at B = 100: energy 3 times and 0.3 times a made-up state.
- **Two resolutions** at each B: heights, directions and ages each finer by 1.4; I within 2%. Partner cut and bottom of the net halved, once, at B = 100 and 200: I within 1% each.
- **Settled:** rate of change of the energy at every height below 0.5% of production, in the largest net change of any wave below 1%, two rounds running.
- **Ages:** the net of ages 1.5 times longer, once at each B: I within 1%. If the memory of any direction doesn't fade (G R G^H at the last age above 1e-3 of its start), the solve stops: "memory doesn't end". Open on paper.
- **Limit:** straight line in B^-0.91 and in B^-1 through B = 200 and 400; both are quoted and their mean is the number. B = 100 must lie within 5% of that line, else "no limit reached".
- **Printed:** I, kappa, slope of <uu>, <vv>, production and loss, lowest value of R over the largest, share taken by the cap, resistance c'(0) of small swirls to a slow shear for u and w (if one is negative the wall condition is unstable and no word below is given), flux of energy through heights, share of the stress by ky.

## Then, only if a limit is reached: how far a real wall is from it
A no-slip wall holds a wave with b = 1/ln(1/(p y_v)). Solve again with b = e for every wave and partners down to py = exp(-1/e), for e = 1/12 and 1/6. That gives the first term, possibly zero, of kappa(y) = kappa [1 + C/ln(y/y_v)]. No number enters: e is the place in the layer.

No second try with another form of the cap, memory or push. A change of numerics is written down with its reason before the next solve. All solves are listed.

## Stays unsaid
That the state is stable in real time; that it is the only one; anything on a benchmark row; anything on real turbulence from the 1/ln term. No row is solved: the row guard has no flow of this kind, since there is no channel, no Re_tau and no bulk speed.

## Conditions of the judge, word for word
- **C1 Limit.** "kappa is extrapolated, not I. D = |kappa(400) - kappa(200)|, q = (kappa(200) - kappa(100))/(kappa(400) - kappa(200)). If q is between 1.5 and 2.5 over the whole range its numerical errors allow, the limit is the interval from kappa(400) to 2D beyond it in the direction of the trend. Otherwise it is the interval to 8D beyond it, and the words 'limit reached' are not used. Both are widened on each side by 3.3 times the largest numerical error of kappa at B = 200 and 400 (sum of the changes with resolution, ages, cut and bottom). The two lines are quoted beside it. A word needs the whole interval in its region." (8D covers 1/ln B, 2D covers powers down to 0.585.)
- **C2 Words.** "3.1 is not answered by this problem. The words are: 'limit inside the pass band', 'limit outside the kill band', 'between'. None of them is a pass or a kill by marks.md."
- **C3 Solves with b = e.** "They are a side result, printed as numbers with B, net and cut. No word uses them. They give C1 + C2 at endless outer size, not a channel at any speed."
- **C4 Check K7.** "By a second hand, on a made-up positive state of full rank with slip at the wall: h, A and G marched together with the cap, for directions near 0, in the middle and near pi/2. The cap must take at least 5% of the trace of G R G^H at one age or more. Compared: test numbers of G R G^H at three ages and of Y summed over ages. Line 1%. With the cap off, K7 must miss. The cap's measure is energy, integral over dy." And: "K2b tests the rounds only."
- **C5 Net.** "K4 is done on the very net of each B, also at the ky where the loss peaks and at twice that, for gain, loss, h, G and viscous loss; line 1%. A net that misses is not used." And: "K5 is done on r* with the run's own cut. The cut is one written factor of (py, py'), the same on gain, loss and h."
- **C6 Negative averages.** "The rounds contain no step that holds R up; `inside()` is not used. What the cap does with motions of R that are negative or below a border is written down before the first solve; the border is listed as numerics and changed tenfold once. Printed for each direction: lowest eigenvalue over the largest, and the lowest energy of a test motion at each height over the local energy. 'Settled, not possible' needs the same negative value, within a fifth, at both resolutions and with ages 1.4 times finer. Until then: 'negative, cause unknown'."
- **C7 Ages and c'(0).** "Read only on a settled state with the cap. Leftover = trace of G R G^H over trace of R, by direction. Above 1e-3: the ages are made 1.5, then 2.25 times longer. Only if the leftover does not fall is the word 'memory did not fade on this net'; otherwise 'ages too short', and no word on 1c. c'(0) has a written formula, is given with and without 1/B, and counts as negative only if it is so at both resolutions by more than their difference; the word is then 'slow-shear resistance negative on this state'."
- **C8 Settled, starts, order.** "Settled means: the residual of E1, with memory computed afresh from the same R, is below 0.5% of production summed over the table and below 1% of a wave's own gross gain for every wave carrying over 1% of the stress; and I changes by under 0.5% over the last five rounds. Both starts are run at every B for which 'dies' or 'not found' is used. Formulas of r* and the starts, nets, ages, cut and border are committed before the first solve of 1c, with or without cap. The second hand's answers are committed before they are compared. Every solve is listed, stopped ones too. A change after a slope has been seen is marked as such, and all B are solved again with it."

## What each outcome allows (from the ruling, in place of our table)
| Outcome | May be said | May not be said |
|---|---|---|
| Interval inside 0.358 to 0.432 | "Form 1c has a computed steady scale-free state at B up to 400; its extrapolated slope lies in the pass band. Worth a wall solve" | passes 3.1; right; predicted; anything on a row |
| Interval outside 0.321 to 0.469 | "Extrapolated, form 1c misses the measured slope band in the limit" | dead by 3.1; pair averages fail; a channel at 700 would miss too |
| Anything between, or an item missing | the numbers | a tendency |
| Both starts meet | "same state from two starts of one shape" | unique |
| Starts differ | "at least two settled states"; all are reported, none chosen | a kappa of 1c |
| Both fall to nothing | "these rounds went to the empty state" | dies; no state exists |
| Not settled in 60 | "not found by this method" | none exists |
| Memory or c'(0) stop | the C7 words | none exists; 1c is impossible |
| Without cap | "by-product, another closure" | form 1c |
A settled state is evidence of existence at that B on that net, not a proof.
**Stays unsaid, besides the plan's list:** existence at B = infinity; that 1/ln terms are there or absent; that the cap has a limit at B = infinity; stability; that the hand-down is local.
