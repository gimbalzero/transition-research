SEEDER REPORT  source=waves, jets and mean winds in atmosphere and ocean (Asny)

**How far I read.** Pages reached me as summaries made by the fetch tool, some of them truncated. Links and reading depth are at the end. Equations and "my claim" steps are mine unless a paper is named.

**Shared exact starting point.** For steady flow, geometry and forcing already give the total shear stress: τ_w(1−y/h) in a channel, τ_w r/R in a pipe, τ_w in plane moving-wall flow. So the unknown is how much shear U' the fluid needs to carry that stress. Each seed supplies the second relation, between U' and swirl strength, without any time for swirl groups to forget each other.

A second exact result (Taylor identity) says the gradient of the eddy shear stress is a flux of vorticity. A third (non-acceleration) says steady, conservative, unbroken waves put no net force on the mean flow.

---

## Seed 1. The breathing mean that is exactly neutral

**Core.** The swirls grow until the mean flow they reshape can no longer feed them on average. The test is made on the moving, breathing mean (rolls and streaks included), not on the smooth time average. Steady turbulence has swirl strength exactly at zero long-time growth.

**Everyday picture.** A child on a swing pumped by a friend who tires as the swing goes higher. The motion settles where each cycle gives back exactly what it loses, although no single instant is balanced.

**What is carried.** The shape of the fastest-growing disturbance (its covariance), riding on a time-dependent mean. No interaction among disturbances is kept.

**What fixes both.** (a) Momentum balance with the disturbance stress sets the mean. (b) The disturbance equation linearised about that mean has zero long-time growth, which sets the amplitude.
- Channel, pipe and moving wall use the same two statements with different geometry.
- A pipe's smooth mean is linearly stable, so only the breathing version can work there.

**Puzzles.** 2 and 3: Coriolis and curvature terms sit inside the linear operator, so a side goes calm when no disturbance can hold zero growth there, and rolls are part of the breathing mean. 4: disturbances born where there is shear live on at the zero-stress point. 8: fast shear leaves growth no time to reach neutrality. Turning frame: the operator carries it.

**Where the analogy breaks.** Atmospheric jets have a clear split between a zonal mean and waves. Wall flows have no such split, so "which part is mean" (here, what doesn't vary along the stream) is a choice.

**Nearest published.** Farrell, Gayme and Ioannou's statistical state dynamics, and Malkus. Known trouble: the restricted model's streamwise stress is too high, its mean profile worsens with Reynolds number, and the retained wavenumbers were picked against simulations. Malkus's frozen-mean version failed Reynolds and Tiederman's 1967 test.

---

## Seed 2. Cat's eyes stacked until they touch

**Core.** Each swirl lives at the height where the mean speed equals its own travelling speed. There it winds the fluid into a closed "cat's eye". The eye grows until it touches the wall or its neighbour, so swirl strength is set by the room available and the local shear.

**Everyday picture.** Balls in a ball bearing between sliding plates: each rolls at the speed of its own layer and is as big as the space allows.

**What is carried.** The swirl's travelling speed, a label no local model has, and with it a height in the flow. Momentum moves by exchange inside the eye.

**What fixes both.** With shear S and an eye streamfunction amplitude ψ, the eye's half-width is 2√(ψ/S). Setting it equal to the distance y to the wall gives ψ = S y²/4. Swirl velocity then scales as S y with no rate and no measured number. The momentum balance closes S.
- Channel and pipe: eyes packed from each wall, narrowing room toward the centre.
- Moving wall: eyes from both walls, plus one family riding at the mid speed.

**Puzzles.** 1: a packing of eyes whose sizes are proportional to distance has no other length, so U' goes as u_τ/y; the constant must come out of the packing. 4: an eye has width, so it carries fluid across the zero-stress height. 5: eyes wrapped round a thin rod have different room from flat ones. 6: viscosity stops small eyes from closing. 7: jets and wakes have different room and speed ranges, so they pack differently. Moving frame: only speed differences enter.

**Where the analogy breaks.** A critical-layer eye is a two-dimensional, nearly steady object. Wall eddies are three-dimensional and short-lived. A spanwise-uniform eye does not feel uniform rotation, so puzzle 2 needs oblique eyes.

**Nearest published.** Critical-layer theory (Miles wind-wave growth, Kelvin's cat's eye). This is from memory, as is the trouble: Miles's inviscid linear growth under-predicts some measured wave growth and leaves out turbulent stresses and airflow separation. Townsend's attached eddies are the turbulence cousin and need measured weights.

---

## Seed 3. The swirls are the mean, rearranged (stairs and walls)

**Core.** There is one field, vorticity. Turbulence moves it across the stream, mixing it in layers ("treads") separated by thin barriers ("risers"). The swirl velocity is nothing extra: it is the velocity that the displaced vorticity itself induces. The mean is the average of the same rearrangement.

**Everyday picture.** A flight of stairs worn into a sand slope: the flat steps are stirred, the edges hold.

**What is carried.** Displacement of material vorticity, and the barrier. A barrier is a place that resists mixing because shear strains eddies there and because displaced contours spring back. Field measure: wave activity, the area a wavy vorticity contour has borrowed relative to straight.

**What fixes both.** Undo the displacements exactly and you get a sorted reference profile.
- Swirl strength follows from the mean by inversion: mixing a shear change ΔS over width d gives swirl speed of order d·ΔS.
- The Taylor identity returns the stress gradient.
- The claim that could be wrong: each tread is mixed as widely as its distance to the nearest barrier or wall allows.
- Channel and pipe: stress must fall to zero at the centre.
- Moving wall: uniform stress, so the step heights and widths must keep it constant.

**Puzzles.** 1: a self-similar staircase whose step widths grow with distance averages to a logarithm. 4: mixing vorticity continues where stress vanishes; flux of stress and flux of vorticity are different things. 2 and 3: the background vorticity of rotation or curvature decides whether a displaced parcel springs back. 6: viscosity rounds the steps. 7: axisymmetry adds stretching, so round jets rearrange differently from plane ones.

**Where the analogy breaks.** In the atmosphere, potential vorticity is materially conserved. In three-dimensional flow, vorticity is stretched and tilted, so the inversion is not closed by displacement alone.

**Nearest published.** Dritschel and McIntyre's PV staircases (abstract only) and Taylor's vorticity-transport theory. Known trouble: vorticity transport does badly in wall flows because of stretching (from memory). What sets tread width is still open (plasma review below).

---

## Seed 4. A ledger of pseudomomentum: born, carried, broken

**Core.** Stress is not a response to the local gradient. It is a delivery. Swirls take a countable quantity (wave action) where they are born, carry it while shear tilts and stretches them, and give momentum to the mean only where they break.

**Everyday picture.** Ocean swell crossing from a storm to a far beach: nothing happens to the water on the way, and the push arrives where the wave breaks.

**What is carried.** A density in position and wavenumber together, N(y,k), moving along rays. It holds direction, age and origin. Shear changes k along the ray, which is the memory.

**What fixes both.** N is born at walls or unstable layers, conserved along rays, and cut back wherever the pile of packets would overturn the flow (total local shear reversing; my choice of threshold). The overturning limit sets the amplitude and the mean force sets U. No wave-wave exchange is used.
- Channel: two streams of packets meet at the centre.
- Pipe: rays in cylindrical geometry focus toward the axis.
- Moving wall: each wall's packets reach the other side.

**Puzzles.** 4: opposing fluxes cancel in stress and add in energy. 8: in fast shear rays tilt before anything breaks, which is the elastic limit for free. 2 and 3: the dispersion relation changes with absolute vorticity, so one side supports rays and the other turns or traps them. 5: curvature bends rays. Turning frame: wave action is the invariant that survives slow changes of frame and medium.

**Extra twist, after McIntyre.** The handy rule "treat pseudomomentum as momentum" can fail when walls give the wave pressure a foothold, and momentum can appear where no wave ever was ("remote recoil"). A wall flow may need that mean pressure as part of the one equation.

**Where the analogy breaks.** Ray theory needs swirls much smaller than the distance over which the mean changes. The largest wall swirls are as large as that distance. Internal and Rossby waves have a restoring force, while shear flow swirls often have none.

**Nearest published.** Lindzen-type gravity-wave breaking and the MS-GWaM ray model. Known trouble: the schemes treat abrupt onset and simplified single waves, the launched source is tuned in MS-GWaM, and wave-wave interaction is left out.

---

**What these fields carry that turbulence models mostly don't:** wave action with a phase speed and a wavevector (seeds 2 and 4), wave activity as borrowed area against a sorted reference state (seed 3), and growth or neutrality of a time-dependent mean (seed 1). Also the Stokes drift, the gap between where particles go and what a fixed probe reads.

## Papers
Read (HTML, via tool summaries):
- McIntyre, wave-vortex interactions and remote recoil, most of it, in two passes: https://ar5iv.labs.arxiv.org/html/1901.11525
- Farrell, Gayme and Ioannou, statistical state dynamics of wall turbulence, two passes: https://ar5iv.labs.arxiv.org/html/1609.06769
- Markeviciute and Kerswell, statistical stability, first part: https://ar5iv.labs.arxiv.org/html/2201.01540
- MS-GWaM gravity-wave ray model, first part: https://ar5iv.labs.arxiv.org/html/2309.11257
- Wind-forced breaking waves, first part: https://ar5iv.labs.arxiv.org/html/2411.03415
- Jets and superrotation review: https://arxiv.org/html/2606.00443v1
- PV "bucket brigade": https://arxiv.org/html/2402.13942v1
- Inhomogeneous mixing and staircases (plasma), first part: https://arxiv.org/html/2510.21170v1
- Eddy-energy (GEOMETRIC) closure, background only: https://ar5iv.labs.arxiv.org/html/1610.00621

Search snippet or abstract only:
- Dritschel and McIntyre (the PDF was unreadable to my tool): https://courses.physics.ucsd.edu/2020/Winter/physics218b/dritschel-mci08.pdf
- Malkus and the Reynolds-Tiederman test: https://dx.doi.org/10.1007/BF02590148
- Nakamura's wave-activity review: https://par.nsf.gov/servlets/purl/10532251

From memory: Miles theory, Townsend's attached eddies, Taylor's vorticity transport.

No files were written by me; the fetch tool cached some PDFs on its own.
