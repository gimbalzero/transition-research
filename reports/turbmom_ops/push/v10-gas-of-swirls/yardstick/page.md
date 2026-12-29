# A yardstick with really carried fluid (Hallveig, 29 December 2026, at Ada's request; unjudged)
**Question.** Our exact answers come from nets of waves cut at a radius of 3 to 5. There nothing carries fluid, and the edge decides (`judge/push_kaneda_cut_net_derivation.md` on `claude/upbeat-ptolemy-prz23u`: 37 to 89% of the couples of like trios sit at opposite edges). Which is the smallest exact flow that can test a memory read on the fluid's paths?
**Answer in short.** Two rungs. *First,* a flat flow whose streamwise velocity is carried along: one plane, all of it uniform along the stream, resolved. The momentum flux there **is** the memory of v on the fluid's paths. *Second,* a resolved three-dimensional box at low speed with shear, for what a flat flow can't show. Zeitlin's cut and point vortices don't serve this purpose.

## 1. What the cut does to carried fluid
The cut equations are the true ones with an extra force F = (1 - P_K) P(u.grad u), P_K the cut, P the projection. Without F and viscosity the circulation of every loop that moves with u is kept; with F it isn't. Its size beside the whole swirl-on-swirl term, for Gaussian fields (`edge.py.txt`, `edge.log.txt`):
| Net | E ~ k^(-5/3) | spectrum that has died out at the edge |
|---|---|---|
| radius 3.2 | .47 | .61 |
| radius 4.2 | .42 | .41 |
| radius 10.5 | .30 | 2e-5 |
| radius 17.5 | .25 | 5e-15 |
So on our nets nearly half the force on a swirl comes from the cut. *More waves alone hardly help;* what helps is a spectrum that viscosity ends before the edge. The nets stay fair tests of closures **for the cut equations** (energy, possible averages, weak exchange).

## 2. What the yardstick must have
(a) carried fluid, with an error that falls fast as the grid is refined; (b) no edge that matters: share of F below 1%; (c) a mean shear and a momentum flux; (d) exact averages from many draws; (e) closures solved on the same waves in minutes; (f) memory made by swirls, not by viscosity.

## 3. The candidates
Costs are counts, not timings, unless marked.
| Flow | Exact in it | Cost | Closure errors it shows | It can't show |
|---|---|---|---|---|
| **A. Flat flow (v, w) in the plane across the stream, u carried,** all uniform along x | vorticity along x and, with the source -S v, u are carried by the fluid; Kelvin's theorem | under 5 core seconds a draw at 96² (timed); closure: size of wave and two times only, since the shear doesn't act on v, w | memory on paths against memory at fixed places; whether a ride costs flux; trapping; independence of carrier and carried | stretching; shear acting on the swirls; the way back from u to v; lasting turbulence |
| **B. Flat flow (u, v) in the plane of the shear** | vorticity carried; the shear tilts every wave | like A; closure on waves in two directions | the shear's part in the memory (S t³) with carried fluid; stress of tilted swirls | stretching, lift-up; energy moves to large sizes, so the box matters late |
| **C. Resolved 3-D box, low speed, shear by moving waves** | everything | about 40 to 160 core seconds a draw at 64³ to 80³ (our program, timed); closure with shear on all its waves some 1e6 couples x ages²: core minutes to hours an answer, to be counted again | all of it | high speed; walls |
| **D. Swirls moved by a given smooth flow** (linear equations, partners given) | carried fluid; carrier not cut | cheapest | one swirl's answer, step by step | exchange; partners that answer; averages that must agree with themselves |
| **E. Zeitlin's cut** (flat flow, matrices) | energy and all powers of the vorticity, for the cut system | cheap | closures that use those invariants | **memory on paths: a matrix has no points that move,** so there is no path to read on. Only flat flow; no version with three-dimensional stretching found (one search) |
| **F. Few point vortices** | really carried, no grid | cheapest | trapping, meetings (Dubin's law) | our closures: the energy of a point is infinite and there is no Gaussian start; no carried u unless added |
| **G. Smoothed carrying** (vorticity carried by a filtered velocity) | Kelvin's theorem for the filtered flow | between A and C | as C at fewer waves | it is another fluid, with a size put in; kept as a fallback for C |

**Why A first.** With u = 0 at the start, exactly, viscosity written as random paths X that run back from (x, t),

    u(x,t) = - S E int_0^t v(X_s, s) ds ,      so      -<uv>(t) = S int_0^t < v(x,t) v(X_s, s) > ds

The momentum flux is S times the summed memory of v on the paths. Every closure has to say this one curve, and it can be read from the draws by following paths, age by age, not only in the sum. This is textbook (Taylor's formula for a carried property) and no new claim.
**Second exact writing,** as a check of the reading: solve u as a carried field; <uv> must agree with the paths' integral. If it doesn't, the program is wrong.
**A's price.** v and w never feel S, so nothing learned there says that a memory *under shear* is right. That is B's and C's part. And flat flows grow long-lived vortices, on which closures are known to do badly (from memory); so A is run from a Gaussian start for a few turnovers, and a closure's miss there isn't yet a miss in three dimensions.

## 4. Is the edge out of the way in A?
Share of F at nu = .02, largest value to t = 2: 6% at 64², **1.2% at 96²**. Above the 1% asked in 2(b), so 96² isn't enough at this viscosity; 128² is the next try. The two grids' fluxes (.246, .218) come from different draws, eight each, and can't be compared.

## 5. What I would build
1. A at 128² or finer, with draws, the flux both ways, and the memory curve on paths and at fixed places. *Before any closure:* edge share below 1%, both writings of the flux agree, two grids with the same draws agree within 1%, 200 draws give the flux to 2%.
2. *Control that can fail:* put a uniform random ride on the plane. The exact flux doesn't change. The curve at fixed places must drop, the one on paths must not.
3. Then closures: pairs at fixed places, the reading on paths, Kaneda's. Lines before.
4. B with the same program (one term more). 5. C, once a closure has passed A and B.

**Choices nothing forces:** the starting spectrum, its size beside the box, the viscosity, the number of turnovers, S (in A it only multiplies), 1% as the edge line. All belong to the test bed and none to a rule. Each is varied by two before a result is told.
**Not checked:** the closure costs; literature on closures for flat flow (Kaneda and others have treated it, from memory); how strongly coherent vortices form within the run.
