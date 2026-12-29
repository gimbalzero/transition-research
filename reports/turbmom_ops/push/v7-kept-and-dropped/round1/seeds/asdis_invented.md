SEEDER REPORT  source=invented from nothing (Asdis)

Nothing was read. Where a seed leans on known mathematics, that is from memory.

## 1. The meeting that drifts apart (picture)
**Core.** A group of three is a meeting of three local wave packets at one spot. Each is carried by the flow smoothed at its own size, so they slide off one another, and the group forgets because its members are no longer in the same room.
**Compute.** For packet i with position X_i, wavevector k_i and size l_i ~ 1/|k_i|: dX_i/dt = V(l_i, X_i), and dk_i/dt = -(grad V)^T k_i, where V(l, x) is the flow averaged over a ball of size l. The group's hold is the overlap of the three envelopes times the phase agreement left by the leftover k1+k2+k3. Their exchange is weighted by the hold.
**Everyday picture.** Three friends walking through a crowd. The crowd moving as one changes nothing; its jostling separates them.
**Carried / given up.** Carried: the separations and the leftover wavevector. Given up: any separately supplied forgetting rate.
**Puzzles.** 3, 4 (uniform carriage cancels exactly), 5; 7 (no packet exceeds its distance to the wall).
**Where it breaks.** Eddies are not tidy packets; ball shape and envelope shape are choices the analogy doesn't fix.
**Followed / left out.** A sample of meetings; all other motion survives only as V.

## 2. Ancestry (quantity)
**Core.** Sort motion by how many handovers separate it from the mean shear, not by size. The claim: only young motion holds a definite momentum-carrying direction; old motion mainly scrambles.
**Compute.** u = u(1) + u(2) + ... Whatever the mean shear creates, from any generation, enters u(1). The product of generations a and b enters generation max(a,b)+1, with its share of pressure. Viscosity and linear carriage keep the label. Carriage by the ball average at the child's size moves a label without ageing it. The momentum flux splits exactly into a table Q(a,b) = <u_x(a) u_y(b)>.
**Everyday picture.** A rumour: first-hand accounts point somewhere; tenth-hand ones are noise.
**Carried.** The number of handovers since contact with the drive.
**Puzzles.** 2 (threes are the step that ages), 5 (each size holds several ages), 6 (steady age distribution), 7 (near the wall, motion can only descend from the shear).
**Where it breaks.** Unlike people, generations can cancel one another, so a generation's square is not a share of the energy.
**Followed / left out.** The first few rows of Q; the older remainder is one lumped stirrer, whose law is open.

## 3. The order-of-deeds record (mathematics)
**Core.** A parcel remembers not how much it was deformed but in what order. Deformation exactly retraced leaves no mark.
**Compute.** Along the path of a ball of size l, let A(t) be its velocity gradient. Keep S1 = integral of A, S2 = double integral of A(t1)A(t2) with t1 < t2, and so on, ordered. Level by level, dS(n)/dt = S(n-1) A. Linear deformation of anything inside the ball is a series in these. With rapidly fluctuating gradients, the average record obeys dE/dt = E (mean A + K/2), where K is the integrated two-time product of the fluctuations. Forgetting then appears as decay in E, with no window put in. K must come from the same records at smaller and similar sizes, which closes the loop.
**Everyday picture.** Turning a cube: forward then left differs from left then forward; forward then back is nothing.
**Carried.** Ordered integrals, which distinguish histories with the same total strain.
**Puzzles.** 1 (a ladder of memory in place of the full past), 4 (gradients ignore carriage), 7 (A at the wall is nearly pure shear).
**Where it breaks.** Pressure is nonlocal, so one parcel's record is not the whole story. Stopping at a finite level is an approximation the equations don't supply. Iterated integrals are old mathematics (from memory); this use is what is offered.
**Followed / left out.** A few tensors per size; the gradient history itself is dropped.

## 4. The self-recorded crowd (procedure)
**Core.** What is left out is not described at all: the followed few are disturbed by recordings of one another, resized. Turbulence is then whatever crowd can be its own background.
**Carry out.**
1. Follow M groups in each size octave, at each distance from the wall.
2. Give each group, as its disturbers, records drawn at random from other followed groups.
3. Rescale each record by the exact inviscid symmetry u(x,t) -> (b/c) u(x/b, t/c). b is set by the size wanted, and c by the momentum and energy budgets there.
4. Run the exact interaction with these borrowed disturbers. Viscosity acts directly.
5. Replace old records with the new ones and repeat until the statistics stop changing. Then raise M.
**Everyday picture.** A choir with no conductor, each singer tuning against tapes of the others, until tapes and singing agree.
**Carried.** Whole time records, so the disturbers keep their own memory and no decay law is assumed.
**Puzzles.** 1, 3, 5, 6 (a steady state is a self-reproducing set), 7 (no records, no stirring: still fluid is a solution; turbulence is a second one).
**Where it breaks.** Borrowed tapes never respond to the singer who hears them; real partners do. Orientations and places of borrowed records need a rule, and near walls rescaling is only approximate.
**Followed / left out.** M groups per bin; all their mutual phase ties with their disturbers.
