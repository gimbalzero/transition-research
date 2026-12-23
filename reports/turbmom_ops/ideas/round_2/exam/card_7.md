# Card 7

## 1 The physical claim

The wall layer is a patchwork of busy places, which carry stress as they would at constant stress, and idle patches, which carry none. A stress that falls away from the wall creates idle patches. They are born at the wall, live for a while, and reach up as far as viscosity carries the news during their life. The share of the wall area that is at rest at a height therefore grows with the steepness of the stress at the wall and falls off with height. What is observed as a shorter mixing length is the mean over the two kinds of place.

The starting idea is that rests last longer where the stress falls; in the law handed in they are all given one mean life, and the fall of the stress sets how many are started.

## 2 Everyday picture

A patchwork seen from above, some patches lively and some asleep. A sleep starts at the wall, spreads upwards while it lasts, and ends. Where the stress drops off faster going outwards, more sleeps are started. What an observer averages over the whole patchwork is the liveliness of an awake patch, reduced by the share of patches that are asleep, while the awake patches work exactly as they did before.

## 3 The law handed in

Wall units throughout: lengths in nu/u_tau, stresses over the wall stress. S = dU+/dy+, tau(y) is the total stress, S + (-uv) = tau, y is the distance to the wall, h is the channel half height, pipe radius or boundary-layer thickness in wall units (its friction Reynolds number).

    g_w = -d(tau)/dy at the nearest wall point        (channel 1/h, pipe 1/h, flat plate 0)
    phi = 1 - exp( -max(g_w, 0) * T * exp(-y / sqrt(T)) )          idle share
    l   = min(kappa y, 0.14 h) * (1 - exp(-y / A))                 mixing length of a busy place
    S_b : S_b + (l S_b)^2 = tau,  that is  S_b = 2 tau / (1 + sqrt(1 + 4 l^2 tau))
    S   = S_b + phi (tau - S_b),   not below zero

An idle patch has no turbulent stress, so there S = tau; the last line is the mean of the two kinds of place.

- **Channel:** tau = 1 - y/h, g_w = 1/h.
- **Pipe:** tau = 1 - y/R, g_w = 1/R, h = R.
- **Flat plate:** g_w = 0, so there are no idle patches and S = S_b with the given total stress.

## 4 Constants

| constant | value | bracket | where it comes from |
|---|---|---|---|
| A | 27.82 | not stated | **the one constant set on the friction of the channel at Re_tau 5186** |
| T (life of an idle patch) | 100 | not stated | read from data |
| kappa | 0.40 | none | chosen before looking |
| cap | 0.14 h | none | chosen before looking |

Chosen after sight of the low-Reynolds data: the stress slope at the wall as the key (over the local slope and the body force); a length capped at a multiple of h instead of an outer-shape formula; exponentially distributed ages of idle patches; births per unit time exactly equal to the slope. Assumed closure: zero stress in an idle patch, the mean as the weighted sum, and nothing carried across the border between the two kinds.

## 5 Other forms, in brief

- **A clock instead of a fixed life:** an idle patch of age a has depth sqrt(a) and breaks up when depth times the velocity difference across it, the integral of (tau - S_b), reaches a critical Reynolds number of about 15; T is the depth squared at break-up. Kept, not handed in: one number is swapped for another, which is not derived either.
- **Heavier tail of lives** (borrowed from another proposal): lives distributed with a power-law tail of index 5/2 in place of the exponential. It helps the upper part and hurts the lower; kept beside, one more borrowed number.
- **Circular pipe:** the age equation solved in a circle, giving I0(r / sqrt(T)) / I0(R / sqrt(T)) in place of exp(-y / sqrt(T)). Right sign, much too small.
- **Signed slope:** g_w keeps its sign, so a rising stress gives fewer idle patches than at constant stress. Kept beside; it breaks down near separation.
- **Other keys** (the local slope, or the body force) and other outer shapes were tried and dropped.

## 6 Exact limits

- Exact: S + (-uv) = tau. For two kinds of place the mean stress also contains a term from any net volume flow of idle fluid; the law sets that flow to zero.
- Zero wall slope: phi = 0 and the law is the busy law.
- Large slope times life: phi tends to 1 at the wall and the layer behaves as laminar there.
- Far from walls: the law has nothing. Frame behaviour: not stated.

## 7 Zero wall stress, thin cylinder, stress rising outward

- **Zero wall stress:** g_w, in units of the wall stress, diverges. With a rising stress phi = 0 and the damping of the busy law suppresses turbulence near the wall, which is wrong. With a falling stress phi tends to 1.
- **Thin cylinder** (tau = R/(R + y)): the wall slope is 1/R, so the law makes the layer idle and shortens the length strongly. The author states that this is a serious failure: it is far stronger than a reported observation.
- **Stress rising outward:** the law handed in changes nothing relative to the busy law, because of the maximum in g_w.

## 8 Pipe against channel

No term knows the pipe's geometry: g_w is 1/h in both, so at equal friction Reynolds number a pipe and a channel have the same profile.

## 9 Weaknesses the author states

- The wall slope as key is strained: a thin cylinder is a serious failure, and the channel-to-pipe comparison lies between what a slope key and a body-force key would give. Something between is wanted and there is no derivation for it.
- The pipe's extra shortening over the channel is not explained.
- The shortening is not even in height: it has a hump near y+ 15 to 20 and falls short above y+ 25. The cause is exponential ages with one viscous reach set against a busy shear that falls strongly with height. The mixture builds the length from two profiles of different shape, so evenness is a coincidence to be tuned and not a property. This weakness belongs to the arithmetic of the core and not only to this form.
- The life of an idle patch is read from data and not derived.
- The border term between the two kinds of place is real and unclosed. It is -phi (1 - phi) (U_r - U_b)(V_r - V_b), with U and V the mean velocities of the idle (r) and busy (b) places; to help where the law falls short it would need idle fluid that is both fast and rising, which is not expected.
- A rest front that grows and ends moves no fluid, so that term may well be zero however busy the border is.
- The plate has no idle patches at all, although the data suggest a small share there.

## 10 What would kill the form, what would kill the core

- **Form:** the uneven shortening (hump and deficit) persisting with any reasonable busy law; a force confined beyond half height (E1 of the starter) changing the near-wall layer; a dip in the stress away from the wall (E3) changing the near-wall shear, since this law cannot react to it.
A simulation that sorts wall-parallel windows at y+ 10 into near-laminar and busy ones, at a low and a high Reynolds number, would test this: the idea asks for extra quiet windows at the low one, with the busy ones unchanged.

- **Core:** windows of near-laminar flow near the wall being no more frequent at low Reynolds number than at high; or busy windows being shortened by as much as the mean is.
