SEEDER REPORT  source=assumption breaker

**How the papers were read.** I read them through a fetch tool that returns extracts and summaries, not page by page. For three long ones the last part was not returned. "Abstract only" is marked. Statements marked (memory) were not looked up. Statements marked (own reasoning) are mine and come from no paper.

---

# Part 1. What every turbulence model takes for granted

**About space**
1. Distance is measured in metres, with the same ruler everywhere and in every direction.
2. "Distance to the wall" is one number: the nearest wall counts, the others don't.
3. A wall is a surface where things stop, not a place where things are born.
4. The stress at a point is decided at that point, or in a small neighbourhood.
5. Space is empty between eddies: an eddy at one place doesn't take room from another.
6. Large and small eddies at the same place are in the same place.

**About time**
7. All eddies share one clock, the laboratory's.
8. "Now" is enough, or now plus a fading trace of the past.
9. The past fades at a rate that can be written down beforehand from local quantities.
10. The averaged flow is steady because the eddies are statistically steady.
11. Eddies are always there. Their number is never a question of survival.

**About the carrier**
12. Momentum rides on lumps of fluid, as heat rides on them.
13. A lump keeps its momentum until it mixes; pressure is a correction.
14. Momentum is the right thing to count. Vorticity, impulse or angular momentum would only be other ways to write it.
15. What leaves one layer arrives in the next one. Nothing is delivered at a distance.
16. Transport is one-way traffic. The net amount is the traffic.
17. Carrying and mixing are the same act: no net flux means no carrying.

**About identity**
18. Eddies are anonymous. Two eddies of the same size and strength are the same.
19. An eddy doesn't know which wall it came from.
20. Up-going and down-going fluid are mirror images.
21. Eddies have strength and size, but no age, no parents and no sign.

**About cause**
22. The mean gradient causes the stress. (The force balance fixes the total stress first; the gradient could be the answer rather than the question.)
23. The mean flow and the turbulence are two things.
24. The mean velocity is a state that some fluid really has.
25. More shear gives more turbulence.
26. The turbulence has no effect on which eddies are possible next.

**About description**
27. Averages exist and suffice; the order of events doesn't matter.
28. Stress is a smooth field, not a sum of rare deliveries.
29. Constants are properties of turbulence, not of the way we measure it.
30. Rotation and curvature are "effects" added to a flat, non-turning normal case.
31. Viscosity acts only on small things and near walls.
32. Density is a weight on the carrier and doesn't change what is carried.

The four seeds remove one item each, from four different groups:

| Seed | Removed | Group |
|---|---|---|
| 1 | The metre (1, with 2) | space |
| 2 | The momentum-carrying lump (12, with 14) | carrier |
| 3 | Anonymity (18, with 17 and 19) | identity |
| 4 | The common clock (7, with 9) | time |

---

# Seed 1. The metre is removed: eddies live in a bent space where the wall is infinitely far away

**Core.** An eddy measures distance in units of the room it has. A step counts as one step when it is as long as the free space around the eddy, so close to a wall a millimetre is a long journey and in the open a metre is a short one. In this space turbulence is the same everywhere, and momentum drops by the same amount per step. The logarithm is then not a law of the wall. It is what uniform turbulence looks like when drawn with our rulers.

**Everyday picture.** A flat map of the round Earth. Greenland looks huge although nothing strange happens there; the map stretches it. The log profile is our map's distortion of an evenly spaced staircase.

**What is carried along / given up.** Given up: length in metres, and "near-wall turbulence" as a separate kind. Carried along: a local ruler, the *room*, which is a property of the place and of everything that surrounds it. Mathematicians have a ready-made version, the quasihyperbolic distance, in which each piece of path is divided by the distance to the boundary. Over a flat wall it is exactly hyperbolic space. Around a single point it becomes a logarithm of the radius combined with the angle, and the shortest paths there can be logarithmic spirals.

**How it speaks to the puzzles**
- **1 (log):** equal drops per step, and steps counted by the logarithm of the distance.
- **5 (cylinder in a pipe):** if *room* means what an eddy sees when it looks in all directions, a thin cylinder blocks only a small part of the view. A step near it is longer than near a flat wall at the same distance. The outer wall surrounds the eddy and takes more of the view. The two walls differ without being told that they do.
- **4 (zero stress):** the ruler doesn't depend on stress or gradient. At the zero-stress place the room is finite and steps go on as usual.
- **2, 3 (spin, curvature):** room can also be limited by something other than a wall. Where a displaced lump is pushed back, the turning acts like a soft curtain and the room shrinks. Where it is pushed on, the room opens until the far wall limits it, which would be the large rolls. Seen this way, spin changes the shape of the space, and no extra force has to be added.
- **6 (small flows):** viscosity sets a smallest possible step. A small flow is only a few steps wide, so an even staircase can't be seen yet.
- **7 (jets, wakes):** there is no wall, and the boundary is the edge of the stirred fluid itself. The space grows with the flow. A plane jet's edge is two sheets and a round jet's is a tube, so the view from inside differs, and viscosity is nowhere in it.

**Where the analogy breaks**
- The mathematical distance uses only the *nearest* boundary point. In that strict form a thin cylinder counts like a flat wall. The all-round view is my change, not part of the mathematics.
- The quasihyperbolic distance is not preserved under conformal maps, only within a factor of two under Möbius maps. The "same everywhere" symmetry is exact for the half-space, not for a channel or an annulus.
- A space has no direction of traffic. It says how far apart things are, not which way momentum goes.
- The soft curtain has no counterpart in the mathematics, where boundaries are places and not tendencies.

**Papers read**
- [Quasihyperbolic Geometry in Euclidean and Banach Spaces](https://arxiv.org/abs/1104.3745) (definition, half-space, punctured space, geodesics, invariance).
- [Encinar and Jiménez, Momentum transfer by linearised eddies in turbulent channel flows](https://arxiv.org/abs/1911.06096), first part: burst sizes and lifespans in the log layer scale with wall distance.
- Room as an all-round view: own reasoning.

---

# Seed 2. The carrier is removed: nobody carries momentum, threads of spin cross the stream

**Core.** Momentum isn't luggage. What crosses the stream is spin, in the form of vortex threads made at the walls, and each thread that crosses changes the speed difference between its two sides. Drag is the rate at which threads cross. A steady drive needs a steady crossing rate, the same at every height, including the places where stress or gradient is zero.

**Everyday picture.** A zip fastener. When the slider moves across, the two halves of the cloth shift relative to each other, although no cloth travels with the slider. In a superconductor, voltage appears in the same way, when vortices cross the current.

**What is carried along / given up.** Given up: the lump with its momentum, and the mixing length as the distance over which it remembers. Carried along: threads with a sign, a *length* and a direction, counted in both directions of travel. The papers show that this traffic really is two-way. Below the height of the peak Reynolds stress the turbulent flux of spin goes towards the wall, against the viscous flux; above it, away from the wall. Scales wider than about three to four times the wall distance carry it one way, smaller ones the other way.

**How it speaks to the puzzles**
- **4 (zero stress):** the exact balance says that the mean spin flux equals the pressure gradient at every height. The place of zero stress isn't special: threads of opposite sign arrive from both sides and cancel there. Mixing without stress is the normal case.
- **1 (log):** without a pressure gradient the net crossing rate is zero, yet the threads still move. The log layer would be a region of heavy traffic both ways in almost perfect balance, and the slope is set by the balance, not by a net flow. (own reasoning)
- **2 (spin):** a turning frame adds its own threads, evenly spread. What counts is the sum, which is the same for every observer. In the simulations the mean speed has a straight part with a slope close to twice the turning rate, where the total spin is about zero, over a wide range of rotation and Reynolds number. In this picture the traffic there has used up its difference. On the calm side the frame's threads add to the flow's own, and the bundle is stiff.
- **3 (curvature):** the same count on a bent path. Zero total spin there means speed falling as one over the radius. (memory)
- **5, 7 (cylinder; round against plane):** threads around a cylinder or a round jet are closed rings. A ring that moves outward gets longer and therefore stronger; a straight thread in a plane flow doesn't. Round and plane differ by the geometry of threads alone.
- **6 (gas):** when density varies, spin per unit mass is the natural count, and density differences pressed sideways make new threads in the middle of the flow. (memory)

**Where the analogy breaks**
- In a superfluid every thread has the same fixed strength and can be counted. In a fluid, spin is continuous and threads have no natural unit.
- Superfluid threads end only at walls or on themselves. Viscosity lets fluid threads fade, merge and reconnect anywhere.
- The crossing rate is known from the force balance, but it doesn't say how steep the mean profile must be to produce it.
- Zero total spin explains a straight profile. It doesn't by itself say why mixing stops at zero and not at another constant value.

**Papers read**
- [Eyink, Turbulent flow in pipes and channels as cross-stream "inverse cascades" of vorticity](https://arxiv.org/abs/0809.1165), all but the last part.
- [Vorticity cascade and turbulent drag in wall-bounded flows: plane Poiseuille flow](https://arxiv.org/abs/2302.03738) (Kumar, Meneveau, Eyink), first part.
- [Statistics and structure of spanwise rotating turbulent channel flow at moderate Reynolds numbers](https://arxiv.org/abs/1612.00254) (Brethouwer), first part.

---

# Seed 3. Anonymity is removed: every eddy has a birthplace and keeps its family sign

**Core.** An eddy is born in a sheared place and takes from it a sign: which way it leans, and so which way it hands over momentum. It keeps that sign while it travels, until it dies or is absorbed by a stronger family. At each point several families live through each other. The stress is the *difference* between them, the mixing is their *sum*.

**Everyday picture.** A border town with commuters from two countries. Equal numbers cross each way, so the net migration is zero, and yet the streets are full. A census that records only net migration reports an empty town.

**What is carried along / given up.** Given up: one turbulence energy and one length at each point. Carried along: a *family register*, meaning how much of the local turbulence came from each side, and its age. The sign isn't recomputed from the local gradient; it is inherited and slowly forgotten. For any geometry, the register is an amount of turbulence labelled with a direction of lean, not with a wall number, so nobody has to say how many walls there are.

**How it speaks to the puzzles**
- **4 (zero stress):** two families in balance. The stress is zero, the mixing is at full strength. If one wall is stronger, its family reaches past the place of maximum speed, so zero stress and zero gradient fall in different places. That is measured: in a channel with one rough wall there is an appreciable separation between the two planes, and shear stress and energy are carried from the rough side towards the smooth side.
- **2, 3 (spin, curvature):** the two families have different fates. Turning helps the lean of one and hinders the other. A hindered family has fewer children than deaths and dies out, which is a calm side with no threshold written in. What then remains there are visitors from the other side. The simulations show the stage before that: oblique bands of turbulent and laminar flow on the stable side.
- **5 (thin cylinder):** a small wall has little surface and a small birth rate, while its children spread into a growing space. A few steps away they are outnumbered by the family of the outer wall.
- **7 (jets and wakes):** a plane jet has two families, one on each side. A round jet has a whole ring of them, every direction meeting on the axis. The cancelling in the middle differs, so the spreading may too, and viscosity has no part in it.
- **1 (log):** next to one wall there is only one family, and each generation is born farther out and larger in proportion.
- **8 (fast shear):** the register can't change faster than births and deaths allow. The old sign lives on for a while after the shear has changed.

**Where the analogy breaks**
- Commuters are countable and stay whole. Eddies split and merge all the time, and in the tracking study both directions are about equally common. A child of two families has no clear nationality.
- People don't change by crossing the border. An eddy is tilted by the shear it enters, and may be turned round before it dies.
- Lean is a direction in space, and it must be described so that a turning observer agrees on it. "Nationality" has no such requirement.
- The families feel each other through pressure at once, at a distance. Two crowds don't.

**Papers read**
- [Fully developed asymmetric flow in a plane channel](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/fully-developed-asymmetric-flow-in-a-plane-channel/6668FE2C5E6138FCC39B5A0EACCE06E1) (Hanjalić and Launder), abstract only.
- [Lozano-Durán and Jiménez, Time-resolved evolution of coherent structures in turbulent channels](https://oa.upm.es/88148/), search extract only (the page refused access): structures tracked from birth to death, splitting and merging comparable.
- [Statistics and structure of spanwise rotating turbulent channel flow](https://arxiv.org/abs/1612.00254), for the bands on the stable side.
- [Encinar and Jiménez](https://arxiv.org/abs/1911.06096), for the tilting of eddies by shear.
- Not obtained: the zero-skin-friction Couette-Poiseuille simulations of Coleman and co-workers ([PMC6907011](https://pmc.ncbi.nlm.nih.gov/articles/PMC6907011)); the page returned only a browser check.

---

# Seed 4. The common clock is removed: turbulence makes its own time, and it can stop

**Core.** There is no time in a turbulent fluid except what the eddies produce by moving past each other. Each parcel has its own clock, and one tick is one real rearrangement of neighbours. Counted in ticks, all turbulence ages, forgets and hands over momentum in the same way. The differences between flows are differences in how fast the clocks run. Since rearranging needs earlier rearranging, the clock feeds itself, and it can run down.

**Everyday picture.** Window glass cooling. Its inner clock slows as it stiffens, and at some point it hardly ticks at all, although nothing was switched off. In a glass, measurements that look irregular in laboratory time become steady when plotted against the material's own time.

**What is carried along / given up.** Given up: seconds, and a relaxation time as a separate thing to be modelled. Carried along: an *age in ticks* for each parcel, travelling with it, and the deformation it has gone through since each past tick. Stress is the deformation not yet forgotten, and forgetting is counted in ticks only. The clock can be started only by relative motion of neighbours, so a moving or turning observer reads the same one.

**How it speaks to the puzzles**
- **8 (fast shear):** much deformation happens between two ticks. Nothing has been forgotten, so the fluid answers like rubber: stress follows strain, not strain rate. In slow shear many ticks pass, and it answers like a liquid. The same rule covers both, and nobody has to say which case it is. The elastic first answer of turbulence is an old theoretical result.
- **2, 3 (spin, curvature):** turning that pushes displaced fluid back lets neighbours swing without changing places. Motion without rearrangement makes no ticks. The clock slows, fewer ticks make still fewer, and the calm side freezes like a glass. Where turning helps, the clock runs fast.
- **6 (small flows):** viscosity also uses up motion without rearrangement. A small flow has lived through only a few ticks between wall and centre, so the common law is approached gradually, as ageing is.
- **4 (zero stress):** the clock is carried with the parcel. At the zero-stress place parcels arrive with running clocks and go on ticking for a while.
- **1 (log):** ticks last longer in proportion to wall distance. Equal deformation per tick, at constant stress, then gives the logarithm.
- **7 (jets, wakes):** a wake's clock keeps slowing as it decays; a jet's slows in step with its growth. Different numbers of ticks per distance travelled give different spreading, with no viscosity in it. A far wake may still be young in ticks, and so remember its body.

**Where the analogy breaks**
- A glass is near thermal equilibrium, and its clock is driven by heat. Turbulence is driven from outside and loses energy all the time. The glass study found time-reversible fluctuations in material time; turbulence has a one-way energy cascade.
- The glass study used one clock for a whole sample and didn't test local clocks. A turbulent flow needs one at each place, and maybe one for each eddy size.
- A glass keeps its structure when its clock stops. A calm fluid loses its eddies to viscosity and forgets everything, so "stopped clock" and "perfect memory" don't go together there.
- A stopped clock can't restart itself. In the spinning channel, bursts do come back on the calm side, from a slowly growing wave that is no part of the clock.

**Papers read**
- [Böhmer and co-workers, Time reversibility during the ageing of materials](https://arxiv.org/abs/2312.02395).
- [Crow, Viscoelastic properties of fine-grained incompressible turbulence](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/viscoelastic-properties-of-finegrained-incompressible-turbulence/CF20D325C94C57E9A82C87251FF6CE30), abstract only.
- [Encinar and Jiménez](https://arxiv.org/abs/1911.06096), first part: a burst runs its course in a time set by the inverse of the shear.
- [Statistics and structure of spanwise rotating turbulent channel flow](https://arxiv.org/abs/1612.00254), for the recurring bursts at high rotation.

---

# How the four differ

- **Seed 1** changes the stage: same actors, different space.
- **Seed 2** changes what crosses: threads instead of lumps.
- **Seed 3** changes who crosses: labelled families instead of a nameless crowd.
- **Seed 4** changes when: own time instead of laboratory time.

**Items on the list with no seed here, left open for others:** 22 (the stress is given and the profile is the answer), 24 (no fluid ever has the mean velocity; the flow is a patchwork of plateaus with thin jumps between them), 28 (stress as rare deliveries), 5 (eddies take room from each other).


---

SEEDER REPORT  source=assumption breaker  ADDENDUM

**How this was read.** As before, through a fetch tool that returns extracts and summaries; several long papers were read only in part. No result for a spinning or longitudinally curved channel is used here. One paper on annuli also treats curved channels; I asked only for its annulus part. "(own reasoning)" means it comes from no paper.

**In short.** Thinking further changed something in each seed:

| Seed | What changed |
|---|---|
| 1 | The all-round view gives the logarithm at a flat wall and makes a thin cylinder fade within a few radii. One reported number points the other way. |
| 2 | The two-way balance sets the *shape* of the profile, not its *steepness*. The first report claimed too much there. |
| 3 | Inheritance is short almost everywhere and long only where the shear is weak. |
| 4 | "Equal deformation per tick" is empty if the shear itself drives the clock. It has to be a resting point between two clocks. |

---

# Seed 1. Room as an all-round view

**Thinking it through (own reasoning)**
- Let the eddy look in every direction and note how far it can see. Averaging the distances fails: over a flat wall half of the views never end. The average has to be over *closeness*, the inverse of the distance. Open directions then count as zero.
- Over a flat wall this average is one quarter of the inverse wall distance. Room grows in proportion to distance, so the logarithm survives.
- Between two walls the closenesses add. In the middle of a channel the room is half of what one wall alone would leave.
- A thin cylinder fills a share of the view that shrinks with distance, and what is seen is also farther away. Its closeness falls with the square of the distance. The number of steps it can cause is therefore limited: after a few radii it hardly counts, and the outer wall takes over.

**What would have to hold**
1. All directions count equally, or with one fixed weighting that is the same in every flow. Pressure reaches every way, which is a reason for an all-round view but not for equal weights.
2. The drop per step is set by the stress at that place, not by the stress at the wall. Around a cylinder the stress falls with radius, so the two choices give different profiles.
3. The drop per step is the same number at a cylinder and at a flat wall.
4. For jets and wakes, the edge of the stirred fluid closes the view as a wall does, or with one fixed fraction of a wall's effect.

**Sharpened core.** Room is the inverse of the average closeness of all boundaries, seen in all directions. Momentum drops equally per step of that size, measured against the local stress.

**Paper read: [Effects of curvature on turbulent flow in concentric annuli and curved channels](https://www.cambridge.org/core/product/8C8AE3479F59270627801A828FC17E91/core-reader)** (Orlandi, Soldati, Pirozzoli), annulus part, first two thirds.
- Direct simulations at a bulk Reynolds number near 5000. The smallest inner radius, over both geometries, is 0.025 of the length delta used in the paper.
- Friction at the inner wall rises as the inner radius shrinks. The difference between the two walls vanishes above an inner radius of about 2.5 delta.
- The place of maximum speed moves towards the inner wall as the radius shrinks.
- The values of wall friction and of the zero-stress radius were in parts I couldn't see.

**A second number, second-hand.** [A one-dimensional model study of annuli](https://arxiv.org/html/2508.09737v1) quotes simulations by Bagheri and Wang at radius ratio 0.1: a log slope constant of 0.28 at the inner wall, against about 0.4 for a flat wall. That is a *steeper* profile.

**What this says about the analogy.** More room at a thin cylinder means fewer steps and a smaller speed difference for the same friction. That agrees in direction with the higher friction. The steeper slope goes the other way. The inner-wall friction Reynolds number in that study's own model run was only about 110, so the log region there is short.

**What you would have to see.** Around each point, measure how far eddies reach in each direction before they lose their likeness to themselves, and compare that with the view from that point. Reach and room should keep one ratio at a flat wall, at a thin cylinder and in mid-channel. The speed drop over one such reach, divided by the local friction speed, should be the same number in all three.

---

# Seed 2. The balance of two-way traffic

**Thinking it through (own reasoning)**
- Zero net crossing and constant stress are the same statement in two languages. So the net balance contains nothing new. Anything new must lie in the *split* into the two directions.
- Outward traffic: small eddies mix spin down its slope. It depends on how fast the spin falls with height.
- Return traffic: wide sideways motions stretch threads near the wall and make them stronger. It depends on how much spin is there.
- If both kinds of motion have the same speed at all heights, and sizes in proportion to wall distance, the two streams fall off with height in the same way. A balance at one height is then a balance at all heights.
- Such a balance makes the spin fall as *some* power of the distance. It gives the logarithm only when a thread gains by stretching exactly what it loses by spreading.
- Both streams double when the spin doubles. The balance therefore can't say how much spin there is. **The steepness has to come from somewhere else.** This corrects my first report, which said that the balance sets the slope.

**What would have to hold**
1. Gain by stretching and loss by spreading are locked one to one, for a reason of geometry. A candidate: a thread lifted at one place must be pressed down and lengthened beside it, because fluid that goes up is replaced from the sides.
2. The speed of the traffic depends on the spin itself, so that the level is fixed. Otherwise the wall fixes it.
3. The count uses total spin, including that of the observer's frame, in both streams.
4. For rings, the lengthening through growing radius is added to the same stretching account and not entered separately.

**Sharpened core.** Threads cross the stream in two directions at once. Small eddies spread them outward, wide motions stretch and return them. The mean profile is the shape at which spreading and stretching pay for each other at every height.

**Paper read: [Vorticity cascade and turbulent drag in wall-bounded flows](https://arxiv.org/abs/2302.03738)**, continued to about nine tenths of the text. Simulated plane channel, friction Reynolds number about 1000.
- Measured in units of the net flux, the outward part reaches about 7 near the buffer layer and the return part about 10 at the bottom of the log layer. The return part is given as about 0.1 near 300 wall units. The extract was loose about the range in between.
- So the net flux is a small difference between large streams low down, but not everywhere.
- Hairpin-like vortex cores carry about 5% of the outward flux at 30 wall units and about 45% at 150, on about 7% of the area.
- Flat, wide cores carry about 20 to 30% of the return flux on about 10% of the area.
- The sizes of these structures were *not* in proportion to wall distance at this Reynolds number, although the wavelength that divides the two directions was.

**What this says about the analogy.** The steady ratio of the two streams that my argument needs isn't visible in these numbers: the return stream weakens strongly with height. The channel has a pressure gradient, so the exact zero-net case wasn't tested.

**What you would have to see.** Follow the two streams separately, with height, in a flow without pressure gradient. Their ratio should stay near one across the log layer while each falls. A marked vortex thread leaving the wall should gain strength by stretching at the rate at which its surroundings lose it by spreading.

---

# Seed 3. Inheritance of the lean

**Thinking it through (own reasoning, with numbers from the papers below)**
- An inherited lean matters only if the eddy arrives before the new shear has turned it.
- Log-layer structures live about 0.6 of their greatest height divided by the friction speed, and move up or down at about the friction speed. They travel about half their own height in a lifetime.
- In the same data a lifetime is about four times the inverse shear. Where the shear is strong, an eddy is thus born, turned and gone almost on the spot. Inheritance adds little, and the log layer looks local.
- Where the shear goes to zero, nothing turns the visitor. It keeps its lean for as long as it lives. Inheritance is long exactly where the local gradient has nothing to say.
- Small eddies have no lean. They mix, but carry no sign. The register therefore belongs to the large ones only.

**What would have to hold**
1. The lean is lost through the local shear and through old age, and by nothing faster.
2. In weak shear, new eddies are born without a sign, so that the visitors decide the stress there.
3. When families meet, their leans add. Merging gives the average, and no family wins by being first.
4. Lean is described by directions within the fluid, relative to the neighbouring fluid, so that all observers agree on it.
5. The two families must differ in *reach* for zero stress and zero gradient to separate. A difference in strength alone moves both places together.

**Sharpened core.** Large eddies inherit the lean of their birthplace and keep it until the local shear has turned them, which takes a few shear times. Where shear is weak, the stress is therefore the sum of what visitors bring, and small unsigned eddies do the mixing.

**Papers read**
- [Coherent structures in statistically stationary homogeneous shear turbulence](https://www.cambridge.org/core/product/E2A28C88B6D4F5925EBD0541A841D2FA/core-reader) (Dong, Lozano-Durán, Sekimoto, Jiménez). Simulated shear without walls, compared with channels.
  - Net stress comes mainly from eddies larger than the size at which shear begins to matter (the Corrsin size). Very few wrong-way structures exceed about five times that size.
  - Among smaller ones, right-way and wrong-way structures cancel.
  - The correlation between the two velocity components drops from about 0.41 to 0.37 as the Reynolds number rises, in part through more cancelling.
- [Coherent structures in wall-bounded turbulence](https://arxiv.org/abs/1710.07493) (Jiménez, review), about three quarters read. It reports the tracking study I couldn't open: the lifetimes and speeds used above. Intense structures fill about 7% of the volume and carry about 60% of the momentum transfer.

**Evidence on the separation of the two places is divided**
- *Seen:* [the channel with one rough wall](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/fully-developed-asymmetric-flow-in-a-plane-channel/6668FE2C5E6138FCC39B5A0EACCE06E1), wall stresses about 4 to 1, "appreciable separation" (abstract; no size given).
- *Not seen:* [a later rough-wall comparison](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/comparison-between-experiments-and-direct-numerical-simulations-in-a-channel-flow-with-roughness-on-one-wall/FC4262F7951E24037B943C7222154DEB) found no region of negative energy production near the maximum speed (abstract).
- *Not seen:* in annuli, the simulations above found no negative production at any radius. [Boersma and Breugem](https://link.springer.com/article/10.1007/s10494-010-9295-y) report that the two places coincide within numerical accuracy (search extract only).

**What this says about the analogy.** Two unequal families don't always produce a visible separation. The picture has to contain a reason why it is appreciable in one flow and invisible in another; point 5 is where that reason would sit.

**What you would have to see.** At the place of zero mean gradient, trace the large stress-carrying eddies back to where they began. Those from one side should lean one way and those from the other side the other way, with each group's stress clearly different from zero while the sum is small. The lean of a visitor should depend on its birthplace and on the shear passed through since, and not on the shear where it is now.

---

# Seed 4. Equal deformation per tick

**Thinking it through (own reasoning)**
- If the shear drives the clock, every tick contains the same deformation by definition. That is true, but it says nothing about the slope.
- The statement has content only with two clocks: the mean flow deforms, and the eddies rearrange at their own rate.
- Equal deformation is then a resting point. Too little deformation per tick starves the eddies, their ticks get longer, and the deformation per tick rises. Too much feeds them, and the ticks get shorter.
- The first report's sources gave two facts: lifetimes in proportion to wall distance, and lifetimes of a few shear times. In the log layer these are *one* fact, since shear there is itself the friction speed over the distance. They can't count as two confirmations.
- A clock has no length. "Ticks last longer in proportion to wall distance" needs a size from outside, such as the room of seed 1.
- My definition of a tick was too loose. In smooth laminar shear neighbours also part for ever, with no turbulence at all. A tick must be a change of neighbours *beyond* what the smooth mean motion does.

**What would have to hold**
1. The resting point is the same number in every flow that has had time to settle.
2. The way back to it takes a fixed number of ticks.
3. Away from it, stress still depends only on deformation counted in ticks. At zero shear the deformation per tick is zero, and only carried-in deformation gives stress.
4. The size of the rearranging region comes from geometry.
5. One clock per place is enough, although large and small eddies tick at different rates. The large ones have to be the ones that count for momentum.

**Sharpened core.** Turbulence keeps its own time, in changes of neighbours that the mean flow alone would not make. Feeding by deformation and wear by rearrangement pull each other to a fixed deformation per tick. Settled flows sit there; hurried or starved ones are away from it and carry their history.

**Papers read**
- [Statistically stationary homogeneous shear turbulence](https://arxiv.org/abs/1601.01646) (Sekimoto, Dong, Jiménez), first three quarters. Simulated shear without walls.
  - Bursts last about 15 to 20 inverse shear times, called approximately universal.
  - The turbulence time measured against the shear stays between 6.8 and 7.7 over the cases listed.
  - Eddy size is 0.38 to 0.45 of the box width: the size does come from outside.
- [Homogeneous turbulence subject to periodic shear](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/direct-numerical-simulations-of-homogeneous-turbulence-subject-to-periodic-shear/B53BE14E1383FAB48E8938A443321EC1), abstract only.
  - Shear swings to and fro. Below a frequency of about half the peak shear rate the turbulence lives on and grows; above it, it decays. From about ten times the peak rate it behaves like unsheared, decaying turbulence.
  - The lag between shear and stress moves steadily from half a cycle to a quarter cycle. A quarter cycle means that stress follows the strain, as in rubber.
  - One swing at the critical frequency lasts about 13 inverse peak shear times, the same order as one burst (own comparison).

**What this says about the analogy.** A glass whose temperature swings quickly simply stops ageing. Turbulence that is swung quickly dies. Its clock needs feeding, and a glass's doesn't.

**What you would have to see.** Mark small groups of neighbouring fluid parcels, subtract the smooth mean deformation, and record how long it takes until a group has lost half of its original neighbours. The mean deformation in that time should be one number in all settled flows. In a flow that has just been changed, stress histories should fall on one curve when plotted against the count of neighbour changes, and not when plotted against seconds.

---

# What was not reached
- The 2014 tracking paper itself (unreadable file), the Couette-Poiseuille simulations of Coleman and co-workers, a study of suddenly released shear (access refused), and full texts of the periodic-shear and rough-wall papers.
- No size for the separation between zero stress and maximum speed in the rough-wall channel.
- No direct measurement was found of an eddy keeping its lean across a zero-gradient place, or of neighbour changes counted as a clock. I ran no search aimed at either one.
