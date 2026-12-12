# What the benchmark covers, and what it does not

Adopted 2026-12-11. The benchmark ([progress_benchmark.json](progress_benchmark.json), version 3) was built by this
project: we chose its 76 rows and their pass bands. This table states its reach so that no report claims more. A
paper title may name the covered classes; it may not say "all flows".

## Covered (rows on the bar)

| Class | Rows | Notes |
|---|---|---|
| Pipes, channels, open channel, Couette and Couette-Poiseuille flows | 26 | friction against DNS; many rows are one flow at several Reynolds numbers, so they are not independent |
| Boundary layers with zero and adverse pressure gradient | 34 | marched layers scored against LES and DNS; the adverse-gradient rows come from one LES family at two groups of stations |
| Plane and round jets, plane wake, mixing layers, wall jet | 11 | spreading rates and two ratios; targets are ranges because the rates depend on how the flow started |
| Separated flows: backward step, periodic hill, wall hump, NACA 4412 near stall, cylinder | 5 | one number per flow; the reference models can run the first three, the airfoil is being built, the cylinder needs an unsteady solver |

Held-out checks outside the bar: square duct, annulus, supersonic channel and pipe, and the sealed set `heldout1`
(nine targets, [vault/README.md](vault/README.md)).

## Known weaknesses of the covered part

- **Our own construction.** Rows and bands were chosen by the project, most of them before the rule they now score.
  An outside review of the rows is open ([external_review_brief.md](external_review_brief.md)).
- **Rows are not independent.** Families are weighted equally to limit this, but inside a family one flow at five
  Reynolds numbers counts five times.
- **Mostly integral numbers.** Friction, spreading rate, reattachment length. Few rows test a profile or a stress.
- **Bands decide passes.** ±3% of DNS, ±5% of LES, the spread across experiments. A row near a band edge can flip
  with the band; the two-resolution check guards the solver side only.
- **Favourable pressure gradient, relaminarisation, and high-Reynolds-number adverse gradient** have no row (the
  last for lack of open data: see the wanted list in [papers.md](papers.md)).

## Not covered (no row, no data directory, no solver path)

| Class | Why it matters for "one rule" | Status |
|---|---|---|
| Streamline curvature and system rotation (curved channel, rotating channel, swirl) | the classic failure of eddy-viscosity rules; changes the stress without changing the strain | **no bar row, but data and solver paths exist** (corrected 2026-12-12 after the scout report): `data/curved_channel_dns`, `data/rotating_channel_dns`, `data/rotating_pipe_dns`, `src/turbmom/rotcurv.py`, `validation/turbmom_curved_channel*.py`, `turbmom_rotating_channel.py`, `turbmom_rotating_pipe.py`, `turbmom_curvature_law.py`, `turbmom_convex_curvature.py`. A candidate held-out class; adding rows is a benchmark change and needs a judged decision |
| Wall roughness | changes the wall boundary condition of every wall flow | not started |
| Compressibility beyond the two supersonic held-out checks; shock interaction | aerospace relevance | hyptran (paused) is about transition, not momentum transport |
| Heat and scalar transport, buoyancy, stratification | the same eddies carry heat; a momentum rule that fails here is not a rule about eddies | not started |
| Three-dimensional mean flow (skewed boundary layers, corner flows beyond the square duct, wing-body junction) | stress and strain are not aligned | square duct only (held-out) |
| Unsteady mean flow (oscillating pipe, vortex shedding) | history effects | cylinder row is on the bar but cannot be run |
| Transition and relaminarisation | where turbulence starts and stops | out of scope by definition of the question |
| Free-surface and two-phase flows, non-Newtonian fluids, magnetohydrodynamics | other physics | out of scope |

## How a class gets added

A class is added with a cited target and its spread (skill `turbmom-find-target`), a solver path the reference
models can run, and rows frozen before any line's rule is scored on them. New classes are added to the bar in
batches with a new benchmark version, and the bar is expected to fall when that happens. Tier 3 of
[goal.md](goal.md) needs a sealed set drawn from classes added after the rule was frozen.
