SEEDER REPORT  source=polymers, liquid crystals, active matter (a fluid that carries a direction as part of its state)

## How the reading was done
I read six open-access papers in their web versions, through a page-reading tool that extracts and summarises. I did not read them line by line. For [B], [D], [E] and [F] the tool covered only about the first 100,000 characters, so later sections are unread. What I say about the papers is paraphrase. Steps marked "memory" or "own reasoning" are not from the papers.

- [A] Turzi, Tumbling in nematic polymers and liquid crystals: https://arxiv.org/abs/1903.05604
- [B] Dolata & Olmsted, A thermodynamically consistent constitutive equation describing polymer disentanglement under flow: https://arxiv.org/abs/2203.06533
- [C] Boundaries control active channel flows: https://arxiv.org/abs/2205.08636
- [D] Han et al., on fluids of self-spinning particles (shear and odd viscosity): https://arxiv.org/abs/2002.07679
- [E] Lerouge & Olmsted, review of non-local effects in shear banding of polymeric flows: https://www.frontiersin.org/articles/10.3389/fphy.2019.00246/full
- [F] Understanding viscoelastic flow instabilities: Oldroyd-B and beyond: https://arxiv.org/abs/2202.08305

I also read Vorticity, Defects and Correlations in Active Turbulence [G]: https://arxiv.org/abs/1402.0715 (seven papers in all).

## What this field carries that a fluid modeller would not
- **An axis with its own equation of motion.** It can settle at a fixed angle in shear or turn over for ever [A].
- **Two separate ways to forget.** The material can rebuild its network, or its natural axis can swing round. The ratio of the two decides between settling and tumbling [A].
- **A count of mutual constraints (entanglements).** It is separate from stretch and orientation. Flow destroys the constraints, and they rebuild on their own clock [B].
- **Stress with no velocity gradient.** Active stress depends on the direction field, not on the shear [C]. Self-spinning particles give an antisymmetric stress at zero gradient [D].
- **A wall condition on the direction, not only on the velocity.** An anchoring strength sets an extrapolation length. Changing it changes which flow appears between the same two walls [C]. The review [E] says the usual no-flux condition on structure has no specific justification.
- **Defects.** These are places where the direction can't be defined. They are made and destroyed in pairs, and their spacing sets the decay length of the vorticity [G].

---

## Seed 1. The eddy's push either locks or tumbles
**Kind:** a change of state in the motion of a direction.

**Core.** Each eddy carries a push, an arrow in the plane of the shear, and it moves mean momentum only while the arrow keeps a steady tilt. Shear, turning of the frame and bending of the path all rotate the arrow. Where they let it settle, the eddies pull together. Where they make it go round and round, the contributions cancel and the side goes calm, although the eddies are still there at first.

**Everyday picture.** Weathervanes in a wind. In one wind they all point the same way and together can push something. In another they spin, and their average push is nothing.

**What is carried along.** The arrow's angle and how well neighbouring arrows agree, separate from the energy. There are two clocks, one for the eddy being rebuilt and one for its axis swinging back. What is given up is the idea that strong eddies always mean strong transport.

**How it speaks to the puzzles.**
- **2 (spin).** Own reasoning, from memory of the displaced-parcel argument: take only shear and Coriolis force on a velocity arrow and leave out pressure. The arrow then locks and grows on one side of the channel and turns periodically on the other. The non-spinning wall layer sits exactly on the border. So small spin would matter strongly, with opposite signs on the two sides and no switch.
- **3 (curved wall).** Following a bent path turns the arrow in the same way, so spin and curvature are one effect.
- **8 (fast shear).** The arrow needs a finite turning angle to lock, so stress lags the shear.
- **4 (zero stress).** Arrows of both tilts arrive from the two sides. Their mean push cancels, but they still stir.
- **Moving or turning viewpoint.** The arrow must be a velocity, not a line of dye. A dye line turns with the fluid and doesn't feel the Coriolis force. The rule must therefore use the turning relative to a non-rotating frame.

**Where the analogy breaks.** A molecule's axis has no head or tail and almost no inertia, while an eddy's push is inertia. A molecule keeps its length, while an eddy's arrow grows and decays. Pressure passes push between directions, including the third one, and a single nematic axis has no counterpart to that. In [A] the shape and the two clocks are material properties; here the flow would have to make them.

**Papers read.** [A]. The locking and turning result for spin is memory and own reasoning, and is close to the known displaced-parcel stability criterion for rotating shear.

---

## Seed 2. Eddies hold each other: momentum goes through the links
**Kind:** a counted, perishable population.

**Core.** Vortex threads hook around one another, and momentum crosses the flow through the hooks, not through the threads themselves. The mean shear pulls threads tight, which loads the hooks and also slips them loose. The faster the shear, the shorter a hook lives, so the stress a given set of hooks can carry hardly depends on the shear rate.

**Everyday picture.** A bowl of long noodles pulled sideways. The drag comes from the crossings. Pull hard and the noodles line up and slide out. Leave them and they tangle again.

**What is carried along.** The number of hooks per unit mass, plus the stretch and direction of the threads. In [B] the entanglement number recovers on the fast chain-stretch time while direction relaxes on the slower escape time, so a fluid can be fully re-tangled and still lopsided. What is given up is a single turbulence time.

**How it speaks to the puzzles.**
- **1 (log law).** If hooks die at a rate set by the shear itself, no outside clock enters. The remaining length is the mesh between hooks. If the wall limits the mesh to a fixed share of the distance to it, constant stress gives a shear that falls as one over distance. The fixed share is an assumption, not something I derived.
- **6 (small and fast flows).** A small flow has only a few hooks per thread, and with so few the law is reached gradually. Counting per unit mass says what happens when density changes: hooks travel with the gas, while the mesh swells.
- **7 (jets and wakes).** Hooks made near the nozzle or body are carried downstream, so a wake can remember its body. In a round jet, threads that run around the axis must lengthen as the jet widens. In a plane jet they need not. That is a geometric reason for different spreading that does not involve viscosity.
- **8 (fast shear).** Before the hooks slip, the tangle answers like a spring: stress follows total strain, not strain rate.
- **3 (curved wall).** Stretched threads along a bent path give a sideways force. In polymers this hoop stress drives instability and rolls [F].
- **4 (zero stress).** Hooks are still present where their net pull is zero, so exchange goes on.

**Where the analogy breaks.** Polymer chains are permanent and can't pass through each other; vortex threads are born, die and reconnect through viscosity. Chain tension pulls along the stream, whereas the averaged streamwise velocity fluctuations act like extra pressure, so the hoop force has the opposite sign unless the tension is assigned to vortex lines. Chains rest at a tangled equilibrium. Turbulence has no such resting state, and without driving the tangle fades.

**Papers read.** [B], [F]. The application to jets, walls and gas is own reasoning.

---

## Seed 3. Eddies are small wheels that carry their own spin
**Kind:** a second conserved-type quantity (angular momentum) next to momentum.

**Core.** Eddies hold spin of their own, and it need not match the local turning of the mean flow. When it doesn't match, eddies and mean flow exert a torque on each other, and that torque appears as a shear stress. The stress therefore follows the mismatch in spin, not the slope of the mean speed, and spin can wander from places where it is made to places where there is no shear.

**Everyday picture.** A tray of ball bearings between two boards. Slide one board and the balls turn. Stop it and the balls still turn for a while, dragging the boards. A ball that rolls to a quiet corner takes its turning with it.

**What is carried along.** Mean eddy spin, with a source (shear), a loss (break-up), a spread from neighbour to neighbour, and a handover torque to the mean flow. In [D] colliding spinners turn part of their own spin into orbital motion, which gives an antisymmetric stress with no velocity gradient. What is given up is the rule that zero slope means zero flux.

**How it speaks to the puzzles.**
- **4 (zero stress).** The two walls make spin of opposite sign and different strength. Spin from the stronger side crosses the point of zero slope, so the places of zero slope and zero stress separate, and eddies of both signs mix there.
- **2 and 3 (spin, curved wall).** The spin that counts is measured against a non-rotating frame, so a turning channel supplies a background that adds to the wheels on one side and opposes them on the other.
- **8 (fast shear).** Wheels take time to spin up, so the torque lags.
- **1 (log law).** Near a wall, wheels fit between the wall and their own height. If each passes a fixed share of its spin upward, no length but the distance to the wall is left. This share is an assumption.
- **5 (thin cylinder).** Few wheels fit around a thin rod at once, and those that touch it stick out far beyond its curvature. The spin it hands out is spread over a growing circumference.
- **7 (jets and wakes).** The two edges of a plane jet send opposite spin to the middle, where it cancels. In a round jet the spin forms closed rings, which cancel differently.

**Where the analogy breaks.** The spinners in [D] are driven by an outside torque; eddies get their spin only from the flow. The averaged product of velocity fluctuations at a point is exactly symmetric, so an antisymmetric stress can only appear after averaging over a region the size of an eddy, or as a separate bookkeeping of the same momentum. In strictly two-dimensional constant-density flow, steady rotation of the frame can be absorbed into the pressure, so the effect of channel spin must come through three-dimensional tilting of the wheels. [D] doesn't treat spin as a spreading field; that part is from memory of micropolar fluid theory, which has been applied to turbulence before.

**Papers read.** [D]. Spin spreading and micropolar theory are from memory.

---

## Seed 4. The walls comb the flow, and the turbulence lives in the parting lines
**Kind:** geometry and topology of a whole field, not a local balance.

**Core.** Every solid surface combs the eddies near it into a preferred direction, and this combing reaches into the fluid through neighbour-to-neighbour alignment. Where combings from different surfaces, or from a surface and the shear, can't be reconciled, the pattern tears and leaves defects. Momentum crosses mainly at the defects, so transport is set by how much misfit the geometry forces on the pattern.

**Everyday picture.** Hair on a head. You can comb most of it flat, but the shape of the head forces a crown somewhere. Combing harder moves the crown and doesn't remove it.

**What is carried along.** A direction field with stiffness, a density of defects, and an anchoring strength at each surface. In [G] distorted bands become unstable and tear into defect pairs, creation and destruction balance, and the defect spacing sets how far the vorticity is correlated. What is given up is "distance to the nearest wall": each point feels all surfaces at once.

**How it speaks to the puzzles.**
- **5 (thin cylinder).** A thin rod has little surface to comb with, so its influence fades quickly and the outer pipe rules almost up to it. Rod size enters through the shape of the field, with no special case.
- **1 (log law).** From memory: in a flat plane, the energy of a defect in a direction field grows with the logarithm of distance, because each ring around it holds the same share. If the mean speed collects equal misfit from each doubling of the distance to the wall, a logarithm follows from geometry.
- **3 (curved wall).** A bent wall splays or bends the combed pattern. In [C], strong anchoring between two walls gives a regular row of counter-rotating vortices, and weak anchoring gives a through-flow. Large slow rolls would be the pattern's own way of storing the misfit.
- **2 (spin).** Rotation tilts the preferred direction against the combing on one side and with it on the other. The side with no misfit makes no defects and falls calm.
- **4 (zero stress).** Two walls that comb in opposite senses must have a parting line between them. Defects gather there, so mixing is present where the net stress is zero.
- **6 (small flows).** When the gap is only a few combing lengths wide, both walls hold the pattern and defects have little room. The common law then appears gradually as the gap grows. In [E], small channels likewise depart from the wide-gap plateau.
- **7 (jets and wakes).** Free flows have no comb. The only misfit is between the moving core and the still surroundings, and its shape differs between a sheet and a round column.

**Where the analogy breaks.** Liquid-crystal stiffness is a material property from molecular forces; eddies have no such energy, and any stiffness would have to come from pressure or from vortex lines acting at a distance. The defects in [G] belong to thin, nearly inertialess two-dimensional layers with energy fed in at small scales, while a turbulent shear flow is fed by the mean motion at large scales. In three dimensions defects are lines and can shrink away. Rotation has no built-in effect on a direction field with no inertia, so puzzle 2 needs the Coriolis force added by hand.

**Papers read.** [C], [E], [G]. The logarithmic defect energy is from memory; its link to the mean speed is own speculation.

---

## How the four differ
| Seed | What carries the momentum | What is new in the state |
|---|---|---|
| 1 | A steady tilt of the eddies' push | Angle and agreement of an arrow, locked or tumbling |
| 2 | Hooks between threads | A count of links with its own rebuilding time |
| 3 | Torque between eddy spin and mean turning | Spin that can wander |
| 4 | Defects forced by geometry | A direction field that feels all surfaces at once |

## Not checked
- I didn't look for earlier turbulence work built on any of these pictures, apart from the overlaps named from memory in Seeds 1 and 3.
- None of the steps marked own reasoning has been worked out in equations here.
