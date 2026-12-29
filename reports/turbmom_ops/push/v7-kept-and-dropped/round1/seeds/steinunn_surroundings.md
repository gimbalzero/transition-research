SEEDER REPORT  source=open quantum systems with memory

**Seed 1. The dressed swirl**

- **Core:** A thing strongly coupled to its surroundings is the wrong thing to follow. Follow it together with the part of the surroundings that moves in step with it at once, and let only the part that lags or deforms it count as "the bath".
- **Everyday picture:** A walker in deep snow. Count walker plus the snow stuck to the boots, and only the snow that slides off drags.
- **Carried along:** The dressing: which part of the neighbourhood currently moves with the group, and how quickly it can re-form. Given up: a fixed list of which modes are "system". The split depends on relative speeds and is found by demanding that the leftover coupling be as small as possible. That demand is itself a choice needing a physical reason.
- **Puzzles:** Fact 4, since uniform carrying goes entirely into the dressing and drops out, also for a moving observer. Fact 3, since what destroys the group's shared phase is only the leftover. Fact 5: no gap is assumed, because each size is carried by larger ones and disturbed by comparable ones.
- **Where it breaks:** The quantum version relies on linear coupling to a harmonic bath, where the shift is exact. Eddies carry each other nonlinearly, and the carrier is itself carried.
- **Followed / left out:** dressed groups / lagging distortion, entering only as memory.
- **Papers:** the polaron transformation is from memory.

**Seed 2. The memory that answers every prod**

- **Core:** The past need not be described by what the surroundings are doing. It is enough to know how they would answer every possible sequence of prods from the few followed things, and that answer can need far fewer remembered states than the surroundings have. The cut is made between past and future, not between large and small.
- **Everyday picture:** You don't model a friend's brain. You keep the few impressions that change how they will respond next.
- **Carried along:** A handful of nameless "memory states" linking past to future, each defined only by its future effect. They are not eddies of any size. Their number grows until the answers stop changing.
- **Puzzles:** Fact 1: the exact push is rebuilt as a step-by-step recursion with a small internal store. Fact 5: no scale gap is needed, only compressibility in time, which must be shown. Fact 6: a driven steady state is a fixed point of the stepping.
- **Where it breaks:** The known cheap constructions are for Gaussian baths whose evolution is independent of what the system does to them, so one memory object is reused for any forcing. Eddies are non-Gaussian and mean shear reshapes them, so the memory must be computed jointly with the followed things.
- **Followed / left out:** resolved few plus memory states / every past detail that changes no future response.
- **Papers:** Keeling, Stoudenmire, Bañuls, Reichman, process tensors, https://arxiv.org/html/2509.07661v1 (first 100k characters, via a summarising fetch).

**Seed 3. The neighbourhood that reproduces itself, built out from the wall**

- **Core:** There is no separate bath; each piece of fluid is bath to the next. Carry the total influence that everything on one side exerts, and require that adding one more layer give back the influence on the layer after it. Step through height, not through time.
- **Everyday picture:** A rumour passed along a queue. What person n+1 hears is what reached n, after n has added their own part.
- **Carried along:** A whole time history of influence (how a layer is pushed, and how it would answer if pushed) as one object passed from layer to layer. In the interior of uniform shear it should repeat or rescale. At the wall it starts empty.
- **Puzzles:** Fact 7: the wall is the starting condition, with no damping rule. Two walls give two recursions that must agree in the middle. Fact 2: partners enter collectively. A flux with zero local gradient is natural, since the object knows about distant layers. The field also has a solvable point where the neighbourhood forgets instantly, and expands around it; a many-partner limit might serve as such a point, which is my conjecture.
- **Where it breaks:** The original has nearest-neighbour coupling, a strict light cone and identical sites. Pressure acts at all distances at once, heights are not identical, and compression of the influence worsens away from the solvable points.
- **Followed / left out:** one layer and the incoming influence / the states of all other layers.
- **Papers:** Lerose, Sonner, Abanin, influence matrix, https://ar5iv.labs.arxiv.org/html/2009.10105 (first 100k characters, summarised).

**Seed 4. The ledger of returns**

- **Core:** Don't evolve the fluid; evolve the question "what is the momentum flux here?" backwards in time. The question spreads from simple quantities into products of ever more eddies. What matters for transport is only the share that ever comes back to simple ones, and among enormously many routes with mixed signs the returns largely cancel.
- **Everyday picture:** Ink diffusing into a maze. You care only about what finds its way back to the door.
- **Carried along:** The weight of the question at each level of complexity (one eddy, a pair, a triad...), with its flow up and back. Given up: everything beyond a chosen depth, with the depth raised until the flux stops moving. Totals that the equations conserve must be exempt from the discarding. A later variant puts an ensemble average in place of the discarded part instead of zero.
- **Puzzles:** Fact 1: the memory is exactly the returning weight. Fact 3: forgetting is weight leaving for many-body products, with no viscosity needed. Fact 2: "very many partners" is what makes returns cancel. Fact 6: the drive enters where the question meets the mean flow.
- **Where it breaks:** The exponential smallness of returns is argued heuristically for 1-D, high-temperature spin chains with random-like signs, where "length" of a product is clear. Turbulence has coherent structures that make signs correlated, and no size gap, so complexity must be counted in interactions rather than in extent.
- **Followed / left out:** low-complexity parts of the flux question / high-complexity weight.
- **Papers:** von Keyserlingk, Pollmann, Rakovszky, operator backflow, https://ar5iv.labs.arxiv.org/html/2111.09904 (first 100k characters, summarised). The ensemble-average variant is from a search summary only, https://arxiv.org/html/2408.08249v1.

No project files were read, and no project details went into any search.

Sources:
- [Process tensor approaches to non-Markovian quantum dynamics](https://arxiv.org/html/2509.07661v1)
- [Influence matrix approach to many-body Floquet dynamics](https://ar5iv.labs.arxiv.org/html/2009.10105)
- [Operator backflow and the classical simulation of quantum transport](https://ar5iv.labs.arxiv.org/html/2111.09904)
- [Extension of dissipation-assisted operator evolution](https://arxiv.org/html/2408.08249v1) (search summary only)
