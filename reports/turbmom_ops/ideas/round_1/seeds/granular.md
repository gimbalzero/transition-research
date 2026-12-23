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
