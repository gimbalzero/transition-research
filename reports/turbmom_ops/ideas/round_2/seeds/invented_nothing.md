SEEDER REPORT  source=invented from nothing  by Zofia

Four seeds, different in kind: a statistic of paths (1), a geometry of surfaces (2), a kernel with a misplaced centre (3), a splitting of the vorticity by origin (4). Nothing was read or searched, and no formula was evaluated on the tables; where I use them I only compare printed numbers. Wall units throughout (viscosity = 1, friction velocity = 1). P is minus the mean pressure gradient: 1/h in a channel of half height h, 2/R in a pipe of radius R. [EXACT] = derived by two routes, for statistically steady flow that is homogeneous along the wall. [CLAIM] = the physical assertion.

================================================================
SEED 1. ABSENCE: the room behind a level
================================================================

CORE. Fluid that leaves a level near the wall comes back to it. How long it stays away on average is fixed by one thing besides the traffic: how much room there is behind the level. When the stress falls quickly there is little room behind every near-wall level, so fluid comes back early, among the same neighbours it left with, and starts fewer new trips. Fewer trips carry less stress, and the mean shear has to carry the rest.

EVERYDAY PICTURE. A village with one gate. If the country outside is large, those who leave return late, one by one, with news. If outside there is only a small yard, they return soon, in the same groups, and nobody inside is stirred to go out. The gate sees fewer passages, though each passage may bring as much as before.

DEFINITION.
In: a steady flow and its fluid paths; a level y.
Do: record each upward crossing of y by a fluid particle and pair it with that particle's next downward crossing. This is one trip. Note its duration T and its gain D = u(coming down) - u(going up).
Out: N(y), the number of upward crossings per unit area and time; the joint distribution of T and D; and the "company" C(y), the fraction of particle pairs less than about ten wall units apart at departure that are again that close at return (the "ten" is a convention).

[EXACT] a. N = <|v|>/2.
[EXACT] b. -uv(y) = N * mean(D). Turbulent stress is trips times gain per trip.
  Route 1: <uv> is upward minus downward flux of u, with equal mass both ways, and the "next downward crossing" map carries the up-crossing measure onto the down-crossing measure.
  Route 2: integrate Du/Dt along each trip and sum. In the channel this gives P(2h - y) from the pressure gradient, -1 from the far wall and -S through the level. The total is 1 - y/h - S, which is -uv.
[EXACT] c. N * mean(T) = (volume above the level)/(area of the level). In the channel this is 2h - y (both halves count); in the pipe it is (R - y)/2.
  Route 1: return-time counting for a volume-preserving motion.
  Route 2: the pressure-gradient term in (b) is P*N*mean(T). In the pipe the whole force on the core inside the level is P(R - y)/2 per area, which is 1 - y/R.
[EXACT] d. Trips below the level have mean duration (volume below)/(N * area), which is y/N at a flat wall. N vanishes like y^2 at the wall, so trips below last ever longer as y goes to 0.
[EXACT] e. In any closed straight duct, volume per wetted wall area = (mean wall stress)/P. Little room and a strong pressure gradient are one and the same fact.
[CLAIM] f. Early return means high company C. High company means that the returning fluid displaces few strangers and launches few trips. N falls; the gain D is held.

WHAT IS CARRIED ALONG THAT NOBODY COUNTS. The time of absence, and the company kept during it. Given up: that turbulent transport at y is decided by the state of the fluid near y.

HOW IT SPEAKS TO THE FACTS.
- B, sign: faster falling stress is less room (e), earlier return, fewer trips, larger S.
- B, same share at y+ 5 to 40: the room behind the level is h or R minus a little, nearly one number for all these heights. One cause for all.
- vv+ and -uv+: in the table the log fall of vv+ is slightly more than twice that of -uv+, in channel and pipe. If N follows the root-mean-square of v (assumed; the shape of the distribution could change), the stress falls about as the number of trips does and the gain per trip stays nearly put. That is the pattern in (f).
- Channel against pipe at equal Re_tau: the pipe has less room behind each level, so it has the larger rise.
- Flat plate: the room above is unbounded and open. Part of the fluid never returns, and strangers from outside replace it. Company is low and there is no rise.
- A: every level has two clocks, y/N below and (room)/N above. As the room grows without limit only the lower clock keeps a finite mean. The shape at constant stress is then the shape of N(y) and D(y) with infinite room. [CLAIM]
- Meaning elsewhere: at zero wall stress, trips, room and gain are all still defined. On a curved wall, use surfaces of constant distance. Far from walls, use any fixed closed surface. A steadily moving observer sees the same D. A turning observer must add to D the Coriolis term, twice the turning rate times the displacement during the trip.

WHAT ONE WOULD SEE. In paths followed at Re_tau 180 against high Re_tau: the distribution of T loses its long tail; C(y) goes up at all heights from 5 to 40 by a similar share; N goes down; mean D hardly moves. Upward launches at y+ 10 to 20 follow arrivals of fluid with long absence, and seldom follow arrivals of fluid with short absence.

WHERE THE PICTURE BREAKS. At equal pressure gradient (R = 2h) the room behind the level is about h in the pipe and 2h in the channel. By mean room alone the pipe should rise more; in the table it rises less. If only the near half of the channel is counted the two rooms are equal, and the picture then gives no difference. Between sliding plates the room is finite while the stress is constant; there the far wall gives returning fluid a large gain, and mean room does not describe the case.

RESEMBLANCE. Return-time theorems for measure-preserving motion; residence time in chemical reactors; path histories in the old mixing-length argument. Different here: the stress is written exactly as trips times gain, the room behind the level sets the mean absence, and the active variable is who comes back together.

================================================================
SEED 2. THE BOOK: shear as stress divided by crease
================================================================

CORE. On a surface of constant u there is no turbulent stress at all; everything crosses by viscosity. Turbulence only creases these surfaces, and the shear is low because the surfaces are creased. The surfaces near a wall are creased together, like the pages of one book, and the outer pages hold the crease open for the inner ones. Where the stress falls outward the outer pages relax, the whole book flattens by one share, and the shear rises.

EVERYDAY PICTURE. Fold a thick book of soft pages into a wave. No page inside is waved on its own account; each keeps its wave because the pages over it do. Weaken the outermost pages and the whole stack settles flatter, the innermost by the same share as the rest.

DEFINITION.
In: snapshots of u, with the wall at rest, and of the pressure.
Do: for each value c > 0 take the surface {u = c} and the fluid {u < c}. Per unit wall area compute
  V(c) = volume of {u < c},
  E(c) = integral of |grad u| over the surface (the viscous stress crossing it),
  a(c) = area of the surface,
  Q(c) = integral of dp'/dx over {u < c}.
Average over snapshots.
Out: the sorted shear S*(c) = 1/V'(c), which is the shear after all fluid has been stacked in order of its u, and the crease K(c) = E(c) * V'(c).

[EXACT] a. E(c) = 1 - P V(c) + Q(c).
  Route 1: the mean of D/Dt of min(u - c, 0) is zero; insert the momentum equation; the advective term leaves nothing.
  Route 2, as a check on smooth unidirectional flow: in the channel it returns S = 1 - y/h. In the pipe V = (R^2 - r^2)/(2R) and E = (r/R)S, and it returns S = r/R. Both are correct.
[EXACT] b. S* = E/K, and for each snapshot K >= a^2. (Cauchy-Schwarz on the surface, with V' = integral of 1/|grad u| over it.) With averages taken separately, mean(E)*mean(V') >= (mean a)^2 follows by the same inequality applied over surface and snapshots together.
[EXACT] c. At a flat wall a sheet that separates wall from core has a >= 1, so K >= 1, with equality only for a flat sheet of uniform gradient. In the pipe the smooth value is K = (r/R)^2: the pages themselves get smaller inward.
[EXACT] d. The integral of E(c) over all c is the total dissipation of u-gradients, <|grad u|^2> per wall area. For c < 0 (backflow) E lacks the wall term 1.
[CLAIM] e. Pages from the wall out to some page c_o are creased as one. The crease of the packet is set by what its outer pages carry, E(c_o), and passed inward as a common factor on K - 1.
[CLAIM] f. When E falls outward, K falls by more than E itself, so S* rises.

Note: S*, the shear of the sorted fluid, is not identical with S, the shear of plane averages. Both integrate to a full velocity range, but they distribute it differently. The seed's claims are made for S* and carried to S by claim.

WHAT IS CARRIED ALONG THAT NOBODY COUNTS. The area and the unevenness of the surfaces, and their nesting: that a crease in one surface is also a crease in its neighbours. Given up: the turbulent stress as a thing in its own right. In this description it does not exist; there is viscous stress and there is folded surface.

HOW IT SPEAKS TO THE FACTS.
- B, sign: the pages lose stress outward, the packet opens, K drops, the shear rises.
- B, same share: one crease belongs to the packet, not to the page. The table's near-equal share from y+ 5 to 40 is the packet moving as one.
- Channel against pipe: two things act on the pages, stress falling outward and pages shrinking inward. At equal Re_tau the first is equal and the pipe has the second in addition: neighbouring creases are crowded together, touch and merge, and the pipe rises more. At equal pressure gradient the pipe's stress falls half as fast. It then rises less, provided the shrinking does less than the falling stress.
- Flat plate: close to the wall the stress hardly falls, so the outer pages of the packet still carry nearly everything, the crease is held, and no rise appears.
- A: no claim.
- Meaning elsewhere: at zero wall stress (a) holds with the 1 replaced by the actual wall stress. On a wall curved across the stream the same recipe holds per wall area. Far from walls, surfaces of any velocity component along a homogeneous direction serve. Adding a constant velocity shifts all labels c and changes no surface. A turning frame adds a Coriolis integral over {u < c}, of the same standing as Q.

WHAT ONE WOULD SEE. In snapshots, the surfaces u = 5, 8, 11 are creased at the same places, with crests above one another. The correlation of their heights is high and drops suddenly beyond some page: that page is c_o. At low Re_tau the crests are lower on all pages together, and before a crest disappears, the outer page flattens first and the inner ones follow. In the pipe one sees neighbouring crests merging sideways more often than in the channel.

WHERE THE PICTURE BREAKS. Q(c), the pressure force on the slow fluid, is not zero, and nothing in the book fixes it. Where u has backflow the surfaces u = c near zero touch or leave the wall and are no longer pages. In the core many surfaces are closed islands and there is no book.

RESEMBLANCE. Effective diffusivity on tracer coordinates, sorted density profiles in stratified mixing, the co-area formula. Different here: the sorted quantity is the momentum itself, which stirs its own surfaces and feels pressure; and the mechanism lies in the common crease of a packet, not in one surface.

================================================================
SEED 3. THE CENTRE INSIDE THE WALL
================================================================

CORE. The shear at y answers to the stress at all heights. One can compute the centre of gravity of this answer, "the height at which the shear at y listens". A shear that rises when the stress falls away is the same thing as this centre lying at negative height, inside the wall. The physical content: stress at y itself pushes the shear up, and stress further out stirs the fluid at y and pushes the shear down.

EVERYDAY PICTURE. A rod hangs level, with a heavy weight near its left end and a balloon further right. The upward pull of the balloon counts negatively, so the balance point can lie to the left of the whole rod, where there is nothing. The point is empty, and it is where the rod is balanced.

DEFINITION.
In: a layer at constant stress next to a flat smooth wall (sliding plates at large Re_tau, say).
Do: add a weak steady streamwise body force that depends only on y and is chosen so that the total stress is changed by a small bump at height y' and nowhere else (two thin opposite sheets of force). Wait, average, and record the change of the mean shear at y per unit area of the bump. A change of the wall stress itself is the limiting bump at y' = 0.
Out: the kernel G(y, y'), and from it
  G0(y) = integral of G over y',  G1(y) = integral of y'G over y',  Z(y) = G1/G0.
Z is the listening height.

[EXACT] a. G0 = S + (y/2) dS/dy, from the constant-stress profile alone.
  Route 1: S = tau * F(y sqrt(tau)); differentiate at tau = 1.
  Route 2: U = sqrt(tau) * f(y sqrt(tau)); differentiate in tau, then in y.
  Consequences: G0 = 1 at the wall; G0 = S/2 wherever S is proportional to 1/y; G0 > 0 exactly where y^2 S grows with height.
[EXACT to first order in 1/Re_tau, if the integrals converge] b. In a channel the stress is lowered by y'/Re_tau, so the change of S at y is -G1/Re_tau = -Z G0/Re_tau. Where G0 > 0, S rises if and only if Z < 0.
[EXACT] c. A local law, where S at y depends on the stress at y and on y, has Z(y) = y. So a local law whose shear grows with stress never gives B.
[EXACT to first order] d. For a pipe add the answer to wall curvature at unchanged stress, c(y)/R. The rise is (-G1 + c)/R in the pipe and -G1/h in the channel. "Pipe more at equal Re_tau" is c > 0. "Pipe less at equal pressure gradient" (R = 2h) is c < -G1. The two pipe facts together say 0 < c < -G1.
[CLAIM] e. G is a positive spike at y' = y plus a negative lobe at y' > y, and in the lobe G(y, y') = -S(y) g(y'): the outer stress speaks to all lower heights with one voice.
[CLAIM] f. The voice is stirring. Stress held at y' works on the shear there, and the motions it feeds reach down past y, where they carry momentum without being fed at y.

WHAT IS CARRIED ALONG THAT NOBODY COUNTS. A sign and a position: where a point listens. Given up: that influence has a positive weight, hence a centre inside the fluid.

HOW IT SPEAKS TO THE FACTS.
- B, sign: Z < 0, by (b).
- B, same share: the product form in (e). One number, the integral of g against the lost stress, multiplies S(y).
- Channel against pipe: (d) turns both facts into one inequality for one function.
- Flat plate: its stress stays near 1 close to the wall and falls only further out. If the lobe g sits where the plate's stress is still close to 1, the plate loses almost nothing there and shows no rise. So the plate says where the lobe is: near.
- A: the sum rule (a) ties the shape of the constant-stress layer to the weights. Spike plus lobe must add up to S + (y/2)dS/dy at each height. Where the lobe is strong, the profile must steepen towards S ~ 1/y^2; where it fades, the profile relaxes. The passage of l+/y+ over a maximum is, in this reading, a trace of the lobe. [CLAIM]
- Meaning elsewhere: the kernel can be measured round any steady state, including one with zero wall stress, a curved wall or no wall. Only the sum rule changes, and only its scaling step. Forces and shears are the same for every steadily moving observer; in a turning frame G depends on the turning rate as a parameter.

WHAT ONE WOULD SEE. Put the bump at y' = 40 and look at y = 15: the shear there falls while the stress there is unchanged, and v-fluctuations there grow. Move the bump down through y: the answer changes sign. For bumps at several y' > y, the profiles of (change of S)/S over y have the same flat shape and differ only in size.

WHERE THE PICTURE BREAKS. It is linear. The first-order rise goes like 1/Re_tau, and the channel table falls faster than that between 109 and 550. The low end of the table is therefore outside the linear picture, and there the centre Z itself moves with Re_tau. If the lobe extends far out with a slow tail, G1 has no finite value and Z does not exist.

RESEMBLANCE. Linear response functions, eddy-viscosity kernels, influence lines of beams. Different here: the object is a centre with signed weights, it has an exact sum rule from wall scaling, and fact B is restated as a location.

================================================================
SEED 4. PASSENGERS AND RESIDENTS
================================================================

CORE. A wall under a mean pressure gradient emits spanwise vorticity steadily, and exactly this amount crosses every height of a channel or pipe and is lost in the core. A wall without mean pressure gradient emits none on balance: its layer lives on vorticity that it keeps. The first layer has through-traffic, the second only residents. Passengers going out use the same motions that otherwise herd the residents to the wall; the herding weakens, less turbulent stress is built up, and the shear rises.

EVERYDAY PICTURE. A sheepdog holds a flock against a fence. Now a steady file of other sheep must be let through from the fence to the open field, by the same dog. The flock near the fence is looser in its order and denser in its number: those kept, plus those on their way.

DEFINITION.
In: a stored velocity field over a time window of length W.
Do: with the velocity taken as given, the vorticity equation is linear in the vorticity. Carry three fields, each obeying it with stretching and viscosity, that add up to the true vorticity:
  old: the vorticity present at the start, with no emission at the wall;
  passengers: zero at the start, with the uniform mean emission P at the wall;
  residents: zero at the start, with the actual emission minus its mean.
(Emission = the tangential viscous flux at the wall, set by the wall pressure gradient.)
Out: at the end of the window, averaged, the three parts of the mean shear, S = S_old + S_pass + S_res, as functions of y and W; and the turbulent carriage of each part through each height.

[EXACT] a. The outward flux of mean spanwise vorticity (of S = -omega_z) through every height is P, in the channel and in the pipe. Viscosity carries -dS/dy of it in the channel, and minus (1/r)d(r omega)/dr with the matching sign in the pipe; turbulence carries the rest.
  Route 1: average the vorticity equation.
  Route 2: the mean momentum equation is itself this statement, with <v omega_z - w omega_y> written for the divergence of the stress.
[EXACT] b. In a channel, turbulence carries vorticity INWARD at the rate B(y) = -dS/dy - P = d(-uv)/dy wherever -uv grows with height, and -uv(y) is the integral of B from the wall to y. Turbulent stress is accumulated herding.
[EXACT] c. At the wall of a flat plate without pressure gradient, and at both walls of sliding plates, the mean emission is zero. Hence S_pass = 0 there for every W. In the plate the outward flux at height y equals the local fall of stress and starts from zero.
[EXACT] d. The three-way split holds for each finite W, by linearity. The passengers' field stays free of divergence and has no wall-normal component at the wall, because the emission is uniform.
[CLAIM] e. Passengers leave mostly by the outgoing motions and lower B by more than their own number. So -uv is smaller and S larger at every height the traffic crosses.

WHAT IS CARRIED ALONG THAT NOBODY COUNTS. The origin of the shear: whether a piece of it is staying or on its way through. Given up: that two layers with the same local shear and nearly the same stress are in the same condition.

HOW IT SPEAKS TO THE FACTS.
- B, sign: faster falling stress in channel or pipe is more traffic, weaker herding, more shear.
- B, same share: the traffic is the same through every height, by (a). A cause that does not depend on y sits behind an answer that hardly depends on y.
- Flat plate: no emission at the wall, no passengers from it, no rise. Here the pressure gradient, not the thickness of the layer, is what counts; the plate at 252 and the channel at a similar Re_tau differ just in this.
- Pipe at equal Re_tau: twice the emission at equal stress, so the larger rise.
- Pipe at equal pressure gradient: equal emission. The passengers are rings that shrink on their way in, and without viscosity a shrinking ring loses vorticity in proportion to its radius. Each passenger weighs less on the way, and the pipe rises less. [CLAIM; the ring rule is EXACT for smooth axisymmetric flow without swirl or viscosity]
- Statement 5 is respected: the pressure gradient enters only at the wall and only in the mean emission.
- A: with no traffic, viscosity's outward leak -dS/dy is balanced at every height by herding alone. The shape at constant stress is the shape of a flock held without gate. [CLAIM]
- Meaning elsewhere: emission has its meaning at zero wall stress, where P alone is left, and on curved walls, where a curvature term joins it. In a pressure rise the emission changes sign: the wall takes in, and the traffic runs backwards. Far from walls, replace the wall by any surface and count what crosses. A steady translation changes nothing; a steadily turning frame adds a uniform vorticity, which has no gradient but is stretched, so the split is to be made with the vorticity of the non-turning frame.

WHAT ONE WOULD SEE. Marked passengers in the channel at 180 found mainly in outgoing, slow fluid between y+ 5 and 40. B(y) reduced where they are found, not elsewhere. Adding a body force that mimics a pressure gradient while the walls slide so as to keep the wall stress: the passengers appear and the shear rises.

WHERE THE PICTURE BREAKS. The fluid does not know the colours; the motion depends only on the sum, so the split describes origin and is not a force of its own. For long windows the coloured parts may grow by stretching while their sum stays bounded. The split is then a statement about window W, and no value for infinite W is asserted. The traffic itself scales as 1/Re_tau, while the table's rise in the channel falls faster.

RESEMBLANCE. Vorticity creation at walls by pressure gradients; Taylor's vorticity transfer; vortex traffic across a superfluid channel; the induction equation for a magnetic field. Different here: the shear is divided by origin into through-going and kept parts, and the claim concerns what the traffic does to the keeping.

================================================================
CORRECTIONS MADE ON THE SECOND PASS
- Seed 1: the room behind a channel level is 2h - y, since trips may cross the core; at first I had h - y. This is why the equal-pressure-gradient statement now stands under "breaks".
- Seed 2: K >= 1 holds at a flat wall only; the pipe's smooth value is (r/R)^2.
- Seed 3: positivity of G0 is conditional on y^2 S growing with height, and is now stated so.
- Seed 4: the split was first written for infinite time; it is exact for finite windows only.
End of report.
