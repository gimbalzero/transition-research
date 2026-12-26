# Plan: form 1c solved once, in the layer without a size (Honorine, 26 December 2026)
Paper behind it: [derivation.md](derivation.md), [nogo.md](nogo.md), check: [check.md](check.md). Nothing about a closure's slope was computed when this was written.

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

## Marks (marks.md 3.1, not moved): pass 0.358 to 0.432, kill outside 0.321 to 0.469
They were made for a channel at Re_tau 700, not for the limit. So:
| Outcome | Word | Allows |
|---|---|---|
| A check misses and stays so | "program not right" | nothing about 1c |
| No settled state from either start in 60 evaluations | "not found" | nothing about existence |
| Energy falls to under 1% of the start from both starts at B = 100, 200 and 400 | "dies on this mean flow" | 1c has no such state that this search finds; a reason to look for a proof |
| "Memory doesn't end", or c'(0) < 0 | "no scale-free answer found" | where 1c stops, to be proved on paper |
| Settled, R below -1e-3 of its largest | "settled, not possible" | 1c as programmed fails its own demand here |
| Limit and value at e = 1/6 both in the pass line | "passes 3.1 in the limit" | an entry ticket: worth a wall solve. Not "right" |
| Both outside the kill line, on the same side | "form 1c as written dead by 3.1" after a judge | the form, not pair averages |
| Anything else | "between" | the numbers, no word |
No second try with another form of the cap, memory or push. A change of numerics is written down with its reason before the next solve. All solves are listed.

## Stays unsaid
That the state is stable in real time; that it is the only one; anything on a benchmark row; anything on real turbulence from the 1/ln term. No row is solved: the row guard has no flow of this kind, since there is no channel, no Re_tau and no bulk speed.
