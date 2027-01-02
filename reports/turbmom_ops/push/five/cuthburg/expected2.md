# Written before running (00:40 UTC, 2 Jan 2027). Derived by hand first, see notes.md.
P1. Even shear, round birth, no brake, no viscosity: -<uv> per birth -> 3 ln2 <v0^2> (= 2 ln2 = 1.38629 for <v0^2>=2/3, earlier/tear.py normalisation), approach like 1/(S t) or slower.
P2. g(x) = -uv(x) > 0 for every age x > 0 (needed for one root). Not proven by hand; if it turns negative, uniqueness claim weakens to the weighted integral.
P3. Beside a wall, any U(y): at k_x->0 and fixed xi = k_x t, -Re(u v*)(y) summed over xi/xi -> U'(y) int |I|^2/(2 xi^2) dxi >= 0. Direct time march of the linear equations with pressure at small k_x must agree.
