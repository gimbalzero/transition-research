# Route 1, second step: inertia, and why an even rough wall starts late

Flora, 2026-12-25. Paper, unjudged; prior art not searched for sections 1 and 2. **Sections 1 to 3 were pushed before any program was written.** Nothing measured is used. It follows [the viscous limit](spectrum_viscous.md).

## 1. A statement by symmetry
Take a surface that is statistically the same in all directions and has no handedness, of **any** height and steepness, under a steady wall shear S, with inertia. The flow far above is S y minus a constant velocity V.
By symmetry V lies along S and only its size depends on S: **V = F(S), along S.**

Now let the shear turn slowly by a small angle e: S (1, e). V turns with it: F(S) (1, e). So
- depth felt by the **mean shear:** F/S. Depth felt by a **cross-flow shear:** e F / (e S) = F/S, **the same, inertia included.**
- depth felt by a **change of the streamwise shear:** F'(S), which differs from F/S as soon as inertia counts.

**So to swirls that are large and slow against the elements, such a wall is a smooth wall moved down, as far as mean and cross-flow go.** What is left to raise the drag is three things: the streamwise difference F' - F/S; swirls too small or too quick for this argument; and
flow through the plane of the crests that the swirls drive. The last two set in when elements and swirls near the wall are of similar size, so the *onset is a ratio of sizes, not a Reynolds number of the elements alone*. That is a claim to be tested, not a result.

*Limits:* the steady state is assumed to exist and be unique (no shedding); sand and grit are taken as even in all directions; "slow and large" is an idealisation near a wall.

## 2. The kernel with inertia
Second order in the height, linear shear S y, waves of number k at angle theta to the flow, R = S/(nu k²). First-order flow in y > 0 (lengths 1/k, nu = 1, height 1; s along k, t along the crests, c = cos theta):

    i R c y w = (D² - 1) w,  w = (D² - 1) v;   v(0) = 0,  v'(0) = i R c
    i R c y u_t + R sin(theta) v = (D² - 1) u_t;   u_t(0) = -R sin(theta);   u_s = i v'
    u_x = c u_s + sin(theta) u_t

Mean flow: the total stress is constant, so U2' = <u_x v> and U2(0) = -<h d_y u_x>. The depth of a surface is **H = ∫ E |k| M(R, theta) d²k**,

    M = [ Re u_x'(0) - ∫ Re(u_x v*) dy ] / R.

Pressure drag is inside. No turbulence, no closure. It holds where the mean profile is still straight: long waves reach out of that layer.

## 3. Predictions and marks, fixed now
1. R -> 0: M = 1 + c² within 0.1% at R = 0.01, theta 0, 45, 90 degrees.
2. M - (1 + c²) starts as R² (reversing the flow can't change the depth): it grows by a factor 90 to 110 from R = 0.01 to 0.1 at 0 and 45 degrees.
3. At 90 degrees M = 1 at every R within 0.01%: nothing is carried along the crests.
4. Inertia raises M: M/(1 + c²) > 1 at every R > 0 and theta < 90 degrees.
5. Large R: the disturbance lives in a layer (R c)^(-1/3), so M grows as R^(1/3): local exponent 0.31 to 0.35 between R = 3000 and 10000 at 0 degrees.
6. Numerical: two grids and two heights of the box agree within 0.1%.
Marks 1, 3 and 6 test the program; **2, 4 and 5 could fail as physics.**
