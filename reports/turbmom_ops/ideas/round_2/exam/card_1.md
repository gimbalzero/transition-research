# Card 1

## 1 The physical claim

Momentum is brought towards the wall in separate transfers born at many heights. Viscosity takes a fixed amount from each, so only the excess arrives. The sizes of the transfers follow a heavy-tailed distribution, and the typical size at a height is set by the stress at the heights where the arriving transfers were born, all of them at or above the height in question. A transfer counts only if its own Reynolds number at birth is large enough. Where the stress falls away from the wall, the births carry less, the transfers are smaller, a larger part is taken by viscosity, and the mean shear rises.

## 2 Everyday picture

An insurer pays only the part of each claim above a fixed first slice that the holder keeps. Claims come in many sizes, with a few very large ones. If all claims shrink, the kept slice takes a larger share of the total. What a given desk handles is the mix of claims filed there and upstream of it, so its figures depend on what happened further away, not only on local conditions.

## 3 The law handed in

Wall units throughout: lengths in nu/u_tau, stresses over the wall stress. S = dU+/dy+, tau(y) is the total stress, S + (-uv) = tau, y is the distance to the wall, H is the channel half height, pipe radius or boundary-layer thickness in wall units (its friction Reynolds number).

    Theta = 0.41 y (1 - exp(-y / A)) v(y)          size of a transfer, in units of what viscosity takes
    R     = 1 - (1 + 1 / (1.5 Theta))^(-3/2)       share viscosity keeps (Pareto sizes, index 5/2)
    l     = sqrt(1 - R) / R                        the same curve read as a mixing length
    S + l^2 S^2 = tau                              that is  S = 2 tau / (1 + sqrt(1 + 4 l^2 max(tau, 0)))
    M     = max(y, h0),   h0 = lowest h with h sqrt(tau(h)) >= A
    v(y)^2 = integral of (n g tau a) dh / integral of (n g) dh,   h from M upwards,   n = 2 M^2 / h^3

In words: v^2 is the mean, over the births above M weighted by n and g, of the birth stress tau(h) times a factor a.

- a = ((H - h) / (H - y))^(1/2) in a pipe (the spreading of a transfer over the changing area, with spreading power 1/4 on the velocity), and a = 1 on a flat wall.
- g = the share of time the flow at h is turbulent: 1 in channel and pipe; 1 / (1 + 5.5 (h/H)^6) on a plate (an intermittency curve recalled from memory).
- **Channel:** tau = 1 - y/h, H = h; the integrals run from M to H. In closed form v^2 = (1 - M/H) / (1 + M/H).
- **Pipe:** tau = 1 - y/R, H = R; the integrals run from M to R.
- **Flat plate:** tau is the total stress of the station, zero beyond the profile. The text of the idea takes the upper limit as H; the script carries it to 2H, where g is very small and the stress beyond the profile is zero.
- If no height satisfies the floor condition, v = 0 and the flow is laminar (S = tau). M is held just below H.

## 4 Constants

| constant | value | bracket | where it comes from |
|---|---|---|---|
| A | 31.4 | 24 to 46 (limits of the search) | **the one constant set on the bulk velocity of the channel at Re_tau 5186** |
| 0.41 | 0.41 | none | assumed |
| tail index | 5/2 | none | from -uv ~ y^3 given Theta ~ y^2 |
| spreading power | 1/4 | none | chosen after sight of pipe data |
| floor threshold | equal to A | any value near 35 to 45 does | chosen after sight |

Assumed: the exponential build-up factor, birth density h^-3, and the intermittency curve. Chosen after sight besides: that birth density (among indices 1 to 4), averaging the stress and not the speed, and reading the size curve as a length. The form of the floor condition is borrowed from another proposal.

## 5 Other forms, in brief

- **Share form:** S = tau R directly, with the same v and floor. No new number, and it keeps a good far field, but the shortening falls off with height and the effect in a channel is short of the data.
- **Floor at one unit of viscous take** (the size Theta of a transfer at birth equal to 1), derived literally: the effect has the wrong sign.
- **Fixed floor height** of 40, or **no floor:** the first works but is a bare number; the second has the wrong sign.
- **Edge stress instead of an average:** v^2 = tau(M). Weak effect.
- **Build-up in the units of the transfer's own speed:** y replaced by y v inside the damping factor. Much too strong.

## 6 Exact limits

- Exact: S + (-uv) = tau. That a transfer counts only if its own Reynolds number exceeds a threshold follows from the core; the number does not.
- There is no turbulent channel below Re_tau = (3 sqrt(3)/2) A, and the flow drops into laminar there by a jump.
- With a linear stress and a finite mean birth height the change is first order in 1/H; no size distribution of births gives more than that in the limit.
- Zero wall stress: see below. Far from walls there is no law.

## 7 Zero wall stress, thin cylinder, stress rising outward

- **Zero wall stress:** the share form gives U = c sqrt(P y) with c = (2/0.41) sqrt((alpha - 1)/alpha) for birth density exponent alpha, and a floor velocity u0 = (2 A P nu)^(1/3). The form handed in measures its length in wall-stress units, which do not exist there, so it **loses this limit**.
- **Thin cylinder** (not computed): transfers coming down gather onto less area and grow, but the stress falls so fast that the lowest birth moves out; the author expects a shorter length, not proven.
- **Stress rising outward:** births carry more stress, transfers are larger and the length is longer, more so for a stronger rise.

## 8 Pipe against channel

The factor a in the birth average, the area ratio (birth over arrival) to the power 1/2 on the squared speed. With no spreading a pipe is the channel.

## 9 Weaknesses the author states

- The floor threshold is identified with A, not derived. The floor as written implies no turbulent channel below a certain Reynolds number, somewhat above where the author believes turbulent channels exist.
- The spreading power is not decided by the core; data chose it.
- The shortening is not even: it rises with height, because near the wall the curve's length grows as Theta^(3/4) and above the floor the births start at the height itself.
- The plate is not solved: the law gives an effect where the data give none, and it loses plate friction.
- No form has both the flat shortening and the right far field at zero wall stress: one wants the wall's velocity unit, the other forbids it.
- The data suggest a steeper fall with 1/Re_tau than any size distribution of births can give in the limit.

## 10 What would kill the form, what would kill the core

- **Form:** turbulent channels in large boxes below the Reynolds number at which the floor condition has no solution, or a layer forced only near the wall (E2 of the starter) staying turbulent with near-wall shear far below the stress; a dip in the stress at y+ 70 (E3) changing the shear at y+ 25 far less or far more than the law gives; the plate, as it stands.
- **Core:** event sizes of -uv at y+ 10 to 40 that do not change with Re_tau, or birth heights of the events met at a height that do not reach well above it.
