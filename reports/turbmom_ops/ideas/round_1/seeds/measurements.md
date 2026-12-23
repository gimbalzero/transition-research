SEEDER REPORT  source=measurements only

No papers read, no web search, nothing from memory. All numbers come from the brief. The arithmetic was done by hand, not run as code. The pictures are my readings of the regularities; the data do not prove them.

---

## Seed 1. The eddy's stride

**Core.** An eddy's size is how far its own random speed takes it in the time the mean flow needs to shear it once. The wall or the layer edge does not give it a size. It only limits how long the stride can grow.

**Everyday picture.** A walker in a crowd with a sideways drift. How far they get before being swept off course depends on their pace and on how hard the drift pulls.

**Regularity (stride = q/S, with q = sqrt(q2) and S = mean shear).**

Uniform shear, streamwise eddy size Lx times S/q:

| Flow | Lx·S/q |
|---|---|
| Tunnel S=84, St 9.8 to 23 (Lx/q = 27.8, 27.8, 27.4, 29.1, 30.4 mm per m/s) | 2.3 to 2.55 |
| Tunnel S=46.8, x/h 6 to 11 | 2.70, 2.79, 2.76, 2.80, 2.90, 2.88 |
| Tunnel S=39.9, St 6.8 to 9.9 | 1.82, 1.99, 2.11 |
| Tunnel S=29, St 4.9 to 8.3 | 1.78, 2.14, 1.74 |
| Run S=14.1, St 6 to 14 | 2.21, 2.53, 2.70 (St 10), 2.25 |
| Run S=28.3, St 10 to 16 | 2.58, 2.41, 2.22 (St 16) |
| Run S=56.6, St 2 to 28 | 1.9, 3.4, 4.5 (St 12), 3.9, 3.2, 2.6, 1.9 |

Lx changes several-fold along these runs and S changes sixfold between them. The ratio stays of order 2 to 3. The fastest run wanders most.

Boundary layer, Re_theta 6500, q/S in wall units:

| y+ | q2 | q/S | (q/S)/y |
|---|---|---|---|
| 100 | 8.55 | 126 | 1.26 |
| 220 | 7.83 | 238 | 1.08 |
| 320 | 7.43 | 310 | 0.97 |
| 450 | 7.00 | 371 | 0.82 |
| 597 | 6.47 | 414 | 0.69 |
| 796 | 5.72 | 440 | 0.55 |
| 995 | 4.87 | 444 | 0.45 |
| 1194 | 3.97 | 449 | 0.38 |
| 1393 | 3.02 | 448 | 0.32 |
| 1592 | 2.10 | 440 | 0.28 |
| 1791 | 1.24 | 456 | 0.25 |

From y/d99 = 0.4 to 0.9, q2 falls 4.6-fold and S falls 2.2-fold, yet q/S stays at 440 to 456, which is 0.22 to 0.23 d99. Near the wall it is about the distance y. It then bends over to one fixed length for the whole outer layer.

The stress goes with it. -uv/q2 = 0.136 to 0.138 from y+ 796 to 1592. So the eddy viscosity there is 0.137 × q × (0.22 d99). At y+ 796 that gives 0.137 × 2.39 × 440 = 144, against a measured 0.78/0.005432 = 144. This is the same numbers rearranged, not an independent check.

The pipe core agrees in kind. Defect/(1 - y/R)² is 7.3 to 9.2 from y/R 0.2 to 0.73 at all three R+. A parabolic core means a roughly uniform eddy viscosity of about 0.055 to 0.065 u_tau R. The plate outer layer gives uv/S/d99 = 0.072, 0.067, 0.061, 0.054 at y+ 796 to 1393.

**What is carried along.** The eddy's random speed, and a stride that has its own history: it lengthens in free shear and saturates where there is no more room.

**Puzzles.**
- Fact 1: near a wall the stride tracks the distance.
- Fact 7: free flows have one stride across their width, set by the width.
- Fact 8: the stride follows q/S only after the flow has had time to build it.
- Facts 2 and 3: rotation or curvature would act on the shearing time that sets the stride. The data here cannot say how.
- Fact 5: "room" around a thin cylinder is not the flat-wall distance.

**Where the analogy breaks.** A walker's pace is given. Here the pace is itself produced by the drift. Where S is zero (axis, wake centre) the stride q/S is unbounded, so only the room sets it there. S alone is also not the same seen from a turning frame.

---

## Seed 2. The stress is a tilt of the energy, not a response to the gradient

**Core.** Turbulence holds a cloud of random velocities, and shear leans that cloud. The momentum flux is the lean times the cloud's energy. The lean saturates quickly at a nearly fixed fraction, so the gradient decides which way the cloud leans and how fast it is fed, but hardly how much it carries per unit energy.

**Everyday picture.** A field of grass in a steady wind. The stems lean to nearly the same angle in a breeze or a gale. A change of wind shows first as a change of which way they lean.

**Regularity: -uv/q2.**

| Where | -uv/q2 |
|---|---|
| Uniform shear, runs S=14, 28, 57, St 4 to 28 | 0.147 to 0.183 |
| Tunnel S=84 | 0.163 to 0.169 |
| Tunnels S=39.9, 29, 13.6 (after start) | 0.142 to 0.173 |
| Plate 6500, y/d99 0.23 to 0.9 | 0.131 to 0.138 |
| Plate 6500, y+ 100 to 220 | 0.114 to 0.123 |
| Very high shear, St 10 to 16 | 0.100 to 0.103 |

It is steadier than the components that make it. In the S=56.6 run vv/q2 doubles from 0.105 (St 12) to 0.21 (St 28), while -uv/q2 moves only from 0.148 to 0.155. The ratio -uv/vv runs from 1.41 to 0.74 over the same stretch. So the stress there is not following the cross-stream motion alone.

The lean arrives first. It is 0.138, 0.161 and 0.183 already at St = 2 in the three runs. S·q2/e and the component shares are still changing at St 10 and later.

The product check (-uv/q2)·(S·q2/e) = production/e holds: at S=14, St 14, 0.159 × 11.21 = 1.78, against 1.784 given.

**Where the gradient vanishes.** At the disk-wake centre, where mean shear is zero, u'/Uo = 0.92 against a peak of 1.10. The energy is fully there, and what vanishes is the net lean, by symmetry. So at a zero-stress point the picture has equal opposite leans arriving from the two sides, not an absence of mixing (fact 4).

**What is carried along.** Two things: the energy, and the lean (size and direction) as a property of the fluid parcel that is transported, is built in about two shear times, and can point against the local gradient.

**Puzzles.**
- Fact 4: the lean is carried across the zero point, so the stress zero need not sit where the gradient is zero.
- Fact 8: at very high shear the lean first reaches 0.17 (St 2), then sinks to 0.10 as the motion turns almost entirely streamwise (uu/q2 = 0.83, vv/q2 = 0.05).
- Facts 2 and 3: turning acts directly on the lean angle. This is a proposal; there are no rotating data here.
- Fact 1: with stress nearly uniform near the wall, a fixed lean means nearly uniform "working" energy (see seed 3 for the part that is not).

**Where the analogy breaks.** Grass has roots and a rest position. The velocity cloud has neither, and its lean is measured against axes that a turning observer sees rotating. The fraction is also not one number: it ranges from 0.10 to 0.18 across the table.

---

## Seed 3. Workers and passengers

**Core.** The fluctuating motion at a point is two populations. One moves fluid across the stream and carries momentum. The other mostly slides fluid along the wall and sideways, is the footprint of bigger eddies farther out, and carries almost none, however energetic it is.

**Everyday picture.** A rowing boat with passengers. The passengers add weight and slosh about with every stroke but move no water. A bigger boat has more of them.

**Regularity: same y+, Re_tau 359, 1272, 1990.**

| y+ | dU+/dy+ | -uv+ | uu+ | ww+ | vv+ |
|---|---|---|---|---|---|
| 12 | .4486, .4526, .454 | .548, .547, .548 | 7.23, 7.93, 8.31 (+15%) | 1.28, 1.59, 1.68 (+31%) | .210, .221, .223 (+6%) |
| 100 | .030, .0234, .0233 | .835, .953, .972 | 2.73, 4.22, 4.87 (+78%) | 1.66, 2.15, 2.36 (+43%) | 1.12, 1.32, 1.32 (+18%) |

- At y+ = 12 the mean shear agrees to 1% and the stress to 0.4%, while total energy grows from 8.72 to 10.22 (17%). So -uv/q2 falls: 0.063, 0.056, 0.054. Production uv·dU/dy is 0.246, 0.247, 0.249.
- At y+ = 100, q2 goes 5.51, 7.69, 8.55. Of the 3.04 increase, uu gives 2.14 and ww 0.71, while vv gives only 0.20. The lowest Re also differs there in mean shear and stress, so it is not a clean comparison.

The pipe shows the mean flow indifferent to all of this. U_centre+ - U_bulk+ = 4.47, 4.30, 4.29, 4.24, 4.23, 4.28, 4.27, 4.34, 4.33, 4.40, 4.36, 4.2 over R+ from 3300 to 530000. The defect at y/R = 0.057 is 8.41, 7.95, 8.14 at R+ = 3300, 20000, 128000.

**What is carried along.** A split of the energy into a working part, which makes stress and sets the mean flow, and a passenger part that is inherited from farther out, grows with the size of the flow, and is dissipated without doing transport.

**Puzzles.**
- Fact 1: the logarithm comes from the workers alone, which explains why it survives while intensities keep drifting.
- Fact 6: in small flows there are few passengers but the workers are still crowded by viscosity.
- It also bears on seed 2: the lean is a fixed fraction only if counted against working energy.
- Facts 2 and 3: the large slow rolls could be passengers or workers, and the picture has to say which. These data contain no curved or rotating case.

**Where the analogy breaks.** Passengers in a boat stay passengers. Here a motion that is a passenger at one height is a worker at the height it comes from. The data give no way to tell the two apart at one point except by comparing flows.

---

## Seed 4. The birthmark

**Core.** The mean shape of a flow can forget where it came from while its mixing strength does not. Turbulence keeps a conserved or very slowly fading mark of how it was made, which sets how effective its eddies are.

**Everyday picture.** Two doughs that rise into the same loaf shape, one much faster than the other because of the yeast it started with.

**Regularity: the two round wakes.**

| | disk | smooth start with noise | ratio |
|---|---|---|---|
| a²·b (momentum check) | 1.14² × 0.77 = 1.00 | 0.84² × 1.44 = 1.02 | about 1 |
| mean deficit shape | same f | same f | 1 |
| width growth per deficit, a/(3b) | 0.494 | 0.194 | 2.5 |
| peak u'/Uo | about 1.13 | about 0.62 | 1.8 |
| (u'/Uo)² | 1.28 | 0.38 | 3.3 |
| growth per deficit over u'/Uo | 0.44 | 0.31 | 1.4 |

One mean shape and one momentum deficit give spreading that differs 2.5-fold. So the mean field at a station does not fix the eddy viscosity. The fluctuation level accounts for most of the difference, but not all of it: a leftover 1.4 sits in how well the motion is organised.

A weaker hint of the same thing: grid decay gives n = 1.18 to 1.36, though the brief says most of that is method. The uniform-shear tunnels with low S show q2 first falling (2.74 to 2.23 at S=29, 1.56 to 0.87 at S=13.6) by different routes from their different starts.

**What is carried along.** A second property of the eddies, separate from energy and size: how organised they were at birth (for example how much they still arrive as repeating, shed structures and how much as disorder). It is set at the body, the trip or the inlet, rides downstream, and fades slowly if at all.

**Puzzles.**
- Fact 7: the different rates of jets and wakes become differences in the mark made at the source, which is part of the geometry, with no switch for flow type.
- Fact 8: a rapidly sheared flow still wears its old mark.
- Facts 2 and 3: rolls that form on a curved or spinning wall would be a mark made along the way.
- Facts 1 and 6: next to a wall the mark is remade continually, so it is the same in every wall flow. This would explain why wall layers forget their origin.

**Where the analogy breaks.** Yeast is a substance one can weigh. Nothing in these data measures the mark independently of the spreading it is meant to explain. The two wakes also differ in Reynolds number (7300 and 1240), and in one being a tunnel and the other a simulation, so birth is not the only difference between them.


---

ADDENDUM  source=measurements only

Gradients for the new rows are central differences of U+ between neighbouring rows, divided by the y+ spacing. On the 6500 table the same method agrees with the tabulated gradient within about 3% at y/d99 = 0.4, 0.8 and 0.9. Arithmetic is by hand.

## 1. Do the regularities hold?

**Stride q/S (seed 1), as a fraction of d99. It holds.**

| y/d99 | Re_theta 1000: q, S, q/S/d99 | 4060 | 6500 |
|---|---|---|---|
| 0.3 | 2.316, .0290, 0.22 | 2.474, .0098, 0.20 | 0.21 |
| 0.4 | 2.167, .0259, 0.233 | 2.331, .00858, 0.214 | 0.221 |
| 0.5 | 1.995, .0233, 0.239 | 2.161, .00771, 0.220 | 0.223 |
| 0.6 | 1.789, .0210, 0.237 | 1.950, .00692, 0.221 | 0.226 |
| 0.7 | 1.541, .0185, 0.232 | 1.693, .00606, 0.220 | 0.226 |
| 0.8 | 1.252, .0148, 0.236 | 1.399, .00496, 0.222 | 0.221 |
| 0.9 | 0.935, .0100, 0.260 | 1.069, .00357, 0.235 | 0.229 |

- It is flat from 0.4 to 0.8 at all three Reynolds numbers, over a 5.5-fold range of Re_tau. The values at 4060 and 6500 agree within 3%. At 1000 they are about 6% higher.
- At fixed y+ it does not collapse. (q/S)/y at y+ = 220 is 0.90 (4060) against 1.08 (6500), and at y+ = 320 it is 0.75 against 0.97. The ceiling goes with d99, not with wall units.
- It also does not hold as stated very near the wall. At y+ = 12, S is the same at all three, but q/S = 6.58, 6.89, 7.04 because q grows. A stride built on all the energy therefore picks up the passengers of seed 3.

**-uv/q2 (seed 2). Flat across each layer, but the level is not one number.**

| y/d99 | 1000 | 4060 | 6500 |
|---|---|---|---|
| 0.3 | .153 | .139 | .134 |
| 0.4 | .156 | .140 | .136 |
| 0.5 | .157 | .142 | .137 |
| 0.6 | .156 | .142 | .137 |
| 0.7 | .155 | .142 | .138 |
| 0.8 | .151 | .140 | .137 |
| 0.9 | .144 | .138 | .133 |
| 1.0 | .128 | .131 | .122 |
| 1.2 | .054 | .059 | .056 |

Within one flow it varies 2 to 3% from 0.4 to 0.8. Between flows the plateau falls from 0.156 to 0.141 to 0.137, so "a fixed fraction" fails at the 14% level at low Reynolds number. The 6500 data also come from another code.

**Passengers at fixed y+ (seed 3). It holds between 4060 and 6500.**

| y+ | change in uu | ww | vv | -uv |
|---|---|---|---|---|
| 150 | 3.93 to 4.64 (+18%) | +9% | +0.4% | +3% |
| 220 | 3.66 to 4.40 (+20%) | +8% | +2% | +5% |
| 320 | 3.31 to 4.08 (+23%) | +9% | +6% | +8% |

The same y+ is a different y/d99 in the two flows, so part of these changes may come from that.

At fixed y/d99 = 0.5 it is less clean. From 1000 to 6500, uu rises 26%, vv 22%, ww 17% and uv 7%. Energy grows faster than stress, as the seed says, but vv rises too. So in the outer layer the passengers are not only along-wall and sideways motion.

**Birthmark (seed 4).** The new rows do not test it. The 4060 and 6500 layers, from different groups, agree at y/d99 = 0.5 within 5% in uu (2.30, 2.42) and 1% in uv (.661, .666). No separate mark of origin shows there. That is what the seed expects of wall flows, but it is weak support.

**Pipe-like defect collapse.** U(1.2 d99) - U at y/d99 = 0.3, 0.5, 0.8 is:
- 1000: 4.86, 3.00, 0.88
- 4060: 5.78, 3.60, 1.13
- 6500: 5.85, 3.67, 1.18

The two higher Re agree within 2 to 4%. The lowest is 17 to 25% below, so the plate does not share one outer shape down to Re_tau = 359.

## 2. Regularities not used before

**(a) Along-flow energy is half the total.** uu/(vv+ww):

| y/d99 | 0.3 | 0.4 | 0.6 | 0.8 | 0.9 | 1.0 |
|---|---|---|---|---|---|---|
| 1000 | 0.97 | 0.94 | 0.96 | 0.99 | 0.88 | 0.69 |
| 4060 | 1.02 | 1.00 | 0.97 | 0.99 | 0.95 | 0.77 |
| 6500 | 1.07 | 1.03 | 0.98 | 0.99 | 0.93 | 0.79 |

So uu/q2 is 0.49 to 0.52 from 0.3 to 0.8 in all three.

**(b) How the other half splits depends on position only.** ww/vv:

| y/d99 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1.0 |
|---|---|---|---|---|---|---|---|
| 1000 | 1.46 | 1.43 | 1.37 | 1.25 | 1.08 | 0.88 | 0.68 |
| 4060 | 1.37 | 1.35 | 1.32 | 1.25 | 1.14 | 0.97 | 0.77 |
| 6500 | 1.36 | 1.37 | 1.35 | 1.26 | 1.14 | 0.98 | 0.79 |

This ratio falls by nearly half between 0.4 and 1.0, while -uv/q2 and uu/q2 hardly move over 0.4 to 0.8.

**Sharpened core for seed 2.** The lean is set by how the energy divides between the along-flow direction and the whole cross-flow plane, which is close to half and half. It is indifferent to how the cross-flow half divides between wall-normal and sideways, and that division is instead fixed by the distance to the edge. (In uniform shear, uu/q2 runs from 0.46 to 0.67 at moderate shear and reaches 0.83 at very high shear, so half and half belongs to the plate's outer layer and is not universal.)

**(c) Energy without stress beyond the edge.** At y/d99 = 1.2, -uv/q2 is .054, .059 and .056, less than half the value inside. vv is then the largest component, at 0.45 to 0.49 of q2.

**Sharpened core for seed 3.** There is a second kind of passenger. At the outer edge it is mainly wall-normal motion that carries almost no momentum: a push without an exchange. So a passenger cannot be recognised by which velocity component it lives in, only by whether its ups and downs arrive matched with a surplus or deficit of along-flow speed.

**(d) Energy and stress fall in straight lines, for seed 1.** The drop in q2 per 0.1 of d99, from 0.5 to 0.9:
- 6500: .90, .94, .93, .86
- 4060: .87, .94, .91, .82
- 1000: .78, .82, .81, .69

A straight line through these reaches zero near y/d99 = 1.0.

**Sharpened core for seed 1.** In the outer layer the stride stays fixed and the energy drains linearly towards the edge. The mean shear is then what follows from the two, S = q/stride, so the mean profile is the output of an energy supply that runs out at the edge.

## 3. What one would have to see inside the flow

- **Seed 1.** The size over which the velocity stays correlated, measured together with the local random speed and shear, should equal speed over shear until it meets the room available. After a sudden change of shear, the size should follow with a lag, not jump.
- **Seed 2.** Follow fluid parcels and record the match between their along-flow and cross-flow velocities. A parcel carried across a place where the mean gradient changes sign should keep its old lean for about two shear times, and be seen pushing momentum against the local gradient there.
- **Seed 3.** Split the velocity signal at one point by eddy size, and see which sizes carry along-flow energy and which carry the matched up-and-down product. Passengers would show as sizes with much energy and almost no net momentum flux, growing in weight with Reynolds number near the wall.
- **Seed 4.** Some measure of organisation, such as how regularly structures repeat or how long a fluctuation stays predictable, should differ between the disk wake and the noise-started wake far downstream. It should fade much more slowly than the deficit and go together with the spreading rate.
