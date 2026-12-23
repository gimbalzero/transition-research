SEEDER REPORT  source=invented method

Nothing was read or searched. There are no links. Anything said to resemble earlier work is from memory and unchecked. The four seeds are a way to derive (1), to read measurements (2), to compute (3) and to let the missing ingredient show itself (4).

---

## Seed 1. The round-trip test: ask whether any "best-choice" principle exists, before guessing which one

**Core.** Suppose the turbulent stress is what comes out of the eddies minimizing (or maximizing) some single convex quantity of the whole mean shear profile. Then measured flows must obey an inequality around every closed tour of flows, whatever that quantity is and however nonlocal. If they obey it, the quantity can be built from the data; if they break it, the whole family of such principles is excluded at once.

**Everyday picture.** A hiker reports the slope underfoot at several places. You can tell whether these can all be slopes of one bowl-shaped valley without knowing its shape. Walk round a loop: you must not come back having only gone downhill.

**Procedure.**
1. Pick flows in the same geometry with the same walls, differing only in driving. Express them in units of the gap h and viscosity nu.
2. For each flow i tabulate the shear S_i(y) = dU/dy and the turbulent stress T_i(y) = -<uv>.
3. Add the mirror images of each flow (swap the walls, reverse the stream) as free extra members.
4. For every pair compute the integral over the gap of (T_i - T_j)(S_i - S_j). A convex principle requires it to be non-negative.
5. For every cycle of three or more, compute the sum of integral T_k (S_{k+1} - S_k). It must not be positive. The worst cycle is found with a shortest-path algorithm.
6. If all pass, build the potential: for a new shear profile S, take the largest value of the chained sum from a base flow through any chain of measured flows ending at S. Its derivative is the predicted stress. Then ask which simple functional it looks like.
7. A second, local form uses three nearby flows: with differences a and b from the middle one, a principle with a smooth potential requires integral dT_a dS_b = integral dT_b dS_a.
8. Carry every integral with its measurement uncertainty.

**Needs.** Two-parameter families at one geometry (both walls moving and a pressure gradient; rotation rate and Reynolds number). Mean profiles and <uv> only.

**Delivers.** A yes or no on the existence of a variational origin and, on yes, a numerical potential to read the law from. On no, the pairs or cycles that violate it, which say where in the flow and between which drivings.

**Puzzles.** 4: a nonlocal potential allows stress where the shear is zero, and flows with two unequal walls are exactly the data to use. 2 and 3: rotation or curvature enters as a setting of the potential; if it exists, the change of stress with rotation at several shears must all derive from one scalar, which ties different rows of data together. 8: a potential of the present shear has no memory, so rapidly sheared flow is where the description needs history added. 1: the potential must reproduce the logarithm.

**Trying it where the answer is known.** Make synthetic flows from laminar power-law fluids and from a mixing-length formula with fixed length (both have potentials and must pass), then from a formula whose length depends on each flow's wall stress, or from a two-equation model, and see what the test reports with realistic noise added.

**Resemblance.** It is related to revealed-preference tests in economics and to cyclic monotonicity in convex analysis. Extremum principles for turbulence exist, but they propose a functional and then compare; this tests existence without proposing one.

**What is given up.** Any local formula as the starting point.

**Limits.** It says nothing across different geometries or domains. A one-parameter family in which shear and stress grow together passes easily and carries little information. Passing does not prove the principle, only that the data do not forbid it. Turbulence is not known to have such a potential.

---

## Seed 2. The balance: weigh one influence against another until they cancel

**Core.** Instead of asking what formula gives the stress, ask which combinations of two influences (spin and shear rate, curvature and Reynolds number, density variation and pressure gradient) leave the flow in the same state. The lines of equal effect are unchanged by any rescaling of the measured quantity, so they show how causes combine before anyone chooses a formula.

**Everyday picture.** A two-pan balance. You learn what an object weighs in units of another without a theory of gravity.

**Procedure.**
1. Choose two control quantities a and b, stated so that a moving or turning observer agrees on them.
2. Choose several observables at matched places: stress over wall stress, the ratio -<uv>/<vv>, the local slope of the mean profile, the position of the zero-stress point.
3. From a two-parameter set of flows, interpolate each observable over the (a,b) plane and draw its contours.
4. Lay the contour maps of different observables over one another. If they coincide, one combined agent acts. If they cross, at least two separate agents act, and the number of independent contour directions counts them.
5. Where they coincide, test whether the two causes add on suitable scales: if (a1,b2) matches (a2,b1), and (a2,b3) matches (a3,b2), then (a1,b3) must match (a3,b1).
6. If it holds, build the scales by stepping: find the change in a worth one fixed step in b, repeat, and read off f(a) and g(b). No functional form is assumed.
7. Look especially for null lines, where one influence restores what the other removed (convex curvature against spin of the helpful sign). The slope of the null line is the exchange rate.

**Needs.** Two-parameter families with enough points to interpolate. One-point averages.

**Delivers.** The number of independent agents, the combination variable with its measured scale, and exchange rates that any proposed law must reproduce.

**Puzzles.** 2 and 3: whether spin and curvature are one thing, and the exchange rate between them, comes out as a measurement. The calm-side extinction line is one contour. 6: Reynolds number can be an axis, showing what a low Reynolds number is "equivalent to". 5: cylinder radius against Reynolds number. 7: spreading rate against added swirl or co-flow.

**Trying it where the answer is known.** Generate a two-parameter set from a model whose combination variable is known and recover it. On real data, use laminar flows with two drivings, where superposition gives the exchange rate exactly.

**Resemblance.** Additive conjoint measurement in mathematical psychology. The analogy between rotation, curvature and buoyancy (Bradshaw) posits a particular combined number; here the number, and whether there is one, is read from crossing or coinciding contours.

**Limits.** It needs overlap in the (a,b) plane, and published flows often lie along single lines. It gives how causes combine, not the absolute size of the stress. Interpolation error moves contours most where the observable is flat.

---

## Seed 3. The customs post: find the shortest list of things that must cross a surface

**Core.** Cut a turbulent flow at a surface and replace one side by a forger who knows only a short declared list of statistics and invents everything else as randomly as that list allows. The shortest list that leaves the kept side unchanged is what eddies actually carry from one region to another.

**Everyday picture.** A forger rebuilding a neighbour across a fence from a description. You learn which details mattered by which forgeries get noticed.

**Procedure.**
1. Run a small direct simulation of a flow at low Reynolds number and record its profiles.
2. Re-run keeping one side of a plane. At the plane, supply velocities generated to have exactly the listed statistics and nothing more (a maximum-entropy random field).
3. Start with mean velocity alone. Add one item at a time: the stresses, a time scale, a length along the wall, a phase between components, a third moment, the rate of change of each.
4. Score how far inward the kept side's profiles are disturbed, and how that depth falls as items are added.
5. From a working list, remove items one by one.
6. Exchange lists between flows: give a channel the list measured in a flow with two unequal walls, or in a spinning channel.
7. Move the plane to special places, above all the zero-stress surface.
8. Write the law as transport equations for exactly the surviving items.

**Needs.** New simulations. Small domains at low Reynolds number fit on a few cores. No existing full fields are used.

**Delivers.** An inventory of state variables for a law, found by necessity rather than chosen from what is customary, and the distance each item's influence reaches.

**Puzzles.** 4: at the zero-stress surface no mean momentum flux passes, so whatever must still be declared there is what keeps the mixing alive. 3 and 2: if the list must include a spanwise size, the large rolls are a carried quantity. 8: whether a rate of change belongs on the list. 6: in a compressible version, whether density fluctuations need declaring.

**Trying it where the answer is known.** Apply the same forger to a system whose state is known, such as a stochastic model with a set number of hidden variables, or a dilute gas, where density, velocity and temperature plus their fluxes are the known list. See whether the procedure returns that list.

**Resemblance.** Off-wall boundary conditions and synthetic inflow turbulence use similar machinery to save computing. Here the aim is the inventory, the forger is deliberately as ignorant as possible, and failure is the informative outcome.

**Limits.** The answer depends on how "as random as possible" is defined. A sufficient list need not be the only one. The kept side can repair a poor forgery within some distance, so shallow damage can hide a missing item. Low Reynolds number limits what is learned about the logarithm.

---

## Seed 4. The collision ledger: hunt for places that look identical and behave differently

**Core.** If two points in two flows have the same values of every quantity a law is allowed to use, but different stress, then no formula in those quantities exists, however clever. Listing such collisions, and which extra quantity pulls each pair apart, lets the missing argument of the law name itself.

**Everyday picture.** Two patients with the same charted symptoms and different outcomes. Before inventing a treatment rule, find what the chart left out.

**Procedure.**
1. Pool every measured point from every flow. Attach a dimensionless description built only from frame-independent quantities: shear, wall distance, viscosity, absolute spin of the fluid, density gradient.
2. Find all near-twins, pairs whose descriptions agree within measurement uncertainty, especially from different flows.
3. Compare the normalized stress of each pair. A difference beyond uncertainty is a collision.
4. Offer candidates one at a time: the second derivative of the shear; the shear at a point a distance r away, with r scanned; an average over the surface at that distance; upstream history. Count how many collisions each removes.
5. Keep the candidate that removes most and repeat until the remaining differences are no larger than the noise.
6. Among pairs that differ in only one entry, read the sensitivity of the stress to that entry. Where the sensitivities are simple (constant exponent, constant ratio), write the differential relation they imply and integrate it.
7. Keep the untwinned points apart: they are untested territory, listed by name.

**Needs.** Only existing profiles, with several Reynolds numbers and honest uncertainties.

**Delivers.** A proof by example that a given set of arguments is insufficient, a measured reach r if a distant value resolves the collisions, and local exponents for building the law.

**Puzzles.** 4: a zero-shear point with stress and one without are an immediate collision, and the ledger shows which added quantity separates them. 5: twins between pipe, flat channel and thin inner cylinder show what about wall shape the eddies feel. 7: twins between jets and wakes show what distinguishes them, without naming the flow. 1: log-region points from different flows should be twins that agree.

**Trying it where the answer is known.** Feed it synthetic data from a model with a known argument list, hide one argument, and see whether the ledger shows collisions and picks the hidden one back out. Laminar non-Newtonian flow with a history-dependent fluid gives a physical version.

**Resemblance.** It is related to the false-neighbour method for embedding time series and to information-based selection of variables. The difference is that each collision is kept as an individual, traceable certificate with a place and a flow, nothing is fitted until the arguments stop colliding, and the reach is itself scanned as an unknown.

**Limits.** No collision is not evidence of sufficiency when twins are scarce. Flows differ in many things at once, so a candidate can resolve collisions merely by telling flows apart; a smooth, continuous dependence within one flow family has to be seen as well. Normalizing the stress is already a choice and changes which pairs collide.
