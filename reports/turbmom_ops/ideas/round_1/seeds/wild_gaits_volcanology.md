SEEDER REPORT  source=animal gaits + volcanology (both used in every seed)

## How the papers were read

I read the papers through a page-reading tool that answers questions about each page. I did not check equations or figures line by line. Numbers below are as that tool returned them. Everything said about turbulence is my own translation or from memory; none of these papers says it.

**Animal gaits**
- [G1] Lee et al. 2011, a collisional perspective on quadrupedal gait dynamics (dogs, goats): https://pmc.ncbi.nlm.nih.gov/articles/PMC3163420
- [G2] Usherwood 2019, impulse model of gaits and pitch avoidance: https://pmc.ncbi.nlm.nih.gov/articles/PMC6916616
- [G3] Owaki & Ishiguro 2017, a robot whose gaits emerge from local load sensing: https://pmc.ncbi.nlm.nih.gov/articles/PMC5428244
- [G4] Tan & Wilson 2011, grip and limb-force limits in turning horses: https://pmc.ncbi.nlm.nih.gov/articles/PMC3107634
- [G5] Thermodynamics of animal locomotion (preprint): https://ar5iv.labs.arxiv.org/html/2004.02661

**Volcanology**
- [V1] Modelling eruptions of Karymsky volcano (preprint): https://ar5iv.labs.arxiv.org/html/physics/0106069. The tool's prose and its numbers disagreed on which stress threshold is higher. I use the numbers: slip starts at 10^5 Pa, sticking returns at 3x10^4 Pa.
- [V2] Thermal feedback in magma flow through a conduit (preprint): https://ar5iv.labs.arxiv.org/html/physics/0302099
- [V3] Cooper 2019, what crystals record about storage (first two thirds of the text only): https://pmc.ncbi.nlm.nih.gov/articles/PMC6335477
- [V4] Daffos et al. 2024, bubble connectivity in sheared, crystal-bearing melts: https://comptes-rendus.academie-sciences.fr/geoscience/articles/10.5802/crgeos.214
- [V5] Iverson 2008, stick-slip plug at Mount St. Helens (**abstract page only**; the chapter was refused): https://www.usgs.gov/publications/dynamics-seismogenic-volcanic-extrusion-resisted-a-solid-surface-plug-mount-st-helens
- [V6] Dingwell et al. 2016, strain recorded in tube pumice (**abstract page only**): https://se.copernicus.org/articles/7/1383/2016/

I could not open the crystal-mush review, the magma-fragmentation review or the work on whole-body angular momentum. No seed rests on them.

**What these fields keep account of that a fluid modeller might not**
- Gait people track the phase of each foot, the angle between force and velocity, where a push lands relative to the centre of mass, and how many units are recruited.
- Volcano people track how long something was stored compared with how long it was mobile, how much a parcel stiffened on its way up, whether pathways connect, and the difference between the stress that starts slip and the stress that ends it.

---

## Seed 1. Clocks that wait while they are loaded

**Core.** Each eddy is a leg with its own clock. The clock runs freely while the eddy is unloaded and is held back while it bears momentum, so an eddy stays "in stance" until its load has gone elsewhere. No eddy knows about the others, but pressure passes the load round. The pattern of who bears load when is the gait, and the mean stress is load per stance times cadence. Between stances the shear winds up a store, and an eddy lets go at a higher load than the one at which it takes hold again.

**Everyday picture.** Several people carry a sofa downstairs. Nobody gives orders. Each moves a foot only when the weight comes off it, and a rhythm appears.

**What is carried along.** A phase, the load now borne, and which of the two states (holding or slipping) the eddy is in. What is given up is the idea that stress follows the present mean gradient.

**How the two fields join.** In [G3] each leg's phase is slowed only by the force on its own foot. Walk, trot and gallop appear as one drive rate is raised, with a range where two gaits are both stable. In [V1] and [V5] a compressible store is fed steadily, the resisting boundary holds and then slips, and it re-sticks at a lower stress. The volcano supplies what loads the leg; the gait supplies how many such legs coordinate.

**How it speaks to the puzzles.**
- *1:* Under a uniform load, every size of eddy waits equally long measured in its own strides. If stride length is set by distance from the wall, each doubling of distance adds the same speed.
- *2, 3:* Turning adds to or subtracts from the load on a crossing eddy. On one side stances shorten and cadence rises. On the other the clocks stay held, and with enough turning they never release. The large slow rolls are a gait in which many legs move in phase.
- *4:* At zero mean stress, legs still step, with left and right loads cancelling.
- *7:* A plane jet has two edges that can alternate. A round jet has a ring of edges that can step in sequence. The same clocks fall into different gaits, so the spreading differs.
- *8:* Under very fast shear, load arrives faster than any clock turns. All legs are caught in stance and the fluid answers like a spring.

**Where the analogy breaks.** Legs are fixed in number and permanent; eddies are born, merge and die. A leg stands on solid ground, while most eddies stand on other eddies. The magma store is compressible; in a constant-density fluid the store has to be accumulated shear or distortion.

**What one would have to see.** Follow single momentum-carrying structures in time: their progress through their life cycle should slow while they carry much stress and speed up after they shed it. Neighbours should show preferred phase differences, and these should change to another preferred set as rotation or curvature rises. The stress at release should be systematically higher than the stress at which carrying resumes.

**Papers read:** G3, V1, V5 (abstract).

---

## Seed 2. The crossing that stiffens on the way, and the push that only steers

**Core.** A parcel crossing the flow leaks its momentum difference through its sides and becomes harder to move as it does so. A quick crossing arrives nearly intact; a slow one seizes up on the way. The same driving can therefore sustain a fast crossing or a slow one. A second account decides which: a push along the parcel's motion changes its energy, while a push at right angles only steers it. Turning of the flow is a steering push, so it can take away the crossing without taking away the energy.

**Everyday picture.** Carrying hot wax across a cold room: run and you can pour it at the far side, stroll and it sets in the ladle. Now put the room on a turntable. You are not slowed, but you keep ending up beside where you were heading.

**What is carried along.** The fraction of the original momentum difference still aboard, and the angle between the force on the parcel and its velocity relative to the surrounding mean flow. What is given up is a single-valued link between driving and flux.

**How the two fields join.** In [V2] heat loss through the wall raises viscosity. Above a critical sensitivity (about 3 in that model) one pressure allows three flow rates, the middle one unstable, with jumps between slow and fast that occur at different pressures going up and coming down. In [G1] the mechanical cost of travel is almost exactly the stride-averaged angle by which force and velocity fail to be perpendicular. Walking cancels much of that collision; trotting hardly any. [G4] adds that a bend demands extra force without extra forward speed.

**How it speaks to the puzzles.**
- *2, 3:* On the calm side the steering push turns crossing motion into along-stream motion, the crossing takes longer, more leaks away, and the flow drops to the slow branch. That is loss of turbulence from one continuous relation, with no switch. On the other side steering helps the crossing.
- *1:* Leakage per crossing depends on the parcel's size against its path. If both grow with wall distance, the same fraction survives at every height.
- *6:* In small or slow flows leakage by viscosity is a large share of every crossing, and this share fades only gradually. In fast gas flows the parcel's mass, and so what it holds and how fast it leaks, changes along the path.
- *4:* What arrives reflects where the parcel started, so exchange goes on where the local gradient vanishes.
- *Moving or turning viewpoint:* the angle must be formed with velocity relative to the mean flow and with the total turning, frame included.

**Where the analogy breaks.** Magma stiffens because its material changes. An ordinary fluid parcel does not become more viscous; it loses coherence, and "stiffening" stands for that. The conduit wall is solid and continuous, a parcel's sides are not. In [G1] the angle is measured for a whole body against the ground, and the simple link to cost holds only for small angles (below about 0.3 rad).

**What one would have to see.** Tag fluid leaving a layer and record crossing time and momentum still held on arrival. There should be two groups, quick and nearly intact versus slow and nearly spent, with few in between. As rotation rises on the calm side, the force on crossing fluid should become more nearly perpendicular to its motion before the fluctuation energy falls. Spinning up and spinning down should lose and regain turbulence at different spin rates.

**Papers read:** V2, G1, G4.

---

## Seed 3. The cold-stored herd

**Core.** At any place most of the eddying fluid is in storage: present, energetic perhaps, but locked and carrying no net momentum. A small part is mobile and does all the carrying. When more momentum must be moved, the flow does not make each carrier work much harder; it wakes more of them. Each carrier has its own cheapest working pace, which is the same whatever the size of the herd.

**Everyday picture.** A taxi rank. Most cabs are parked. A busy evening brings out more cabs; it does not make each cab drive five times as fast. Each cab also has an odometer and a registration date, and the two say very different things.

**What is carried along.** The number (or mass) of mobile carriers, separately from the stored stock; two ages, time since birth and time spent mobile; and where each carrier was last loaded. What is given up is the idea that fluctuation energy measures carrying ability.

**How the two fields join.** In [V3] crystals are 10^4 to 10^5 years old, yet diffusion clocks show that they were hot for far less time: under 1% of the time above 750 C in some cases. Mobilisation is fast, and one sample mixes crystals of different origins. In [G5] muscle is a set of identical units in parallel. Changing gait mostly changes how many are active (about 2.6 times the walking number for trot, 5 times for gallop), and the minimum cost of transport does not depend on that number.

**How it speaks to the puzzles.**
- *7:* If the best working pace belongs to the carrier and not to the herd, spreading rates do not depend on viscosity. They differ between jet and wake shapes because the ratio of stored to mobile fluid differs, as does how long fluid has been in storage since the nozzle or body.
- *8:* Waking takes time. Under sudden strong shear the stock is there but the mobile number lags, so stress falls behind energy.
- *4:* At zero stress there are carriers from both sides, with different origins. Their loads cancel, their number does not, and mixing follows the number.
- *2, 3:* Rotation or curvature shifts the threshold for waking. The calm side can hold a large stock with almost no mobile members, then lose the stock as well. Slow rolls are a mass awakening.
- *6:* In small flows the herd is too small for the mobile share to settle. In gases the herd is counted by mass, not volume.
- *1:* At each height the waking rate follows from the space available there, and the pace per carrier is fixed.

**Where the analogy breaks.** Crystals keep their identity for ages; eddies do not, so an eddy's birth date is blurred. A muscle unit is recruited by a nerve signal, and turbulence has no recruiter: waking has to come from the local flow. The [G5] fit rests on one horse. Stored crystals are nearly inert, while stored eddies still decay.

**What one would have to see.** Most of the momentum flux should come from a small share of the volume, and when the flux changes that share should change much more than the flux within each active region. Fluid tracked over long times should show long quiet life and brief carrying episodes. After a sudden change in shear, the active share should lag while the fluctuation energy responds at once.

**Papers read:** V3, G5.

---

## Seed 4. The long body with two feet

**Core.** A large eddy is one body touching the flow at two distant places. A push at one end moves the whole body and also tips it, so the far end can be driven the same way, the opposite way, or not at all, depending on how the eddy's mass is spread along its length. Momentum therefore passes from one end to the other without anything happening in the middle. How much enters at an end is limited either by the grip there or by the strength of the body, whichever is less. Whether the ends are joined at all depends on small debris that shear has lined up into a path.

**Everyday picture.** Striking a door-length plank floating on water. Hit it near one end and the other end swings back towards you; hit it at a certain point and the far end stays still. Stand on a narrow log and your push is limited by the foothold, not by your legs.

**What is carried along.** Length and orientation of the eddy, the spread of its mass (one shape number), the state of its two footholds, and how well its interior is connected. What is given up is stress as a local quantity: it belongs to a pair of places.

**How the two fields join.** In [G2] a dimensionless pitch inertia decides whether a push at the hip lifts or lowers the shoulder. At the value one the two ends do not feel each other, and gaits are ways of avoiding wasteful tipping. In [G4] tight bends are limited by grip and wide ones by limb force, with the change near 30 m radius for horses. In [V4] sheared magma develops connected bubble channels, and connection rises with the crystals present, not simply with the amount of gas: isolated at 0-10% crystals, mostly connected at 30-50% (that paper's own figures vary). [V6] reports that bubbles keep a record of simple shear, so the path has a direction and a memory.

**How it speaks to the puzzles.**
- *4:* The place of zero stress is just a point along the body, between two feet pulling differently. Fluid there is moved by both ends. The point of zero stress and the point of zero gradient need not coincide.
- *5:* A thin cylinder is a narrow foothold. An eddy much wider than the cylinder is grip-limited there and strength-limited at the outer pipe. The ratio of eddy length to surface radius enters by itself, with no special case.
- *2, 3:* Turning acts on the whole body as a tipping moment. On one side it lays the body down, on the other it stands it up. A row of upright bodies with matching tilt is a roll.
- *1:* Near a flat wall, one foot is on the wall and the body can be any length up to the distance considered. If lengths are spread evenly by ratio, each doubling contributes equally.
- *7:* In a jet or wake neither foot has solid ground, and both stand in slower fluid. In a plane jet one body can reach both edges; in a round jet bodies must share a curved edge, so grip per body differs.
- *6:* In small flows the lined-up debris is sparse, bodies are poorly connected, and the far end hears less.

**Where the analogy breaks.** A horse's back is nearly rigid; an eddy bends, stretches and tears, so its mass spread is an average over shapes. Hoof grip is dry friction with a threshold, and fluid at a wall has none. Magma's crystals are real solids that force bubbles together; in a turbulent flow the smaller eddies must play that part.

**What one would have to see.** Velocity signals at two distant points in one large structure should respond to an event at one end within a time much shorter than local mixing would need, and the sign of the far response should change with the structure's shape. Around a thin cylinder, the momentum taken up per large structure should level off as the structures grow wider than the cylinder. Where small-scale activity inside a large structure is weak, its two ends should be less correlated.

**Papers read:** G2, G4, V4, V6 (abstract).

---

## How the four differ in kind

| Seed | What is new in the account | What is given up |
|---|---|---|
| 1 | Phase and holding/slipping state | Stress tied to the present gradient |
| 2 | Momentum left aboard; force-velocity angle | One driving, one flux |
| 3 | Number of mobile carriers; two ages; origin | Energy as the measure of carrying |
| 4 | Two ends, mass spread, connection | Stress as a local quantity |

**Not checked:** whether any of these pictures already exists in the turbulence literature. I did not search for that.


---

SEEDER REPORT  source=animal gaits + volcanology  **ADDENDUM (second pass)**

As before, papers were read through a page-reading tool, not line by line. Unless a paper is cited, statements about fluids are from memory or are my own reasoning.

## A. Corrections and confirmations

**New papers**
- [G6] Aoi et al. 2013, hysteresis in a robot's walk-trot transition, compared with dogs (first 100,000 of 122,000 characters): https://pmc.ncbi.nlm.nih.gov/articles/PMC3627097
- [V7] Nonlinear Processes in Geophysics 2015, the Iverson plug model with added noise: https://npg.copernicus.org/articles/22/197/2015/
- [V8] Dobson et al. 2020, bubbles and crystals imaged while magma is sheared (first 100,000 of 158,000 characters): https://www.frontiersin.org/articles/10.3389/feart.2020.00287/full
- Fluids, read only to answer question 1:
  - [F1] Manneville, review of the transition to turbulence near walls (first 100,000 of 159,000 characters): https://ar5iv.arxiv.org/html/1403.6374
  - [F2] Brethouwer, channel flow in spanwise rotation (first 100,000 of 128,000 characters): https://ar5iv.labs.arxiv.org/html/1612.00254
  - [F3] Deshpande et al., active and inactive motions: https://arxiv.org/html/2406.15733v2

**The two slip thresholds (V1).** The contradiction is in the paper itself, as quoted by the tool.
- One sentence says the slip threshold is below the stick threshold.
- Everything else quoted says the opposite. Slip starts when stress exceeds the slip value, sticking returns when it drops below the stick value, and the listed values are 10^5 and 3x10^4 Pa.
- My reading stands: release happens at the higher stress. The odd sentence looks like a slip of the pen, but I cannot prove that.

**The Mount St. Helens plug (V5).** I still have only the abstract, but V7 sets out the model.
- It corrects my first report. This model has no pair of thresholds. It has one friction law that weakens as slip gets faster, plus a store of pressure and conduit volume.
- Two thresholds are therefore an assumption of the Karymsky model, not a general finding about volcanoes.
- V7 also finds that weak noise in the friction shortens and shrinks the cycles.

**Tube pumice (V6).** Still abstract only. Three attempts at a fuller text or a substitute on the same topic failed. V8 replaces it for the point I needed, and narrows it:
- Bubbles joined while the melt was sheared. None joined when it was left at rest for the same time.
- Earlier shearing changed the later bubble population, but the ring-like structures were short-lived.
- So the memory is partial and needs continued shear. "Bubbles keep a record" was too strong.

**Two stable gaits (G3).** Confirmed and better documented by G6. Trot turned to walk near 4 cm/s and walk to trot near 5 cm/s, with an unstable state between. Walking became stable only because each leg's clock is reset when its foot lands.

## B. What would have to hold in a fluid

### Seed 1. Clocks that wait while loaded

**The clock** is the eddy's tilt. Mean shear turns every eddy over, from leaning against the flow to leaning with it, and that turn is its stride.

**What holds it back.** A crossing eddy exchanges fast and slow fluid, and so flattens the velocity difference around itself. That difference is what turns it. Carrying a load therefore slows its own clock, and no signal from elsewhere is needed.

**What passes the load round.** Two things do:
- *Pressure.* It acts at once at constant density, and at finite speed in a fast gas.
- *The total.* At a given height the total stress is set by the driving force, as body weight is for an animal. When one eddy lets go, the mean flow there speeds up unevenly, the shear steepens, and other clocks turn faster. Flattening in one place also steepens the shear next door.

**What has to be true**
- The flattening is strong enough, and lasts long enough, to be felt within one turn.
- Release feeds itself: a faster crossing must meet less opposition. This replaces the two thresholds.
- Birth acts as the reset. A new eddy starts at a definite tilt, as a landing foot restarts its clock.

**Open point.** A jet has no fixed weight to share. What is fixed there is the total momentum along the jet, so load is shared across the whole width and not height by height.

**Sharpened core.** An eddy slows its own clock by wiping out the shear that turns it, and hands the load on by steepening the shear around it.

### Seed 2. The crossing that stiffens

**What sets the leak against the crossing.** There are two kinds of leak, and they behave differently.
- *Leak by the parcel's own motion* (pressure drag, stirring at its sides). It goes faster when the parcel goes faster. The loss per distance is then fixed, and a slow parcel arrives with the same fraction as a quick one. This leak alone gives **no slow branch**.
- *Leak on an outside clock* (viscosity, the turning-over by mean shear, the turning of the flow). Here a slow parcel loses more. Only this kind can feed back and give two branches.

**Does the slow branch exist?**
- *For a whole flow near a wall, yes.* F1 describes laminar and turbulent states at the same Reynolds number, with strong hysteresis and an unstable state between. In plane Couette flow, coexistence as turbulent-laminar bands spans roughly Re 325 to 415. The slow branch is the laminar state.
- *For single parcels inside developed turbulence, not shown* by anything I read.
- *On the calm side of a spinning channel,* F2 finds laminar and turbulent patches side by side, more turbulent at higher Reynolds number. That is a mixture of the two states, not one clean jump. F2 does not discuss hysteresis, so the different spin-up and spin-down rates in my first report remain a prediction.
- *In jets and wakes,* the laminar state is itself unstable at all but low speeds, so the slow branch is no resting place. With only the first kind of leak left, spreading does not depend on viscosity.

**The steering part.** The Coriolis force does no work; it only moves energy between directions. F2 fits this in part. Rotation weakens the wall-normal motion most. At high rotation the turbulent shear stress on the calm side is negligible while weak large-scale fluctuations remain.

**Sharpened core.** Two branches appear only where an outside clock competes with the crossing. Where the parcel's own motion sets the leak, there is one branch, blind to viscosity.

### Seed 3. The cold-stored herd

**What storage is.** An eddy is stored at a place if its motion there does not cross the flow. F3 describes this split. Active motions carry all the wall-normal motion and shear stress at a height. Inactive ones, from taller eddies, add energy there but no stress.

This corrects my picture. Sleep is not a property of the eddy alone. The same tall eddy can be awake higher up and asleep near the wall.

**What wakes a carrier.** The recruiter is the shortfall. If too few carry, the driving force is not balanced, the shear steepens, and stored eddies are turned into a crossing position. A second route is contagion: a passing carrier disturbs its sleeping neighbours.

**What puts it back to sleep**
- It has flattened the difference it lived on.
- Shear has turned it past the useful angle.
- Steering by rotation has turned its crossing into sliding.
- A wall blocks its crossing.

**What has to be true**
- Waking is quicker than the decay of the stock.
- Contagion or arrivals from elsewhere matter. If local shear were the only waker, everyone would sleep where the gradient is zero, and puzzle 4 would go unanswered.
- The pace per carrier is set by its size and the stress it lives in, not by how many others are awake.

**Sharpened core.** The flow recruits by falling short: missing stress steepens the shear, which wakes carriers, and carriers wake each other.

### Seed 4. The long body with two feet

**What gives an eddy a mass spread.** At constant density it is shape alone, plus the surrounding fluid that pressure forces to move with it. My own arithmetic with the G2 measure (four times the pitch inertia, divided by mass times the squared distance between the feet):

| Shape | Value | Far end's response |
|---|---|---|
| Even column, feet at its ends | 1/3 | Opposite way |
| All mass at the two feet | 1 | None |
| Mass reaching beyond the feet | above 1 | Same way |

So the sign of the far response follows from shape. Fluid dragged along outside the feet raises the value. In a gas, the dense end counts for more.

**What gives a foothold**
- *At a wall:* the wall blocks motion into it at once, through pressure. Along the wall, grip comes only from viscosity in the thin layer beneath and from the small eddies there. Grip is the stress that layer can hand over, times the surface the eddy covers. On a thin cylinder that surface cannot exceed the circumference.
- *In open fluid:* the foothold is the inertia of the slower fluid the foot sinks into.

**What has to be true**
- The eddy lasts longer than a pressure push takes to turn it. Otherwise it is torn, not tipped.
- Its parts stay joined. By V8 this needs continuing shear, so a body carried into a quiet region gradually comes apart.
- Grip and strength act one after the other, like two resistances in a row. Fluid grip has no slipping threshold, so the hard "whichever is less" of my first report becomes a smooth blend, with no switch.

**Sharpened core.** The shape of a large eddy decides whether its far end follows, stays still or kicks back, and grip and strength limit the push in series.

## C. What needs both fields

| Seed | Survives with gaits alone | Survives with volcanoes alone | Needs both |
|---|---|---|---|
| 1 | Clocks slowed by load, coordination through the body, and hysteresis between gaits (G6 shows it without any store) | One site that loads, releases and reloads | A steady supply loading many self-timed carriers, so that release in one place sets the timing elsewhere |
| 2 | Steering against braking: the calm and stirred sides (2, 3) | Leak against crossing time: two branches, gradual approach (6), viscosity-blind spreading (7) | Loss of turbulence by rotation: steering lengthens the crossing, and the longer crossing tips it onto the slow branch |
| 3 | A variable number of carriers at a fixed pace | Stored against mobile, two ages, mixed origins | Stress that lags energy under sudden shear (8): it needs a stock to draw on and a count that takes time to change |
| 4 | The lever, the two feet and the grip limit: puzzles 2, 3, 4 and 5 | Connection built by shear and helped by small solids | How well the far end hears the near one, and how that fades in small flows (6) or without shear |

- Seed 4 leans most on one field. Most of it is gait mechanics; the volcano part supplies only the joining of the body.
- Seed 2 divides most evenly. Each half answers different puzzles, and the vanishing of turbulence under spin needs both.
- In Seed 1 the volcano is not needed for hysteresis, contrary to what my first report implied. It is needed for the steady loading and the sudden release.

## D. Still not checked

- Whether these pictures already exist in turbulence research. I did not search for that systematically. Two neighbours turned up: the active/inactive split in F3 is close to the storage idea in Seed 3, and the tilting of eddies by shear (Seed 1) is, from memory, a long-studied process.
- The full texts of V5 and V6, and the unread final parts of V3, G6, V8, F1 and F2.
