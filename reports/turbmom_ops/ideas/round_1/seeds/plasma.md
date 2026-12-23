SEEDER REPORT  source=magnetised plasma

## How the reading was done
I read the HTML text of the papers below through a page-reading tool that returns extracts, not line by line. PDF versions came back unreadable. The tool did not return the last quarter of one paper ([2004.03739](https://ar5iv.labs.arxiv.org/html/2004.03739)). For two sources I saw only search summaries; they are marked "summary only". The transfers to ordinary fluids are my own and are not claims of these papers.

## What this field measures or carries that a fluid modeller would not
- **A population of eddies with an address in position and wavenumber.** Each packet is followed as a particle ("drifton") moving through the mean flow. The *curvature* of the mean flow enters its equation of motion, not only the shear ([Zhu & Dodin review](https://ar5iv.labs.arxiv.org/html/2101.04160)).
- **Excess and deficit counted separately.** Blobs (excess) and voids (deficit) are born in pairs and travel in opposite directions. The field measures the skewness, the flux of fluctuation intensity, and the "production ratio": how much of the local turbulence arrived from elsewhere compared with what was made on the spot ([Long, Choi & Diamond](https://arxiv.org/html/2510.21170v2)).
- **Flux where the gradient is zero.** The momentum flux is split into a part from the gradient, a part from the velocity itself (Coriolis pinch), and a "residual stress" that needs neither. A symmetry decides whether the last part may exist ([rotation reversals review](https://ar5iv.labs.arxiv.org/html/1701.08095)).
- **Memory.** A flux that answers its cause late can pile up into jams ([Diamond et al.](https://arxiv.org/html/2510.14280v1)).
- **Steps.** The width, lifetime and leakiness of flow layers are measured as objects ([KSTAR staircase study](https://arxiv.org/html/2207.06610v5)).
- **Two boundaries.** In a reduced staircase model, end steps attach to the boundaries and last much longer than inner ones. Unequal turbulence levels at the two ends give a single step attached to one wall ([Malkov & Diamond](https://ar5iv.labs.arxiv.org/html/1811.12887)).

---

## Seed 1. Eddies are passengers who pay when they get off
*Kind: a kinetic picture, with a carried tag and trajectories.*

**Core.** An eddy packet takes a fixed amount of wave-like momentum from the mean flow where it is born, carries it unchanged, and hands it back only where it is broken up. The mean flow feels nothing along the way. The stress at a point is the net traffic of tags through that point, so it depends on where the passengers boarded and where they get off, not on the local shear.

**Everyday picture.** A tram line where the fare is paid at the exit. Standing at a middle stop, you can't tell the takings from the speed of the tram there. You need to know who is on board and where they will get off.

**What is carried along.** Position, the wavenumber along the flow (kept for life), the wavenumber across it (turned steadily by the shear), and the momentum tag. In the plasma version there are three kinds of path:
- *trapped*: the packet circles around a velocity maximum;
- *passing*: it crosses the layer;
- *runaway*: it is sheared into ever finer strips until it dies.

What is given up is a stress that is a function of local quantities.

**How it speaks to the puzzles.**
- *4 (zero stress, still mixing):* at a velocity extremum the shear can't tear packets, so they collect there. The place is full of eddies whose tags cancel in the sum. Zero stress and zero shear are different conditions, so they needn't coincide.
- *8 (fast shear):* a packet needs time to be turned and broken. Until then it still carries its old tag.
- *1 (log law):* if boarding and exit distances both scale with distance from the wall, the traffic has no length of its own.
- *7 (jets and wakes):* where packets get off is set by turning, not viscosity. A round jet and a plane jet give packets different room to leave.
- *6 (slow flows):* viscosity makes passengers get off early, before the shear has done its work.
- *Moving observer:* a steady shift of speed changes every packet's frequency equally and leaves the paths as they were.

**Where the analogy breaks.** Plasma packets are true waves, nearly two-dimensional, with a frequency set by a background gradient. Wall eddies have no such restoring force and often live about one turnover, so "packet" is a loose word for them. The number of packets isn't exactly conserved even in the plasma: the improved theory exchanges enstrophy with the mean flow through the variation of its curvature. In purely two-dimensional motion a uniform spin drops out, so puzzle 2 needs the third dimension, which this picture lacks.

**Papers read.** [Zhu & Dodin, wave-kinetic review](https://ar5iv.labs.arxiv.org/html/2101.04160); [Zhu, Zhou & Dodin, tertiary modes](https://ar5iv.labs.arxiv.org/html/1910.05227); [the same authors, scalar model](https://ar5iv.labs.arxiv.org/html/2004.03739). Summary only: [Diamond et al. 2008, momentum theorems](https://fapp.ucsd.edu/2008_Diamond_MomentumTheoremsPPCF.pdf). From memory: the general idea that waves change the mean flow only where they are made or destroyed.

---

## Seed 2. Every lump leaves a hole, and the two walk apart
*Kind: two populations and a symmetry rule. No gradient is needed.*

**Core.** Mixing events make pairs: a lump with too much momentum and a hole with too little. They leave in opposite directions, and *both* carry momentum the same way, because a deficit moving up the gradient equals an excess moving down it. The stress is the sum of two streams with separate birthplaces, ranges and lifetimes, and it vanishes where the streams from the two sides balance.

**Everyday picture.** A crowded cinema row. One person moving left and one empty seat moving right are the same transfer. In a long row, though, the seats and the people can travel different distances before they stop.

**What is carried along.** Two intensities instead of one, plus the imbalance between them (the skewness). The guiding rule is joint reflection: swap lump for hole *and* left for right, and the law must look the same. Anything that breaks the mirror allows a flux with no local gradient. Candidates are a nearby wall, wall curvature, spin, or turbulence that is stronger on one side. What is given up is the idea that the turbulence at a point was made at that point.

**How it speaks to the puzzles.**
- *4:* this is the direct case. At the zero-stress point lumps from one wall meet lumps from the other. Both streams are strong and mix heat or dye, while their momentum cancels.
- *5 (thin cylinder in a pipe):* lumps leaving the cylinder spread into growing room, while holes arriving at it converge. The two streams become unequal by geometry alone.
- *3 and 2:* a lump on a curved path, or in a spinning channel, is flung differently from a hole. One side helps the pair to separate, and the other pulls it back together before it has transferred anything.
- *6 (gas flows):* lumps and holes from layers of different density carry different mass at equal volume.
- *7:* at a free edge, lumps go out into calm fluid and holes come in. The spreading rate is their exchange at the edge.
- *Turning observer:* the rule is stated in differences between a lump and its surroundings, so a steady speed drops out. A turning frame adds a real sideways push that depends on the sign of the difference.

**Where the analogy breaks.** Plasma blobs are driven sideways by charge separation in a curved magnetic field, which gives them a motor of their own. A fluid lump has no such motor and moves because of pressure and the eddy that threw it. What pairs conserve in the plasma is density; momentum in a fluid is also exchanged through pressure while the lump travels. In the lowest-order plasma theory the residual stress comes only from up-down asymmetry of the magnetic surfaces, which has no direct fluid counterpart.

**Papers read.** [Long, Choi & Diamond, inhomogeneous mixing](https://arxiv.org/html/2510.21170v2); [Diamond et al., flux jamming](https://arxiv.org/html/2510.14280v1) (joint reflection rule); [rotation reversals review](https://ar5iv.labs.arxiv.org/html/1701.08095) (residual stress). From memory: lumps and holes resemble the ejections and sweeps of wall flows.

---

## Seed 3. The smooth profile is a staircase seen from far away
*Kind: a self-made pattern. The object carried is a step, not an eddy.*

**Core.** At any instant the mean flow is not smooth. It is a set of well-mixed treads separated by thin, leaky risers where the shear is concentrated. Momentum crosses a tread almost freely and is held up at each riser, so the resistance to momentum transfer is a count of risers. The smooth profile is the average over steps that wander, merge and re-form.

**Everyday picture.** Motorway traffic. Drivers react late, so an even stream breaks into jams and open stretches. The average speed over the whole road depends on how many jams there are, not on the behaviour at one spot.

**What is carried along.** The spacing of the steps, the leakiness of the risers, and the delay between a disturbance and the flux that answers it. The plasma papers give two routes to steps. In one, the flux *falls* when the disturbance grows. In the other, the flux only answers late, and no falling branch is needed. What is given up is a smooth mean profile as the basic object, and with it the local gradient as something meaningful.

**How it speaks to the puzzles.**
- *1:* near a wall steps can be only as wide as their distance from it. If each tread is a fixed multiple of the one below and each riser costs the same jump in speed, the average is a logarithm. The constant is then a jump per step and a ratio of widths.
- *6:* a small or slow flow has room for only a few steps. The common law then arrives one step at a time, so gradually.
- *8:* the delay is part of the picture. A sudden change first piles up at the risers.
- *2 and 3:* spin or curvature changes how leaky risers are. On the calm side they seal, and once all are sealed the side stops being turbulent. On the stirred side they fail and treads merge into very wide ones, which would look like large slow rolls.
- *4:* the zero-stress place lies inside a tread. It is well mixed and carries no net flux.
- *5:* on a thin cylinder each riser is a ring, and its area grows with radius, so equal steps no longer cost equal jumps.
- *Moving observer:* jumps and widths are the same for everyone. In a turning frame the total rotation, flow plus frame, must decide the leakiness.

**Where the analogy breaks.** Plasma steps are held up by a wave elasticity that resists mixing across the risers. A plain shear flow has no such elasticity unless spin, curvature or density supplies it. Plasma steps can last long compared with an eddy, while thin shear layers in wall turbulence move and break up quickly. In the reduced staircase model the steps merge over time and don't settle into a fixed geometric series; the constant ratio is my addition.

**Papers read.** [Malkov & Diamond, staircase and mergers](https://ar5iv.labs.arxiv.org/html/1811.12887); [Diamond et al., flux jamming](https://arxiv.org/html/2510.14280v1); [KSTAR avalanches and staircase](https://arxiv.org/html/2207.06610v5), where a heat bump took about 4 ms to leave the view with a staircase and about 1.8 ms without. Summary only: [Dif-Pradalier et al. on non-local flux](https://fapp.ucsd.edu/Dif_PRE10.pdf). From memory: near-uniform momentum zones separated by thin shear layers are reported in wall turbulence.

---

## Seed 4. The eddies feed a middleman, and the middleman eats them
*Kind: an ecology with a threshold. A third party stands between mean flow and eddies.*

**Core.** Eddies don't only drain the mean flow. Sheared eddies lean, and leaning eddies push momentum *back* into organised motion: bands or rolls that are neither mean flow nor eddy. This middleman tears up the eddies that feed it, and only its own slow friction limits it. The net stress is the ordinary down-gradient mixing minus what the lean returns, and the turbulence level is set by how fast the middleman dies.

**Everyday picture.** Grass, rabbits and foxes. More rain on the grass doesn't give more rabbits, it gives more foxes. To learn the number of rabbits you ask how long foxes live.

**What is carried along.** The strength of the middleman, with its own slow memory, and the average lean of the eddies. The lean builds up over an eddy's life and saturates when the shear is fast. What is given up is the idea that a stronger drive must mean stronger eddies. There can be a range where the flow is unstable on paper and still nearly quiet, because the middleman takes everything.

**How it speaks to the puzzles.**
- *2:* the calm side is where the middleman wins. Past a certain spin it eats the last eddies, and turbulence ends at a threshold without a switch in the rule.
- *3:* the large slow rolls *are* the middleman, made visible. On the concave side it is fed strongly, and it carries momentum itself.
- *8:* in the plasma scaling theory, when shear is slow compared with the eddies the momentum flux grows with shear; when shear is fast it stops growing. The lean is then complete and more shear adds nothing.
- *6:* viscosity acts first on the middleman, not on the eddies. Small flows have weak middlemen, and the common law appears only as they become long-lived.
- *4:* the two parts of the flux can cancel at a place where the shear isn't zero, and both remain active there.
- *Survival by moving:* in strongly sheared plasma, patches of turbulence live on only by travelling. They steepen the drive ahead and leave calm behind, and any fixed place falls quiet again. This gives a picture of the last turbulent patches on a calm side.
- *Turning observer:* the lean is measured against the total rotation, so frame spin and flow curvature enter through the same door.

**Where the analogy breaks.** In plasma the middleman can't tap the driving gradient itself, which makes it a pure predator. Rolls in a fluid do carry momentum across the shear and so draw on the mean flow directly: they are predator and competitor at once. Plasma eddies are driven by a temperature or density gradient, and shear is mainly their enemy. In a plain shear flow, shear is also their only food. The near-zero momentum diffusivity was found in particular tokamak conditions, not as a general property.

**Papers read.** [McMillan & Dominski, low momentum diffusivity](https://www.cambridge.org/core/product/2C30B861227C12810482C8FE5A6AF58B/core-reader) (lean and antidiffusive flux); [suppression of turbulence by sheared flows](https://ar5iv.labs.arxiv.org/html/2405.00854) (flux against shear, mirror symmetry); [McMillan, Pringle & Teaca, advecting structures](https://ar5iv.labs.arxiv.org/html/1802.08519) (travelling patches); [Zhu, Zhou & Dodin](https://ar5iv.labs.arxiv.org/html/1910.05227) (quiet range above the linear threshold). From memory: the fox-and-rabbit form, in which the turbulence level is set by the friction on the flow bands.

---

## How the four differ
| Seed | What carries the momentum | What is given up |
|---|---|---|
| 1 | A tag held by a travelling packet, paid at the exit | Stress as a function of local quantities |
| 2 | Two opposite streams, lumps and holes | Turbulence made where it is found |
| 3 | Steps and leaky risers | The smooth mean profile |
| 4 | Eddies minus what they return to a middleman | Stronger drive means stronger eddies |

## Not covered
- None of the papers treats an ordinary wall flow, jet or wake. Every link to the eight facts is my transfer.
- Puzzle 6 (density change in fast gas flows) is touched only by Seed 2. Puzzle 7 is touched only by Seeds 1 and 2.


---

SEEDER REPORT  source=magnetised plasma  ADDENDUM

Same reading method as before (extracts returned by a page-reading tool). Everything in part 1 is my own reasoning. No published result on spinning or curved channels was used for it.

## Corrections to the first report
- **Seed 4, puzzle 8.** "When shear is fast the momentum flux stops growing" is the prediction of one scaling theory. Other simulations show a peak, a dip and then a rise (part 2). In plasma that rise comes from a second drive, the shear of the flow *along* the magnetic field.
- **Seed 4, puzzles 2 and 3.** I said the middleman wins on the calm side and is also the strong rolls on the stirred side. One creature can't do both in the same way. Part 1 takes this up.
- **Two sources stay "summary only".** I tried again to read Diamond et al. 2008 (momentum theorems) and Dif-Pradalier et al. 2010 (non-local flux). Their PDFs came back undecoded and I found no readable copy. I read three other papers for numbers instead: Barnes et al., Highcock et al., and a 2026 paper on friction and step size.

---

## 1. What would have to hold in an ordinary fluid

### Seed 1. The passenger's tag
- **Sharpened core.** The tag is *absolute* momentum: the packet's own streamwise momentum plus the part it owes to the turning of the frame at its position. On a curved path the tag is angular momentum. A packet that moves sideways keeps this total and pays the difference where it breaks up.
- **How the third dimension enters.** The packet must be able to move across the flow as a long streamwise strand, sliding past its neighbours. Flat, two-dimensional eddies can't do that, which is why uniform spin is invisible to them. For a strand, spin matters at once: it arrives with a mismatch to its new surroundings, and the turning pushes it back or further on. Pushed back, it oscillates like a true wave and pays little. Pushed on, it runs away and pays a lot.
- **What would have to hold.**
  1. Packets are long in the stream direction compared with their width, so that pressure along the stream changes the tag only slowly.
  2. A packet crosses a good part of its range before it breaks up.
  3. Break-up is governed by accumulated turning by the shear, with viscosity acting only at the end.
  4. Near a wall, range is proportional to birth distance.
- **Where it strains.** Pressure is the leak in the tag. If pressure exchanges momentum as fast as the packet travels, the tag means nothing.

### Seed 2. What throws a lump
- **The thrower.** The motor is the mean shear, working through pressure. Neighbouring eddies squeeze slow fluid between them and it squirts outward. Because volume is conserved, other fluid must come in to replace it. So the pair is born from conservation of *volume*, where the plasma pair is born from conservation of density.
- **Sharpened core.** The two partners need not look alike. The outgoing one can be narrow and quick, the returning one broad and slow. They match in volume, not in range or lifetime, and that difference produces flux without a local gradient.
- **What would have to hold.**
  1. The throw is short and the coasting long, so that the lump remembers its birthplace.
  2. A lump loses its difference from the surroundings over a distance proportional to its own size.
  3. Size at birth is set by the distance to the wall, or by the width of the free layer.
  4. In a spinning or curved flow, the sideways push on the momentum difference acts during coasting as well as at the throw.
- **Where it strains.** With no motor of its own a lump may coast only about its own size. The picture then has a short memory, and the two streams at a zero-stress place must come from nearby.

### Seed 3. What makes treads grow with distance
- **The mechanism.** Each tread is stirred by eddies as wide as the tread. They nibble at the risers on both sides and also keep them sharp. If the stress is the same at every height, the stirring speed is the same in every tread, so each riser must have about the same jump in speed to pass that stress on. Wide treads turn over slowly, narrow ones quickly.
- **Sharpened core.** The staircase is always being rebuilt. Narrow steps are made at the wall, drift outward and merge. A step can be only as old as its distance from the wall allows, so width grows with age and age with distance. The logarithm is a steady stream of merging steps, not a standing pattern.
- **What would have to hold.**
  1. Merging takes a fixed number of tread turnovers at every height.
  2. The jump per riser doesn't add up in a merger. The excess must be spent on turbulence, otherwise outer risers would carry ever larger jumps.
  3. Stirring sharpens a riser faster than its own instability rolls it up, or a rolled-up riser is replaced at once.
  4. Spin or curvature changes the leakiness of a riser by supplying the elasticity a plain shear flow lacks.
- **Where it strains.** Condition 2 is the weak link in the reasoning: simple merging adds the jumps.

### Seed 4. A middleman that also draws on the mean flow
- **Sharpened core.** In a fluid the middleman eats by starvation as well as by tearing. A roll carries momentum across the layer, flattens the mean profile, and so removes the shear the eddies live on. It has two incomes: what leaning eddies return to it, and what it takes from the mean flow directly.
- **Resolving the calm and stirred sides.** Total rotation, flow plus frame, would decide the *form* of the returned momentum. Where turning pushes displaced fluid on, it goes into rolls, which carry momentum and stir. Where turning pushes it back, it goes into flat bands or waves, which carry little momentum and only shear the eddies. That is one middleman with two forms and one variable between them, so no switch is needed.
- **What would have to hold.**
  1. The middleman lives clearly longer than the eddies; otherwise it is just another eddy.
  2. The return from leaning eddies is a real share of its income, not a trickle beside what it takes directly.
  3. Its losses are set by wall friction or by its own break-up, in proportion to its size.
  4. In a plain flat-wall flow, with no spin or curvature, a weak middleman is still present, so that the rule stays the same rule.
- **Where it strains.** If the direct income dominates, the rolls are only large eddies and the ecology disappears.

---

## 2. Numbers the field has

**Status:** M = measured in a device, S = simulated, T = theory.

| Quantity | Value | Status and source |
|---|---|---|
| Production ratio (turbulence arriving compared with made locally) | "much larger than 1" outside the plasma edge, near the density limit (J-TEXT). No figure in the abstract | M, [2511.15024](https://arxiv.org/abs/2511.15024), abstract only |
| Share of that spreading carried by blobs | about 81%, high-density case | M, same abstract |
| Dividing line used | ratio 1 or more: fed mainly from elsewhere | definition, [2510.21170](https://arxiv.org/html/2510.21170v2) |
| Blob lifetime | 8.1 and 11 microseconds (two J-TEXT discharges) | M, same review, Table 1 |
| Blob speed | 70 and 630 m/s | M, same table |
| Blob radial length | 0.6 and 6.6 mm | M, same table |
| Step (tread) width | about 10 gyroradii (HL-2A, TJ-II); under 10 (DIII-D); 10-50 (KSTAR); about 50 (W7-X); 10-100 (Tore Supra) | M, same review, Table 3 |
| Step width, simulated | most often about 40 gyroradii (GYSELA) | S, same table |
| Step width in KSTAR, in cm | 2-33 cm, in a plasma of 50 cm minor radius | M, [2207.06610](https://arxiv.org/html/2207.06610v5) |
| Step lifetime in KSTAR | 0.1-1.0 ms, long tail | M, review, Table 3 |
| Speed of heat avalanches | 60.5 ± 24.5 m/s | M, KSTAR paper |
| Response delay of the flux | **no value found.** The jamming paper treats it as a parameter, of the order of the turbulent decorrelation time | T, [2510.14280](https://arxiv.org/html/2510.14280v1) |
| Rise of oscillating flow after a void burst | about 1 ms (MAST). A related delay, not the flux delay | M, review |
| Shear where the *heat* flux changes regime | seen at about 100, against an estimated eddy rate of about 70, in the paper's units | S, [2405.00854](https://ar5iv.labs.arxiv.org/html/2405.00854) |
| Shear where the *momentum* flux levels off | theory: once shear exceeds the rate of the largest eddies. No measured value found | T, same paper |
| Shear at the heat-flux minimum | about 0.25 for one gradient, about 1 for a steeper one (units: thermal speed over major radius) | S, [Barnes et al.](https://ar5iv.labs.arxiv.org/html/1007.3390) |
| Momentum flux against shear | rises, peaks, drops, rises again; no shear value given for the peak | S, [Highcock et al.](https://ar5iv.labs.arxiv.org/html/1008.2305) |
| Ratio of momentum to heat mixing | 1.0-1.8 in one set; close to 1 above shear 0.4 in another | S, Highcock; Barnes |
| The same ratio where eddies lean strongly | 0.71 without the returned momentum, 0.22 with it | S, [McMillan & Dominski](https://www.cambridge.org/core/product/2C30B861227C12810482C8FE5A6AF58B/core-reader) |
| Kick needed to start turbulence | amplitude about 0.13 at shear 0.5, about 0.7 at shear 1.0 (model units) | S, [1708.03565](https://ar5iv.labs.arxiv.org/html/1708.03565) |
| Friction and step size | steps get narrower as friction on the bands rises, roughly with its logarithm; above a critical friction there are no bands | T and S (reduced model), [2602.19527](https://arxiv.org/html/2602.19527v1) |

**Cautions**
- The KSTAR widths don't agree between sources. The KSTAR paper gives a sound gyroradius of about 1.6 mm, so 2-33 cm is about 12-205 gyroradii (my arithmetic), against 10-50 in the review.
- The J-TEXT table shows blob length rising elevenfold, while the extract of the review's text says 1.1 times. I quote the table and couldn't resolve the difference.
- In that table, speed times lifetime is about 0.6 and 6.9 mm (my arithmetic), nearly the listed length. Either blobs travel about one length in a lifetime, or the length was worked out that way. I didn't find the definition.
- The review also lists about 3, 40 and 50-200 ms for other devices. These are record lengths, not lifetimes.

**What the numbers say to the seeds**
- *Seed 2:* outside the plasma edge most turbulence is imported, and mostly by lumps.
- *Seed 3:* step width varies widely between devices and within one device. A single sharp step size is not what the field sees.
- *Seed 4:* the momentum returned by leaning eddies can remove most of the net momentum mixing in particular conditions, while in other simulations the ratio stays near 1.

---

## 3. What you would have to see to say "this is happening"

**Seed 1.** Follow marked strands of fluid from birth to break-up and record their absolute momentum. It should stay nearly constant along the ride and change sharply at the end. The force on the mean flow should appear at the break-up places and be absent in between, even where many strands pass. With spin, absolute momentum should be the quantity that stays constant, while ordinary momentum drifts along the way.

**Seed 2.** Sort the fluid at one point into excess and deficit and measure the momentum flux of each separately, with the direction it came from. At the zero-stress place both streams should be strong and opposite, not both weak. Traced back, they should come from different sides, and the turbulent energy arriving there should exceed what is made there. The imbalance between lumps and holes should change sign near the place where the streams balance.

**Seed 3.** Take instantaneous profiles and measure them relative to the risers, not to the wall. Speed should be nearly flat between risers and jump across them, with about the same jump at every height and spacing that grows with distance. Followed in time, risers should drift outward and merge, with a waiting time that grows with distance. After a sudden change in the driving, the stress should pile up at the risers first.

**Seed 4.** Split the motion into mean flow, long-lived rolls or bands, and short-lived eddies, and measure the energy passing between each pair. There should be a steady flow of energy from eddies *to* the long-lived part, together with a systematic lean of the eddies. When the long-lived part strengthens, the eddies should weaken after a delay, and then the reverse. Damping only the long-lived part should make the eddies stronger, and on the calm side it should bring turbulence back.
