# Card 5

## 1 The physical claim

Turbulence is an engine fed by the work of deforming the mean flow, tau S, with viscosity as its internal loss S^2. What is left for the turbulent load is the production P = tau S - S^2, which can never exceed tau^2/4. The claim is that the share of this work which goes into the load, in the wall layer as a whole, is fixed by the wall's own clock: it does not depend on the Reynolds number, on the outer flow, or on whether the duct is a channel or a pipe. The eddy length of the layer adjusts, by one factor, until this income is met. The assumption replaced is that the inner length is the same at every Reynolds number and only the local stress changes.

## 2 Everyday picture

An engine with friction inside it. Fuel goes in as the work of deforming the flow; part is lost inside the engine itself, and only the rest reaches the load. What reaches the load is owed a set share of the fuel over a working stretch near the wall, counted as a whole and not moment by moment. When less fuel arrives, the engine changes its stroke, the same way everywhere, until the sum over the stretch comes out right. If the fuel falls too far, no stroke can meet the share at all, and the engine does not run.

## 3 The law handed in

Wall units throughout: lengths in nu/u_tau, stresses over the wall stress. S = dU+/dy+, tau(y) is the total stress, S + (-uv) = tau, y is the distance to the wall, h is the channel half height, pipe radius or boundary-layer thickness in wall units (its friction Reynolds number).

    l_w = kappa y (1 - exp(-y / A))
    -uv = (lambda l_w)^2 |S| S,   that is   S = 2 tau / (1 + sqrt(1 + 4 lambda^2 l_w^2 tau))

The factor lambda is one number for each wall and each station. It comes from the income condition over the band y+ 10 to 40:

    integral from 10 to 40 of (P - tau g) dy = 0,   with P = S (tau - S)

where S is the shear of the law above with the factor lambda, and g(y) = S_w (1 - S_w) is the share of production at constant stress, with S_w the root of S_w + l_w^2 S_w^2 = 1. lambda is the **larger** root. It is sought between 0.05 and 2.5; if there is none, the law gives no turbulent solution.

- **Channel:** tau = 1 - y/h.
- **Pipe:** tau = 1 - y/R. The condition is the same, without area weights.
- **Flat plate:** tau is the total stress at the station; the same steps give lambda there.

The mean velocity is U = integral of S dy.

## 4 Constants

| constant | value | bracket | where it comes from |
|---|---|---|---|
| A | 29.106 | 27 to 31 (judgement) | **the one constant set on the bulk velocity of the channel at Re_tau 5186** |
| band ends | 10 and 40 | none | chosen after sight; the range in which the starting observation was read |
| weight in the band | 1 (not 1/y, not g) | none | chosen after sight |
| kappa | 0.40 | none | chosen |

Assumed besides: the income condition itself, the exponential damping factor, one factor for the whole length, and the choice of the larger root. No number is derived. Nothing drops out in plain shear.

## 5 Other forms, in brief

- **Income met at every height:** P = tau g locally. Dropped: no real solution. Capping it at tau^2/4, or scaling it to touch the cap, gives the wrong sign.
- **Another weight in place of the band:** weight 1/y or g over the layer. Dropped: no better reason for it; the band was kept after sight of data.
- **Bands named by the energy account:** the band where production exceeds dissipation (about y+ 6 to 36), and the band that exports no energy on balance (0 to about 18). Simulations do show such places, but both bands fail badly: the first gives far too large an effect, and in the second the factor does not stay near one even at high Reynolds number.
- **Pipe with its areas:** the condition weighted by (1 - y/R). Right sign, far too small to matter, because within 40 units of a wall the area changes little and weights both sides of the balance.
- **The same band on a different outer length** (a polynomial in y/h): kept only as a control; the condition does little there.

## 6 Exact limits

- Exact: S + (-uv) = tau, and P = tau S - S^2 <= tau^2/4. A consequence is that no law may prescribe the production at a point.
- At high Reynolds number the stress is constant over the band and lambda = 1 is a root by construction of g.
- At low Reynolds number the income asked for exceeds what any profile can deliver: below a friction Reynolds number of roughly sixty there is no solution, and somewhat above that one length factor still cannot deliver it.
- Far from walls, wall behaviour beyond that of the damping factor, and frame behaviour beyond the next section: not stated.

## 7 Zero wall stress, thin cylinder, stress rising outward

- **Zero wall stress:** the band, given in viscous units, moves to infinity. Undefined.
- **Thin cylinder** (tau = R/(R + y), area weight 1 + y/R in the condition): for very small radius there is no root, so the law gives no turbulent solution, although turbulent flow is reported there. This speaks against the law.
- **Stress rising outward:** the law gives a longer near-wall length. Whether the shear then falls or rises depends on the size of the lengthening, because the stress raises the shear and the length lowers it; the law's sign needs a lengthening above a certain size.
- **Turning frame:** the Coriolis force does no work, so the law predicts an unchanged inner profile at unchanged wall stress. **Jet:** no wall, no band, nothing.

## 8 Pipe against channel

No term in the law handed in knows the pipe's geometry: at equal friction Reynolds number a pipe and a channel have the same profile. The variant with areas in the condition changes almost nothing.

## 9 Weaknesses the author states

- Evenness with height is put in, not found: one factor gives the same shortening at every height by construction, so the data's even ratio cannot support the law.
- The band is the law. It was chosen after sight, it works only because a shortfall in its lower part cancels an excess in its upper part, and moving it changes the results by a large factor. That is a fact about this window, not about the layer.
- The pipe's extra shortening is not explained.
- The plate shows a small effect of the wrong sign.
- The physical reason is missing: there is no law for the dissipation and the export of energy of the layer below a given height, and no derivation of why the income of a window should be tau g or where the window ends.
- Zero wall stress is undefined, and a thin cylinder has no solution.
- It is not a tensor closure: in two or three dimensions it needs integrals along the wall normal.

## 10 What would kill the form, what would kill the core

- **Form:** a layer with stress rising outward in which the shear rises clearly, or in which the lengthening is below what the law's sign needs; a channel at very low Reynolds number whose shortening is clearly smaller than the law gives; sustained turbulence with a normal mixing length where the law has no root (a thin cylinder, or a layer forced only near the wall).
- **Core:** two wall flows with the same stress over y+ 0 to 60 and a different shear in the wall layer. A channel and a pipe at low Reynolds number are close to such a pair.
