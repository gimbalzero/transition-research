# Card 4

## 1 The physical claim

The motion at one height is fed by what is produced at other heights. Every layer acts as a source; what a given height receives is the sum of what reaches it, and the reach has a fixed width in wall units. Where the sources around a height are weaker than in a layer of constant stress that goes on for ever, that height is supplied less, its eddies are shorter, and the mean shear has to rise to carry the stress that is left. The claim replaces the idea that the mixing length at a height is set by that height and its local stress alone. The loudness of a source is taken to be its turbulent production.

## 2 Everyday picture

A hall in which many people talk. What you hear where you stand is not only your neighbour but everyone within earshot. If the people some way off fall quiet, your spot is quieter too, although nothing right beside you has changed. A wall that reflects sound adds a mirrored copy of the talkers. The strength of what is heard at one spot, compared with what would be heard there in an endless hall where everyone talks equally, says how much that spot is supplied. Because the voices carry over a set distance, spots close to each other are supplied nearly alike, which is why the shortfall is nearly the same across the layer near the floor.

## 3 The law handed in

Wall units throughout: lengths in nu/u_tau, stresses over the wall stress. S = dU+/dy+, tau(y) is the total stress, S + (-uv) = tau, y is the distance to the wall, h is the channel half height, pipe radius or boundary-layer thickness in wall units (its friction Reynolds number).

Three steps, solved together by iteration.

1. Load (loudness of the sources): Q(y) = kappa y P(y) / u_s, with production P = (-uv) S = (tau - S) S, and u_s the largest value of sqrt|tau| on the wall normal (u_s = 1 in channel and pipe).
2. Field equation: Phi - L^2 Phi'' = Q, with no flux at the wall (Phi' = 0 at y = 0), and no flux at the far end of a domain that reaches well beyond the flow (the script uses a uniform grid to the larger of 3000 and twice the edge plus 20 L, 12001 points).
3. Share: r(y) = Phi(y) / Phi0(y), where Phi0 is the solution of the same equation for a flat layer at constant stress tau = 1 with no edge (load from the base law below). r is clipped at zero from below and is 1 at y = 0.

Length and shear:

    l0 = kappa y (1 - exp(-y / A))
    l  = l0 r
    S + l^2 S |S| = tau,   that is   S = 2 tau / (1 + sqrt(1 + 4 l^2 |tau|))   where tau > 0, and S = 0 where tau <= 0

How the load is continued beyond the flow:

- **Channel** (tau = 1 - y/h): the load for h < y < 2h is the mirror image of the near half, Q(y) = Q(2h - y); it is zero beyond 2h.
- **Pipe** (tau = 1 - y/R): the load is zero for y > R.
- **Flat plate:** tau(y) is the total stress of the station, as given; the edge is taken at 1.6 h (h = friction Reynolds number), the stress is zero beyond the end of the given profile, and the load is zero beyond the edge.

The iteration replaces S by the mean of old and new until the largest change is below 1e-6.

## 4 Constants

| constant | value | bracket | where it comes from |
|---|---|---|---|
| A | 23.9 | 18 to 30 (limits of the search) | **the one constant set on the bulk velocity of the channel at Re_tau 5186** |
| L | 25 | tried from 15 to 40 | chosen after sight of the low-Reynolds data; nothing in the picture gives it |
| kappa | 0.40 | none | assumed |

Also chosen: the power one of the share on the length (after sight), and production, not stress, as the loudness (after sight). Assumed: u_s as the velocity unit; the exponential damping factor; local balance. The field equation with a fixed width has the shape of an equation borrowed from another proposal.

## 5 Other forms, in brief

- **Sum over heard heights, one factor per height.** (y d/dy)^2 Phi - 16 Phi = -16 Q, the same as Phi(y) = 2 * integral of Q(y') min(y/y', y'/y)^4 dln y'; the reach grows with height; l = l0 Phi/Phi0. Not handed in: the shortening it gives is uneven with height.
- **The same with one factor for the whole layer:** lambda = (integral of Phi dln y) / (integral of Phi0 dln y) over y+ 10 to 40, l = lambda l0. Even by construction, but the evenness is imposed, and the two ends of the band are chosen numbers. The band factor is borrowed from another proposal.
- **Coherent sources:** amplitudes add, Phi = integral of min(r, 1/r)^2 sqrt(Q) dln y'. Not handed in: the effect in a channel is weak, although this power has the best defence.
- **Intensity on the viscosity:** nu_t = nu_t0 r instead of l = l0 r. This is the one reading that can be defended (independent sources add in mean square), and it gives too little in a channel.
- **Silent floor:** sources below a chosen height do not count. Gives evenness, but the height is a free dial.
- **Pipe by images in a circle, or a field equation with a ring term** in place of the flat-wall sum. Not handed in: no geometry calculation produced the pipe's extra shortening.

## 6 Exact limits

- Exact: S + (-uv) = tau.
- In a flat layer at constant stress with no edge, Phi = Phi0 by definition, so r = 1 and the law is the base law l = l0.
- Sources well inside a distance L of a height are all heard nearly alike, so the share is nearly flat below L.
- Wall behaviour, behaviour far from walls and frame invariance: not stated.

## 7 Zero wall stress, thin cylinder, stress rising outward

- **Zero wall stress:** u_s is the largest stress of the column, so the damping and the share stay defined; the share is set by the sources higher up. L then has to be measured in units of that velocity.
- **Thin cylinder** (flow along it): the stress falls quickly because the area grows, so the sources are weaker and the length is shorter than at high Reynolds number. The effect of a convex wall on the reach itself is not computed, and nothing was set on this case.
- **Stress rising outward:** the sources above are louder, the share exceeds one and the length is longer. Its size is untested.

## 8 Pipe against channel

No term knows the area or the curvature of a pipe: the field equation is that of a flat wall. The one difference between the two geometries is the continuation of the load: a channel has the mirror image of its other half beyond the centre plane, and a pipe has no source beyond its radius.

## 9 Weaknesses the author states

- L is a second number, chosen after sight, and the size of the channel effect depends strongly on it. Nothing in sound or images gives it.
- The first power of the share on the length has no acoustic or image argument; it was chosen because its size fits.
- The law has moved away from its starting picture: the reach no longer grows with height.
- The pipe is heard as a flat wall, so the extra shortening of a pipe at low Reynolds number is not explained; honest geometry calculations gave nothing or the opposite.
- The plate is affected where little or nothing is observed, and plate friction is poor.
- The common place from which all near-wall heights are supplied is not derived from the field equation.

## 10 What would kill the form, what would kill the core

- **Form:** simulations in which the near-wall shortening at low Reynolds number grows from y+ 5 to 40 by more than the run-to-run scatter for a reason other than the width; or a plate at low Reynolds number that shows no rise at all where the law gives one; or a derivation showing that no fixed width of this size in wall units can exist.
- **Core:** a near-wall layer (below about y+ 40) that keeps its length whatever surrounds it.
