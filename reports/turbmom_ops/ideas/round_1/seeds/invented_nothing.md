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


---

SEEDER REPORT  source=invented from nothing  ADDENDUM

Nothing was read, and nothing was run: all of this is hand derivation. "Exact", "claim" and "from memory" mean what they did in the report.

**What changed against the report**

| Seed | Holds | Corrected |
|---|---|---|
| 1 | Toll identity; spin cancels over each trip | The 1/h law for reach is wrong near a wall |
| 2 | Speed-sheet balance, after time averaging | The bound K >= 1 needs a covering sheet; a channel counts two walls; the fast-fluid direction holds only summed over speeds |
| 3 | Surviving share; uniform-gradient result | The contrast C was not frame-free; the turning number X acted on the wrong loops |
| 4 | Twin's opening rate = 2E | The log-law argument works for the stress, not for the energy |

---

## 1. Derivations by a second route

### Seed 1: the toll identity

*Conditions:* statistically steady, constant density, no mean flow through the level, finite volume so that almost every parcel returns.

- Let `a = Du/Dt`. For each upward trip, `u_out - u_ret = -(integral of a over the trip)`.
- In a steady volume-preserving flow, time spent on trips fills the region above y0 evenly. So for any quantity f: `<v+> * mean(integral of f dt over an upward trip) = integral from y0 to H of <f> dy`. (T)
- With f = a: `<v+> * mean(u_out - u_ret) = -(integral from y0 to H of <a> dy)`.
- Separately, the mean momentum balance is `d<uv>/dy = <a>`, with `<uv> = 0` at the wall H. Its integral gives the same right side with `<uv>(y0)` on the left. **The identity holds.**
- Trips below the level give the same stress by the same steps from the other wall. With varying density, use mass flux and require `<rho v> = 0`.

**Spin.** *Conditions:* constant spin about the spanwise axis, `Du/Dt = ... + 2*Omega*v`.
- The quantity `m = u - 2*Omega*y` changes only by pressure and viscosity. At departure and return y is the same, so the toll in m equals the toll in u. **This holds for every single trip, not only on average.**
- It doesn't follow that the toll at given reach and duration is equal on both sides, because spin can change the pressure met on the way. That sentence in the report is a claim.

**Correction to the 1/h claim.** Put f = 1 in (T): `mean duration of upward trips = (H - y0)/<v+>`, and of downward trips `y0/<v+>`. If reach beyond h fell like y0/h and duration grew like h, the mean upward duration would be about y0*log(H/y0)/<v+>, which is too short. The 1/h law belongs to steps of constant size, not to steps that grow with distance from the wall. Section 2 has the replacement.

### Seed 2: the speed sheet

**Flux.** *Conditions:* constant density, periodic or homogeneous along the stream, c above every wall speed, **averaged over time**. The report omitted the averaging; at a single instant there is also a storage term.
- Follow `max(u - c, 0)`. Its rate is Du/Dt where u > c and zero elsewhere. The steady average over the volume gives `0 = < integral over u>c of [G - (dp'/dx)/rho + nu*Lap(u) + 2*Omega*v] >`.
- Integrating the viscous term by parts gives `-nu * integral of delta(u-c)*|grad u|^2 dV`, which is `-nu * integral over the sheet of |grad u| dA`. The wall term is absent because u < c there. **The balance holds.**
- The leak is `integral over the sheet of p' n_x dA / rho`, with n pointing out of the fast region. It is the form drag on the folds.

**Lower bound.**
- `dY/dc = (1/A) <integral over the sheet of dA/|grad u|>`. By Cauchy-Schwarz, `K >= (<sheet area>/A)^2`. This always holds.
- `K >= 1` needs a sheet that covers the wall. **Near the top speed the sheet is only islands and K can be below 1**, so "K can't go below 1" was too strong.
- K = 1 needs a flat sheet *and* one constant gradient over it, in space and time.
- A channel has two walls. Counting both gives K = 4 for smooth symmetric flow. Use the covered area, 2A, or treat each wall separately. Around a cylinder, use the area of the smooth sheet at that radius.

**Which way fast fluid moves.**
- Let `q(c,y) = <v where u > c, else 0>`. Summed over c, it gives exactly `<u'v'>(y)`.
- Where turbulent stress has its usual sign, `<u'v'>` is negative by the lower wall and positive by the upper. Fast fluid then moves toward the nearer wall at both. **This is true summed over speeds. It is not proved for each c, and it fails where the stress runs against the gradient.**
- Total check: using the linear total stress, the spin term summed over c is `2*Omega*(integral of <u'v'> dy) = -Omega*H*(tau_low - tau_up)`, with tau the wall stresses divided by density. It vanishes when both walls pull equally.

### Seed 3: loops

**Surviving share.** *Conditions:* flat absorbing wall, loops from `dG/ds = Lap G`.
- Route A, wall modes: `(2/pi) * integral of sin^2(ky) exp(-k^2 s) dk = [1/(2 sqrt(pi s))] * (1 - exp(-y^2/s))`. Dividing by the free value leaves `1 - exp(-y^2/s)`.
- Route B, bridge maximum: a closed walk with variance 2s reaches distance y with probability `exp(-2y^2/(2s)) = exp(-y^2/s)`. **It holds.** The half-survival size is `s* = y^2/ln 2`.

**Uniform gradient.**
- With `U_i = const + (d_l U_i) x_l`, the constant drops out around a closed loop, and `C_ik = (d_l U_i) A_lk` with `A_lk = closed integral of x_l dx_k`. **It holds.** Reversing a loop flips both C and A, so their product doesn't care about direction.
- **Correction:** C contains solid rotation, so near a wall a merely turning fluid would show a stress, and a turning observer would get another answer. Subtract the loop average of the antisymmetric gradient before forming C. In a uniform gradient this leaves `C_ik = S_il A_lk`, with S the strain rate. The rate `|C|/|A|` is then frame-free too.
- Plain shear at a flat wall still gives a flux proportional to `y^2 * (dU/dy)^2`, because the surviving population at s* scales with y alone.

### Seed 4: the twin

*Conditions:* U held fixed by a force with no fluctuating part, `<u'> = 0` at the start, averages over many snapshots.
- Write the fluctuation equation as `du'/dt = L u' + Q(u',u')`. L holds mean shear, spin, viscosity and the pressure answering the mean flow. Q holds self-advection and the rest of the pressure.
- Let the twin's fluctuation be `-w`. Then `dw/dt = L w - Q(w,w)`, with `w = u'` at the start. **The twin is the same flow with its self-interaction reversed.**
- Stress is quadratic, so it is the same for w and -w. Its rate is E + O in the real flow and E - O in the twin. Steadiness gives O = -E, so the twin opens at 2E. **It holds**, and so it does for each component of stress and for energy.

**Correction: energy and stress behave differently.**
- Q conserves total energy, so the volume total of the odd part of the energy rate is zero. The twin's *total* energy doesn't open at first order.
- In the logarithmic region production and dissipation nearly balance (from memory), and both are even. The energy therefore says little there. **The log-law argument must use the stress:** `<v'^2>` times shear is even, and the scrambling of stress by the self-made pressure is odd and of order speed cubed over size.
- At zero stress there is no production in plain shear, so the twin's local energy opens at -2 times (dissipation minus viscous diffusion). Exactly there, turbulence lives only on what the odd part delivers.

---

## 2. Each seed one step further

### Seed 1: what sets reach and duration

**Sharpened core:** a level isn't the unit; a *pair* of levels is.
- Let `N(y0,y1)` be the volume per wall area and time that goes from y0 to y1 before coming back. *Exact:* `N(y0,y1) = N(y1,y0)`, because each parcel alternates between the two levels.
- *Exact:* the mean time for a full cycle between them is `H/N(y0,y1)`. In a pipe or annulus, H becomes the volume per unit area of the reference surface. **Duration is not free: volume and N set it.** Around a thin cylinder the outside volume is huge, so outward trips must be long.
- *What replaces 1/h (claim):* near a wall N depends on the levels only through their ratio. If successive steps forget one another, resistances to passage add up, and N falls like 1/log(y1/y0) for large ratios.
- *What sets reach (claim):* a parcel continues while its wall-normal push outlasts the return pull. Spin and curvature enter there and nowhere else, so the open function is N alone.

### Seed 2: what sets the leak

**The leak is the wage of the cross motions.**
- *Exact:* summed over all c, the leak equals `-(integral of <p' du'/dx>)/rho`, the energy that streamwise motion hands to the other two directions. Summed over all c, the rubbing equals the viscous loss of the streamwise component.
- The budget of the cross motions gives `total leak = (loss of v') + (loss of w') + 2*Omega*(integral of <u'v'> dy)`.
- *Claim:* if the finest folds have no preferred direction, the three losses are equal. Leak to rubbing is then **2 to 1 without a fitted number**, for the part of the flow where fine folds do the rubbing. Smooth flow has no leak, and small flows lie between.
- On the stirred side the spin term is negative: spin pays part of the wage and less leak is needed. On the calm side it is positive: the leak must also pay the spin. When it can't, cross motions starve and the folds go.
- *Still open:* the sum over c is exact; the share at each c is a claim.

### Seed 3: pressure and turning, answered together

**Sharpened core:** a loop is a closed chain of fluid, and pressure is the tension that makes all its links move together.
- *Exact, constant density:* pressure adds up to zero around a closed loop. It redistributes momentum between links but adds none to the loop.
- **Correction to X.** The report tied X to the loop's area along the spin axis. Rolls lie in the plane across the stream, where that area is zero, so they would have felt nothing.
- *Replacement:* in the frame turning with the mean strain axes at absolute rate W, a parcel's relative velocity obeys `du'/dt = -M u'`, where M is the velocity gradient seen in that frame plus the turning term 2W. For a loop of length L with unit tangent t, `X_loop = -(1/L) * closed integral of t.(M^2).t dl`.
- *Checks:* plain shear gives M^2 = 0. A channel with spin Omega and shear S gives `2*Omega*(2*Omega - S)` times the share of the loop that runs wall-normal. A curved stream gives `2(U/r)` times the absolute vorticity, times the same share.
- *Partly derived:* for a thin tube in the cross-plane with fixed shape, averaging the force around it gives `d2(speed)/dt2 = -X_loop * speed`. Tall loops feel the turning fully; flat, wide ones hardly at all, because the sideways links are dead weight.
- *Life rule (still a choice, now without a new constant):* `rate^2 = (|C|/|A|)^2 - X_loop`, and a loop with no positive rate carries nothing. It is one smooth expression for both sides of the channel. On the runaway side tall cross-stream loops gain most, which favours rolls.
- *Still open:* M^2 also feeds loops in pure strain without vorticity; I don't know whether that is wanted.

### Seed 4: the eddy size in the ceiling

**Let the odd part measure its own size.**
- The odd stress rate at x contains a pressure term, which is a sum over all space: how the self-interaction at x' pushes the fluid at x.
- *Definition:* `ell(x)` is the radius of the ball around x that holds half of that sum, counted in absolute value. The walls are inside it, because the pressure response is computed for the true geometry.
- By a flat wall, far from other lengths, ell must be proportional to y. Around a thin cylinder the ball reaches past the body, so ell isn't the distance to the surface. At zero stress ell stays finite.
- *To predict it rather than measure it (claim):* eddies grow until their turnover rate has fallen to the rate of the mean strain or until geometry stops them, whichever comes first. Where strain vanishes, size is carried in with the lopsidedness from the neighbours.
- *Still open:* this names the limit but not how the two limits blend.

---

## 3. A fifth thing, for the record only

**Drag has rivers.** Mark a patch of wall and trace backward, along the lines of the full momentum flux, where the momentum it drains came from.
Each patch then has a catchment, and catchments merge with height like tributaries; the unnamed quantity is how many wall patches one patch of flow at height y feeds.
At zero stress stands a watershed: momentum on its two sides drains to different walls, while the watershed itself wanders and mixes the fluid.
