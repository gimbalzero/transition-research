# Dragan's card: how long a swirl keeps the motion it was given (screen-grade, unjudged)

[core.md](core.md) (written first, unchanged), [predictions.md](predictions.md) (pushed before computing), `validation/turbmom_v2_dragan_fading.py` and `.log` (11 s). No flow data opened.

## Core
Carrying the fluid along or turning the observer changes no distance between particles, so only distances changing can erase memory. No coefficient is put in: the rate is a kinematic rate.
- **A, size.** A swirl remembers until neighbours and mean flow change its size e-fold: `d ln k/dt = -n.S.n`.
- **B, lasting separation** (rival). Only separation that keeps growing erases; turning undoes some stretching.
- **C, shared shape.** Memory as the overlap of a material ball's shape with its first one. Sketch only: no equations, the overlap measure is free.

**Already here:** A's sentence is Rafael's ([size change](../../v2_size_change.md): `K` 2.07, another rate built on it). The sharp-cut eddy-damped rate is published with a hand-set 0.36 (Pouquet et al. 1975, recall).
New as far as I looked: A's rate as `sqrt(2/15)` and its dependence on direction; B1. No proper prior-art check.

## Forms
Each gives only the fading rate `mu` for an eddy-damped exchange, lifetime `1/(mu_k+mu_p+mu_q)`, plus `nu k^2`. Exact part: `d ln k/dt = -n.S.n`; the isotropic mean `<(n.S.n)^2> = (2/15) <S:S>`.

| | Rate | Assumptions | Choices |
|---|---|---|---|
| A1 | `mu^2 = (n.S.n)^2 + sum_{p<k} (n.p)^2 n.Phi(p).n` | eddy-damped exchange; size change erases; swirl is a wave; neighbours frozen | e-fold; rms; cut at `k`; adding in squares (4) |
| A2 | `1/mu` = time at which the variance of `ln k` is 1, neighbours' strain fading at their own `mu_p` | first three; neighbours fade exponentially | unit variance; cut; adding in squares (3) |
| B1 | `mu = <max(0, largest Re eigenvalue of (mean + neighbours' gradient))>` | eddy-damped exchange; lasting stretch erases; neighbours frozen and Gaussian | largest eigenvalue; mean; cut (3) |

**Numbers:** `2/15` follows from averaging over directions. B1's 0.414 is a Gaussian average (Monte Carlo). **The cut at `k` is a number (1) that I chose.**

## Box turbulence (`K` measured about 1.5 to 1.7, known beforehand)
| Form | `lambda = mu/(int_0^k p^2 E)^(1/2)` | `K` | Against my prediction |
|---|---|---|---|
| A1 | 0.365 | **1.41** | as said: low, a miss |
| A2 | 0.329 | **1.32** | as said: lower still |
| B1 | 0.414 | **1.53** | inside my guess, inside measured |
| other choices: A1 mean modulus / doubling | 0.291 / 0.527 | 1.21 / 1.80 | |
| B1 root mean square | 0.498 | 1.73 | |
| A1 cut at `k/2` / `2k` | 0.230 / 0.580 | 1.04 / 1.92 | |

**B1's 1.53 is no evidence:** its own choices run from 1.53 to 1.73, the cut alone moves any form by a factor 1.8, and the measured value was known. Check of the program: `K(0.36) = 1.397`, as `fp28`.
**Against B1, and A1:** neighbours that change give less lasting stretch than frozen ones (A2 shows it for A: 0.365 to 0.329). From memory, unchecked: particle tracking in simulations finds line stretching and
Lyapunov rates well below the frozen values. If so, the honest version of B has a much smaller `lambda` and misses low.

## What each does elsewhere
| | A1, A2 | B1 |
|---|---|---|
| Energy | kept, triad by triad | same |
| Averages never negative | yes in round steady turbulence; **in a mean flow no guarantee**, the exchange structure decides | same |
| Uniform carrying | nothing | nothing |
| Turning | no effect on `mu` at a given instant; only through `n` being turned by the mean flow | rate falls: 0.89, 0.71, 0.57, 0.54 at turning = 0.5, 1, 2, 4 times the neighbours' `(S:S)^(1/2)` |
| Plain mean shear (same scale) | acts on `n1 n2 != 0` only, second order | rate **rises**: 1.06, 1.19, 1.47, 1.90, although the shear alone erases nothing |
| Weak shear, first order | no change of `mu` (by symmetry) | no change of `mu` |
| Viscosity alone | `mu = nu k^2`, exact | same |
| Wall | **not defined**: no `n` across the layer. Needs an operator for "size", as Rafael's | pointwise from the local gradient; "neighbours up to `k`" still needs a size between walls |
| Free layer | same rule | same rule |

## Weakest point
"Neighbours are the swirls larger than itself, cut exactly at `k`." Nothing in geometry fixes it, and `K` goes as cut^(4/9). Without a reason for the cut, neither core is free of a tuned number. A size measured
by an operator, or a triad-by-triad condition (which of the three can change which), is what would have to replace it.
**Second:** this is only the time. The structure that carries it in a mean flow is where the project is stuck (order of work, step 1), and I add nothing there.

## Surprising predictions (testable on a simulation of uniform shear or of a box)
1. **A:** at one wave number, motion that doesn't vary along the flow (`k1 = 0`, streaks) forgets no faster however strong the mean shear is; motion leaning along the diagonals forgets much faster.
2. **B:** at one wave number, the fading doesn't depend on direction at all, and adding rotation at about the neighbours' strain rate lengthens memory by about 1.4.

A decides against B by looking at whether decorrelation depends on the direction of `k` under strong shear. I have not looked.
