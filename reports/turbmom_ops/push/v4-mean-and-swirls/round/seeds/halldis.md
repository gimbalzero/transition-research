SEEDER REPORT  source=assumption breaker (Halldis)

**What I assume and what I read.** The four seeds are proposals in words, with no derivation or computation behind them. I read only web pages through a summarising tool, and only in part (links at the end). "[mem]" marks what is from memory.

**What theories that split a flow into mean and swirls take for granted**
1. The mean is taken at fixed places, not following fluid or loops.
2. One averaging (ensemble, time or homogeneous direction) exists, commutes with derivatives, and all these agree.
3. There is one mean for given geometry and forces.
4. The mean has the symmetry of the geometry.
5. What gets averaged is velocity (momentum), not vorticity, circulation or paths.
6. Everything that is not the mean is "a swirl": a large steady roll and a tiny eddy are one kind of thing.
7. The mean comes first and swirls are fed by it.
8. The momentum flux is a one-point, one-time second moment.
9. The flux is a function of something (the gradient, a state, a history): there is a law to find.
10. What happens at a point is set by that point and its neighbours.
11. The wall acts through a distance, or through a boundary condition only.
12. Swirls are random; their phases don't matter.
13. Swirls forget, so some forgetting time or rate exists.
14. Swirl strength is a separate unknown, carried by its own transport equation.
15. Energy is the currency of that strength.
16. Swirls are smaller than the distances over which the mean changes, so a gradient means something.
17. A steady mean means the swirls are in local balance.
18. Fluid at a point has one present state; where it has been is not needed.
19. Each parcel has one path, and particles are not tracked.
20. Viscosity matters only through a Reynolds number and near the wall.

The second pass added one item: (21) the momentum balance is read only as an equation for the mean. In channel, pipe and plane Couette it can be read the other way: the total flux is already known exactly from the forces (linear in height, linear in radius, constant). What is unknown is which mean profile and which swirls can deliver it. All four seeds use this.

---

## Seed A: the wall's ledger
**Removed:** 5 and 18 (momentum is the thing carried; a point's present state is enough).

**Core.** Only walls make vorticity. The inside stretches, carries and cancels it. The mean flow at a point is the average of what was made at the walls and arrived there along all past routes, and the swirls are exactly the scatter of those routes. This part is exact for Navier–Stokes (Constantin–Iyer, applied to channel flow by Eyink, Gupta and Zaki).

**What fixes mean and strength together (the claim that could be wrong).** Followed backward, routes spread and the stretched vorticity they bring grows exponentially. In a steady flow, mixing of routes by viscosity must cancel that growth exactly. The claim: the swirls are as strong as makes the growth of one typical pair of neighbouring routes equal the rate at which viscosity merges them, and no stronger. The mean is what the surviving arrivals add up to. This follows single routes and pairs, never groups of swirls forgetting each other.

**Everyday picture.** A river coloured only by dye from its banks. The colour midstream tells you which bank points and which times it came from.

**Carried.** Each route's deformation matrix and its wall birth place and time.

**Three flows.** Channel: the pressure gradient feeds vorticity of opposite sign from both walls, and it cancels in the middle. Pipe: rings are born at the wall and shrink toward the axis, so the cylinder's geometry is in the stretching with nothing added. Plane Couette: the mean wall source is zero (it equals the wall pressure gradient). The total vorticity is fixed by the wall speed difference, and momentum crosses only through fluctuating sources that cancel on average.

**Puzzles.** (4) At zero stress, routes from both walls still arrive; their mean contributions cancel, their scatter does not. (2, 3) Spin and curvature act on the stretching of each route. (5) A thin cylinder is a small source area. (6) The merging rate is where viscosity enters at every height. (1) The log law needs the arrivals from height y to be self-similar; I have not shown it.

**Where it may break.** The identity is exact but closes nothing; all the content is in the balance claim. The average is a small remainder of huge cancelling contributions.

**Nearest published:** Eyink–Gupta–Zaki. Known difficulty: the variance of the backward invariants grows exponentially, so the sampled average is badly conditioned. It is a representation, not a closure.

---

## Seed B: no law for the flux, only an edge
**Removed:** 9 and 13 (the flux is a function of something; swirls need a forgetting time).

**Core.** The fluid has no stress law. The swirl flux is a reaction, like the force from a floor, and takes whatever value the forces require. What is fixed is the mean flow: wherever swirls live, it sits exactly at the edge where the best disturbance can just rebuild itself once; below that edge there are no swirls.

**What fixes both.** Take a disturbance, let it grow on the mean and make streaks, and let the streaks' own growth return a new seed. The condition is return ratio exactly 1. The first step is linear, but the second needs streaks of a definite height, so the strength comes out of closing the loop. In one line: at every height, the smaller of (1 − return ratio) and (swirl flux) is zero.

**Everyday picture.** A sandheap. No formula links slope to sand flow. The slope stays at its limit, and the flow is whatever you pour.

**Carried.** One thing: whether each disturbance cycle reaches back to its start.

**Three flows.** Channel, pipe and Couette differ only in the linear operator and the known flux. Because the loop is of finite size, it can exist where the laminar profile is linearly stable at every Reynolds number (Couette, pipe [mem]).

**Puzzles.** (2, 3) Spin or curvature changes the return ratio. On the calm side it falls below 1 and the swirls end with no switch; large rolls are a loop with a long return. (4) A cycle born on the sheared side spans the zero-stress point, so mixing there is not tied to the local gradient. (7) The same edge on a spreading profile would set the spread. (6) Viscosity is inside the linear step. (8) Little to say: the seed is for flows that have had time to close the loop. (1) A log law needs the critical cycle at height y to have size y; that is a claim.

**Where it may break.** A sandheap has a single slope and local avalanches. Here the edge is a property of a whole profile, and several loops and several mean profiles may sit on it. Choosing "best", "once" and the two-step loop are all choices that have to be forced by something.

**Nearest published:** Malkus's marginal stability, and Markeviciute and Kerswell's threshold transient growth. Known trouble: testing the mean profile with Orr–Sommerfeld uses only the lowest statistic and was quickly rejected. The newer transient-growth form takes streak amplitude and turnover time from simulations.

---

## Seed C: the balls that fit
**Removed:** 10, 11 and 16 (locality, wall distance, small swirls).

**Core.** Momentum is carried by overturnings that occupy room. An overturning is a ball lying wholly in the fluid, of any size and place. It acts on every point inside it and knows only what lies inside it. Walls matter solely by deciding which balls fit; no distance appears anywhere.

**What fixes both.** A ball turns with exactly the energy that fully mixing the mean momentum inside it would release, minus the viscous cost of one turnover, and with nothing left it does not exist. Its motion can be a specific exact vortex (Hill's) [mem]. The flux at a point is the sum over balls containing it. Setting this sum plus viscous stress equal to the known total gives one integral equation for the mean. No history and no transport equation.

**How many balls.** Scale invariance gives the count dc dr / r^4 (centre c, radius r), so a point sits in dr/r balls of each size. The overall constant in front is **not** fixed by that. It is an open gap. A space-filling sphere packing is one candidate that might fix it, but the choice of packing is itself open.

**Everyday picture.** Spoons of all sizes stirring a pot of odd shape; a spoon goes only where it fits.

**Carried.** Nothing is transported; the unknown is the population of rooms.

**Three flows.** Channel: balls up to the half-gap and beyond, including ones straddling the centre. Couette: every ball sees a momentum difference of the same sign, and the gap-wide balls see nearly the whole wall difference. Pipe: the family of balls fitting in a circle differs from that between planes, so pipe and channel differ without a switch.

**Puzzles.** (1) The dr/r count with size the only length gives a logarithm. (4) Straddling balls mix at zero gradient and zero stress. (5) A thin wire removes few balls, so the outer fluid hardly feels it. (6) Small flows have too few decades of balls. (7) Round and plane jets occupy different room. (2, 3) Spin and curvature change the energy a mixing releases, down to none. (8) Little to say: the balls have no age.

**Where it may break.** Real overturnings are not spheres, interact, and are deformed by shear. Complete mixing inside a ball is a claim that could easily be wrong.

**Nearest published:** Townsend's attached eddies (and nonlocal eddy-diffusivity forms [mem]). Known trouble (Jiménez's review): the model omits viscosity and dynamics, the shear-stress argument has logical flaws, amplitudes are fitted, and large scales differ between pipe and channel without explanation.

---

## Seed D: cat's eyes that just touch
**Removed:** 12 (phases don't matter) and 6 (swirls are one kind of thing riding with the local mean).

**Core.** Swirls are waves, each travelling at one speed, and each traps fluid where the mean speed equals its own, in a closed "cat's eye". Fluid can cross the flow only by being handed from eye to eye. The waves are just strong enough that neighbouring eyes touch: weaker, and momentum could not get across; stronger, and they would destroy each other's eyes.

**What fixes both.** Each eye has half-width 2·sqrt(v/(kU')), where v is the wave's cross-flow amplitude, k its wavenumber and U' the local mean shear. Touching fixes v from the eye spacing. The flux through the eyes must equal the known total, which fixes U'. This is a condition on geometry at one instant, with no forgetting.

**Scaling check, not a derivation.** If the eye at height y has size proportional to y and k proportional to 1/y, then v is proportional to U'y and the flux to (U'y)^2. A constant flux then gives the log law. The constant would come from the phases inside an eye and the packing ratio; both still have to be computed, and the shape choice k ~ 1/y still has to be forced.

**Everyday picture.** A row of turning gears from one wall to the other. A gap stops the drive, and overlapping gears grind.

**Carried.** Each wave's speed, phase and trapped region.

**Three flows.** Channel: two ladders of eyes meeting at the centre. Couette: wave speeds fill the range between the wall speeds, with a symmetric ladder and constant flux. Pipe: helical waves, with eye areas shrinking toward the axis.

**Puzzles.** (4) A large eye centred near the zero-stress point stirs it while carrying no net flux. (2, 3) Spin or curvature changes the vorticity that makes the eye; where no eye can be held, the ladder stops and the side is calm, while large rolls are zero-speed or slow eyes. (5) Eyes wrapping a thin cylinder are not the eyes beside a plane. (6) Near the wall viscosity erases eyes faster than they form. (8) An eye needs one circulation time to exist; faster shearing leaves only elastic wave response. A change of observer shifts wave and mean speeds together.

**Where it may break.** Cat's eyes are two-dimensional and steady; real waves are three-dimensional and short-lived. Eyes that merely touch may pass too little flux.

**Nearest published:** critical-layer and vortex–wave interaction theory [mem], and Chirikov's resonance-overlap rule [mem]. Known trouble [mem]: the simple touching rule misplaces the onset of chaos by a factor of about 2.5 in the standard map, because smaller resonances between the eyes matter.

---

**Links, with how much I read**
- [Eyink, Gupta, Zaki, Part I](https://ar5iv.labs.arxiv.org/html/1912.06677): the first 100k of 179k characters, as a tool summary. Part II [abstract](https://arxiv.org/abs/1912.06684v1): search summary only.
- [Constantin–Iyer](https://arxiv.org/abs/math/0511067): search summary only.
- [Markeviciute and Kerswell, extended Orr–Sommerfeld](https://ar5iv.labs.arxiv.org/html/2201.01540): partial, as a tool summary.
- [Markeviciute and Kerswell, transient growth](https://arxiv.org/abs/2206.09681): abstract.
- [Jiménez, "The eddies are attached, but it is all right"](https://arxiv.org/html/2408.09259v2): tool summary.
