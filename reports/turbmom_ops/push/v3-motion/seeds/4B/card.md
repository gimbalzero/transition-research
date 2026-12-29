# 4B: The eddy that wears its own copy (Wymond, 29 December 2026). Hangs on the owner's word.
Screen-grade.

## Core
Far from walls and viscosity, the law for the effect of motions finer than D is the same law at 2D, fixed by the step from 2D to D. False if, in resolved data at cuts well inside one layer, its coefficient still changes with D.

## One answer, a line, or none?
Heat balance: c_child Q(cut) = flux = c_parent Q(parent), Q = D^2<|S|^3>. So parent = c Q(cut)/Q(parent). If both levels looked alike for every c, every c would be fixed (the known flaw). Only the distortion a wrong child leaves at its own cut singles c out.
Toy (Sabra shell model, size ratio 2^r, drain like |S|D^2; same at 9 and 12 shells): r=2 has one fixed point, c=0.52, reached from 2 and climbing from 0.05 (0.46 after 4 generations). r=1, 3: none for c 0.05 to 2 (parent near 0.42c, 0.73c at small c). Over r=1..8, roots near 0.52 (r=2), 0.21 (r=5), 0.20 (r=7), 0.29 (r=8), none at 4, 6: no convergence. My existence argument failed.

## Forms
- F1, neighbourhood copy: stress = c[(uu)~ - u~u~], c from heat. A law of nearby velocity.
- F2, local: stress = -2cD^2|S|S, c from the two-level identity. A law of strain now; best, the one with a toy analogue.
- F3, carried subgrid heat e: viscosity c1 D sqrt(e), loss c2 e^1.5/D; c1, c2 from drain and energy identities. Diffusion of e free.
- F4, history law: chances of the unresolved given the resolved past, self-copying. Infinitely many conditions.
- F2v (start repaired): build upward from the exact end, c=0 where nothing is unresolved; c at each Re_D = |S|D^2/nu from the level below.

**F2 in full.** Unknowns u(3), p, c: 5. Equations 5: momentum, continuity, c<M:S~> = <L:S~>, with L = (uu)~ - u~u~ (deviator), M = -2[4D^2|S~|S~ - (D^2|S|S)~]. No slip, periodic ends, the flow's force. Contraction with S~ because heat is the exact budget.
**This is the dynamic Smagorinsky model (Germano and others 1991; from memory, not opened).** Not new.

## Choices
| Choice | Standing |
|---|---|
| separate box: height, place, top, bottom, forcing | **free**; absent in F2 on the whole flow |
| resolved fraction D/y, also near wall | hoped numerical; not shown: **free** |
| filter | plane: forced by laminar limit; shape **free** |
| variables, tensor, memory | **free** (F1-F4) |
| averages (symmetry, time) | numerical |
| shrink ratio | **free** (toy: no convergence) |
| which fixed point | continuation from c=0 (fixed now) |
| "smallest box alive" | dropped for refinement |
| wall box and join | none in F2 |
| child's rotation | through resolved motion only: assumption |
| negative c | no clipping; stability not shown |

## Ada's eight conditions
| Condition | F1-F3 solved in run | F2v chain (F4 alike) |
|---|---|---|
|1 no choice| no: filter, ratio, D(y)| no: box size, forcing|
|2 never stored| met| only if chain re-solved each use|
|3 converged| not shown| not shown|
|4 not compared| met| met|
|5 words, refutation| Core| Core|
|6 several states| continuation| continuation from c=0 (F4: none)|
|7 not benchmark| whole flow simulated| periodic box; none run|
|8 cost, share| whole flow, coarse| chain plus whole flow|

The ruling doesn't settle F2 (no small piece).

## Limits
Parallel laminar flow: plane filtering gives L_xy=0, c=0. No strain, no shear stress. Uniform speed changes nothing. Spin: filtered Coriolis is exact, identity unchanged, both walls, no switch. Channel, Couette, pipe: same.
**Logarithm:** not from a periodic shear box: stress goes as (S L_z)^2, so slope holds L_z/y, free (Sekimoto, Dong, Jimenez 2016: width "sets the length and velocity scales"). With F2 standing on the wall it is an output, if D/y converges.

## Finer motion
Heat passes down the chain to viscosity. By Kolmogorov scaling (assumed) the halvings grow as 0.75 log2(y+): 6, 7.5, 9 at y+ 180, 1000, 5000, up to an offset.

## Surprising prediction
On the calm side of a spinning channel the fine-level coefficient does not fade with spin; only resolved motion does. Arithmetic: Omega/S_D goes as D^(2/3), 0.16 of its value after four halvings. I can't derive the seed's sharp break height. Deciding solve: that side at three D/y, following the height where resolved motion stops; smearing under refinement refutes the break.

## Cost (estimates, core hours)
First decisive (3-D forced box, ratios 2, 4, 8, three nets): 10-30. Channel with F2: Re_tau 180, 5-20; 5000, 1000-10000 (wall layer resolved): hardly cheaper than simulation.

## Weakest point
The answer depends on which level is parent; richer laws need a choice of which moments to match.

## Nearest work
Germano 1991 (memory). Porte-Agel, Meneveau, Parlange 2000 drop scale sameness near the ground (search summary; paper refused, 405). Biferale, Mailybaev, Parisi 2017 close Sabra by multiplier statistics from "a single long-time simulation" (opened): F4's kind, not self-solved.

## What would kill
F1: too little drain, or c<0. F2: c depends on ratio in deep inertial data. F3: no positive c2. F4: iteration doesn't settle. Core: scale dependence surviving large separation.

## Forms tried: 8
Pure rescaling (dropped: every c fixed). Toy drain on last shell by |u_N| (dropped: not steady; flux 7.0 two levels up, drain 2.05). Toy strain from one shell (dropped: ripple at cut, root only at r=2, near 0.86; changed after seeing this). Kept: F1, F2, F2v, F3, F4.

## Log
No value compared with a measured one. Steering risk: knowing the dynamic model is thought to work favoured F2. Toy time about 15 core minutes, over the 10 allowed.
