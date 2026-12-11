# Line `nonlocal`: the stress is an integral over the surrounding mean flow

**Foundation.** An eddy carries momentum across its own size, so the stress at a point depends on the mean strain
over a neighbourhood, not on the strain at that point: τ(x) = ∫ K(x, x′) S(x′) dx′. The work is to derive the kernel's
size and shape from the flow itself (its vorticity-bearing width, its own stress field), with walls entering as
boundaries of the integral and not as a distance function.

**Why this is different in kind.** Every rule tried so far is local in the strain. Today's failures are all
statements about what a local rule cannot see: the length after reattachment remembers the shear layer above it
(D42, D43); no single free-shear constant puts the seven free-shear rows in band, decided by the wall jet and the mixing
layer, with the cause not established (D44); the outer length under adverse pressure gradient shortens at fixed thickness (D41).

**Known prior art to check first** (prior-art agent, before the first derivation): non-local and fractional-gradient
mixing-length models (for example Egolf's difference-quotient model, Hamba's non-local eddy viscosity from DNS,
measured eddy-viscosity kernels by the macroscopic forcing method). Hamba-type kernels measured in channel DNS are a
direct test of any proposed kernel. An idea already published is tested as published.

**Entry exam.** Plane channel and pipe: the log layer and friction from the kernel alone. A kernel whose width
scales with distance to the wall reproduces the log law trivially and has smuggled the wall distance back in: the
exam must be passed with the width set by a flow quantity, and the charter's claim to differ in kind depends on it.

**First cheap decisive tests (sketch lane).**
1. On committed DNS (channel, the high-Reynolds-number boundary layers, the jets), what kernel width does the
   measured stress and strain imply at each height, and does one flow-derived scale collapse it across wall and free
   flows? If only wall distance collapses the wall rows, this line reduces to the incumbent; say so.
2. Does a kernel that passes the plane jet give the round jet and the wake without a new constant (L5)?

**Kill conditions.** Three judged negatives in a row; or the kernel width needs wall distance to pass the entry exam.

**Constants allowed.** State the count in each derivation; the goal's tier 2 allows seven in total.
