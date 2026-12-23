SEEDER REPORT  source=granular flow and dense suspensions

## What this field measures or carries that a fluid modeller would not

- **Rattle speed and crowding, as one variable.** The ease of flow is read from grain velocity fluctuation, grain size and packing fraction, not from the local shear.
- **A yield condition that distant flow can remove.** An intruder in still grains creeps under any force once a band elsewhere is sheared.
- **Who is touching whom.** It records the directions of near-contacts, and finds that a second-rank record is too coarse after the shear is reversed.
- **Response to turning the shear.** It measures a stress at right angles to the new flow direction, which is zero in steady state.
- **Grain spin apart from the vorticity**, with its own balance.
- **Whether particles return to where they were.** Irreversible motion can die out altogether, and the stress drops with it.

## Seed 1. Permission to slip is borrowed

**Core.** A parcel of fluid can give way under shear only as fast as the eddies around it rattle it and as far as they leave it room. Both are made wherever flow is vigorous and spread outward, so a place with no mean shear of its own still yields, using agitation borrowed from elsewhere.

**Everyday picture.** A spoon stuck in a jar of rice sinks when someone taps the far side of the jar.

**What is carried along.** A "fluidity": rattle speed divided by eddy size, times a factor for how crowded the eddies are. Crowding is the new item. It is a second property of the eddy population, separate from their energy and size: what fraction of the space is taken. The fluidity relaxes toward its local value over a cooperation distance that grows as the local stress nears the threshold for flowing on its own. A related finding is that shear-to-push ratio times a small power of the rattle energy collapses many flow geometries onto one curve (exponent about 1/6 for spheres). Carried into eddies, the confining push would be the cross-stream agitation.

**Puzzles.**
- 4: at zero shear stress the fluidity is still finite, so mixing goes on.
- 1 and 5: the wall limits eddy size and room. A thin inner cylinder is a poor supplier of agitation, because it has little area from which to feed a large volume.
- 6: in a small flow the cooperation distance is not small compared with the gap, so the local law is reached only gradually.
- 7: a jet or wake has no wall to set the size, so room and agitation must set the spreading.

**Where the analogy breaks.** Grains keep their size and number. Eddies are created, split and vanish. A granular threshold comes from solid friction, and a fluid has none. The collapse with rattle energy was fitted to simulation data with no balance equation for that energy.

**Papers read.** [Zhang and Kamrin, microscopic fluidity](https://ar5iv.arxiv.org/html/1606.08885); [creep and loss of yield](https://ar5iv.labs.arxiv.org/html/1408.3884) (authors Henann and Kamrin, from memory); [Kim and Kamrin, power-law scaling](https://ar5iv.labs.arxiv.org/html/2005.00732).

## Seed 2. Eddies remember which way they were pushing

**Core.** Momentum is carried by eddies that are at this moment pressing on one another, and the directions of pressing are a stored state. Contacts are made along the direction being squeezed, carried round by the local rotation, and broken when pulled, so the stress answers to how far the flow has strained or turned them, not to the present shear alone.

**Everyday picture.** A crowd leaning on each other while queueing. If the queue suddenly turns, those now being pulled apart let go at once, and it takes a few steps before new shoulders take the weight. Meanwhile the crowd is easy to push through and shoves sideways.

**What is carried along.** A map over directions of pressing pairs, not a stress and not an energy. Its clock is accumulated strain, not seconds. The stress has two parts: one that jumps at once with the flow, and one that waits for contacts to be rebuilt. After a reversal the map in the shear plane has four lobes, which no single ellipsoid (one second-rank tensor) can draw, so a fourth-rank record may be needed.

**Puzzles.**
- 8: very fast shear acts before contacts are rebuilt, leaving only the instant part.
- 2 and 3: rotation carries new contacts away from the squeezing direction, sooner or later according to its sense, so one wall keeps its load-bearing pairs and the other loses them. The rotation to use is that of the fluid relative to an inertial frame, which makes the statement the same for any observer.
- 3 again: a sudden turn of the shear gives a transient stress sideways to the flow, and in dense suspensions this can tend to push the flow direction further round. That is a possible seed of rolls.
- 1: near a wall, pairs that would press across it cannot exist.

**Where the analogy breaks.** Grain contacts need two solid bodies and a gap. Eddies overlap and act on each other at a distance through pressure. In suspensions the memory is independent of shear rate because there is one time scale. Turbulent contacts also die by the eddies' own decay.

**Papers read.** [Chacko, Mari, Fielding and Cates, shear reversal](https://ar5iv.labs.arxiv.org/html/1707.01828) (first 100,000 of about 130,000 characters); [Blanc et al., shear rotation](https://ar5iv.labs.arxiv.org/html/2212.02165).

## Seed 3. Eddies have a spin of their own

**Core.** The average spin of the eddies is a separate thing from half the mean vorticity. Their mismatch drags on the mean flow like gears that fail to mesh, and spin itself is handed from neighbour to neighbour and across the layer.

**Everyday picture.** A tray of ball bearings between two plates. At a wall the balls cannot roll the way the bulk shearing asks, and they pass that frustration inward, ball to ball.

**What is carried along.** A spin vector with its own inventory: made or removed by the mismatch with vorticity, passed across the flow by a couple stress (a torque flux), and pushed by external torques. The momentum flux gains a part that changes sign with the mismatch.

**Puzzles.**
- 4: where the ordinary shear stress is zero, spin and spin flux need not be zero, so the two walls can exchange through that surface.
- 2: in a spinning channel the eddy spin is compared with the total (absolute) vorticity, which adds to the frame rotation on one side and cancels it on the other. The difference of two spins is the same in every frame.
- 3 and 5: on a curved wall the couple stress has a curvature term that a flat wall lacks.
- 6: the region where spin differs from vorticity has a thickness of a few eddy sizes, giving a gradual approach in small flows.

**Where the analogy breaks.** The turbulent momentum flux is an average of velocity products and is symmetric by construction, so an antisymmetric part cannot be that average itself and can only stand for it after averaging over eddies of finite size. A fluid has no permanent grains to own a spin. In the simulations read, spin followed vorticity when no external torque was applied in uniform flow, and they differ mainly near boundaries.

**Papers read.** [Takechi, Yoshida and Arimitsu, spin and vorticity](https://ar5iv.labs.arxiv.org/html/1106.5306) (first 100,000 of about 112,000 characters). The near-boundary remark also appears in search summaries of this literature.

## Seed 4. Calm is an arrangement the eddies find

**Core.** Eddies stir because they keep running into one another and are knocked onto new paths. A cross motion of the right size lets them shuffle until each has room and returns where it came from, and once irreversible encounters die out the extra momentum transport collapses. Turbulent and calm are two outcomes of one rule of making room.

**Everyday picture.** Shaking a jammed drawer sideways while pulling it. A small jiggle frees it, and a large one makes things collide again.

**What is carried along.** The fraction of eddies that are still colliding, as opposed to their energy. It can reach exactly zero and stay there unless a neighbour brings activity in. The quantity that sets it is the strain amplitude of the cross motion compared with the room between eddies. In dense suspensions, sideways oscillation of about 1 to 5 percent strain lowers the viscosity by about a decade, while larger amplitudes restore contacts.

**Puzzles.**
- 2 and 3: rotation or curvature adds a turning motion to each eddy pair. On one side it helps them find non-colliding paths until none collide, and on the other it keeps throwing them together. The turning must be counted relative to an inertial frame.
- 2, full calm: a state with zero activity gives a real end of turbulence at finite spin, with no switch.
- 8: activity cannot appear faster than encounters happen, so rapid shear finds it lagging.
- 4: activity crossing from either side keeps a zero-shear surface stirred.
- 7: a free flow's edge is a front where active eddies invade quiet fluid, so its spreading rate is a front speed set by encounters and not by viscosity.

**Where the analogy breaks.** The suspension's quiet state is reached by slowly forced particles without inertia. Turbulent eddies are inertial and decay on their own. The viscosity drop comes from avoiding frictional contacts, which shrinks as particle friction falls, and eddies have no surface friction. In suspensions the oscillation is imposed from outside, whereas here rotation or curvature has to supply it.

**Papers read.** [Shaken and stirred: random organization reduces viscosity](https://ar5iv.labs.arxiv.org/html/1804.01262) (authors Ness, Mari and Cates, from memory). The front-speed statement for puzzle 7 is my own extension, with the background on spreading of activity taken from memory.

## Reading note
All papers were read through a fetch tool that returns a summary of each page, not the raw text, so check numbers against the originals before using them. The PDF links for 1707.01828 and 1408.3884 were unreadable, and the HTML versions linked above were used instead.


---

SEEDER REPORT  source=granular flow and dense suspensions  (ADDENDUM)

All numbers come from a fetch tool's summaries of the linked pages, not from the raw text. Arithmetic marked "mine" is not in any paper.

## 1. Second paper for seeds 3 and 4

### Seed 3 (spin)

**What was measured.**
- [Lätzel et al., experiment against simulation in a 2D Couette cell](https://ar5iv.labs.arxiv.org/html/cond-mat/0211274): mean particle spin changes sign from one layer to the next near the inner wheel (negative, positive, negative) and falls quickly to zero further out. Simulated spins were a little higher than measured ones. Shear band about 5 to 6 particle diameters.
- [Companion continuum analysis](https://ar5iv.labs.arxiv.org/html/cond-mat/0103016): the "excess rotation" (spin minus the rotation of the mean flow) oscillates from layer to layer near the wheel. The size is shown only in a figure.
- [2D sheared packing, rotations tracked](https://ar5iv.labs.arxiv.org/html/2012.05356): mean microrotation zero, neighbours anticorrelated like gears (correlation index down to about -0.3), rotation patches spanning up to ten diameters.
- [3D Couette, MRI, X-ray and video](https://arxiv.org/html/cond-mat/0003433): spin is small near the moving wall, still rising slowly at 4.5 diameters, and under one turn per 13 diameters of travel. It has to be included to make two velocity-gradient measurements agree.

**Effect on the core.** It sharpens it. The spin that differs from the flow's rotation is found as a counter-rotating, layered pattern near a wall and as gear-like pairs in the bulk, not as a large smooth mean spin. So the carried item may be better stated as alternation of spin between neighbours, with its size and reach, as well as the mean mismatch. I found no couple-stress magnitude and no measured decay length for the excess rotation. The first report's near-boundary remark now rests on the two Couette papers above.

### Seed 4 (calm as an arrangement)

**What was measured.** [Propagating irreversibility fronts in cyclically sheared, settling suspensions](https://ar5iv.labs.arxiv.org/html/2111.08762) (simulation).
- A front separates an irreversible (active) dense region below from a reversible (quiet) dilute region above, and moves up at constant speed with a fixed shape.
- Front width grows as the quiet-side density approaches critical, as distance from critical to the power -1.15 (plus or minus 0.18).
- The longest reach of an avalanche diverges with exponent 1.03 (plus or minus 0.08), matching the width.

**Effect on the core.** It sharpens one point: activity enters a quiet region by bursts, and how far a burst reaches grows without bound as the quiet region nears the threshold.

**Correction to my first report.** This front's speed is fixed by the settling speed and conservation of particle area. It is not set by encounter rate. My statement under puzzle 7, that a free flow spreads at a front speed set by encounters, is my own extension, and this paper does not support it.

## 2. Numbers for seeds 1 and 2

### Seed 1
| Quantity | Value | Source |
|---|---|---|
| Cooperation distance | grain size times A, divided by the square root of the distance of the stress ratio from its static value | [inclines](https://ar5iv.labs.arxiv.org/html/1408.5205) |
| A, glass beads (3D) | 0.48, "use this value throughout" | [PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC3637726) |
| A, 2D discs | 1.8 | [creep](https://ar5iv.labs.arxiv.org/html/1408.3884) |
| Static stress ratio, glass beads | 0.382 | inclines |
| Thinnest layer that still flows | pi/2 times the cooperation distance; an empirical fit uses a length of about 1.65 grains | inclines |

Mine: with A = 0.48 the cooperation distance is about 1.5 grains at 0.1 from the threshold and about 4.8 grains at 0.01 from it.

### Seed 2
- [Ness and Sun, reversal simulations](https://ar5iv.arxiv.org/html/1509.01530) (authors as given by the search), packing 0.54. There are two stages. The fluid-borne stress peaks about 50% above steady at a strain of 0.001 and subsides from 0.01; with a short rest first the surge is about 100%. A new contact network forms between strains of 0.5 and 2.
- [Chacko et al.](https://ar5iv.labs.arxiv.org/html/1707.01828): at packing 0.5, relaxation takes about 2 strain units, with a fast part inside the first 0.01.
- [Experiments and simulation on reversal](https://ar5iv.labs.arxiv.org/html/1509.02750), packing about 0.5: viscosity drops at once, stays flat up to a strain of about 0.1, rises from about 0.3, and is back by 10. The contact part recovers after a strain of order one.
- [Blanc et al.](https://ar5iv.labs.arxiv.org/html/2212.02165): the minimum is at a strain of about 0.35 after full reversal and 0.15 after a right-angle turn. The sideways stress reaches up to 50% of the main shear stress at packing 0.57.
- **Size of the jump.** I found no number for it in any text read; it appears only in figures.

## 3. What one would have to see inside a turbulent flow

**Seed 1.** One would see the ease with which the mean flow gives way at a point follow the local fluctuation speed, eddy size and how much of the space the eddies fill, including where the mean shear is zero. Disturbing one region should change the give of a distant, unchanged region, with a reach that lengthens where the local stress is nearer to sustaining flow by itself. Two places with equal energy and size but different filling should differ.

**Seed 2.** One would need a directional census of which neighbouring eddies are pushing on each other, showing more pairs along the squeezing direction than along the stretching one. After a sudden reversal or turn of the mean shear, part of the momentum flux should jump at once and the rest should follow the accumulated strain, with a transient flux at right angles to the new direction. In a rotating or curved flow the census should be turned away from the squeezing axis by different amounts on the two walls.

**Seed 3.** One would see the average turning rate of finite-size eddies differ from half the vorticity of the mean flow, or neighbouring eddies turning in opposite senses in a regular pattern, most clearly near walls. There should be a measurable flux of spin across the layer, including across the surface where the shear stress is zero. The momentum flux, coarse-grained over one eddy size, should change when that mismatch changes at fixed mean shear.

**Seed 4.** One would see a fraction of the fluid in which eddies are no longer knocking one another onto new paths, with nearby fluid returning to nearly the same arrangement after each turnover or oscillation. That fraction should grow toward the whole on the calm side as spin or curvature rises, and the time to settle into it should become very long near the change. Into the calm region, activity should arrive in intermittent bursts whose reach grows as the change is approached.
