# A yardstick with really carried fluid (Hallveig, 29 December 2026, at Ada's request)
**JUDGED (Vigdis, `../../../judge/push_v10_yardstick_derivation.md`, whose wordings bind): flow A sound with limits, *as a test of the memory of a passively carried velocity component*. It is not a test of momentum transport in shear flow. Section 5 was unsound as first written; corrected below.**
**Question.** Our exact answers come from nets of waves cut at a radius of 3 to 5. A cut net has no carried fluid, and what a closure read on paths means there is a gap (`judge/push_kaneda_cut_net_derivation.md` on `claude/upbeat-ptolemy-prz23u`; its count of couples at opposite edges, 37 to 89%, is for nets of radius 10.5 and 17.5 and not weighted by energy). Which is the smallest exact flow that can test a memory read on the fluid's paths?
**Answer in short.** Two rungs. *First,* a flat flow whose streamwise velocity is carried along: one plane, all of it uniform along the stream, resolved. The momentum flux there is S times the summed memory of v on the fluid's paths, *because pressure doesn't act on u in that flow.* *Second,* a resolved three-dimensional box at low speed with shear, for what a flat flow can't show. Zeitlin's cut and point vortices don't serve this purpose.

## 1. What the cut does to carried fluid
The cut equations are the true ones with an extra force F = (1 - P_K) P(u.grad u), P_K the cut, P the projection. Without F and viscosity the circulation of every loop that moves with u is kept; with F it isn't. It sits on the waves outside the net and cancels what would feed them; no kept swirl is pushed by it. Its rms beside that of the whole swirl-on-swirl term, for Gaussian starting fields in three dimensions (`edge.py.txt`, `edge.log.txt`):
| Net | E ~ k^(-5/3) | E ~ k^4 exp(-k²/2), dead at the edge only for the two larger nets |
|---|---|---|
| radius 3.2 | .47 | .61 |
| radius 4.2 | .42 | .41 |
| radius 10.5 | .30 | 2e-5 |
| radius 17.5 | .25 | 5e-15 |
So at such starts the cut removes a part whose rms is .4 to .6 of the whole. *More waves alone hardly help;* a spectrum that viscosity ends before the edge does. Nets stay fair for energy, possible averages and weak exchange of closures defined on the cut system.

## 2. What the yardstick must have
(a) carried fluid, with an error that falls fast as the grid is refined; (b) no edge that matters: share of F below 1%; (c) a mean shear and a momentum flux; (d) exact averages from many draws; (e) closures solved on the same waves in minutes; (f) memory made by swirls, not by viscosity; (g) *added by the judge:* what is measured must be acted on as momentum is in a shear flow, by pressure and by shear on the swirls that carry it. **A fails (g).**

## 3. The candidates
Costs are counts, not timings, unless marked.
| Flow | Exact in it | Cost | Closure errors it shows | It can't show |
|---|---|---|---|---|
| **A. Flat flow (v, w) in the plane across the stream, u carried,** all uniform along x | vorticity along x and, with the source -S v, u are carried by the fluid; Kelvin's theorem | under 5 core seconds a draw at 96² (timed); closure: size of wave and two times only, since the shear doesn't act on v, w | memory on paths against memory at fixed places; whether a ride costs flux; trapping; independence of carrier and carried | **pressure on u (none acts there);** stretching; shear acting on the swirls; the way back from u to v; lasting turbulence. *A closure that treats momentum as a dye can pass A and be badly wrong in a real shear flow* |
| **B. Flat flow (u, v) in the plane of the shear** | vorticity carried; the shear tilts every wave | a new program (moving waves, a moving edge, pressure on u); not costed | the shear's part in the memory (S t³) with carried fluid; stress of tilted swirls | stretching, lift-up; energy moves to large sizes, so the box matters late |
| **C. Resolved 3-D box, low speed, shear by moving waves** | everything | about 40 to 160 core seconds a draw at 64³ to 80³ (our program, timed); closure with shear on all its waves some 1e6 couples x ages²: core minutes to hours an answer, to be counted again | all of it | high speed; walls |
| **D. Swirls moved by a given smooth flow** (linear equations, partners given) | carried fluid; carrier not cut | cheapest | one swirl's answer, step by step | exchange; partners that answer; averages that must agree with themselves |
| **E. Zeitlin's cut** (flat flow, matrices) | energy and all powers of the vorticity, for the cut system | cheap | closures that use those invariants | memory on points that move: a matrix has none. Carrying itself survives as a rotation W(t) = R W(0) R*, and A's integral has an analogue there. Only flat flow; no version with three-dimensional stretching found (one search) |
| **F. Few point vortices** | really carried, no grid | cheapest | trapping, meetings (Dubin's law) | our closures: the energy of a point is infinite and there is no Gaussian start; no carried u unless added |
| **G. Smoothed carrying** (vorticity carried by a filtered velocity) | Kelvin's theorem for the filtered flow | between A and C | as C at fewer waves | it is another fluid, with a size put in; kept as a fallback for C |

**Why A first.** With u = 0 at the start, exactly, viscosity written as random paths X that run back from (x, t),

    u(x,t) = - S E int_0^t v(X_s, s) ds ,      so      -<uv>(t) = S int_0^t < v(x,t) v(X_s, s) > ds

The momentum flux is S times the summed memory of v on the paths. The curve can be read from the draws by following paths, age by age, not only in the sum. This is textbook (Taylor's formula for a carried property; a dye with a mean gradient in flat turbulence, whose literature I haven't looked up) and no new claim. "Paths" are fluid paths plus the random walk of viscosity.
**Second exact writing,** as a check of the reading: solve u as a carried field; <uv> must agree with the paths' integral. If it doesn't, the program is wrong.
**A's price.** v and w never feel S, so nothing learned there says that a memory *under shear* is right. That is B's and C's part. And flat flows grow long-lived vortices, on which closures are known to do badly (from memory); so A is run from a Gaussian start for a few turnovers, and a closure's miss there isn't yet a miss in three dimensions.

## 4. Is the edge out of the way in A?
Largest share to t = 2, nu = .02: vorticity 6% at 64², 1.2% at 96², .2% at 128²; **u: 17%, 4%, .6 to .7%** (judge). The flux itself, same starting waves, agrees within .1% on all three grids (judge, 4 draws). So the share is no measure of the error in the flux; 1% is a choice, kept as a margin for the curves.
Also from the judge: with carrying switched off the flux is .46 instead of .22, so swirls halve it; but the energy falls by viscosity alone.

## 5. What is built
A only, by [build_A.md](build_A.md), written before the run. The control is a ride **along the span:** flux and curve on paths unchanged, the curve at fixed places not. (A ride across the shear feeds u and does change the flux; my first text missed that.) B is a new program, to be costed and judged by itself; C follows. **A closure isn't discarded for a miss in A,** and no result from A is told as a result on closures for shear flow.

**Choices nothing forces:** everything uniform along x; no forcing; u = 0 at the start; the square box and round cut; the edge share and its 1%; the ride's size; the noise count of the paths; the starting spectrum, its size beside the box, the viscosity, the number of turnovers, S (in A it only multiplies), 1% as the edge line. All belong to the test bed and none to a rule.
**Not checked:** the closure costs; literature on closures for flat flow (Kaneda and others have treated it, from memory); how strongly coherent vortices form within the run.
**Missing from the table (judge):** a steady stirred flat flow; a dye with a mean gradient in a resolved three-dimensional box without shear.
