# Card 8

## 1 The physical claim

A patch of fluid can keep itself turning only if its own Reynolds number is large enough: its height times the velocity that its local stress sets, over the viscosity. Climbing from the wall, there is a first height at which a patch passes this number. Everything below that height is the lower end of motions that start there. It takes its measure, how hard it is stressed and how much area there is at that radius, from that height and not from where it happens to be. Above it every height is its own master. Where the stress falls between the wall and that height, all the motions below are weakened together and the mean shear rises.

The assumption replaced is that every height in the wall layer reads the stress where it stands.

In a high-Reynolds channel the two readings agree, because the stress hardly changes between the wall and the first such height. At low Reynolds number that height lies where the stress is well below the wall's, so the motions under it are fed less than their own local stress would suggest.

## 2 Everyday picture

A ladder leaning against a wall with loads hung on it. The lowest steps cannot carry their own weight; they hang from the first step that can. If that step is weakly loaded, everything hanging under it is weak in the same proportion. Steps higher up stand on their own and answer only to their own load, wherever the steps below happen to be.

## 3 The law handed in

Wall units throughout: lengths in nu/u_tau, stresses over the wall stress. S = dU+/dy+, t(y) is the total stress, S + (-uv) = t, y is the distance to the wall, h is the channel half height, pipe radius or boundary-layer thickness in wall units (its friction Reynolds number). a(y) is the area ratio: 1 on a flat wall, 1 - y/R inside a pipe.

    holding height  z = lowest y with  y sqrt(|t(y)|) = R1
                    (if no height reaches this, z = the height where y sqrt|t| is largest)
    read at         b = max(y, z)
    length          l = 0.401 y (1 - exp(-y sqrt(|t(b)|) / R1)) * min(|t(b)|, 1)^0.639 * a(b)^0.352
    shear           S + l^2 S |S| = t,   so   S = 2 t / (1 + sqrt(1 + 4 l^2 |t|))

The `y` in the length and in the exponent is the patch's own height; only the stress and the area ratio are those of the holding height.

- **Channel:** t = 1 - y/h, a = 1.
- **Pipe:** t = 1 - y/R, a = 1 - y/R, with h = R.
- **Flat plate:** t is the total stress of the station, a = 1.
- **Two walls with different stresses:** each wall has its own region up to the zero of the stress, its own wall units and its own holding height.

## 4 Constants

| constant | value | bracket | where it comes from |
|---|---|---|---|
| R1 | 25.067 | 24 to 27 | **the one constant set on the friction of the channel at Re_tau 5186** |
| 0.401 | 0.401 | none | the usual slope of the length |
| stress power | 0.639 | none | carried over unchanged from an earlier fit; not derived, not refitted |
| area power | 0.352 | none | from the same earlier fit |

The exponential damping factor is a borrowed shape. R1 appears twice, in the holding height and in the damping, and that double use is an assumption. The borrowed numbers are not free of data.

Assumed: (a) there is a sharp holding height; (b) the motions below it share its stress and its area ratio; (c) the number that defines it equals the damping number; (d) a length, with local balance between length and stress.

## 5 Other forms, in brief

- **Holding number different from the damping number:** holding height at y sqrt|t| = k R1 with k = 0.75 or 1.25, R1 refitted. Kept only as a sensitivity: the results depend strongly on k.
- **The holding height speaks to the damping only,** and the size factor min(|t|,1)^0.639 a^0.352 is taken locally. Dropped: the shortening is far from even with height.
- **A fixed height** y+ 40 in place of the holding height. Dropped: poor fit.
- **The law without its idea** (the wall's own stress read everywhere, area local): reference only; it has the wrong sign at low Reynolds number.

## 6 Exact limits

- Exact: S + (-uv) = t and the wall behaviour.
- At high Reynolds number the stress hardly changes between the wall and the holding height, so reading there or locally agrees.
- A holding height exists in a channel or pipe only if h is at least (3 sqrt(3)/2) R1, about 65. Below that the formula stays finite and does not give a laminar flow.
- Uniform motion of the observer changes nothing, since the law uses distance, stress and area.

## 7 Zero wall stress, thin cylinder, stress rising outward

- **Zero wall stress:** measured in wall units of the pressure rise, the holding condition has a solution at a finite height, the cap in the stress factor is reached, and the length stays finite near the wall. Nothing diverges. No such layer was solved.
- **Thin cylinder** (t = R/(R + y), a = 1 + y/R): the length is strongly shortened, which for the smallest radius the author states is far stronger than a reported observation. The law cannot tell stress lost to a larger area from stress lost to a force. Nothing was set on this.
- **Stress rising outward** (flat wall): the holding height is lower, the stress read there is larger than at the wall, the damping is weaker and the near-wall length is longer.
- **Turning frame:** nothing on rotation. **Jet:** no wall, so no lowest holding height; no formula. **Far from walls:** not stated.

## 8 Pipe against channel

The area ratio at the holding height, a(b)^0.352, in the length. Below the holding height it is the same at every height. Without it the pipe would be the channel.

## 9 Weaknesses the author states

- The holding height is a corner. Nothing in nature is that sharp, and the data show no step between y+ 30 and 40, while the law's shortening jumps just above the holding height. A soft form would need a second number.
- The double use of R1 is a choice and the results are sensitive to it. A form with that much leverage on a chosen ratio needs the ratio derived, and it cannot be derived.
- Three borrowed numbers. The idea is one sentence; the law around it is not the author's.
- No outer length: the length goes to zero at the centre line, so the centre velocity will be too high. The outer profile was not compared with data.
- The thin cylinder.
- Nothing is said about which motions carry the hanging: only about means, so no fluctuation can be sorted to test it.
- Pipes at higher Reynolds number come out a little high, and plates rise slightly where the data fall slightly.

## 10 What would kill the form, what would kill the core

- **Form:** a layer forced only within half the height (E2 of the starter) showing far less rise in the buffer layer than the law gives; or a channel at very low Reynolds number whose shortening is not even below y+ 30.
- **Core:** a correlation between motions at y+ 10 and 30 that does not change with Reynolds number; or a flow in which the stress between the wall and y+ 25 is changed, the stress at y+ 30 held, and the near-wall length follows the local value.
- **The pipe term:** a pipe and a channel at equal stress near Re_tau 181 whose lengths differ at y+ 30 but not at y+ 5.
