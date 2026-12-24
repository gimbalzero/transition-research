# F-omega, design: where do the published models stand on the lines that P2 failed?

**Screen-grade diagnosis of published models. No candidate, no constant changed.** 2026-12-23. **Written before the runner exists and before any number.**
Asked for by the coordinator (second decision in [version2_direction.md](version2_direction.md)); it fills finding 8 of the [P2 audit](../judge/v2_p2_audit.md): no standard model was ever shown on these lines.

## 1. Questions
1. Does the omega-based stress frame (SSG/LRR-omega) hold **15a,** the line that closed P2's elliptic-blending frame?
2. Where do the standard models stand on the same lines?

## 2. Lines
Exactly those of [v2_p2_frame.md](../ideas/v2_p2_frame.md), sections 3 to 5, as coded in `screens/p2_lines.py`. Quantities, limits, Reynolds numbers and grid tolerances are **imported from that file** (`passes`, `GRID`, `lnl`, `data`, the bands in y+). No limit moves.

| Line | Quantity | Limit |
|---|---|---|
| **15a, decides** | mean l/(kappa y (1 - y/h)^0.639) - 1 over y+ 60 to 100, kappa 0.401, Re_tau 1000.5 and 5186 | 4 to 8% at both |
| 14a | pipe's length shorter than the channel's, mean over y+ 5 to 40, Re_tau 181 | 3 to 9% |
| 14b | the same at y+ 5, 10, 20, 30, 40 | positive |
| 15b | length against simulation at y+ 60, 80, 100 | 3% |
| 15c | excess at y+ 60 to 100 over the model's own log layer, Re_tau 5186 | positive |
| 16a | ln l of the channel at 5186 minus Couette flow at Re_tau 131.6 and 250, y+ 5 to 15 | within 0.05 |
| 16b | the same against the channel at 109 and 150, y+ 5 to 40 | 0.336 ± 0.08, 0.199 ± 0.05 |
| 10 | kappa of the log layer; spread of uv/k and of eps y there | 0.37 to 0.42; 20% each |
| F | wall stress at equal bulk Reynolds number: channel 1000, 5186; pipe 361, 550, 999 | 1.5% |

- l = sqrt(-uv)/(dU/dy) in wall units. -uv is the model's own turbulent shear stress. dU/dy is a spline of U, as for P2.
- P2's line L (friction at 109, 150, 181) is printed beside, and line 9 (total stress closes) as a code check. For these solvers it is measured as the largest gap between viscous plus turbulent stress and the exact total, and must stay below 1e-3.
- **Not defined:** S-A and version 1 carry no k or eps, so for them line 10 is kappa alone, and is marked so.

## 3. Models
Published constants, solvers of `src/turbmom` unchanged:

| Model | First code | Second code, on 15a |
|---|---|---|
| **SSG/LRR-omega** | `b1d_ssglrr` | `b1d_ssglrr_second` |
| S-A, k-omega 2006, SST | `b1d` | `b1d_second` |
| k-epsilon (Launder-Sharma) | `b1d_ke` | `b1d_ke_second` |
| version 1 (`principle-c1`) | its own length and shear functions, from `b1d_v1` | none; it is algebraic |
| P2's published elliptic set | not run again; its committed numbers are printed beside | - |

Version 1 is our scored rule with its frozen constants. No new candidate.
**The flows are driven by the wall stress,** as for P2: the pipe gets its Re_tau through the pressure gradient. For Couette flow the plate speed is found that gives Re_tau.

## 4. Rows
Compared by equations and viscosity, across flow names (`frozen_inputs.json`, wall rows):
- **Channel at Re_tau 1000.5 is a row under another name.** To all these models a symmetric channel and the benchmark's open channel are the same problem; its Re_b/2 of 19930 is 0.3% from the open-channel row at 19999.5. The channel at 181 may come near the open-channel row at 2850. *P2, a candidate, solved the same channel at 1000.5; its page doesn't say so.*
- No pipe, channel or Couette input lies within 2% of a row of the same name. Nearest: pipe 37700 against 44000, channel 1000.5 against 934, Couette Re_tau 250 near the row at Re_c 4800.
- The runner prints, for every solve, the nearest such row and marks those within 2%. For published and already scored models this is allowed (coordinator); it is said here.
- Not touched: Couette-Poiseuille, annulus, rotating, curved, rough, injection and suction.

## 5. Convergence
- 200 and 400 cells from wall to centre, on each verified solver's own wall grid (it refines at the wall too, unlike P2's). The tolerances are P2's. A number that moves by more gets 800 cells; if 400 to 800 still moves by more, "not settled": no verdict on that line.
- A second start, ten times the eddy viscosity: change in ln l and U_b+ below 1e-3.
- **15a in both codes:** they must agree within 0.8 points (P2's grid tolerance for it) at both Reynolds numbers. If not: no verdict for that model.

## 6. Reading, fixed before the run
| Outcome | Then |
|---|---|
| SSG/LRR-omega holds 15a | the omega frame goes into version 2's derivation as it stands |
| it misses 15a | the budget split of section 7 names the term that is off first. **An assumption to derive anew; no repair is proposed** |
| every model misses 15a | said plainly: the line asks for something no standard closure gives. The coordinator has its data checked |
| some eddy-viscosity model holds 15a and the stress model doesn't | the stress frame is not what the line needs |

*A pass on 15a alone shows only that line.* Lines that a model was tuned to in effect (kappa, friction) count for nothing new.

## 7. The split, for SSG/LRR-omega and the other models that carry k
- Change from Re_tau 5186 to 1000.5, mean over y+ 60 to 100, in 100 Δln: -uv, k, eps, P/eps, S. The same from the simulations (`channel_lee_moser`; eps from the k budget). The audit gives for the simulation -6.9, -28.8, -5.7, -1.1, +0.1.
- **Order of blame,** from l² = (-uv)/S² and P = (-uv) S: stress is fixed by the momentum balance. So the change of S decides 15a. S = (P/eps) eps/(-uv): the term "off first" is whichever of **eps** and **P/eps** has the larger error in its change. k is printed because the closure ties eps and the stress to it, but it doesn't enter l.
- Also the *level* at each Reynolds number: ln of model over simulation for the same quantities, since a line can fail by level or by change.
- Terms of the k budget of SSG/LRR-omega at y+ 60, 80, 100, against the simulation: production, dissipation, diffusion, over the production.

## 8. Predictions, before any number
*What I have seen:* P2's results and audit, the scores by family (not by row) in the stress model's audit, no length profile of any of these models.

| Model | 15a holds | why | 14a holds | 14b holds |
|---|---|---|---|---|
| SSG/LRR-omega | 8% | built to follow a log law with kappa near 0.41; that gives an excess of about 2% over 0.401, not 4 to 8 | 40% | 40% |
| S-A | 4% | length kappa y times a damping below 1 | 25% | 45% |
| k-omega 2006 | 12% | the same log law; omega's viscous part may lift the length above it | 40% | 45% |
| SST | 10% | as k-omega | 35% | 40% |
| k-epsilon | 5% | damping still acts at y+ 60 to 100 | 45% | 45% |
| version 1 | 3% | damping of at most 1 | 55% | 80% |

- **Every model misses 15a: 70%.**
- If the stress model misses, I expect it by *level* at 5186 (too short by 3 to 8 points) and by *change* too (a fall of 2 to 8 points towards 1000, where the simulation has -0.9).
- 15c, for the omega models: holds, 50%. 16a: holds for all, 70%.

## 9. Fixed while the runner was written, before the run
- `screens/f_omega.py` replaces only the function `solve` of `p2_lines.py`; `report`, `passes`, `friction`, `starts`, `GRID` and `data` are P2's own code.
- Mechanics were tried at Re_tau 7000, and Couette 400 and 3000, printing changes only. There the second codes agree with the first to 1e-4 in dU/dy at y+ 60 to 100 (k-epsilon 5e-4), and version 1's functions agree with its own solver to 5e-6.
- The profile is cut at y/h 0.6 (the lines read up to 0.37). In SSG/LRR-omega the velocity gradient changes sign near y/h 0.85 to 0.89 at Re_tau 7000, where its blending switches back towards the near-wall set.
- **Asked for by the coordinator:** line 15a uses a fixed kappa of 0.401. The output also takes 15a apart into the level of the model's own log layer and the excess over it (15c), so a miss by kappa alone can be seen. The verdict stays with the line as written.
- The Kasagi file for channel 109 was fetched from its laboratory; its checksum is the one in `p2_lines.py`; it is not committed.

**For the register:** six models on 11 flows of three kinds. Published models as a diagnosis; entered before the run.
