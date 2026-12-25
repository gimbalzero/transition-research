# The escape: mean density as weight and in the condition (Gideon, 2026-12-25)

Paper, unjudged. **Derived by hand; pushed with its marks before the program.** It is the way out named in the [ruling](../../judge/version2_density_demands_derivation.md): velocity u, weight r(y), condition div(r u) = 0.

## The form
Uniform pressure, constant heat capacities, G = rho h. **r(y) = <rho>**, the mean density itself. Means U, H weighted with density; u, h measured from them. Then r H = G exactly, and **r/rho = 1 + h/H exactly**. F(y) = f + d<sigma_xy>/dy: mean force of driving and viscosity per volume.

1. Swirls: r [u_t + U u_x + v U' e_x + u.grad u - mean] = - r grad phi + (F h/H) e_x + div sigma',  div(r u) = 0.
2. Heat: r [h_t + U h_x + v H' + u.grad h - mean] = friction heating' + div (k grad T)'.
3. Means: r<uv> - <sigma_xy> = total stress, d/dy = -f.  r<vh> - <k dT/dy> = q, dq/dy = <sigma : grad u>, u here the full velocity with mean U + <uh>/H.

The gas has - grad p, its own density in the inertia, and div u = 0. **Put in on purpose:** the mean density for the true one in inertia and pressure, and the condition. **Kept:** the mean force on light and heavy fluid, F h/H, linear and exact.

## Each demand, by hand
- **Energy.** Integral of r u.(u.grad u) = integral of r u.grad(|u|²/2) = 0, since div(r u) = 0 and no fluid passes the walls. In w = r^(1/2) u the exchange is a product of two that conserves |w|² exactly. The same line gives the integral of r h². **Demand 3 as it stands.**
- **Pressure.** Integral of r u.grad phi = 0 for every admissible u: an orthogonal projection, no work.
- **Uniform motion along the walls.** div(r a0) = 0, so a0 is admissible, and u.grad a0 = 0. It carries, nothing else. **It doesn't fade swirls either:** in the 7th form C[a] v is the pressure gradient that belongs to a.grad v + v.grad a; for a = a0 its source is a0.grad div(r v) = 0. This needs C written with r and the plain velocity a.
- **Averages stay possible.** The 7th form's proof uses only: a real random motion, a product of two, energy conserved for any memory A. All three hold for w. For heat: r^(1/2) h with a memory of its own and the same noise conserves its square in the same way. The memory must not mix u and h. The 8th form has no such proof, here or at constant density.
- **Total stress.** r u.grad u_x = div(r u u_x): carrying makes no momentum. - r grad phi has no mean along the flow, F h/H has none since <h> = 0. So the total stress is linear, exactly.
- **Wall heat.** Swirl energy gains F <uh>/H from light and heavy fluid. Adding U times the mean equation, the swirl energy and the heat, everything is a derivative except f (U + <uh>/H). In the gas the plain mean velocity is <u> = U + <uh>/H. So **q_w = tau_w times the plain bulk velocity, exactly as in the gas**, for any stress law, if friction heating is
  the same sigma : grad u that the momentum equation loses. Without the term F h/H one gets the weighted bulk velocity instead.
- **Mean drift.** <v> doesn't appear: the weighted mean of v is zero, and the heat flux r<vh> is free. The conflict of items 7 and 9 of the first page is gone.
- **Constant density** gives back the form of pieces 1 and 2, with temperature carried along.

## The price of the wrong divergence
The form says div u = - v (ln r)': a swirl moving to the warm centre swells until it has the density of its new place. In the gas it keeps its volume.

**Uniform shear, r = exp(-s y), no viscosity, linear motion.** With w = r^(1/2) u and waves exp(i k.x), let K = i k + (s/2) e_y and K* = i k - (s/2) e_y.
- Gas: condition K.w = 0, pressure force along K*.  Form: condition K*.w = 0, pressure force along K.

**So the form is the gas with the density gradient turned round, s -> -s.** Turning x and y both round (half a turn about z) leaves the shear and the stress as they are and also changes s into -s. Hence:
**for any population of swirls that looks the same after half a turn about z, energy and shear stress of the form and of the gas are equal, exactly and at every time.** The price sits only in what is lopsided under that half turn: carriage of energy up or down, and swirls that already differ between up and down. Near a wall they do.
First-order density effects therefore can't be read off a round start; walls, curvature of r(y) and products of two are not in this argument.

## Marks and sizes, fixed now
1. Energy, heat square, momentum, uniform motion (exchange and C), pressure work in random periodic fields: zero to 1e-10 of their terms.
2. Linear motion, round start in w, s/k = 0.1, 0.3, 0.6, St 1 to 4: stress and energy of form and gas equal to 1e-8.
3. Sizes, no mark: (a) y |(ln r)'| with the mean density of the last page, the swelling of a swirl that moves by its own distance from the wall; (b) the same linear motion, wave by wave:
   the largest difference of a single wave's stress from the gas, over the mean stress; (c) <uh>/H over the bulk velocity, what q_w would lose without F h/H, with heat and momentum taken as carried alike.

**Dropped, named, not sized:** rho' in the inertia of swirls (products of three with the true density), h' times pressure, the small divergence from conduction and friction. Effect on C_f: unknown.

---
## Result

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_mean_density_form.py`.

| Mark | Result |
|---|---|
| 1. Energy, heat square, momentum, pressure work, uniform motion, its fading | **holds**, 1e-13 or better |
| 2. Linear motion, form against gas | **holds**, 4e-14. The density gradient itself lowers the stress by 1% to 27% in these cases, and the form carries that |
| 3a. Swelling y \|(ln r)'\|, largest | 0.13 to 0.15 at Mach 1.5, 0.33 to 0.38 at Mach 3, near y+ 5 to 7 |
| 3b. Wave by wave | **no difference** (rounding) |
| 3c. <uh>/H over bulk velocity | 0.06 to 0.16% and 0.24 to 0.63%: what q_w would miss without F h/H |

**3b says more than the derivation did.** Taking the complex conjugate of the gas's equations for one wave gives the form's equations for the same wave. So each wave has the same energy and stress in both, if the starts are conjugate, as real averages are. What is reversed is the phase, that is how a swirl leans in height. In uniform shear the wrong divergence
costs nothing for averages without such a lean, and turns the lean round where there is one. This was seen after the run; the marks didn't ask for it.

## Comparison
| | Plain u and h, div u = 0 ([page](both_demands.md)) | Mean density throughout |
|---|---|---|
| Exchange makes no energy | no, and it can run away | **exact** |
| Uniform motion along the walls | exact | **exact** |
| Total stress linear | not guaranteed | **exact** |
| q_w | not guaranteed | **exact**, with F h/H |
| Averages stay possible | proof lost | **7th form's proof holds**; 8th: none |
| Divergence of the swirls | right | wrong by up to 0.15 and 0.38 of v/y |
| Density fluctuations | first order kept | only where the mean force acts on them |

**So of the two, the mean-density form is the one that obeys the rules of the pieces, and demand 3 stays as it is.**

**What it costs, as far as known**
- In uniform shear without viscosity: nothing for energy and stress, for averages without lean. Not known: near a wall, where swirls do lean, r(y) is curved, and the swelling is largest; and in the exchange, where the argument doesn't reach.
- Not sized: rho' in the inertia and pressure of swirls, the small divergence from conduction and friction, sound (its own page). **Effect on C_f: unknown for all of these.** Meeting every demand isn't being right.
- Choices, counted: mean density in the inertia, in the pressure and in the condition (one); a memory for h of its own that doesn't mix with u, the rule itself still open (one). No number.
- Sizes 3a and 3c use heat and momentum carried alike, for the estimate only, and constant-density profiles.

**The piece waits here** for a first joined form at constant density. Then: this form with that exchange; products of three; heat in shear.
