SEEDER REPORT  source=discs, stars, oceans, atmosphere

**How I read.** I read the sources below as web text through a summarising fetch tool, so I have not checked equations against typeset pages. Some long pages were read only in part, as noted at the end.

**What this field measures or carries that a fluid modeller usually would not**
- **A stress that exists with no mean strain.** It is made by rotation together with a second preferred direction (the Lambda effect). Simulators isolate it by suppressing the mean flow and measuring what stress remains.
- **Angular momentum flux as the conserved current.** A material tag, potential vorticity, is stirred, and the momentum change is bookkept separately.
- **Momentum in transit in waves.** It is emitted in one place and delivered in another, filtered by the flow in between.
- **A second stress tensor.** Discs carry the magnetic (Maxwell) stress beside the Reynolds stress, and the two transform differently when the flow deforms them.
- **Eddy energy and eddy shape as separate quantities.** Ocean modellers bound the stress by the energy and leave the shape as dimensionless numbers.
- **The correlation between two points**, not only the one-point stress (direct statistical simulation).

---

## Seed 1. Eddies with a grain make stress out of rotation

**Core.** Eddies whose fluctuations are stronger in one direction than another transport momentum as soon as the fluid they sit in rotates, with no need for a velocity gradient. The total stress is an ordinary smoothing part plus a part set by the eddies' lopsidedness times the local rotation, and the two can oppose each other.

**Everyday picture.** A crowd jostling mostly front to back on a turning merry-go-round: the turn converts that back-and-forth into a steady sideways drift of momentum, even if everyone started at the same speed.

**What is carried.** The lopsidedness of the eddies (which direction they shake in, relative to the wall), as its own transported quantity with its own production and decay. The wall plays the part that gravity plays in a star: it gives the arrow. My extension, not the paper's: "rotation" should be read as the absolute rotation the fluid feels (frame plus local turning of the mean flow), split so that the part already counted as smoothing is not counted twice.

**Puzzles.**
- 2 and 3: rotation or curvature adds a stress of one sign at one wall and the opposite relative sense at the other.
- 4: the zero of stress and the zero of velocity gradient need not coincide, because the two parts cancel at a different place.
- 5: around a thin cylinder there are two cross-stream directions of unequal freedom, hence a second lopsidedness.
- 7: round and plane flows have different anisotropy.
- The stellar finding that large tilted columns reverse the sign of this stress at fast rotation bears on the large rolls of puzzle 3.

**Where the analogy breaks.** In the star, gravity and convection create the lopsidedness from outside the flow. Near a wall it is created by the shear and the wall together, so it is not independent of the gradient. The paper also reports that stellar mean-field theory disagrees with its simulations in size (about ten times) and, at fast rotation, in sign.

**Papers.** Käpylä, [Lambda effect in rotating hydrodynamic convection](https://arxiv.org/html/2603.09328v1).

## Seed 2. Stir the spin, and let momentum follow

**Core.** Eddies do not mix momentum. They mix absolute vorticity (the spin of a fluid parcel including the frame's spin), and the mean velocity is whatever is left after that spin has been rearranged. Mixing is one-way and self-sharpening: where the profile is already flat, stirring gets easier, and where it is steep, parcels are pulled back and a barrier forms.

**Everyday picture.** A staircase in a stirred jar of salty water: well-stirred landings separated by sharp risers that stirring does not cross.

**What is carried.** How far parcels have been displaced from where they belong (a stirring history that can only build up mixing, not undo it), and the restoring stiffness that a spin gradient gives. Momentum flux is not a primary unknown; it is derived from the flux of spin.

**Puzzles.**
- 2: a landing of uniform absolute vorticity means a mean velocity gradient pinned near twice the frame rotation. From memory, spinning channels show such a slope on the turbulent side.
- 2 and 3: the calm side is the side where the background makes parcels spring back.
- 4: spin is still being stirred where the momentum flux passes through zero.
- 7: a jet sharpens and a wake spreads according to where the landings and barriers sit.
- 1: a wall-bounded version would need the landing size to grow with distance, a staircase whose steps widen outward.

**Where the analogy breaks.** The single conserved tag exists for thin, rotating or stratified layers that move nearly in two dimensions. In a three-dimensional boundary layer, vortex stretching changes a parcel's vorticity, so the tag is not conserved. The theorem I read also requires the background spin to increase monotonically across the region.

**Papers.** Wood and McIntyre, [angular momentum changes due to potential vorticity mixing](https://ar5iv.labs.arxiv.org/html/0908.3443). The identity linking spin flux to stress divergence (Taylor 1915) I know from memory and saw confirmed only in a search summary ([related paper](https://arxiv.org/pdf/2003.04944), not opened). The Phillips barrier mechanism and the salt staircase are from memory; the [Dritschel and McIntyre review](https://courses.physics.ucsd.edu/2020/Winter/physics218b/dritschel-mci08.pdf) could not be read.

## Seed 3. Momentum in the post

**Core.** Part of the shear stress is not exchanged between neighbouring layers. It is posted: disturbances launched in one place carry momentum across the flow and hand it over where they are absorbed, mostly where the local flow speed catches up with their own pattern speed. Because letters going with the stream and against it are damped differently, the net delivery has a sign even where the flow is locally flat.

**Everyday picture.** Ocean swell carrying a push from a distant storm to a beach that has no wind.

**What is carried.** A spectrum over pattern speeds of momentum in transit (wave action), with a source, a travel direction and an absorption place. The velocity profile decides who receives it, and that delivery then reshapes the profile.

**Puzzles.**
- 4: at the zero-stress or zero-gradient place, deliveries from the two walls pass through and keep mixing.
- 1: a logarithmic profile would be the shape for which the pattern speeds launched at the wall are absorbed evenly in proportion to distance.
- 5: around a thin cylinder only whole numbers of waves fit the circumference, so part of the post has no route.
- 3: on a concave wall the waves can stand and grow into rolls.
- 7: a jet, with no wall, launches from its own steepest region.
- 8: travel takes time, so a suddenly strained flow still receives mail written under the old conditions.

**Where the analogy breaks.** Stellar waves ride on a stably stratified background that restores displaced parcels, and they travel far before thermal damping removes them. An unstratified wall flow has only the weaker stiffness of its own vorticity gradient and rotation, and its own turbulence damps disturbances quickly. The launch spectrum in a star comes from a separate convection zone. Frame independence requires pattern speeds to be measured relative to the fluid or the launching surface, not the laboratory.

**Papers.** Aerts, Mathis and Rogers, [Angular momentum transport in stellar interiors](https://ar5iv.arxiv.org/html/1809.07779). The reversing wind layers of the tropical stratosphere, the classic laboratory-scale demonstration of this mechanism, are from memory.

## Seed 4. Two stresses that deform in opposite senses

**Core.** The eddy stress is one of two stores. The second is the bundle of stretched vortex lines, which like a magnetic field is carried frozen into the fluid and so deforms in the opposite sense to the momentum stress under the same mean flow. Momentum transport is the outcome of the mean flow loading the two stores differently while they pass energy between them and relax.

**Everyday picture.** A polymer solution: stretched strings remember how they were pulled, and the liquid around them answers at once. Here both the strings and the liquid are eddies.

**What is carried.** Two symmetric tensors, each kept positive, each moving with the flow. In Ogilvie's disc model the momentum store feels the frame rotation directly and the magnetic store does not; both are stretched by the mean gradient, with opposite signs; all the modelled terms are local relaxation and exchange, set by the stores and one length. My hydrodynamic reading puts the covariance of the fluctuating vorticity in the magnetic store's place.

**Puzzles.**
- 8: under very fast shear both stores respond elastically, like a solid, because relaxation has no time to act.
- 6: the gradual approach to the common law is the second store not yet filled.
- 2 and 3: rotation and curvature act on the two stores unequally, so one side loses the exchange and can fall silent altogether. In the model, the quiet state with both stores empty is always a solution.
- 4: both stores are transported into the zero-shear place and still hold stress there.

**Where the analogy breaks.** A magnetic field is a separate substance with its own energy. Vorticity is the curl of the same velocity, so the two hydrodynamic stores are not independent, and fluctuating vorticity has production terms from mean vorticity and its gradient that the magnetic field lacks. Ogilvie's purely hydrodynamic limit sustains no turbulence in rotating flows that are stable by Rayleigh's test unless the isotropising constant is large. His constants were set to 1 as a first choice, not fitted to wall flows, and his length is imposed by the disc's thickness.

**Papers.** Ogilvie, [On the dynamics of magnetorotational turbulent stresses](https://ar5iv.labs.arxiv.org/html/astro-ph/0212442).

---

## Also read, as background to the seeds
- Tobias, Dagon and Marston, [Astrophysical fluid dynamics via direct statistical simulation](https://ar5iv.labs.arxiv.org/html/1009.2684): carries two-point correlations, which hold nonlocal information. Second-order truncation reproduces zonal jets.
- Mak and co-authors, [geometrically and energetically constrained eddy parameterization](https://ar5iv.labs.arxiv.org/html/1802.02816): stress bounded by a transported eddy energy (last 2,400 characters not read).
- Ji and Goodman, [Taylor-Couette flow for astrophysical purposes](https://ar5iv.labs.arxiv.org/html/2212.08741): in quasi-Keplerian laboratory flow with well-controlled ends, the measured turbulent angular momentum flux was indistinguishable from zero despite very large Reynolds numbers.

**Partial reads.** Wood and McIntyre: first 100,000 of 129,000 characters. Aerts and co-authors: two passes over 193,000 characters, each answering only the questions I asked.


---

SEEDER REPORT  source=discs, stars, oceans, atmosphere
ADDENDUM (second pass). The same caveat applies: web text read through a summarising fetch tool.

## Seed 2: barrier mechanism and spin flux

**What is conserved.** Potential vorticity follows each fluid parcel when there is no forcing or viscosity. In the simplest layer it is the flow's vorticity plus the Coriolis parameter; in a tank, the fluid depth enters as well. Momentum is not conserved parcel by parcel.

**The link, now read.** The [magnetised PV-mixing paper](https://ar5iv.labs.arxiv.org/html/2003.04944) states the Taylor identity: the rate of change of the zonal mean velocity equals the eddy flux of vorticity, which equals minus the cross-stream gradient of the Reynolds shear stress. It adds that a magnetic (Maxwell) stress breaks the freezing-in, and the drive vanishes when the two stresses cancel. From memory, a three-dimensional wall flow has the same identity with a second term, from the eddies tilting and stretching vortex lines.

**Barrier mechanism.** A [reduced model of staircase formation](https://ar5iv.labs.arxiv.org/html/1811.12887) lets the eddy mixing length shrink where the PV gradient is steep. This gives two stable levels of eddy intensity: flat, stirred steps and steep, quiet risers. Steps later merge. These are solutions of a model, not observations. A [second numerical study](https://ar5iv.arxiv.org/html/0803.2893) attributes barriers to the restoring force of a steep gradient at eastward jets and to shear, and finds barriers at westward jets too.

**What has been measured.** A [rotating-tank experiment](https://ar5iv.arxiv.org/html/2008.10304) (Lemasquerier, Favier, Le Bars; first 100,000 of 176,000 characters read):
- Without direct forcing of the mean flow, the eddy vorticity flux is the only source of zonal momentum.
- There are two jet states. The zonal flow holds 23% of the kinetic energy in one and 58% in the other. The jump between them has hysteresis (forcing velocity 3.11 to 3.32 mm/s).
- PV mixing grows in the strong state, but **no clear staircase** was seen.
- A [later experiment](https://arxiv.org/abs/2208.05530) by the same authors (abstract only) also found only moderate PV mixing, with up to 70% of the energy in jets.

**Sharpened core.** The staircase is the limit of strong mixing against weak forcing and friction. Short of that limit, the claim is that momentum changes only by a flux of spin, and that the flux depends on how stiff the spin gradient is.

## Seed 1: a second source, with observations

**Measured.** [Barekat, Schou and Gizon](https://ar5iv.labs.arxiv.org/html/1410.3162) used 15 years plus 4 years of solar oscillation data. Near the surface, the logarithmic radial gradient of rotation is about -1 from the equator to about 60 degrees latitude, over the top 10 Mm or so. Conserving parcel angular momentum would give -2. Mean-field theory explains the layer as a balance between the rotation-made stress and eddy viscosity. Simulations had not reproduced it.

**Simulated size** (same lead author as my first source, so not independent). [Käpylä and Brandenburg](https://ar5iv.labs.arxiv.org/html/0806.3751): the off-diagonal stresses are about 0.01 to 0.05 of the mean square eddy velocity. The vertical one is largest at weak rotation (Coriolis number about 0.3) and fades at fast rotation. Its link to anisotropy is approximate, and the horizontal version is poorly confirmed.

**Sharpened core.** The effect can fix a definite non-zero gradient that stays nearly the same over a wide range of latitudes. My reading, partly from memory: where little momentum flux crosses, the gradient is set by the balance of the two stress parts, not by the gradient being zero. The paper does not discuss that boundary condition. The strength also depends on the rotation measured against the eddy turnover time, so it need not grow in proportion to rotation.

**Other observation.** [Hathaway and Upton](https://ar5iv.labs.arxiv.org/html/2006.06084) measured a horizontal stress from giant solar flow cells: consistent with zero at low latitudes and strongly equatorward at high latitudes. Their text gives no magnitude.

## Seed 3: a second source, direct simulation

**Simulated.** [Couston, Lecoanet, Favier and Le Bars](https://ar5iv.arxiv.org/html/1806.06536): turbulent convection under a stable layer emits waves, and a slowly reversing mean flow appears by itself, driven by wave damping at critical layers and by viscosity and heat diffusion. Reduced models that keep only Gaussian wave statistics miss it badly: root-mean-square mean flow of 370 and 415 against 179 in the full simulation (simulation units), and period of about 0.33 against 0.125 thermal times. The summary I got reports no wave momentum flux values.

**Sharpened core.** The post arrives in bursts. The average spectrum of pattern speeds is not enough; how intermittently the source emits changes the delivered flow. The mean flow also filters what is sent on, so sender, carrier and receiver form one loop.

## Seed 4: a second source, disc simulations

**Simulated.** [Pessah, Chan and Psaltis](https://ar5iv.arxiv.org/html/astro-ph/0612404) ran rotating sheared boxes with magnetic fields for shear parameter from -1.9 to 1.9, 150 orbits each:
- Stress is not proportional to shear.
- When the angular velocity increases outward, stress decays to near zero, even from strong initial disturbances. An eddy viscosity would give a large negative stress there.
- The scatter between repeat runs at the Keplerian value was about 20%.
- Their own closure matches the vanishing; **Ogilvie's model, my first source, predicts negative stresses there and does not.**

**Sharpened core.** The second store can gate transport: it can be filled for one sense of shear and drain completely for the other. That contradicts the specific constants and terms of my first source, not the two-store claim. These runs are magnetic, so they say nothing direct about vortex lines.

**A relative that already exists.** [Garaud and Ogilvie](https://ar5iv.labs.arxiv.org/html/astro-ph/0503223) applied a hydrodynamic one-store version to wall flow and rotating cylinders (first 100,000 of 117,000 characters read). Length is the wall distance; the three constants are 0.412, 0.6 and 12.48. The log-law slope and intercept were used to choose the constants. Torque agreement is good in several cylinder cases, plane Couette onset is 412 against about 1300 measured, and Keplerian shear is stable.

## What one would have to see inside a turbulent flow

- **Seed 1.** A shear stress that remains where the mean strain is zero, or that changes when only the absolute rotation changes. It should track the lopsidedness of the eddy velocities (which direction is shaking hardest) measured at the same place. The sign should follow from which direction that is.
- **Seed 2.** The cross-stream flux of absolute vorticity carried by identifiable parcels that keep their value while they travel. In instantaneous profiles there should be flat stirred stretches with sharp edges, and fewer parcels crossing where the gradient is steep.
- **Seed 3.** Coherent patterns that keep one pattern speed while crossing many layers, with a time lag between disturbances at distant heights. The momentum flux, sorted by pattern speed, should drop where the local mean speed matches that speed.
- **Seed 4.** A covariance of vorticity whose principal directions and response time differ from those of the velocity covariance, with a measurable transfer of energy between them. After a sudden change of shear, the two should lag by different amounts.

## Not reached
The laboratory reversing-flow experiments of Semin and co-authors are behind bot checks on both hosts I tried, and I did not go around them. The Dritschel and McIntyre review remains unread. The Phillips effect and the salt staircase therefore stay from memory.
