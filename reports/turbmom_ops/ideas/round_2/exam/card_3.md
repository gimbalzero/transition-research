# Card 3

## 1 The physical claim

The reach of an eddy at a height is set not only by its distance to the wall. It is cut by the fraction of the wall's stress that is left at that height. Momentum carried towards the wall acts like tension on a line: where the line is taut a disturbance travels far along it; where part of the tension has been let out before it arrives, the disturbance dies sooner. A force between the point and the wall takes tension out, and in a pipe the line is also spread over a shrinking area as one moves inwards. A shorter length means a lower eddy viscosity and a higher mean shear for the stress that remains.

The assumption replaced is that the mixing length at a wall distance y+ is the same function of y+ whatever the stress does.

Nothing happens on a flat plate in this picture, because its tension is nearly whole through the wall layer. A force between the point and the wall is what takes tension out in a channel or a pipe.

## 2 Everyday picture

A clothes line. Pulled tight, a flick at one end runs far along it. Let some of the pull out and the same flick dies close to your hand. How far a shake reaches depends on the pull left at that place, not on how long the line is.

## 3 The law handed in

Wall units throughout: lengths in nu/u_tau, stresses over the wall stress. S = dU+/dy+, t(y) is the total stress, S + (-uv) = t, y is the distance to the wall, h is the channel half height, pipe radius or boundary-layer thickness in wall units (its friction Reynolds number). a(y) is the area ratio: 1 on a flat wall, 1 - y/R inside a pipe.

    q = y^2 |t|                                       (a patch's own Reynolds number, squared)
    M = 0.160801 y^2 (1 - exp(-sqrt(q / 635.04)))^2 * min(|t|, 1)^1.278 * a^0.704
    S = 2 t / (1 + sqrt(1 + 4 M |t|))                 (that is, S + M S |S| = t)

M is the square of a mixing length. Everything is read at the point itself; no height is picked out.

- **Channel:** t = 1 - y/h, a = 1.
- **Pipe:** t = 1 - y/R, a = 1 - y/R.
- **Flat plate:** t is the total stress of the station, a = 1.
- **Two walls with unequal stress:** each wall has its own region up to the zero of the stress and its own wall units.

## 4 Constants

| constant | value | bracket | where it comes from |
|---|---|---|---|
| 0.160801 | 0.401 squared | none | the usual slope of the length |
| 635.04 | (25.2 squared) | none | carried over unchanged from an earlier fit; not derived, not refitted |
| 1.278 | power on the tension | none | from the same earlier fit |
| 0.704 | power on the area | none | from the same earlier fit |

**No constant is set** on the bulk velocity of the channel at Re_tau 5186 or anywhere else; the author names none and gives no bracket. The price is that the law is not tuned to zero friction error anywhere. This does not mean there are no constants: four numbers come from data by way of the earlier fit, one shape is borrowed (the exponential damping), and two choices are made here: to cut the size of the length by the tension, and to cap it at 1. The cap keeps a stress larger than the wall's from lengthening the size of an eddy, though it may still weaken the damping.

What each piece is for: the power on the tension is the idea, and without it the damping and local balance see the falling stress far too weakly. The cap holds the far-wall size finite as the wall stress goes to zero. The damping is the ordinary one in the patch's own Reynolds number, so it too reads the local stress. The area factor alone separates a pipe from a channel and asks nothing about the flow's name.

What would fix the power on the tension: how the correlation length of the wall-normal motion at fixed y+ changes when only the stress above is changed, at one Reynolds number. No such measurement is known to the author.

## 5 Other forms, in brief

- **Tension as the velocity of the patch:** M times min(|t|, 1), so the length goes as the root of the tension. This is the clean reading of a wave speed on a line, but it fits worse. Dropped.
- **Mean tension from the wall up to y** in place of the local value, with the power 1.278. A try at mending the lack of evenness. Dropped: worse, since the mean is tauter than the local value; some channels get the wrong sign.
- **The law without its idea:** M with no tension factor, the damping and local balance alone. Reference only; far too little.

## 6 Exact limits

- Exact: S + (-uv) = t.
- At constant stress on a flat wall the law is the base length with exponential damping.
- A local law: a change of stress above a height does nothing below it.
- Where the stress exceeds the wall's, the size factor is held at 1.
- Where the stress vanishes, as at a channel's centre, the length goes to zero.

## 7 Zero wall stress, thin cylinder, stress rising outward

- **Zero wall stress:** in wall units of the pressure rise, the cap holds the size factor at 1 and the damping reads y sqrt|t| / nu. The length is finite and nothing diverges. No such layer was solved.
- **Thin cylinder** (t = R/(R + y), a = 1 + y/R): the area acts twice and in opposite directions, and the length is shortened. The author states that for the smallest radius it is too short and that the shortening grows with height where the reported observation speaks of similar values. Nothing was set on it.
- **Stress rising outward** (flat wall): the size is capped, the damping is weaker and the length is longer than at constant stress.
- **Turning frame:** the law does not see rotation; a gap. **Jet and far from walls:** no wall, no length; no law written.

## 8 Pipe against channel

The area term a^0.704 on the squared length. At equal stress and h it is the only difference: ln(l_pipe / l_channel) = 0.352 ln(1 - y/h). It is read where the point is.

## 9 Weaknesses the author states

- Evenness, the largest fact after the rise of the shear itself, is missed below y+ 30: near the wall the tension is still nearly whole, so a power of the local tension has nothing to work with. The assumption that fails is locality. A mend would need the line to feel tension from above, which is no longer this core.
- The power on the tension is a number with no reason in the picture. A line's wave speed goes as the root of its tension, and that form is worse.
- Four numbers from data, none derived here.
- Nothing outside the wall layer: at a channel's centre the length goes to zero, which no measurement supports.
- In channels at very low Reynolds number only part of the measured rise is obtained.
- The pipe's extra shortening is missed below y+ 20.
- The law is close to a re-writing of what many modifications of the mixing length do; its content is the claim that they should depend on the tension.

## 10 What would kill the form, what would kill the core

- **Form:** a layer forced only within half the height (E2 of the starter) showing a clear rise of the shear at y+ 5; or a simulated channel near Re_tau 100 whose shortening at y+ 5 is confirmed equal to that at y+ 30 by a second group.
- **Core:** a flow with the stress lowered by a force between the wall and y+ 40, pipe or channel, in which the length at y+ 40 does not shorten.
- **The area part:** a pipe against a channel at equal stress near Re_tau 181 with the full difference already at y+ 5.
