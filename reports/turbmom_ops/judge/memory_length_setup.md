# Setup (written before any computing)
The fading of one wave: h_k(tau) = int dp J(p/k) k p E(p) int_0^tau G_p, dPhi/dtau = nu k^2 + h_k.  It enters in three places:
1. round state: `Lagrangian.memory` (matrix J) -> G -> triad time theta -> steady spectrum, Ko;
2. shear step, lopsided stirrers: kernels H1, H2 (`shear.kernels`) -> Lambda;
3. shear step, moved wave: F = int dPhi/dln k, taken from the Phi of 1 (so it follows by itself; viscosity in it is not touched).

**Way A (chosen): the coupling in front of h is multiplied by c.** J -> c J and H1, H2 -> c H1, c H2. The memory inside h is the form's own new one (h fades itself faster). Nothing else is changed: not viscosity, not exact linear motion, not the exchange's coefficients. This is "h multiplied by one number": the equation dG/dt = -(nu k^2 + c h[G]) G.
**Way B (remark, run afterwards): the finished fading is multiplied.** h is worked out with the unmodified memory G0 (c = 1 equation in the present spectrum) and only the triads' G fades with c h[G0]; Lambda -> c Lambda0. B at c is near A at c^2.

Box: stirring size searched for R_lambda 284 as in the program, at every c. The lowest wave and the program's floor on the stirring size are scaled by sqrt(c) for c < 1 only (otherwise the floor is hit at c = 0.25).
Ko: the program's endless range (`constant`), with the same c J. In that range the only rate is sqrt(c Ko) e^(1/3) k^(2/3), so Ko = Ko(1) c^(1/3) exactly; the runs check it.

Added after the runs: the sentence "B at c is near A at c^2" was wrong. h grows from zero, so the fading is c w^2 t^2/2 at first in both ways; B follows A closely (Ko about c^0.36), and "over c^p law" in the B lines of extra.log uses the wrong power 2/3.
Extra values for the crossings: c = 1.11 (upper edge of the Ko mark) and 2.25 (C1 reaching 0.44).
