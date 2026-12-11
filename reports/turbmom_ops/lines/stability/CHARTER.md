# Line `stability`: the mean flow sits at marginal stability

**Foundation.** Turbulence is what an unstable mean flow does until the mean flow it leaves behind is only just
unstable. The momentum the eddies carry is therefore not set by a length measured from a wall: it is whatever amount
holds the mean profile at the edge of instability. The stress follows from a stability condition on the mean profile
itself (with the eddy stress acting back on the disturbance, or not: that is the first choice to examine).

**Why this is different in kind.** No wall distance and no prescribed length. Geometry enters only through the
boundary conditions of a stability problem, so the same statement is defined in a pipe, a jet and behind a step
(requirement R10).

**Known prior art to check first** (prior-art agent, before the first derivation): Malkus's marginal-stability theory
of turbulent channel flow and its criticism by Reynolds and Tiederman; upper-bound theory (Howard, Busse); the
restricted-nonlinear, quasi-linear and resolvent descriptions built on the mean profile. An idea already published is
tested as published, with its authors' constants.

**Assets already in the repository.** The paused hyptran project holds linear stability and parabolised stability
solvers (`src/hyptran/`); `src/turbmom/` holds the mean-flow solvers for every benchmark row.

**Entry exam.** Plane channel and pipe: the mean profile and friction from the foundation alone.

**First cheap decisive tests (sketch lane).**
1. Take measured mean profiles (channel DNS, the plane jet, the mixing layer) and compute how far each is from
   marginal stability under the simplest version of the condition. If measured turbulent profiles are nowhere near
   marginal by any consistent measure, the simplest version is dead; say which version is left.
2. Does the condition, applied to the plane jet and the round jet, order their spreading rates the right way
   (requirement L5)? That is the row every local rule failed.

**Kill conditions.** Three judged negatives in a row on this foundation; or the entry exam cannot be passed without a
wall-distance input.

**Constants allowed.** State the count in each derivation; the goal's tier 2 allows seven in total.
