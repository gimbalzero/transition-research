# Card 2

## 1 The physical claim

The pressure gradient that drives a duct flow also drives a steady current of mean vorticity from the wall into the fluid. The near-wall structures have two jobs: to keep themselves going, and to handle this through-traffic. The same structures serve all heights of the wall layer, so whatever share of their effort the traffic takes is lost at every one of those heights alike. The mixing length is therefore shortened by a factor that depends only on the size of the traffic, measured at the wall in wall units. Where there is no traffic, the length is that of a layer at constant stress; where the traffic runs the other way, the length is longer.

What is carried is mean vorticity. Its current across a surface, viscous and turbulent together, is in an exact sense the mean force density along the flow, and so is the same at every radius of a pipe. A change of velocity frame leaves it alone.

## 2 Everyday picture

A village road with herders and travellers. The herders look after their own animals and also see the travellers through. They are one shared staff. When few travellers come, the herders lose a little time in proportion to their number. When many come, travellers begin to queue, and the loss grows with the square of the arrivals. The time lost does not depend on which field a herder was tending, so every field suffers by the same fraction.

## 3 The law handed in

Wall units throughout: lengths in nu/u_tau, stresses over the wall stress. S = dU+/dy+, tau(y) is the total stress, S + (-uv) = tau, y is the distance to the wall, h is the channel half height, pipe radius or boundary-layer thickness in wall units (its friction Reynolds number).

    w = kappa y (1 - exp(-y / A))
    l = w / (1 + (w / (0.12 h))^4)^(1/4) * exp( -(11.25 p + 2756 max(0, p)^2) )
    S + l^2 S^2 = tau,   that is   S = 2 t / (1 + sqrt(1 + 4 l^2 t)),  t = max(tau, 0)

The load p, one number per flow:

    p = chi J nu^2 / u_tau^3

J is the flux of mean vorticity from the wall into the fluid, equal to minus the pressure gradient along the flow (over the density and the viscosity); chi is a geometry weight.

- **Channel** (tau = 1 - y/h): J in wall units is 1/h, chi = 1, so p = 1/h.
- **Pipe** (tau = 1 - y/R): J in wall units is 2/R, chi = 2/3, so p = 4/(3R).
- **Flat plate** (zero pressure gradient, tau as given): J = 0, so p = 0 and the exponential factor is 1.

The linear term is signed: where the stress rises outward, p < 0 and the length is longer. The square term applies only for p > 0.

## 4 Constants

| constant | value | bracket | where it comes from |
|---|---|---|---|
| A | 26.09 | 22 to 32 (limits of the search) | **the one constant set on the bulk velocity of the channel at Re_tau 5186** |
| 11.25 | 11.25 | none | read from the data of the four simulated pipes |
| 2756 | 2756 | none | read from the same data (a time of about 52.5 wall units, squared) |
| chi (pipe) | 2/3 | none | chosen after sight; a cross-section average of r/R, not derived for a near-wall structure |
| kappa | 0.40 | none | assumed |
| outer cap | 0.12 h | none | assumed |

Assumed besides: the exponential damping factor, the form of the cap, local balance, and that one staff serves every height.

## 5 Other forms, in brief

Why linear plus square: staff that is merely shared loses in proportion to the arrivals; arrivals that have to wait add the square. Slower service at load, batches or variable service change the coefficients, not the powers.

- **A single power:** factor exp(-(52 p)^(3/2)). Not handed in: nothing motivates the power 3/2. A queue gives whole powers only, as any such birth-and-death process is analytic in the arrival rate at light load.
- **Split loss:** the linear term lengthens or shortens the damping length, A exp(c1 p), and the square acts as a common factor exp(-(c2 p)^2), c1 and c2 refitted on the pipes. Better for the pipes, but it makes the shortening vary with height where the data are even.
- **Other loads:** p as the slope of the stress at the wall; or the size of the gradient of mean vorticity at the wall (no average needed). Not handed in: the first gives too little in a pipe; the second is not the traffic, and on a thin cylinder it shuts turbulence off.
- **Current as counted, with no geometry weight** (chi = 1 in a pipe). This is what the core says taken at its word, and it overshoots the pipe.
- **Control:** a published pressure-gradient correction of the damping length. It behaves differently: it is linear and weak.

## 6 Exact limits

- Exact: S + (-uv) = tau.
- Wall: -uv grows as y^4 (from the damping factor).
- No load (p = 0): the base law, unchanged.
- Frame: the load is a wall-normal derivative of vorticity, so it is unchanged by a shift in velocity, a uniform acceleration or a steady rotation.
- Far from walls: the law has no term.

## 7 Zero wall stress, thin cylinder, stress rising outward

- **Zero wall stress:** p is measured in units of u_tau and grows without bound. With a favourable gradient the length goes to zero; near separation the signed linear term makes the length explode. **Not handled:** a second velocity scale is needed and the author has none.
- **Thin cylinder** (flow along it, no pressure gradient): J = 0, so the law gives the length of a high-Reynolds channel. The author expects this to miss a reported shortening. Nothing was tuned on it.
- **Stress rising outward:** a longer length; its size is untested.

## 8 Pipe against channel

The geometry enters through the load: the wall flux J of a pipe is twice that of a channel at equal wall units (2/R against 1/h), and the weight chi = 2/3 reduces this to a factor 4/3. The factor chi is the only term that was put in for the pipe's sake, and it was chosen after sight.

## 9 Weaknesses the author states

- Taken at its word, the core gives a pipe twice the load of a channel, which is too much. The weight that repairs this is not derived: a near-wall traveller has no reason to care about a cross-section average.
- The two numbers in the exponent were read from the pipe data. Their ratio would mean a very variable service time, and there is no way to derive either of them.
- The geometry weight was chosen knowing both pipe and channel data, so the channel comparison is not independent of it.
- One common staff for all heights is an assumption, borrowed from another proposal. The law is exactly even in height; the data are even only at the lowest Reynolds numbers, and no form is both even there and sloped above.
- There is no treatment of zero wall stress, and a thin cylinder is expected to be missed.

## 10 What would kill the form, what would kill the core

- **Form:** a forced layer with the body force confined to the near-wall half (E2 of the starter) showing a much smaller rise than the law gives; a dip in the stress away from the wall (E3) changing the near-wall shear, since this law cannot react to it; a flat-wall flow with p between 0.003 and 0.01 whose shortening is clearly off the two-term curve; or, in E2, a shortening that differs strongly between y+ 5 and 40.
- **Core:** no derivation of a near-wall weight on the traffic exists. The core is already strained, because the traffic as counted gives a pipe too large a load.
