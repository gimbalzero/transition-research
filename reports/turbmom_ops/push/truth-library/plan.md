# Plan: a plane channel held in full, Re_tau 150 (Bertrand, 2026-12-26; for a judge, no production step taken)

**Runs:** the exact equations between two walls in four boxes and two resolutions, then one larger box. **How long:** 6.7 hours on 4 cores, the larger box 6.7 more.
**Gives:** averages with error bars, spectra by height, pair averages, wave histories, states to start from. **Decides nothing about any idea.** It never sets a number, chooses a form or
adjusts one (push page, rule 3).

## 1. Program and speed
Fourier in x and z, Legendre-Galerkin in y (`src/turbmom/chdns.py`, [howto](howto.md)). Fixed push, so u_tau = 1 is given and the bulk speed is an outcome. Unit of time h/u_tau.
**Row guard, asked 26 December:** Re_tau 150 with the published bulk number is clear, before and after; nearest channel row 19.5% off, all other rows further than the guard asks.
**Known to me beforehand:** the published case (section 3), and trial runs of box D up to t = 12, looked at only for speed, budgets at one instant and settling. None of that goes into the averages.

## 2. Runs
Waves counted after the 3/2 rule. Spacing = length / (2 x largest wave), in wall units. Times measured alone on this machine (26 December), steps per unit time from box D's trial, scaled.

| Run | Box (h) | Box (wall units) | Waves kx, kz; degree in y | Spacing x, z | Thrown away + averaged | Cost |
|---|---|---|---|---|---|---|
| **A** main | 4 pi x 2 pi | 1885 x 942 | 0..63, +-63; 96 | 15.0, 7.5 | 10 + 100 | 0.27 s x 400 x 110 = 3.2 h |
| **B** coarser | same | same | 0..47, +-47; 80 | 20.1, 10.0 | 10 + 100 | 0.12 x 300 x 110 = 1.1 h |
| **C** half box | 2 pi x pi | 942 x 471 | 0..31, +-31; 96 | 15.2, 7.6 | 10 + 200 | 0.06 x 400 x 210 = 1.4 h |
| **D** small, for switching | pi x pi/2 | 471 x 236 | 0..21, +-21; 80 | 11.2, 5.6 | 10 + 300 | 0.02 x 520 x 310 = 1 h |
| **E** larger, if the clock allows | 8 pi x 4 pi | 3770 x 1885 | 0..127, +-127; 96 | 14.8, 7.4 | 10 + 40 | 1.2 x 400 x 50 = 6.7 h |

Starts: A and B from a spin-up on B's grid; C and D from random waves (seeds 11, 12); E from A repeated twice each way, plus random waves of 1% (seed 13).
The thrown-away time is fixed now. It is extended, by 10 at a time, only if the first quarter and the rest of the averaging time differ in bulk speed by more than their joint 95% interval; both are then reported.
Step: 0.7 of the grid speed limit. Saved every 10 minutes, resume shown bit-identical. Snapshots every 0.25, wave histories every 10 steps.

## 3. Checks and marks
**Before production, done** (`validation/turbmom_chdns_checks.py`, log beside it; all pass): laminar start against its series; Orszag's unstable wave, growth 3.7397e-3 on two resolutions; an oblique disturbance with lift-up against the
matrix exponential; swirls on swirls do no work (1e-12); third order in time; energy balance in time; the same start on two grids; all stress budgets at one instant within 1%.
*Two of these failed at first.* The ww budget missed by 2.8%: the averaging program had left out the production by the momentary cross-stream mean. Repaired, 0.02%. The energy balance missed my line of 1e-4 at a step I had picked by hand (1.7e-4);
the error falls eightfold per halved step, so the check now asks for that and for 1e-4 at the smallest step. At the production step the scheme loses 0.08% of the dissipation (one trial, box D).

**Marks on the averages, fixed now.** Heights y+ = 5, 15, 30, 60, 100, 150. Intervals 95%, from blocks of 5 time units, both walls averaged first.

| # | Mark | Pass |
|---|---|---|
| M1 | Total stress against its exact straight line, A | within 1% of the wall stress everywhere |
| M2 | Energy: work = loss of the mean + loss of the swirls; budgets of uu, vv, ww, uv by height, A | 1%; rms residual 1% of the largest term |
| M3 | **Two resolutions**, A against B: bulk and centre speed, U, rms u, v, w and -uv at the heights | within 2% |
| M4 | **Published**, A against Iwamoto, Suzuki & Kasagi 2002 (nearly the same speed and box): the same quantities. Only rounded percentages are printed, its rights are reserved | within 2% |
| M5 | The same source: production, dissipation of energy at the heights | within 5% |
| M6 | Error bars: 95% half-width of each quantity in M3 and M4 | at most 2%; else "not settled", and the run is extended once by 100 |

- A quantity outside its line whose 95% interval reaches the line is called **undecided**, not passed.
- If M3 fails, A isn't called converged. Then a finer run (0..95, +-95, degree 128: 1.1 s a step) decides, 20 time units, started from A. B is coarser than usual practice on purpose, so a miss by B says first that B is poor.
- -uv at y+ 150 is zero by symmetry and has no mark. The source states no uncertainty; 2% is the project's convergence line, not a spread between sources.
- M4 is a check of the program on a known flow: an entry ticket, not evidence for anything.
- C and D get no pass mark: how far they are from A **is** their result, printed beside every use of them.

## 4. What else could make it look right, or wrong
| Explanation | What tells it apart |
|---|---|
| Too few waves, errors cancel | M3; the fall of the spectra at the last waves by at least 100 from their top |
| The box props the flow up | A against C and E, two-point averages at half the box: printed |
| Not settled | first quarter against the rest; M1 (a drifting mean bends the stress line) |
| The same slip in the program and in its averages | M4; the linear checks don't use the averaging program |
| The time step feeds or drains energy | 0.08%, above |

## 5. What stays unsaid
- One low speed. There is no logarithmic range at 150: nothing here speaks of a wall slope constant, and nobody may read one off.
- Nothing longer than the box exists. In A the longest motion along the flow is 4 pi half gaps; streaks and large motions near the middle may be cut. D holds about two streaks and is honest near the wall only
  (Jimenez & Moin 1991; Flores & Jimenez 2010, both from memory).
- No other flow: no rotation, curvature, roughness, moving walls.
- An idea that agrees with these data is not supported by that. One that misses by more than the error bars and the A-to-B difference is wrong here.

## 6. What comes out, and where
- In git, each under 5 MB: averages with one line per snapshot (so that anyone can make error bars), stress budgets, spectra by height (all waves, about 20 heights), pair averages R(y,y') of u, v, w for the waves kx 0..4, kz 0..8 on 31
  heights, histories of a few waves, one starting state each for C and D in single precision.
- Outside git: all snapshots, about 12 MB each in A. Hash, size and the command that makes them again are listed. **They live on this machine only and go when it goes:** whoever needs another average asks
  me before 27 December, 09:00 UTC, or runs the command.
- One command makes all averages from the snapshots: `python tools/chdns_stats.py RUN OUT --t0 10`.
