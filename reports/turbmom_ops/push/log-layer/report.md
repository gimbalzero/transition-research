# Can a pair-average closure be solved once, far from the wall? (Honorine's team, 26 December 2026)
Unjudged as a whole; which parts are judged is said below. Everything numerical is screen-grade. **Form 1c was not solved, and no kappa of any closure was computed.**

**Answer in five lines**
1. **On paper, yes, as a problem:** for form 1c the layer where height is the only size is closed, partner sums converge by counting, and the slope would come out as kappa² = I, a pure number, at a cost without speed in it. Existence of a solution is not shown. We found no proof that it is impossible.
2. **In practice, not yet.** The checks set before the solve are not all met, so by our own plan it was not started. The one that stopped us is K2b: with the cap, the rounds don't settle on a made-up steady state.
3. **What stands in the way is the cap, as far as we can see.** Without it the same rounds bring the residual to 0.6% of production in three rounds; with it they swing or level off, near 0.4 to 1 of production for one made-up state and near 4 to 9 for another. (A third state was tried with faulty rounds only.)
4. **A steady state of 1c, if there is one, may hold memory that never fades.** The cap can keep alive what would fade without it; near a wall this is open (judged, with limits).
5. **Real walls:** a no-slip wall is forgotten only as 1/ln of the distance. So even a clean kappa from here may differ from the slope of a channel at a given speed by an unknown term in 1/ln, possibly zero.

## 1. What the paper part says
Two routes that didn't see each other (Theobald `derivation.md`, Auberon `nogo.md`), checked by a third person (Philippine, `check.md`; its lists of allowed wordings bind).
- **What plays the eigenvalue?** Nothing has to be searched for: velocities are measured in V = u_tau/kappa, the mean flow is then given, and I = -<uv>/V² of the solution is kappa². With viscosity y V/B: kappa² = I(B) + 1/B, approached as about B^-0.9 to B^-1 (estimate).
- **Large ky:** the stress left out falls as (ky)^-1.2 (estimate). **Small ky:** a uniform slip costs nothing, and the wall must put no force on it; otherwise partner sums diverge. That condition brings no number with it.
- **Slow carrying** cancels exactly in 1c. Closures whose memory feels slow velocity have no such solution.
- **Open:** existence, uniqueness, stability; convergence over ages; whether eddies resist a slow shear in the solution (positive made-up states break it).
- **Memory** (`ages.md`, `drain.md`; judged SOUND WITH LIMITS by Severine): the test top(mu) decides on lasting for one motion only; a made-up round state solves E1 with its cap and keeps a memory without end.

## 2. The checks
Plan frozen by a judge (Octavian) with conditions C1 to C8. The program is Rosalba's (`program.md`), the second hand Leocadie's, K4 and speed Eudoxie's, the rounds and K2b mine.

| | Check | State | Number (line) |
|---|---|---|---|
| K1 | toy closure with a known answer | **holds**, two programs | 1e-5 (1%) |
| K2a | exchange and h at chosen points | **holds on one net of 14** (y0 = 0.004, dp = 0.07), misses 3 of 30 on the nets meant for the run. Not blind: two slips were found by comparing | all 30 under 1% of the net |
| K2b | rounds return to a known state | **MISSES with the cap** | section 3 |
| K3 | a uniform slip does nothing | **misses** on the net for B = 100, without the cut (with it the test loses its object) | 0.13 to 0.48% on the net K2a needs, up to 0.9% on others (0.1%) |
| K4 | round field far from the wall | **missed** with the net's top at 40 (loss 1.5%); with 60 **holds**: gain, loss, h, memory, viscous loss; not repeated with y0 = 0.004; B = 200, 400 not done | 0.21%, memory 0.98% (1%) |
| K5 | energy | holds with the cut; **misses without it** | 0.4 to 0.6%; 12 to 21%, worse with a deeper bottom, cause open (1% of the transfer) |
| K6 | must fail | fails as it must | I 28% low with u = 0; 57% and 200% left over with unequal partners |
| K7 | memory marched with the cap | **not met.** The program's two nets agree within 0.05% in h; the second hand differs by up to 3% in h. With A given both agree within 0.13%; the second hand's small basis explains the gap for one test field, part of it for another, not for two | up to 2.3% in the memory at age 0.5, 5.4% at age 1 (1%) |

## 3. K2b, and my own faults in it
In order, all logs in `checks/k2b_*`, all on a rough net (45 to 49 heights, 3 directions):
1. **My first rounds departed from the frozen plan:** they held gain and loss as well as the memory. Most of these runs also had the cap off. They missed, cap on or off.
2. **The known state was a bad one:** held steady only by a push that takes energy out. Fitzwilliam's channel work had met the same two faults (`push/fast-sum/cap/three_answers.md`); the coordinator pointed me there.
3. **The net was a bad one:** averages went negative where my cut and the taper at the net's top act.
4. **With the plan's rounds, a push that gives energy, a deeper net and B = 5:** cap off 31, 1.4, 0.13, 0.006 of production in rounds 0 to 3. Cap on: a swing between I = 1.05 and 1.29 from two ways in. Half steps end the swing, not the wandering (0.4 to 1.0). A push that feeds every motion: 211 down to 9, then level; with steps of one fifth 4 to 5.6 over 14 rounds, no trend.
**Where it swings** (`checks/swing.log`, four rounds): the same motions switch every second round. Those clearly negative in one round lose their memory, and so their loss; in the next they are positive and keep it; then they are negative again. 44 to 46 of 98 motions in each direction are left out at a time. *Likely, not shown:* this jump at the border drives the swing, not the cap's bend itself.
On the channel Fitzwilliam and Barnaby do arrive with the cap at a stirred state with well-filled motions. So this is not "the cap has no steady state".

## 4. Found on the way
- **A cut of slow partners can't keep both energy and slip** if it depends on height: on all three legs it pushes on a uniform slip (up to 0.28 of the rate 1/y at ky = 0.08, in the direction that feeds it); left out, 12 to 21% of the transfer is lost. A cut by the triangle's shape could keep both, but not with these transforms (Rosalba, reasoning).
- **h can't be marched in age,** since a larger partner wave is older on its own shell. It is repeated to a fixed point: 12 times from nothing, a factor 3 each time.
- **Cost,** coarse net for B = 100: h 81 s a repetition, cap 81 s, exchange 48 s, 7.1 GB, 4 cores. Our count in the plan had left the repetitions out.

## 5. What this does not say
Not that 1c has no scale-free state, nor that it has one. Not that 1c passes or fails any mark. Nothing on a benchmark row, a channel, or real turbulence. "Doesn't settle" is said of our rounds on made-up, pushed states at B = 5; **form 1c itself was never put into them.**

## 6. If somebody goes on
1. The cap first: a small pushed case where the rounds with cap are followed motion by motion; what C6 lets the cap do with negative motions looks like the place. A Newton solve of the same residual is the test of round against state.
2. A way to treat slow partners that keeps energy and slip. First find what leaks above ky 12 without a cut (Eudoxie: split partners into slow and fast).
3. K7 to 1%, with a basis of 48 or more on the second side. Memory below 15 GB for the fine net. Only then B = 100. `settings.md` holds what is fixed for it.

**Searched in our own work before judging** (Results, derivations, assumptions, requirements, theory book; words: scale-free, only size; infinite Re, asymptotic slope; log layer, log law; settle, swing; slip, sweeping, Galilean): no earlier scale-free wall solve of a pair closure. Nearest: similarity solves of free shear layers at infinite Re (R52, R60, R62), all with one-point closures, and the channel search that didn't settle (theory book, blackboard; `searches.md` on `claude/push-bench`).
