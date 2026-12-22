# The reference height z of the drag balance, from geometry

One page, paper only, not judged. It follows [rough_drag_balance.md](rough_drag_balance.md) and the coordinator's terms of 2026-12-22: the argument is pushed before any number is
computed, one formula for every surface, no c fitted per surface. **Sections 1 to 3 were pushed first; section 4 came after.**

## 1. What the balance says z is

The pressure drag of elements spread over heights y is, per unit plan area,

    ½ C_D ∫ U⁺(y)² a(y) dy,   a(y): frontal area per plan area and per unit height,   λ = ∫ a dy

The balance writes it as ½ C_D λ U_z². So z is not free: **U⁺(z)² = ∫ U⁺² a dy / λ**, the mean square velocity over the frontal area. Two things are needed.

- **U⁺(y) among the elements.** The rule supplies one: with A135 a fully rough wall has U⁺ = ln(1 + y/δ)/κ above the zero plane, δ = k_s e^(−κB_s) = k_s/30.2, and nothing below it.
  So the parts below the zero plane get no drag. This *stretches A135 into the layer where it is stated to fail*; it is the assumption of this page (Az).
- **a(y).** For an irregular surface a(y) = p(y)·ES/2, with p the height distribution and ES the mean absolute streamwise slope. This is exact if slope and height are independent, as they are for a
  Gaussian surface. ES cancels in z. Cubes: a is constant from floor to top. Spheres: a follows the sphere's width.

**Zero plane:** the mean height of the surface, for every surface, as in the source of the blind case. p is the zero-mean gamma distribution with the surface's k_rms and
skewness (Gaussian at zero skewness).

**Result:** c = z/k_s from k_rms/k_s and skewness for irregular surfaces, and from the exact shape for cubes and sand. No constant is added.

## 2. An independent check: the drag coefficient it implies

Fully rough, V = 0, so C_D = 2/(λ U⁺(z)²), with λ the part above the zero plane included in full. λ is geometry too (ES/2 for irregular surfaces). A blunt body has C_D of about 0.3 to 1.5.

## 3. Lines, fixed before the numbers

- **Closed** if C_D for sand or for cubes lies outside 0.3 to 1.5: the balance would not describe its own drag.
- **Closed** if c is not larger for cubes than for sand: the width would have the wrong order.
- **Closed** if 90 c < 30 for sand: at k_s⁺ 90, where sand is fully rough, z would still be in the buffer layer, and the width would have the wrong size.
- Otherwise it stays open for a sheltering law. It is not a prediction even then: both surfaces' transitions have been seen.

**Known or guessed beforehand.** c = 0.7 is known to fit sand. While choosing the zero plane I estimated in my head that packed spheres stick out of their mean plane by only about a quarter of
their diameter, which would give a c far below 1/3. **So I expect the third line to close the route.** The mean plane is kept all the same, because it is the plane used for irregular surfaces; moving it
to the floor for sand alone would be a choice per surface.
Cube spacing isn't in my sources: a plan density of 1/4 (gap equal to the cube) is assumed, and 1/9 is shown beside it.
