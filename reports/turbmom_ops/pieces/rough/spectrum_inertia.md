# Route 1, second step: inertia, and what a wall even in all directions does to slow swirls

> **Judge: section 1 and the conclusions of section 4 SOUND WITH LIMITS** ([report](../../judge/rough_symmetry_statement_derivation.md)). The turning argument is right; what I drew from it was too much. His own solution agrees with M to four decimals for R = 0.1 to 10000.
> **Withdrawn:** the old title ("why an even rough wall starts late"); "a smooth wall moved down"; that exactly three things are left; that they raise the drag; the onset as a ratio of sizes; "R below 10 is close to slow flow". Struck through below.
>
> **May be said:** "For a surface statistically the same in all directions, under an unbounded uniform shear with a unique mean state, a slow, uniform cross-flow shear feels the same depth as the mean shear, F/S, at any height and with inertia. A small, slow change of the streamwise shear feels F'(S)."
> "In that limit, a difference between mean and cross-flow depth is ruled out as a cause of extra drag. Regular arrays are not covered." "For low isotropic surfaces F' - F/S = ∫ E |k| R dM/dR d²k, positive in the computed range."

Flora, 2026-12-25. Paper, unjudged; prior art not searched for sections 1 and 2. **Sections 1 to 3 were pushed before any program was written.** Nothing measured is used. It follows [the viscous limit](spectrum_viscous.md).

## 1. A statement by symmetry
Take a surface that is statistically the same in all directions and has no handedness, of **any** height and steepness, under a steady wall shear S, with inertia. The flow far above is S y minus a constant velocity V.
By symmetry V lies along S and only its size depends on S: **V = F(S), along S.**

Now let the shear turn slowly by a small angle e: S (1, e). V turns with it: F(S) (1, e). So
- depth felt by the **mean shear:** F/S. Depth felt by a **cross-flow shear:** e F / (e S) = F/S, **the same, inertia included.**
- depth felt by a **change of the streamwise shear:** F'(S), which differs from F/S as soon as inertia counts.

~~So to swirls that are large and slow against the elements, such a wall is a smooth wall moved down, as far as mean and cross-flow go. What is left to raise the drag is three things: the streamwise difference F' - F/S; swirls too small or too quick for this argument; and~~
~~flow through the plane of the crests that the swirls drive. The last two set in when elements and swirls near the wall are of similar size, so the *onset is a ratio of sizes, not a Reynolds number of the elements alone*. That is a claim to be tested, not a result.~~

*Why struck:* two equal depths don't make a smooth wall. That also needs the same depth for streamwise changes and no flow through the shifted plane. And near a smooth wall swirls have fixed sizes in wall units, so for one shape a ratio of sizes *is* a Reynolds number: my contrast was empty.
**Regular arrays fail with inertia** (judge): two equal waves at right angles give 1.877 for the mean and 1.571 for cross-flow at R = 10. An evenly spread random surface is needed, and a swirl must cover many of its elements. For sand and grit that is an assumption.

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

---
## 4. Outcome (after e432982c): five marks met, **mark 5 missed**
[Script](../../../../validation/turbmom_rough_spectrum_inertia.py), `.log` beside it.

| R = S/(nu k²) | 1 | 10 | 100 | 1000 | 10000 |
|---|---|---|---|---|---|
| M, waves across the flow (slow limit 2) | 2.11 | 2.75 | 4.47 | 8.35 | 16.8 |
| M, 45 degrees (slow limit 1.5) | 1.54 | 1.85 | 2.83 | 5.11 | 10.1 |

- Met: slow limit; start as R² (factors 95 and 98 for 100); no effect at 90 degrees; inertia always raises M; numerics.
- **Missed: the exponent between R = 3000 and 10000 is 0.308, the mark asked 0.31 to 0.35.** What broke: I took the law for large R to have set in there. Looked at afterwards, so no evidence for a pass: the exponent goes on to 0.319, 0.327 and 0.330 per decade up to R = 10^7,
  towards 1/3. The mark stays missed.

**What it says about roughness.** In wall units R = 1/(k+)². At R = 1 (about 6 viscous lengths) M is 6% above slow flow for waves across, at R = 10 (about 20) already 38%. There the wave also needs about as long to adjust as a swirl near the wall lasts, so "slow" is in doubt together with "inertia-free" (judge). Longer waves act more strongly per height and slope, but soon reach out of the straight part of the mean profile, where this kernel no longer holds.

**What it doesn't say.** M is a depth, not a roughness function. In the limit of section 1 a *difference* between mean and cross-flow depth is ruled out as a cause of extra drag; that turbulence feels nothing else is not shown. One part that might, F' - F/S, is ∫ E |k| R dM/dR d²k, and it needs the swirls: how strongly do changes of the streamwise shear act, and when are swirls no longer "large and slow"? **That
is where the route needs the exchange next to a smooth wall (piece 3).** Not solved here.

**Independent check of the first-order flow, after the run.** Charru, Andreotti & Claudin (2013) print the wall shear over a wavy bed: 2 + iR/2 at small R, 1.06 e^(i pi/6) R^(1/3) at large R. The program gives 2.000 and 0.4999 at R = 0.01; at R = 10^7 a size of 1.068 and a phase of 29.9 degrees,
still closing in. So the one-third power is known, not a finding. The mean depth M also contains the stress integral, which this doesn't test. Tuck & Kouzoubov (1995) have an apparent wall shift with inertia for ridges; only the abstract was seen, and M should be compared with it.

**Prior art for section 1** (shallow; [report](../../prior_art_reports/rough_isotropic_origin_before.md)): N1, low confidence. The nearest is Chernyshenko's quasi-steady theory for smooth walls, where the wall flow turns with the large swirls. For cubes on a lattice, Abderrahaman-Elena et al. (2019) find turbulence only displaced while the cubes are small, and an origin of the turbulent
stress already deeper than the mean's at k+ about 6; that origin includes flow through the crest plane, so it doesn't decide section 1. Khorasani et al. find that this flow matters more than slip, already without inertia and without a threshold in size. **That speaks against my claim that the onset is a ratio of sizes;** and near a smooth wall swirl sizes are fixed in wall
units, so the two can't be told apart there.

**Not checked:** section 1 has had no independent reader. A judge should see it before anyone builds on it; I don't rule on my own idea.
