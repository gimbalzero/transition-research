SEEDER REPORT  source=invented from nothing

Nothing was read or searched. Where I lean on remembered mathematics or facts I say so. Vermund drew each picture first.

---

## Seed 1. Rings: count closed loops of traded places

```
   y ^     ___
     |   /     \   one ring: every parcel moves into
     |  |   x-->|  the next one's place, no gap, no pile-up
     |   \_____/
     +----------------> x      two rings touch at X: splice
          (  )(  )  ->  (        )  ->  (   )(    )
```
**Core.** The thing that moves in a turbulent flow is not a lump but a closed ring of parcels handing places to one another. Rings touch only where they cross, and there they splice or cut.

**Everyday picture.** People changing seats in a full theatre. Nobody can move alone, so every move is a circle of moves.

**Counted.** Take v = u minus the mean velocity, at one instant. v has no divergence, so it can be written as a bundle of closed, or very long, field lines, each with a thin tube of flux q. A ring is one such line. Record its length L, its tilt, and its oriented area. The population is n(L, shape, place). The momentum carried across the flow is the volume average of v_x v_y summed over ring segments, so it comes from tilted rings. A ring feels the mean shear by being carried and tilted by it, exactly, as a material loop.

**Why meetings are simple.** A full ring already keeps volume, so the distant action of pressure that only keeps volume is built into the object. A meeting is local: two arcs exchange ends. One ring becomes two, or two become one. If any bit of length can meet any other, the chance of a splice goes as L1 L2 and the chance of a cut as the length inside one ring. The balance of the two then has no free number: the count of rings with length in dL goes as dL/L (split-merge mathematics of permutation cycles, from memory).

**Puzzles.** *Log:* dL/L means every doubling of ring size holds the same length of ring. A point at height y has room for as many doublings as the logarithm of y. *Spiky or not:* v_x at a point is the sum of the few long rings stretched along the stream; v_y and v_z come from short arcs that are there only now and then. *Spin:* a ring has an oriented area, and frame rotation favours one tilt of it on one wall and the opposite tilt on the other. *Jets:* rings around a round jet can close around the axis; in a plane jet they cannot close around anything.

**Carried that usual models don't carry.** Connectedness: what happens at one end of a ring is the same object as the other end.

**Where the picture breaks.** Field lines at one instant are not material. The pressure that bends rings, beyond keeping volume, is not a touch. The split into loops is not unique, and taking field lines is a choice.

---

## Seed 2. Turnabouts: count along size, not in space

```
  ball radius r grows  ->  . o O ( )  (   )
  arrow w = change of ball-average velocity:  ->  ->  ^  <-  <-  v
                                              \__ one turnabout __/
```
**Core.** At a point, the flow is a stack of independent pushes ordered by size. What should be counted is how many times the push changes its mind as you widen your view.

**Everyday picture.** Zooming out on a coastline and counting how often the direction you would call "where it is heading" swings round.

**Counted.** Let u_r(x) be the velocity averaged over a ball of radius r about x, and s = ln r. Let w(s) = du_r/ds. The turn count T(x) is the angle swept by the direction of w on the unit sphere as r runs from 0 to the distance to the nearest wall. Uniform motion and solid rotation both drop out of w. At the smallest r, w points steadily along the Laplacian of u and sweeps no angle, so the viscous end switches itself off with no cutoff. Momentum is carried by T and by the size of the push at each turn: u_r changes by the sum of w ds.

**Why meetings are simple.** There are none in space. Turns are events strung along one line, s. The claim is that well-separated turns are independent of one another, like clicks, with a rate per unit s that depends only on what the point can see: size of push, mean stretch, spin, all from the equations.

**Puzzles.** *Log:* away from viscosity and with one stress passing through, the rate of turns per unit s is the same at every r, so T grows like ln y, and the mean speed is the running total of the biased steps. *Spiky or not:* v_x adds up one bounded kick from every turn, which gives thinner tails than a bell. v_y and v_z get kicks only from sizes near the top that fit under the wall, and whether such a kick is there is a matter of chance, which gives fatter tails. *Spin:* a turn has a handedness about the spin axis; same-handed and opposite-handed turns differ. *Jets:* the largest r at which w still turns is set by the shape of the moving region, not put in.

**Carried that usual models don't carry.** A count of reversals in size at each point. No eddy, no length scale.

**Where the picture breaks.** The clicks are in size, not in time, and one still has to say how the click rate is moved from place to place. Ball averages of neighbouring size overlap, so independence can only be approximate.

---

## Seed 3. Chords: a gas of fronts on straight lines

```
 wall ////////////////////
        \      |      /
          \    |    /        many chords through point P,
             \ |  /          each ends on wall or still fluid
        ------- P -----
             /   \
 on one chord:  --->|<---      two fronts meet and become one
```
**Core.** Pressure is the average of what happens along all straight lines through a point. So do the bookkeeping line by line: each line holds a one-dimensional gas of squeeze fronts, and space is rebuilt by averaging over directions.

**Everyday picture.** A body scanner: many flat shadows, each simple, add up to the solid thing.

**Counted.** On each line with direction e through the flow, take a(z) = e . u(x0 + z e). A front is a place where da/dz has a negative local minimum. Its label is the drop in a, the jump of the two sideways components across it, and its speed. Count n(e, z, drop, sideways jumps). Differences only, so a moving observer counts the same. The stress is rebuilt from the direction average of the drops and jumps.

**Why meetings are simple.** On a line, only neighbours meet, two at a time, and they either merge, adding their drops, or are pulled apart by the stretch along e. The part of pressure that acts at a distance is what turns gas on one direction into gas on another, and that exchange is fixed geometry (the lines-through-a-point form of the inverse Laplacian), with no constant to choose.

**Puzzles.** *Log:* seen from height y above a flat wall, lines in random directions reach the wall at distances whose spread contains y and no other length. *Spiky or not:* fronts lie mostly across the squeezing direction, so how sharp each velocity component looks depends on which chords are long. *Spin:* it rotates the line direction e, so fronts on one side are carried into the squeezing directions and on the other side out of them. *Jets:* the spread of chord lengths across a slab and across a cylinder differ as pure geometry, so the two jets differ with no switch.

**Carried that usual models don't carry.** Direction of the line, and both ends of it. The wall enters as the end of a chord, not as a distance.

**Where the picture breaks.** A real swirl tube crossing a line shows as two sideways jumps and no drop, so fronts alone miss it. Gases on neighbouring lines are not independent.

---

## Seed 4. Crossed pairs: count what is out of order

```
  height        sorted          shuffled
    y3            C                A  \
    y2            B                B   | pairs (A,C) etc. are "crossed"
    y1            A                C  /
  a swap of two neighbours changes the crossed count by exactly one
```
**Core.** Turbulence is a stack that keeps being shuffled against the order its mean flow has. Momentum crosses a level only through pairs that are in the wrong order, and each swap of neighbours is one unit event.

**Everyday picture.** A hand of cards: how shuffled it is equals the number of pairs out of order, and every neighbour swap changes that number by one.

**Counted.** Give each parcel the label m = u_x minus 2 Omega y, in a frame spinning at Omega about the span axis; in general it is the velocity along the stream as a non-spinning observer would keep it. Take two points separated by d. They are crossed if m2 minus m1 has the opposite sign to the difference of their mean m. C(y, d) is the fraction of crossed pairs, and J(y, d) is the mean size of the mismatch. Both use differences only. The momentum flux at a level is the net rate at which crossed pairs are made across it, times J.

**Why meetings are simple.** The only event is two touching parcels changing order. Everything distant is just the sum of neighbour swaps.

**Puzzles.** *Spin:* the label m contains the spin. On one wall the spin makes each swap push the pair further out of order; on the other it pushes them back. Where the mean m is flat, no order exists locally, yet far pairs can still be crossed, so flux passes with no local gradient. *Log:* the claim is that near a wall the crossed fraction is the same for every separation d in units of y, which leaves 1/y as the only slope available to the mean. *Spiky or not:* a parcel's m is what it kept after a chain of swaps limited by the wall; the two sideways velocities are the swapping itself, which comes in bursts. *Jets:* the circle of fluid at radius r grows with r, so in a round jet the pairs available to cross change with radius in a way they do not in a plane jet.

**Carried that usual models don't carry.** A record of disorder for every separation, not an intensity at a point.

**Where the picture breaks.** Cards keep their faces. Pressure changes a parcel's m while it moves, so swaps repaint the cards, and in three dimensions "neighbour" and "order" refer only to the one direction across the mean flow.

---

Papers read: none, as the brief required. The split-merge result in seed 1, the loop decomposition of divergence-free fields, and the line-average form of the inverse Laplacian in seed 3 are from memory and unchecked. No files were created.
