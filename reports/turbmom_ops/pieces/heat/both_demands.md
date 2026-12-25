# Density that varies: can one form keep the energy and stay blind to uniform motion? (Gideon, 2026-12-25)

> **Judge: UNSOUND as a whole; demand 3 stays unchanged** ([report](../../judge/version2_density_demands_derivation.md)). Right: section 1 for rho^n u with the true density, and D for carrying of swirls by swirls alone. Wrong or missing:
> - **D isn't all the energy the form makes.** The kept term "h' times the mean-flow pressure" does work that is in no account. So does the mean drift <v> that carries the heat: 0.5 to 0.6% of production net at Mach 3, 2% uncancelled.
> - **Nothing bounds the energy.** The exchange alone, without viscosity, ran away in the judge's box (10^4 times).
> - **The total stress isn't guaranteed:** carrying makes momentum too, 0.08 to 0.13 tau_w at Mach 1.5, 0.17 to 0.29 at Mach 3.
> - Lists: h' times fluctuating friction is a product of two; viscosity and conductivity changing with h' were in neither list; G/H with a plain mean H isn't the mean density.
> - **Withdrawn:** "gives up exact energy by a known amount", "keeps positivity", "better bargain", the proposal to change demand 3, and any smallness for C_f. D compared like with like is 3 to 8% locally.
> - Section 1 left out an escape: the mean density in the condition. That is [mean_density_form.md](mean_density_form.md).

Paper, unjudged. **The argument, the proposed form and the marks are pushed before the program is written.** Asked by the coordinator after the [ruling](../../judge/version2_heat_first_page_derivation.md).

**What a form with products of two needs:** (a) an energy that is a positive square of the unknown; (b) a solenoidal condition linear in the unknown, so that pressure is a fixed projection; (c) a uniform velocity a0 that shifts the unknown without changing the exchange.

## 1. No velocity variable does it
Take q = rho^n u, any n, uniform pressure, density free to fluctuate.
- Energy rho |u|²/2 = rho^(1-2n) |q|²/2 is a square of q alone **only for n = 1/2**.
- div u = div(rho^(-n) q) = 0 is linear in q **only for n = 0**.

So no n has both. For n = 1/2 a stronger statement holds: uniform motion shifts w by rho^(1/2) a0. If w had to obey any fixed linear condition div(w/s(y)) = 0, this shift would have to obey it too, that is a0.grad rho = 0: **no density fluctuation that varies along the motion.** With such fluctuations, energy as a square of w and pressure as a fixed projection
exclude each other as soon as the form is blind to uniform motion. The gas itself escapes, because its projection depends on its density.
Not covered: variables that aren't rho^n u. Velocity and momentum together (u, m = rho u) have energy m.u/2, which isn't positive by itself, and the link m = rho u, a product, is lost in averages.

## 2. What can be had: plain velocity and enthalpy (n = 0)
At uniform pressure **1/rho = h/G is linear in h**, no expansion needed. With plain means (U, H) and plain fluctuations (u, h):
- u_t + (carrying by U and u) = -(h/G) (grad p - force - div sigma);  h_t + (carrying) = (h/G) (friction heating + div k grad T);  div u = 0 but for conduction and friction heating.
- Uniform motion: exact, linear, for any size of density fluctuation. Solenoidal condition: linear. With H(y)/G in front, pressure is an orthogonal projection in the square weighted by rho_m = G/H(y).
- Density fluctuations stay in, to first order: h' times the mean force and mean viscous force, and h' times the pressure that the mean flow makes with a swirl.
- **Dropped:** h' times the pressure that two swirls make, and h' times fluctuating friction: products of three.
- **What it costs: the energy.** Carrying of u by u makes, per unit time, D = (1/2) times the integral of rho_m'(y) <v |u|²>.

**Where that energy is.** In the gas, carrying conserves the integral of rho |u|²/2 = rho_m |u|²/2 + (rho - rho_m)|u|²/2. So D is taken exactly from the second part, S3 = integral of (rho - rho_m)|u|²/2, a product of three, which the form doesn't carry. S3 is bounded by the density fluctuation times the energy.

Against it, n = 1/2 with the mean density: energy exact, but a uniform velocity a0 pushes swirls with (1/2) v (ln rho_m)' a0, and no density fluctuations at all.

## 3. How large is the loss? Marks, fixed now
Sizes from low-speed channel simulations (smooth plane channel, a calibration flow) and the rows' Mach numbers. No supersonic data. T(y) = <v|u|²>/2 comes from integrating the turbulent-carriage term of the energy budget. The mean density comes from the exact energy flux, and, **for this estimate only**, heat and momentum carried alike:
h/h_w = 1 + 0.4 M_b² x integral of (U_m(y) - U) dU / U_b², U_m the mean of U between y and the centre. Local units: velocity scale (tau_w/rho)^(1/2).

1. Identities in a random periodic field: D equals the loss of S3, and uniform motion drops out, to 1e-10.
2. **The loss may be left out and declared if |D| over the total production is below the row's limit** (1% at Mach 1.5, 2.3% at Mach 3). Also reported: the integral of |rho_m' T|, without cancelling between layers, and the largest local ratio of D's integrand to production outside y+ = 5.
3. Reported, no mark: (1/2) y (ln rho_m)', the relative push of a uniform velocity on a swirl of size y in the n = 1/2 form.

Said beforehand: this sizes the energy loss, not its effect on C_f, and not the dropped pressure term, of relative size h'/H in the triple products.

---
## Result

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_density_demands.py`. The budget file lists <v|u|²>/2 itself, so nothing had to be integrated for T.

| Mark | Result |
|---|---|
| 1. Identities, 1e-10 | hold: D is the energy made, the third-order part loses exactly that much, uniform motion drops out; the n = 1/2 form pushes as stated |
| 2. Mach 1.5: \|D\| over production below 1% | **holds: 0.08 to 0.14%** (0.5 to 0.7% if layers may not cancel; at worst 3% of the local production outside y+ 5) |
| 2. Mach 3: below 2.3% | **holds: 0.11 to 0.26%** (1.2 to 1.4%; at worst 8% locally) |
| 3. Push of a uniform velocity in the n = 1/2 form, reported | up to 0.07 (Mach 1.5) and 0.18 (Mach 3) of the carrying of a swirl of size y, near y+ 6 |

Four Reynolds numbers, Re_tau 180 to 2000. The estimated centre is 1.5 and 2.9 to 3.0 times as warm as the wall: rough, since heat and momentum were taken as carried alike.

**Answer to the question.** No variable rho^n u keeps both demands in a form with products of two. **Plain velocity and enthalpy keep uniform motion, positivity, the solenoidal condition and the first-order density fluctuations, and give up exact energy by a known amount D**, estimated at a few tenths of a percent of the production. That is the better
bargain: the other choice loses uniform motion near the wall by up to 7 to 18% and has no density fluctuations.

**Proposal for the joined equation:** unknowns u and h, plain averages, R four by four; weight rho_m(y) in the energy; demand 3 read as "the exchange makes no energy except D = (1/2) integral of rho_m' <v|u|²>, which the gas takes from (rho - rho_m)|u|²/2". It is a change of demand 3 for varying density, so it is the coordinator's to grant.

**Not covered, and could be larger than D**
- The dropped products of three: h' times the pressure two swirls make, h' times fluctuating friction, and <rho' u v> in the stress. Their relative size is at most about h'/H (0.1 to 0.3) times how strongly the three go together, which is unknown here.
- The effect of any of this on C_f.
- D is computed from the triple correlation of constant-density flow. The forms' own triple correlation isn't known.
- The proof that averages stay possible was checked for neither form with h in it: the 7th form's needs a memory that doesn't mix u and h, the 8th has no such proof at constant density either.
