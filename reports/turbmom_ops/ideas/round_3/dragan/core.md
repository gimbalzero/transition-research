# Dragan: three cores on how long a swirl keeps its motion (written before reading; never edited afterwards)

Seen before writing: the brief, `AGENTS.md`, the one-page map the session start prints, and the last three commit titles. No page of `ideas/`, `judge/`, requirements or ledger.

**What all observers agree on.** Carrying the whole fluid along, or turning the observer, changes no distance between two fluid particles. So nothing built on
velocity, or on the observer's own vorticity, may erase memory. What may: how distances between neighbours change (strain `S`), the turning of the fluid seen by a
non-turning observer (`W`, the same for every turning observer once `2 Omega` is added), lengths (a swirl's size, a wall distance) and viscosity.

## Core A: a swirl keeps its motion while it keeps its size
**Claim.** A swirl is a pattern with a size `1/k` and a direction `n` across its crests. It remembers until its neighbours and the mean flow have changed its size e-fold.
**Why.** Turning and carrying it leaves it the same swirl; only a change of size makes it a different one, exchanging with different partners. Kinematics give
`d ln k/dt = -n.S.n`, so no coefficient is needed: rate = how fast the size changes. From neighbours (random), the root mean square of `n.s.n`; for isotropic neighbours
this is `(2/15) s:s`, the same for every `n`. "Neighbours" means swirls larger than itself: `s:s = integral_0^k p^2 E(p) dp`.
**Choices here:** e-fold (not doubling); root mean square (not mean modulus); only larger swirls (cut at `k`); mean and random parts added in squares.
I know the root mean square gives `sqrt(2/15) = 0.365`, and I remember a fitted constant of the eddy-damped closures near 0.36. That is recall, unchecked, and it did not pick the choices above; other choices get listed with their results.
- **Near a wall:** nothing new is added. The wall acts by allowing no swirl wider than the room there, so the neighbour sum is over what fits; memory shortens as `y / (stress velocity)`. At the wall only viscosity is left.
- **Uniform shear `dU/dy`:** mean part `n.S.n = (dU/dy) n1 n2`. Swirls with no variation along the flow (`n1 = 0`, streaks) do not have their size changed by the mean:
  they live as long as the neighbours let them. Swirls leaning along the diagonals forget fastest. Memory depends on direction, not only size.
- **Free layer:** the same rule; no wall, so the largest size is the layer's own, and the same swirl lives longer than at equal size next to a wall only through what fits.
- **Rotation:** size is untouched by the observer's turning, so rotation does not enter the memory time. It enters the waves (Coriolis phases), which the momentum
  equations already carry. Box turbulence in rotation slows because partners get out of step, not because memory changes.

## Core B: only lasting separation erases
**Claim.** Memory is lost at the rate at which neighbouring fluid particles go on separating exponentially. A stretch that is later undone erases nothing.
**Why.** Folding back and forth returns the pattern; only growth of distance that keeps growing cannot be reversed. It is a rate all observers agree on.
- **Uniform shear:** the mean shear separates particles only in proportion to time, so it erases **nothing** by itself; only the swirls do. With turning beating strain
  (inside a vortex) nothing is erased; with strain beating turning, memory is short. So memory is long in vortex cores and short between them.
- **Near a wall:** next to the wall the flow is nearly plane shear, so memory there is long compared with `1/(dU/dy)`.
- **Free layer:** the same; rolled-up vortices keep memory, braids lose it.
- **Rotation:** background rotation of an inertial fluid changes the turning, so it changes where strain beats turning: unlike A, rotation enters the time.

## Core C: memory is the shared shape
**Claim.** A swirl's motion lives in the material it was given to. What it remembers is the part of a small material ball's shape that has not changed: the correlation
of its present shape with its first one, set by the deformation tensor alone (objective, no rate chosen by us).
**Why.** It gives a memory *function*, not one time, and it cannot turn negative if built from a positive overlap of the two shapes.
- **Uniform shear:** the shape keeps changing linearly, so memory falls as a power of time, not exponentially. **Near a wall** the same, cut off by viscosity.
- **Rotation / free layer:** pure turning of a ball changes nothing: full memory.
- Weak point seen at once: which measure of overlap is a free choice.

**Order:** A first (most fixed by geometry), B as its rival (it differs exactly where the mean flow is a plain shear), C kept as a sketch.
