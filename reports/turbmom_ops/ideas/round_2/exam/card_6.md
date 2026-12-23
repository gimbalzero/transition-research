# Card 6

## 1 The physical claim

The layer next to the wall is creased as one. Surfaces of constant mean velocity are stacked like sheets, and the crease of the sheets below a certain height is held from outside: by the force that passes through one sheet some way up, shared over the wall area of the sheet that receives it. All sheets below the holding height get the same share. The eddy viscosity of the whole inner layer is multiplied by this one factor, so where the force at the holding height is less than at the wall, the eddies are weaker everywhere below it and the mean shear rises.

The starting idea has the outer sheets holding the inner ones by the force that passes through them, in proportion to that force (linear), and per unit area of what receives it.

## 2 Everyday picture

A thick stack of paper pressed into folds by a weight that rests on one sheet some way up. The sheets under it cannot fold more deeply than that weight makes them, whatever their own position in the stack. Where a curved stack gives a sheet less or more area than the holding sheet, the same force is spread over more or less paper, and the folds change in proportion.

## 3 The law handed in

Wall units throughout: lengths in nu/u_tau, stresses over the wall stress. S = dU+/dy+, tau(y) is the total stress, S + (-uv) = tau, y is the distance to the wall, h is the channel half height, pipe radius or boundary-layer thickness in wall units (its friction Reynolds number). a(y) is the area per unit wall area at height y: 1 on a flat wall, 1 - y/R in a pipe.

1. Holding height: y_o = 40, or h if h is smaller. In general the height at which y_o sqrt(largest |tau| between 0 and y_o) = 40.
2. Share: g(y) = tau(y_o) a(y_o) / a(min(y, y_o)), not below zero, with tau measured over the largest stress up to y_o (which is the wall stress in the three geometries here; the script uses tau as given).
3. e = min(max(y - y_o, 0) / h, 1),  F = (2 - e)(3 - 4 e + 2 e^2) / 6,  D = 1 - exp(-y / 26)
4. K - 1 = g ( sqrt(1 + 4 (kappa y F D)^2) - 1 ) / 2,   and   S = tau / K

- **Channel:** tau = 1 - y/h, a = 1.
- **Pipe:** tau = 1 - y/R, a = 1 - y/R.
- **Flat plate:** tau is the total stress of the station, a = 1.

## 4 Constants

| constant | value | bracket | where it comes from |
|---|---|---|---|
| kappa | 0.4185 | 0.39 to 0.45 (limits of the search) | **the one constant set on the bulk velocity of the channel at Re_tau 5186** |
| holding height | 40 | none | chosen after sight; it is also the height where the surfaces are most creased in low-Reynolds flows |
| power of the share | 1 (linear) | none | chosen after sight |
| damping number | 26 | none | taken from the literature, with the square-root form |
| F | polynomial above | none | a published outer shape |

Structures chosen after sight: the area of the receiving sheet, F counted from y_o, and the square-root form over the plain square of the damping.

## 5 Other forms, in brief

- **Sheet at y+ 70 with a square root:** g = sqrt(tau(70)), with or without area factors. Close to the law handed in for channels, since both amount to one length times the stress slope; with a receiving-area factor it lets a layer forced only near the wall go laminar.
- **Leaning integral:** g taken from an average of sqrt(tau) over the heights above with a decay length of 50. Kept beside, not handed in: in a channel the effect is too large, and it reacts to a force far from the wall.
- **Sheet at y+ 40 without the area factor:** too little effect in a pipe.
- **Wall slope as key** (borrowed from another proposal): g = 1 + 40 d(tau)/dy at the wall, with and without the area factor. Good fit, but there is no holding sheet, a dip in the stress above the wall does nothing, and g is zero on a cylinder thinner than 40. Kept beside.
- **Spine form and sorted-surface sketch:** not completed or failed.

## 6 Exact limits

- Exact: S + (-uv) = tau.
- Exact: surfaces of constant mean velocity cannot cross where the velocity rises with y.
- Exact: in a steady state the volume between two surfaces of constant velocity, per wall area, is set by the mean shear; this identity contains no length that ties the crease of one surface to that of another.
- Near the wall the surfaces of constant velocity are one relief, shifted: they are creased together from below, by the wall shear.
- Constant stress on a flat wall: g = 1, and the law is the base law.
- Where the stress is linear, a reading at a distance is, to first order, 1 + length times the stress slope.
- Frame behaviour and behaviour far from walls: not stated.

## 7 Zero wall stress, thin cylinder, stress rising outward

- **Zero wall stress:** with a pressure gradient P, y_o = (40^2 nu^2 / P)^(1/3), the velocity unit is the square root of the largest stress up to the height considered, g = 1, and beyond y_o the velocity follows the square-root law U = 2 sqrt(P y) / kappa. No new number.
- **Thin cylinder** (tau = R/(R + y), a = 1 + y/R): g = R/(R + y) below the holding height, so the length is shortened, more with height and more for the thinner cylinder. Nothing was set on it.
- **Stress rising outward:** g = 1 and y+ is taken with the velocity unit of the larger stress, so the near-wall length is longer, more so for a stronger pressure rise.

## 8 Pipe against channel

The area ratio a(y_o) / a(min(y, y_o)) = (1 - y_o/R) / (1 - min(y, y_o)/R) in the share. Without it the pipe would equal the channel.

## 9 Weaknesses the author states

- The mechanism that should hold the crease does not come out of the geometry: neither the fact that the surfaces cannot cross nor the conserved volume between them passes a crease from height 40 down to the wall, and viscosity can pass it only for very wide wavelengths.
- The measured flattening of the surfaces is not one share at all heights; the flat share is found in the eddy viscosity and not in the creases.
- The data fix roughly one length, not a holding height: a reading at a distance, an average and the wall slope cannot be told apart in a channel.
- The shortening breaks above about y+ 30 and is too weak at the lowest Reynolds number; the assumption that fails is that every sheet under y_o gets the whole share and no other.
- Nearly all of the choices were made after sight of data.

## 10 What would kill the form, what would kill the core

- **Form:** a dip in the stress at y+ 70 (E3 of the starter) raising the shear at y+ 15 far less or far more than the law gives; a force confined beyond half height (E1) changing the near-wall layer; a pipe and a channel at equal stress near Re_tau 181 whose eddy viscosities at y+ 20 barely differ.
A table of how much the surfaces crease at low Reynolds number already counts against one share for the surfaces themselves.

- **Core:** snapshots showing no correlation between the heights of surfaces at y+ 10 and 40 at low Reynolds number, or a correlation that does not fall when the stress at the outer sheet is cut. The single-reading idea as a whole is killed by a flow where a reading at a distance should give a rise and none appears.
