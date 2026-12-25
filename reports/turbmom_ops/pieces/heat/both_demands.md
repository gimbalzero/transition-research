# Density that varies: can one form keep the energy and stay blind to uniform motion? (Gideon, 2026-12-25)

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
