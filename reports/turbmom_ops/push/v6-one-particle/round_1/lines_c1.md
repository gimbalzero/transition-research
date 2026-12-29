# Lines: least push on a pair (C1), at the start from a Gaussian field (Tyra, 29 December 2026). Pushed before the program.
**Why this test.** From a Gaussian start everything is known exactly. C1's a is the shadow (orthogonal projection) of the true push on the shapes phi(v) + chi(w) + w.grad mu(v), because its conditions (i) to (iii) are exactly the products with those shapes. For Gaussian pairs the slow push is quadratic: parts vv, ww and **v times w**. The first two are allowed shapes; the third only if its coefficient is a gradient in y. Nothing says it is. If it isn't, C1 breaks the demand "right at first from a Gaussian start", and the hand-over between sizes grows at a wrong rate from the first moment.

**Computed.** Three dimensions, periodic box, no mean flow, round spectrum, no viscosity. Shadow by least squares over all separations. No sampling.
- *A:* share of the true push (mean square, over all pairs) outside the shapes.
- *B:* error of the second time derivative of the energy at each size, d²R_jj/dt² at t = 0, against its exact value (carrying and pressure together): root mean square over separations, relative.
- Two spectra: a narrow and a broad one. Nets: two each, the finer with at least 1.3 times the points.

**Controls (a miss means no answer):** the true push meets (iii) to 1e-8; a made-up push of the allowed shape is returned with error below 1e-4; total energy has zero second derivative to 1e-8, true and C1.

| Outcome (both spectra, nets agree within a tenth of the value) | What we do |
|---|---|
| B below 0.02 | demand met as far as this shows: the dynamic test is planned, to a gate |
| B above 0.10 | **C1 is out in this form:** it breaks an exact demand by a wide margin at the first order where it closes anything. The claim "no more push than forced" is then wrong for the v-w part; name what carries it. No repair by adding a term |
| between, or the spectra disagree | can't tell; the size is reported, the form stays with a named fault |

0.02 and 0.10 are my choice, made before any number was seen; they enter no equation.
**Not covered:** shear, walls, later times, the claim for settled flow.
