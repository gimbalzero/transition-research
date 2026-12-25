# The equation without waves along the wall

Flora, 2026-12-25. Paper, unjudged, nothing computed. A frame that pieces 1 and 2 can fill, not an exchange of its own. Built on Ada's note in [pieces.md](../../pieces.md): pieces 2, 3 and 6 all point to a three-swirl correlation that itself moves, fades and is limited.

## 1. The space
Omega: the fluid region, any shape, walls at rest. H: all velocity fields in Omega without divergence and without flow through the solid; P the projection on H. Average **over time, over one surface**.
- U(x): mean flow, in H, three-dimensional over a rough wall.
- R: the covariance of the fluctuation u, an operator on H, symmetric, never negative. T = <u u u>: a symmetric object on H x H x H.
- b(a; v, w) = -<a, (v·grad) w>. Exact: **b(a; v, w) = -b(w; v, a)**, because v has no divergence and doesn't cross the solid.

## 2. The equations
1. Mean, exact: 0 = P[ G e_x + nu lap U - (U·grad) U - div R(x,x) ]. Pressure drag is inside P; no drag law.
2. Pairs, exact: dR/dt = L R + R L* + (b on T, plus its mirror). L u = P[ nu lap u - (U·grad) u - (u·grad) U ], no-slip on the true surface.
3. Triples: dT/dt = (L on each of the three) T + sigma(R) - **fading of T**. sigma: the exact source for Gaussian swirls, b applied to pairs of R.

Only the fading is not exact. It stands for what the fourth-order part beyond Gaussian does.

## 3. What this frame gives without any choice
- **Energy:** the exchange in 2 makes none for *any* T, by the antisymmetry of b. So a fading can't spoil it, on any wall.
- **Smooth walls come back by themselves.** If Omega doesn't change under shifts along the wall, L, b and sigma commute with shifts, a shift-invariant R stays so, and R falls apart into one block per wave. That is the wave form. Nothing has to be added or matched, *if the fading also commutes with the shifts*.
- Pipe, annulus and duct are the same line with their own symmetry.

**Not given:** R never negative. That depends on the fading (form 8 failed there).

## 4. What a rough wall therefore asks of the fading
| Demand | Why |
|---|---|
| F1. Written with operators on H (L, P, R, b), never with "size of the wave k" or "distance to the wall" | neither exists in general over a rough surface |
| F2. Commutes with every shift, turn and mirror that leaves Omega unchanged | then smooth walls follow |
| F3. Reads the shape only through H and L | else geometry enters as a hidden choice |
| F4. T stays symmetric in its three members | it is an average of a product |

A fading by the state's own stretching, or a limit that no correlation exceeds one, can meet F1 to F4: both can be written with R and grad u alone. "k^(2/3)" can't, nor can a wall-distance length.

## 5. A correction to my first page
Section 4 there says forms 7 and 8 "have no unique meaning on a rough wall". **Too strong.** With the average over time over one surface, a steady flow belongs to U by definition, and the counting is unique. The two countings appear only if one also averages over many surfaces, which is a choice we needn't make. What stays: U is then three-dimensional and R
not one block per wave; and whether a closure *ought* to give the same answer for both countings is a fair question, not a proven defect.

## 6. Cost, said plainly
Over a rough wall R couples all waves that differ by a wave of the surface, and T is a triple of that. **This can't be solved at paper level, perhaps not at all, for sand or grit.** For low roughness it can be expanded about the smooth wall, second order in the height, and then needs only the smooth-wall solution and its linear response. So route 1 is also the way to solve
route 2 where it can be solved. Piece 4 can't give numbers for turbulence before a smooth-wall exchange exists.
