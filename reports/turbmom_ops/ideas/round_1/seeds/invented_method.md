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


---

ADDENDUM  source=invented method

Worked by hand. No papers or searches. Where a mend conflicts with the report, the mend replaces it.

---

## Seed 1, the round-trip test

**Worked case A: cycles on a two-cell flow.** Shear states are A=(2,1), B=(1,2), C=(3,3).
- With stress T=|S|S in each cell, which has a potential, both A-B-C-A and the reverse tour give -24. Both pass.
- With T=(S1+S2, S2-S1), which has no potential, every pair passes, and the two tours give -3 and -9. Both cycles pass too.

So the pair and cycle tests can say "yes" to a law with no potential. They test convexity much more sharply than existence.

**Mend: add circulation.** Take half the difference between the forward and reverse sums, W. This is the trapezoidal loop integral of T dS. A potential requires W=0. Here W=0 for the first law and 3 for the second. Shrink the loop: W divided by the loop area must go to zero, because trapezoid error falls faster than the area.

**A simplification found on the way.** For parallel flow the total stress is linear, so integration by parts gives, for any pair:

integral(dT dS) = dG dq + d(tau_top) dU_w - nu integral(dS^2)

Here G is the pressure gradient, q the flow rate, U_w the wall speed and tau_top the total stress at the moving wall. The viscous part drops out of W altogether. So W = sum over the loop of (mean G times dq + mean tau_top times dU_w). The existence test needs no profiles and no <uv>, only drag, flow rate and wall speed: the pressure gradient must change with wall speed exactly as the wall stress changes with flow rate. This is a necessary condition only.

**Symmetry trap.** Let p = q - U_w h/2. In the (p, U_w) plane, mirror symmetry makes this reciprocity hold identically on both axes, that is at pure pressure flow and at pure wall-driven flow, whatever the law. A loop centred on either axis says "yes" for nothing. Loops must have both p and U_w away from zero.

**Worked case B: the global form.** Take G=p(12+aU^2) and mid-gap stress tau=U(1+bp^2). Both respect the symmetries, and a potential exists only if a=b. Go round the square p from 1 to 2, U from 1 to 2.
- With a=2, b=1 the corner sums give 21 + 7.5 - 30 - 3 = -4.5, which equals the exact area integral.
- With a=b=2 they give 21 + 13.5 - 30 - 4.5 = 0.

**Smallest data.** Three or four flows round one mixed loop, with four global numbers each. The profile and cycle tests need the same flows with their mean profiles.

**Wrong "yes".** A loop on a symmetry axis. Only pairs tested. Global reciprocity holding while the profiles admit no potential.
**Wrong "no".** Flows that differ in h, viscosity or wall finish. Wall-stress error larger than W. A loop too large for the trapezoid rule. Two states coexisting at one setting near laminar-turbulent change.

---

## Seed 2, the balance

**Worked case: laminar, two drivings** (nu=h=1). Bottom wall stress is U + G/2 and flow rate is U/2 + G/12. Their contour slopes dG/dU are -2 and -6. The contours cross, so step 4 as written would report two agents in a linear superposition.

**Mend 1.** Compare only shape observables, free of overall size. With P=G/U, the wall stress ratio is (1+P/2)/(1-P/2) and q/U is 1/2 + P/12. The contours now coincide.

**But that "yes" is forced.** Only one dimensionless group exists here, so nothing else could happen.
**Mend 2.** The two axes must be two independent dimensionless groups.
**Mend 3.** Two observables tied by an exact balance share contours automatically. Check for such identities first and count the pair once.

**Worked additivity check.** For O=(1+a)(1+b), start at a=0, b=0 and step to a=1. The matched b is 1. Then b=3 matches a=3. The closing pair gives 4 and 4: it passes, as it should. For O=a(a+b), with a from 1 to 2 the matched b is 3. Then b=6 matches a=2.772. The closing pair gives 7.00 and 7.68: it fails, with a 10% gap. Measurement noise must be well under that gap.

**Smallest data.** Three flows not on one line in the plane, with two observables. This gives two local contour directions and already says whether they cross. Additivity needs about a three by three patch.

**Wrong "yes".** Observables linked by a balance, or a plane that holds only one real group.
**Wrong "no".** A third number drifting across the set (often the Reynolds number as the other control is changed), size left in an observable, or interpolation across sparse points.

---

## Seed 3, the customs post

**Worked case: two streams of carriers.** They move right and left and scatter into each other. The left source is f+=1, the right sink is f-=0, the length is 4 and the mean free path 1. The flux is f+ - f- = 0.2. At the cut x=2, f+=0.6, f-=0.4, density n=1.0 and J/c=0.2. The kept side is 0 to 2 and needs only the incoming f-.
- A forger told n alone, assuming the two streams are equal, sends 0.5. The kept side then has flux 1/6 instead of 0.2.
- A forger told n and J sends (n - J/c)/2 = 0.4, which is exact.

The known list (n, J) comes out.

**Unclear step, mended.** If the forger is instead adjusted until the density at the cut matches, n alone gives flux 0.2 exactly. Feedback hides the missing item. The forger must take its list from the reference run and never be corrected by the kept side.

**Second trap.** In a channel with a fixed pressure gradient, the force balance fixes the wall stress and total stress whatever the forger does. Score only what the balance leaves free: the velocity difference across the kept side and the normal stresses.

**Third trap.** No statistical list can know the instantaneous connection between the two sides.
**Mend: bracket every run.** Feed the true planes recorded from the same instants, which should show no damage. Then feed true planes from an independent run, which have every statistic right and no connection. The second is the best any list can do, and each item is measured against it, not against perfection.

**Smallest data.** One flow, one plane, and four runs: reference, same-instant planes, independent planes, and one list.

**Wrong "yes"** (an item looks unneeded). The score is fixed by balance, feedback repairs it, or the score is taken too far from the cut.
**Wrong "no"** (an item looks needed). The forger's invented motion takes some distance to become real turbulence, and an added item only shortens that adjustment.

---

## Seed 4, the collision ledger

**Worked case.** Make up T=l^2 S^2 with l = min(0.4y, 0.1).
- Described by S alone, the points (y=0.1, S=10) and (y=0.5, S=10) give T=0.16 and 1.00. This is a collision.
- Pairs at S=10 and y=0.25, 0.5 or 0.6 all give 1.00, so the dependence on y saturates.
- At y=0.1, doubling S takes T from 0.16 to 0.64, exponent 2. At S=10, doubling y does the same, exponent 2.

**A flaw that gave the answer whatever the data said.** Adding any variable, even random numbers, reduces collisions, because fewer pairs still count as twins.
**Mend.** Fix the list of twin pairs using the old description and never delete one. A candidate z is credited only if the stress difference in those pairs is a single smooth function of the difference in z. It must also do better than the same z shuffled among the points.

**Tolerance.** With T proportional to S^2, a 5% twin tolerance on S alone makes a 10% spread in T. Each pair's allowed difference must include its mismatch times the local sensitivity.

**A stranger replacement for step 4, with no candidate list.** For each colliding pair, walk outward from both points together and record the distance at which their two neighbourhoods stop looking alike. Let the data mark how far the stress can see. A test case shows what to compare. Let T be the average of S over a window of half-width r0. Take S=1, S=1+x and S=1+x^2, with x measured from the point. All three have S=1 there. The second differs from the first at once but gives the same T. The third differs in T by r0^2/3. So compare the sum of the two sides, (S(x)+S(-x))/2, for this kind of reach, and keep the difference of the sides as a separate column, since a law with direction would use it.

**Smallest data.** Two points with the same description and clearly different stress are already a certificate. Two profiles can supply it.

**Wrong "yes"** (set looks sufficient). There are no twins, or the only twins lie where all flows agree anyway, such as next to the wall.
**Wrong "no"** (set looks insufficient). Uncertainties are too small, one experiment has a systematic offset, or the twin tolerance ignores a steep dependence.

---

On the third request: the two changes in kind are the drag-gauge reciprocity test inside Seed 1 and the walk-outward comparison inside Seed 4. The four cores stand.
