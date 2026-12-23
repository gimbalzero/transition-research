SEEDER REPORT  source=invented from nothing

No papers, searches or project files were read. Resemblances to known ideas are from memory and marked so. In each seed, "exact" means it follows from the equations of motion under the stated conditions. "Claim" means it is invented. The algebra was done by hand and not checked numerically.

The four seeds differ in kind:
1. a ledger kept along fluid paths
2. a change of coordinate, from height to speed
3. a geometry of loops
4. a comparison between a flow and its negated twin

---

## Seed 1. The toll of a round trip

**Core.** Eddies carry momentum only through trips that come back changed. A fluid parcel that leaves a level and later returns with the same speed has carried nothing, however violent the trip. The stress at a level is the traffic through it times the average speed lost or gained between leaving and returning.

**Everyday picture.** A border post that counts each traveller's purse on the way out and on the way back. It never needs to know what happened abroad, only the difference.

**How to compute it.**
- *In:* parcel paths in a steady flow between walls, and a level y0.
- *Do:* for each upward crossing, record the speed `u_out`. Follow the same parcel to its next downward crossing and record `u_ret`. Also record how far it went (reach h) and how long it was away. The toll is `u_out - u_ret`.
- *Out:* the joint distribution of toll, reach and duration at each level.
- *Exact, for constant density and no mean flow through the level:* `<u'v'>(y0) = <v+> * mean(u_out - u_ret)`, where `<v+>` is the mean upward volume flux. The same stress must come out if one uses trips below the level instead. With varying density, count mass instead of volume.

**What is carried along.** An open account: the speed at departure, held until the parcel returns. The local gradient is given up as the cause of the stress.

**Claims on top of the identity.**
- Trips are scale-free: the share reaching beyond h falls like 1/h until a wall interferes.
- The toll is a fixed fraction of the mean speed difference the parcel visited, and that fraction depends only on trip duration compared with the parcel's mixing time.
- The mean profile is the one for which the upper and lower ledgers agree at every level.

**How it speaks to the puzzles.**
- *(1)* Near a wall the only limit on downward trips is y0 itself, so the ledger has no other length.
- *(2)* The Coriolis push along the stream is `2*Omega*v`. Over a closed trip it adds up to `2*Omega*(y_ret - y_out) = 0`. This is exact: spin can't change the toll directly. It acts only by changing how far and how often parcels travel. On the calm side they are turned back early, before paying.
- *(3)* The same holds for curved walls if the account is kept in angular momentum.
- *(4)* At zero stress the traffic is full and the tolls are large, but gains and losses cancel. Mixing depends on the spread of tolls, stress on their mean.
- *(5)* A parcel leaving a thin cylinder has much room outside and little chance of finding the cylinder again, so outward trips are long.
- *(6)* In small flows a parcel pays by viscosity during the trip, and few trip sizes exist.
- *(7)* In jets and wakes some parcels never return. These one-way travellers are the spreading.
- *(8)* Under fast shear most accounts are still open, so the stress reflects trips begun under the old flow.

**Where the analogy breaks.** Parcels aren't travellers with a fixed purse: pressure changes their speed at a distance, so part of the toll is paid without contact. In a growing flow the never-returning parcels need a separate entry. The identity says nothing by itself about reach or duration.

**What one would have to see.** Tracked particles in a simulation show tolls that grow with reach in the same way at different heights once reach is divided by distance to the wall. In a spinning channel the toll at given reach and duration stays the same on both sides, while the distribution of reaches shifts strongly.

**Resemblance (from memory).** Mixing length also has parcels that travel. There the parcel goes one way and dissolves; here nothing counts until it returns, and up and down must agree.

**Papers read:** none.

---

## Seed 2. Crumpled speed sheets

**Core.** Stop asking how momentum crosses a height, and ask how it crosses a speed. Fluid faster than c can lose its excess to slower fluid only by viscous rubbing across the sheet where the speed equals c, or by pressure and body forces. Stirring carries nothing across that sheet; it only crumples it, making more area and steeper contact.

**Everyday picture.** A radiator. Heat leaves through metal, and folding the metal is what makes it work.

**How to compute it.**
- *In:* the instantaneous streamwise speed `u(x,y,z)`, pressure and wall area A.
- *Do:* for each c, find the sheet `u = c`. Compute its rubbing `F(c) = (nu/A) * integral over the sheet of |grad u| dA`. Compute its resting height `Y(c)` = volume of fluid slower than c, divided by A.
- *Out:* the crumple number `K(c) = (F/nu) * dY/dc`.
- *Exact:* for a sheet that covers one wall, K is at least (sheet area / A) squared, so K = 1 for smooth laminar flow and more for any crumpling.
- *Exact, for steady channel flow with fixed walls and driving force G per unit mass:* `A*F(c) = G*V(c) - (integral over the fast region of dp'/dx / rho) + 2*Omega*(integral over the fast region of v)`, where `V(c)` is the volume faster than c. The middle term is the pressure leak: momentum that jumps the sheet without rubbing.

**What is carried along.** The sheet itself: its area, its steepness and its leak. Height is given up as the main coordinate, and the mean profile is recovered from Y(c).

**Claims.**
- A sheet crumples until its folds are as deep as its resting height. Beyond that, new folds are flattened as fast as they are made.
- In equilibrium the leak is a fixed share of the rubbing.
- Viscosity thins the folds but doesn't change the total passed on, because area makes up for it.

**How it speaks to the puzzles.**
- *(1)* If fold depth follows resting height, K grows in proportion to Y. A constant flux then gives equal speed steps for equal ratios of Y, which is the logarithm.
- *(2)* The spin term has opposite sign at the two walls, because fast fluid moves toward its own wall in each case. Where sheets stop folding, K falls to 1: that is the calm side.
- *(3)* Slow rolls are one long fold shared by many sheets at once. For curved flow, use sheets of angular momentum.
- *(4)* In speed there is no zero-gradient place in the interior. Rubbing always runs from fast to slow. Near the top speed the sheets pinch off into closed islands, and these keep exchanging momentum even where the stress at that height is zero.
- *(5)* Sheets around a thin cylinder gain area as they move outward even when unfolded, so geometry enters before turbulence does.
- *(6)* K can't go below 1, so small flows approach the common law gradually from a floor. Density enters as a weight on volume and rubbing.
- *(7)* A round jet's sheets are closed tubes, and a plane jet's are pairs of leaves. They have different area to fold for the same enclosed fast volume.
- *(8)* Fast shear steepens sheets before it can fold them, so area lags behind.

**Moving or turning view.** Adding a constant speed only relabels c. In a turning frame the spin term appears explicitly, as above.

**Where the analogy breaks.** A radiator's fins don't change the heat source, while here the folded quantity also drives the folding. Speed alone doesn't say which wall a piece of slow fluid belongs to, so with two unequal walls each sheet needs a wall label. In three-dimensional mean flow "speed" needs a chosen direction. Pressure has no counterpart in the radiator.

**What one would have to see.** In snapshots, the crumple number plotted against resting height is a straight line through the logarithmic region. The pressure leak keeps a steady share of the total there. On the calm side of a spinning channel the sheets are visibly smooth and K is close to 1.

**Resemblance (from memory).** An effective diffusivity in tracer coordinates is used for atmospheric tracers. The difference is that the labelled quantity is momentum itself, which drives the folding and can leak across its own sheets by pressure.

**Papers read:** none.

---

## Seed 3. Surviving loops

**Core.** An eddy must close on itself, so the room for eddies at a point isn't a distance but a population: all closed loops through that point that hit no wall. Momentum is carried around these loops. Their size, tilt and survival set how much is carried and in which direction.

**Everyday picture.** Dogs on random walks that must end where they started. In an open field long walks succeed. Beside a wall they fail. Around a single lamp post most still succeed, and some go around it.

**How to compute it.**
- *In:* the wall geometry, the mean velocity field U and the frame's spin.
- *Step 1, room.* Draw random closed loops through x with size parameter s (loop size about sqrt(s)). The surviving share is `R(x,s)` = the heat kernel with absorbing walls divided by the free one, returned to the same point. *Exact for a flat wall at distance y:* `R = 1 - exp(-y^2/s)`.
- *Step 2, coherence.* For each loop compute `C_ik = closed integral of U_i dx_k`, the momentum contrast it spans, and its signed area tensor `A_jk`. In a uniform gradient, C is the gradient times the area.
- *Step 3, size.* The working size `s*(x)` is the smaller of two: where R falls to one half, and where typical contrast per area falls to one half of its largest value over s. The same "half" is used for both.
- *Step 4, turning.* Let W be the absolute turning rate of the mean strain axes, following the fluid and averaged along the loop. Let G_abs be the absolute mean circulation of the loop. The number `X = 2*(W.A)*G_abs/|A|^2` is positive when a displaced loop swings back and negative when it runs away. Positive X shortens the loop's life relative to its own rate `|C|/|A|`; negative X lengthens it.
- *Out:* momentum flux = one constant times the symmetric part of the average over surviving loops of `rate * C_ik * A_jk / |A|`, taken with the sign that moves momentum from fast to slow.

**What is carried along.** A whole distribution of loop sizes and tilts at each point, and the winding of loops around solid bodies. Wall distance is given up.

**How it speaks to the puzzles.**
- *(1)* Beside a flat wall `s*` is proportional to y squared, so the flux goes as (y times gradient) squared. Constant stress then gives the logarithm.
- *(2, 3)* In plain shear W is zero and X vanishes. In a spinning channel W is the spin; along a curved wall it is the turning of the stream. X then has opposite signs on the two sides. Runaway loops can be large and slow, which is a place for the rolls.
- *(4)* A loop has finite size. Where the local gradient is zero it still spans contrast on either side, and unequal walls make the survivors lopsided.
- *(5)* A thin cylinder stops far fewer loops than a plane at the same distance. This follows from geometry with no added constant.
- *(6)* A loop also needs a turnover faster than its viscous decay. In small flows only a narrow band of sizes passes.
- *(7)* Without walls the coherence condition sets the size. Loops in a round jet meet quiet fluid in two directions, in a plane jet in one.
- *(8)* Loops drawn earlier are carried and tilted by the mean flow, so the population at any moment is an old one.

**Where the analogy breaks.** Real eddies aren't random walks, and the loops here don't push one another. The strain axes have no direction where the strain vanishes, so W exists there only through the average along the loop. The way X changes loop life is a choice, not a consequence. The recipe has no pressure.

**What one would have to see.** Take closed instantaneous streamlines of the fluctuating motion in cross-planes and collect their size and tilt statistics. The size distributions at different places, including beside a thin cylinder, fall together when plotted against the survival share R, and don't when plotted against wall distance.

**Resemblance (from memory).** Mixing length and nonlocal kernels. The difference is that length, direction and nonlocal reach all come from one population of closed curves, and topology counts.

**Papers read:** none.

---

## Seed 4. The negative twin

**Core.** Give every turbulent flow a twin with the same mean flow and every fluctuation reversed in sign. The twin has the same stress and the same energy, yet it isn't at rest: it starts to change at once. What separates the two is a lopsidedness that ordinary averages of pairs can't see. The claim is that this lopsidedness is what holds the stress in place, and that turbulence can hold only so much of it.

**Everyday picture.** A spinning top leaning into a steady circle, and a photograph of it with the spin reversed. The two pictures look the same; the next moment does not.

**How to compute it.**
- *In:* many snapshots of a steady turbulent flow, with fluctuation u' about the mean U.
- *Do:* start a second simulation from U - u'. This is a legal flow: it is divergence-free and satisfies no-slip. Hold U fixed in both, run both, and average over snapshots. Record the stress of each, `T_real(y,t)` and `T_twin(y,t)`.
- *Out, three quantities:*
  - the opening rate, d(T_twin)/dt at t = 0
  - the twin's debt, `D(y) = integral over time of (T_twin - T_real) dt`, which has the units of a viscosity
  - the forgetting time, `|D| / |T_real|`, or the same built on energy where the stress is zero
- *Exact:* the stress rate splits into an even part E (all terms with two fluctuations: mean shear, spin, the pressure response to the mean flow, viscosity) and an odd part O (all terms with three). In the steady real flow `E + O = 0`. In the twin the rate is `E - O = 2E`. The twin's opening rate therefore reads off the even part directly.

**What is carried along.** The odd part, O, as a quantity with its own supply, limit and travel. A model that carries only stresses and energies gives both twins the same future.

**Claims.**
- The odd part has a ceiling: a fixed number times (fluctuation speed) cubed over eddy size.
- Sustained turbulence sits at that ceiling.
- Lopsidedness is carried by the eddies themselves, so it can be made in one place and spent in another.

**How it speaks to the puzzles.**
- *(1)* Near a wall E goes as (speed squared) times shear, and the ceiling as speed cubed over y. Setting them equal gives shear proportional to speed over y, hence the logarithm.
- *(2, 3)* Spin and curvature enter only the even part. On the calm side E weakens, so there is nothing for lopsidedness to balance and the twins become alike as the turbulence dies. On the stirred side E exceeds what ordinary eddies can balance, and larger, slower motions must take up the rest.
- *(4)* At zero stress the twins still part, because the odd part contains the transport of fluctuations by fluctuations. Exchange there shows up as a nonzero opening rate.
- *(5)* The eddy size in the ceiling must be that of eddies free to pass around the cylinder. This seed doesn't supply it.
- *(6)* In small flows viscosity, which is even, does part of the balancing, so the ceiling is approached gradually.
- *(7)* In jets and wakes lopsidedness made upstream travels downstream. Viscosity isn't in the ceiling, and flows that begin differently can keep different shares.
- *(8)* Fast shear multiplies E at once while O needs time to form. The twins then move together, and that is what "no time to adjust" means here.

**Moving or turning view.** Fluctuations are the same for every moving or turning observer, so the twin is the same twin for all of them. The spin term is linear in the fluctuation and therefore belongs to E.

**Where the analogy breaks.** The twin can't be made in a laboratory; it exists only in computation. A top has one spin, while a turbulent flow has a lopsidedness at each size, possibly of different sign. The mean must be held fixed by an artificial force. The twin removes no information, so it shows that memory exists without saying which triple product holds it.

**What one would have to see.** After reversal, the twin's energy first runs from small eddies to large ones, its stress departs from the real one, and both then return to the same steady state. The peak departure and the forgetting time, measured in local eddy turnovers, are nearly the same through the logarithmic region, and shrink toward zero effect where the spinning channel becomes calm.

**Resemblance (from memory).** Time-reversal experiments reverse the whole velocity, and third-moment closures model triple products. Here only the fluctuation is reversed and the mean stays, so the separation between twins isolates the odd part as one measurable object with a proposed ceiling.

**Papers read:** none.

---

## Links between the seeds
- **Seeds 1 and 2** both begin from an exact identity and add claims to it. They treat spin differently: over a round trip its streamwise push cancels, while across a speed sheet it doesn't. Both statements hold, because they are different accounts of the same flow.
- **Seed 3** is the only one that supplies a length from geometry.
- **Seed 4** is the only one about what must be remembered.

## Set aside while working
- *Order of stirring* (large eddy then small, against small then large). For a mean tag that varies only with height, the difference in flux vanished at second order by my hand calculation. What remained was a third-order effect without a clear picture.
- *Wall names* (each parcel carries the name of the last wall it touched). It overlapped with the ledger in Seed 1.
