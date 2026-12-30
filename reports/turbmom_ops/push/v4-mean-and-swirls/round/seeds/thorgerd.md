SEEDER REPORT  source=many-body physics of a condensate solved together with its fluctuations (Thorgerd)

**Papers read** (through the fetch tool, which returns extracts, not the full text)
- [P1] Zaremba, Nikuni, Griffin, trapped Bose gas at finite temperature, [arXiv cond-mat/9903029](https://ar5iv.labs.arxiv.org/html/cond-mat/9903029). Read about 200k of 237k characters.
- [P2] Gardiner, Morgan, number-conserving condensate plus non-condensate, [arXiv cond-mat/0610623](https://ar5iv.labs.arxiv.org/html/cond-mat/0610623). Read about 200k of 207k.
- [P3] Yukalov, self-consistent theory of Bose-condensed systems, [arXiv cond-mat/0611139](https://ar5iv.labs.arxiv.org/html/cond-mat/0611139).
- [P4] Coupled normal fluid and vortex tangle in a helium counterflow channel, [arXiv:1608.06162](https://ar5iv.labs.arxiv.org/html/1608.06162).

**What this field carries that fluid people usually don't**
- A second correlation, between a fluctuation and its mirror partner (the anomalous average). P3 says it can exceed the ordinary one and cannot be dropped.
- A separate potential (energy price) for the ordered part and for the rest. Their difference drives exchange and produces entropy (P1).
- Orthogonality between the two parts as an explicit condition, which brings nonlocal terms (P2).
- A theorem-level demand that the fluctuations keep a zero-cost mode. Schemes that conserve tend to lose it, and schemes that keep it tend to break conservation (P3).

## Seed 1. Two conditions, two prices: the swirls must be able to slide for free

**Core.** The mean flow and the swirl strength are fixed by two different exact demands. The first is the momentum balance of the mean. The second is that the motion a test swirl actually feels (the mean flow plus the average push of all the other swirls) has a mode that neither grows nor decays. The strength is whatever makes the second true.

**Everyday picture.** A crowd fills a corridor. It settles at the density where one more person drifting along neither gets sped up nor stopped.

**Carried.** The mirror-pair correlation (a swirl with its partner of opposite phase) beside the ordinary Reynolds stresses. In the Bose case the zero-cost condition is the ordinary self-interaction minus the mirror one (Hugenholtz-Pines). No memory of one group of swirls for another is followed. The push of the others has to be built from equal-time correlations, and deriving that is part of the seed.

**Puzzles.** Channel, pipe and moving wall: same two demands. Only the stress line (linear, linear in radius, constant) and the shapes that fit differ.
- Log law: near a wall the only length is the distance, so neutrality ties the strength to the wall stress.
- Spin and curvature: they enter the neutral-mode operator directly. On the calm side the only solution is zero strength, with no switch. The large rolls are neutral modes themselves.
- Zero shear stress: a mode has width, so the strength there need not vanish.
- Thin cylinder, jets: the modes feel the wrap-around geometry.
- Slow flows: viscosity sits in the operator, and the strength leaves zero continuously or by a jump at onset.
- Very fast shear: the seed describes steady states only.
- A change of moving or turning frame changes the mode's speed or the body forces, not whether it is neutral.

**Where the analogy breaks.** The Bose zero mode is forced by a broken phase symmetry and by equilibrium. A shear flow is driven and dissipative; its nearest symmetry is that a swirl pattern may be shifted along the stream.

**Nearest published.** Malkus 1956, marginally stable mean profile. Known fault: [Reynolds and Tiederman 1967](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/stability-of-turbulent-channel-flow-with-application-to-malkuss-theory/C18D749B68CA58A993D2E4236682E68F) (abstract only) found profiles matching experiment to be stable, and the marginal profile of greatest dissipation not to match. That test used the mean alone. A second relative is amplitude fixed by marginality in [Michel and Chini](https://arxiv.org/pdf/1903.05374) (search summary only), shown on model slow-fast systems.

## Seed 2. The swirls have their own drift speed, and exchange runs on the difference

**Core.** The swirls are a second fluid with their own velocity, the speed at which their momentum travels, separate from the mean speed. Momentum passes between the two only through this difference, and the energy handed over per unit of momentum is exactly what the swirls must then get rid of.

**Everyday picture.** A moving walkway and the people walking on it. What heats the soles is the mismatch, not either speed.

**Carried.** A drift speed c(y) of the swirl population and its pseudomomentum (momentum belonging to the pattern, not to the fluid). For a wave, energy over pseudomomentum is c, and for the mean it is U. These play the part of P1's two potentials. Force times (U − c) is P1's entropy-producing equilibration term. The exact links are Taylor's identity (the stress gradient is the flux of vorticity) and the pseudomomentum balance. c gets its own momentum equation, as the normal fluid does in two-fluid hydrodynamics, so no forgetting times between swirl groups enter.

**Puzzles.** Channel and pipe: the force handed over follows the pressure gradient, and c(y) adjusts. Moving wall: c must take the centre speed at mid-gap by symmetry, while U − c is nonzero on either side.
- Zero shear stress: the net handover vanishes there, but swirls arriving from each side with different c still carry and mix.
- Spin and curvature: they change the mean vorticity gradient that pseudomomentum is measured against, and with it the sign of what the mean can hand over.
- Thin cylinder: what is conserved is angular pseudomomentum.
- Very fast shear: c and pseudomomentum have no time to move from their initial values, which gives the elastic, reversible response.
- Only U − c appears, so moving frames are automatic.

**Where the analogy breaks.** Atoms are counted and each is either condensed or not. A patch of fluid motion has no such label, and the wave relation "energy over momentum equals c" is exact only for small disturbances.

**Nearest published.** Wave and mean-flow interaction theory (Andrews and McIntyre; critical layers; from memory). Known fault: pseudomomentum in its simple form is a small-amplitude quantity and blows up where the mean vorticity gradient is zero.

## Seed 3. There is no split: the mean is the condensate of one correlation matrix

**Core.** Take one correlation of the whole velocity between every pair of points. The mean flow is its one outsized eigenvalue and is not chosen beforehand (the Penrose-Onsager way of defining a condensate). The turbulent state lies on the edge of what such a matrix is allowed to be: besides the exact steady identities, some combination of motion and force balance has zero variance, meaning a hidden balance holds at every instant.

**Everyday picture.** A choir heard as one sound. The "tune" is found afterwards as its loudest common part. A packed suitcase has its shape set by which walls are touched.

**Carried.** One joint moment matrix of velocity, vorticity and force terms, including mean-with-swirl entries that a split discards. Given up: the mean as a separate unknown with its own closure. The strength is set by positivity (no quantity can have negative variance) plus stationarity, with no time history at all.

**Puzzles.** Channel, pipe and moving wall are the same matrix problem with different domains and boundary data. Rotation and curvature enter the identities as linear terms, so they move the edge. Large rolls would appear as a second large eigenvalue, a fragmented condensate, with no one deciding in advance what counts as mean. Zero shear stress is unremarkable, since no gradient appears. Jets and wakes differ through geometry only. Slow flows are the limit where one eigenvalue holds everything. Rapid shear needs the time-dependent identities. The identities must be written in a frame-covariant way for the edge to be the same from a turning frame.

**Where the analogy breaks.** A quantum density matrix obeys linear evolution and has a variational ground state. Turbulence has a moment hierarchy that does not close and no energy to minimise, so "on the edge" is a claim and not a theorem.

**Nearest published.** Bounds on turbulent transport (Howard, Busse, background and sum-of-squares methods; [Chernyshenko et al. review](https://users.ox.ac.uk/~engs1373/CGHP_2014.html), search summary only). Known fault, from memory: they give ceilings, not the state, and the drag ceilings at high Reynolds number do not show the logarithmic fall of real friction.

## Seed 4. Saturated vapour: the swirls are full, and the mean takes the rest

**Core.** At each place and size there is a maximum swirl content, reached when the swirl's own vorticity is strong enough to fold over the vorticity lines it rides on. In turbulence every size that can be fed is full, so strength follows from geometry and the mean alone, and the mean adjusts until full swirls carry the stress the walls demand.

**Everyday picture.** Air over a pond holds only so much water. Anything extra is rain.

**Carried.** A capacity and a filled fraction, per size and per distance from walls. In the ideal Bose gas the excited states have a ceiling counted from the available states, and the surplus goes into the condensate. Here the count is which swirl shapes fit at that place. Folding over is an instantaneous geometric condition, so no forgetting is followed. The folding also fixes the swirl's tilt, hence how much stress a full swirl carries, though that needs the finite-amplitude shape solved.

**Puzzles.** Channel, pipe and moving wall: same counting, different walls and stress line.
- Log law: sizes up to the distance from the wall, all full, give shear proportional to friction velocity over distance.
- Spin and curvature: they stiffen or loosen the vorticity lines. Where the capacity goes to zero the side is calm.
- Zero shear stress: large swirls filled from neighbouring places still occupy it.
- Thin cylinder: fewer and differently shaped swirls fit around it than over a flat wall.
- Slow flows: only a few sizes exist, so the common law arrives gradually.
- Jets and wakes: with no wall the largest size is the layer width, and round and plane count differently.
- Very fast shear: swirls are under-filled, and filling takes time.
- Folding is judged in the frame moving and turning with the fluid.

**Where the analogy breaks.** The Bose ceiling is an equilibrium count fixed by temperature. Here filling is by instability, there is no temperature, and a swirl can overshoot.

**Nearest published.** Saturation of breaking gravity waves (Lindzen 1981) and Prandtl's mixing length (both from memory). Known fault: the mixing length gives nothing where the shear is zero, and breaking thresholds fix sizes only to order one. The difference here is that capacity belongs to a finite size, not a point.

**Related reading not turned into a seed.** In P4 the helium coupling (swirl tangle plus a laminar mean only) has a mutual force nearly uniform across the channel except near the walls, and flattens the mean profile. The vortex line density there is an output, not given by a local law.

**Lab book entry (for the coordinator).** Question: what fixes mean and swirl strength together without swirl-to-swirl memory? Proposed, underived: (1) neutrality of the swirl-dressed operator; (2) exchange by difference of drift speeds; (3) edge of positivity of one correlation matrix; (4) filled capacity. Label: idea seeds, none tested.
