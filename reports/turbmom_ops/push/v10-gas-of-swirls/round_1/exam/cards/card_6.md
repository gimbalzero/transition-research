# Card 6: Swirls that answer only to the crowd

Screen-grade. Marks: [D] derived by hand, [P] checked by program, [G] guessed or claimed, [M] from memory.

## Core, everyday picture, what is carried
A swirl is pushed by the mean flow, by the walls, by the frame's turning, by pressure and by viscosity. The starting claim drops one thing: what one swirl does directly to another. All they do together is change the mean flow, and every swirl feels that change at once. Picture: traders who never deal with each other, only with one price that all their dealing moves. Carried: for every pair of places x, x', the table C_ij(x,x') = <u_i(x) u_j(x')> of swirl velocities, together with the mean U. Nothing else is remembered.
In nature this needs: the direct swirl-on-swirl push, after pressure, does not decide the mean momentum current. That could be wrong.

## Exact facts and first question
The first question is what is lost and what is kept when that one push is left out.
1. [D] The push left out neither creates nor destroys energy when summed over the whole fluid. Leaving it out therefore leaves the energy account whole.
2. [D] Each swirl shape u then obeys an equation linear in itself: du/dt = -U.grad u - u.grad U - 2 Omega x u - grad p + nu lap u, div u = 0, no slip. Call the right side L(U) u.
3. [D] C is an average of products of such shapes, so C(t) = M C(0) M^T with M the map that carries shapes forward. No direction of C can turn negative: energies stay positive for any start, any length of time.
4. [D] Averages are over the directions in which the flow and its walls do not change. That set is read from the geometry.
5. [D] Because C is an average of products, at every place <uv>^2 <= <uu><vv> and each normal stress is >= 0. No clipping or repair is ever needed to keep the stresses possible.
6. [D] The total along-stream momentum changes only by the drive and the wall stresses: the current -<uv> moves momentum about and makes none.
7. [D] Shapes that do not vary along the stream, without frame rotation: v only decays by viscosity, and u is raised by v acting on U'. They can borrow a great deal for a while and cannot keep it, so lasting swirls need shapes that vary along the stream.

## Forms
**Form 1, the moving table.** dC/dt = L(U) C + C L(U)^T ; dU/dt = drive - d<uv>/dy + nu U'' ; <uv>(y) = C_12(y,y). (Plane channel written; the general case is the same with the mean stress as a tensor.) Inputs: geometry, viscosity, drive, frame rotation, starting state. Constants: none. No calibration.
[D] Energy: d/dt [ integral U^2/2 + integral tr C(x,x)/2 ] = drive work - viscous loss of the mean - viscous loss of the swirls. The exchange -<uv> U' enters the two parts with opposite signs and cancels.
[P] A small program (one oblique wavelength, 16 wall-fitting shapes, mean on 8, no drive, no viscosity, run to t=8): total energy holds to 2e-14 of itself, without and with frame rotation; the most negative eigenvalue of C over its largest is -4e-12, round-off. The split between mean and swirls changes with the rotation.
Numbers from the program (scale-free units): at t=8 the swirls hold 0.078 and the mean 0.493 without frame rotation, and 0.056 and 0.514 with Omega=0.5, out of the same total 0.571. Halving the time step leaves these unchanged to the digits shown.
Kill: an error in fact 1.

**Form 2, the resting state.** In a statistically steady state L C + C L^T = 0. [D] Then C sits only on shapes of L(U) that neither grow nor decay. A mean flow with a growing shape cannot last, since the smallest disturbance on that shape grows until it has changed U. So the mean adjusts until the occupied shapes are exactly neutral, and their sizes are whatever carries the drive: -<uv> = sum over neutral shapes a of A_a (-u_a v_a), with A_a >= 0 fixed by the mean balance.
Choices not forced: none in the law; which resting state is reached follows from the start. Without any disturbance C stays zero [D]: laminar flow is a solution, and turbulence needs a start.
Kill: a proof that no resting state exists and that the moving table settles to no statistics.

**Form 3, momentum current by its own account.** The stress obeys the usual exact account with production, pressure, viscosity and carriage by the mean; the hand-over among swirls by third products is absent by the claim, and no stand-in for it is added.
Written out for the plane channel with frame rotation Omega about z, at one height:
d<uv>/dt = -<vv> (U' - 2 Omega) - 2 Omega <uu> + pressure term + viscous term.
[D] The first two parts show how rotation enters: it weakens or strengthens the current according to its sign against the shear, with no added coefficient. Pressure needs the two-place table, which is why C is kept at separate places.
Kill: an account of a computed flow in which the third products are as large as the production.

## Limits
Wall: swirls obey no slip and div u = 0, so uv ~ y^3 [D]. Zero stress: C need not vanish there. No shear and no drive: swirls decay by viscosity; nothing is fed [D]. No viscosity: Form 1 holds as written. A uniform ride changes only the phase of each shape and leaves C unchanged in a rideable box [D]; a turning frame enters through 2 Omega exactly. Plain uniform shear: a single shape grows and then turns away, so lasting swirls there need the walls or a start that keeps supplying shapes [D].

## One prediction that would surprise
[G] In a resting state the momentum current of a channel is carried by a few exactly neutral wavelengths along the stream, not by a continuum: making the box longer adds no new carrying wavelength beyond those, however high the Reynolds number.

## Reach, 2-D and 3-D
Wall layers, channels, rotating and curved walls: the law applies as written. Jets, wakes, mixing layers: the same with the stream direction treated as slowly varying [G]. 2-D is the same table with one averaging direction. A flow with no unchanging direction keeps only a time or ensemble average, which is a weaker reading.

## What would kill the core
A computed turbulent flow in which leaving out the direct swirl-on-swirl push changes the mean profile by order one, with everything else kept. Small-size hand-down is the obvious place to look.

## Missing
No mean profile has been computed, so the log law is neither shown nor refuted. Nothing hands energy down from size to size except viscosity and the mean's own shearing, so spectra may be badly wrong at high Reynolds number. The averaging direction is weak where the geometry has none.
Also missing: a statement of which resting state is reached when several exist, and a count of how many shapes are needed before the answer stops moving.

## Routes set aside
- Giving each pair a common drain to stand for the missing push: needs a rate that nothing fixes.
- Holding the mean fixed while the table grows: the energy account then no longer closes.
- Keeping only C at x = x': pressure needs the neighbours, so the law no longer closes.

## Not checked
No wall flow solved and no data compared; the program above checks the energy and sign statements only. The literature was not searched.
