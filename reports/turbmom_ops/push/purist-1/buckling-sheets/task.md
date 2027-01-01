# Task: mean flow and small swirls solved together
**Don't open** `claim.md`, `plan.md`, `numbers*`, `conv*` here, nor the ledger lines of today: they hold a prediction.

**Mean flow** (x along, y up, z across; S = 1): velocity (S y + a(z,t), v(z,t), 0). Small swirls u' act on it:
    a_t = -S v - d/dz <u'w'>,      v_t = -d/dz <v'w'>        no pressure, no viscosity
**Small swirls** feel at each z the local uniform gradient, du_i/dx_j = A_ij: A = [[0, S, a_z],[0, 0, v_z],[0, 0, 0]], and move linearly:
    dk/dt = -A^T k,    du/dt = -A u + 2 k (k.A u)/k^2
The mean flow doesn't carry them in z, so each z has its own swirls. They are born isotropic (all directions of k equally likely, u perpendicular to k, both directions alike) with energy (1/2)<u'.u'> = 1, and are replaced at random: each lives a time drawn from an exponential law of mean T = 1. Replacement does nothing to the mean flow. Averages are over directions and over ages.
**Start:** swirls in the settled state of a = v = 0; then a tiny ripple, a = eps cos(Kz), v free to choose.

**Wanted:** the growth rate sigma of the fastest growing ripple, for K = .05, .1, .2, .4, after the start has died away (say how you know), or by solving the linear problem for exp(sigma t) directly. Two different ways if you can. Then sigma/K against K, carried to K = 0 (value and slope), with errors from step, ages, directions and eps. Check first: with a = v = 0 held, the energy, and -<u'v'>, settle; give both.
**Don't** replace the swirls' response by any slow-change formula. If the equations above look wrong to you, say so before running.
**Hand in** in `run/`: programs as `.py.txt`, outputs as `.txt`, `result.md` (half a page). Minutes of computing, not hours; 4 cores.
