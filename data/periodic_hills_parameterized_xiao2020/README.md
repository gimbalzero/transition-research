# Periodic hills of parameterized geometry, DNS at Re_H 5600 (Xiao, Wu, Laizet & Duan 2020): derived wall lines and bubble columns

**Source.** H. Xiao, J.-L. Wu, S. Laizet & L. Duan, "Flows over periodic hills of parameterized geometries: a dataset
for data-driven turbulence modeling from direct simulations", Comput. Fluids 200, 104431 (2020),
doi:10.1016/j.compfluid.2020.104431. The paper is not read here and not redistributed. The data were provided by
S. Laizet, organised by X. Zhou, and posted on the NASA TMR page "DNS: parameterized periodic hills",
https://tmbwg.github.io/turbmodels/Other_DNS_Data/parameterized_periodic_hills.html (mirror). The page states no
licence; the data are NASA-hosted. The linked GitHub repository (xiaoh/para-database-for-PIML) has no LICENSE file
as of 2026-12-12.

**Flow.**
- 29 DNS (Incompact3d, immersed boundary), all at Re_H = 5600, based on the crest height H and the bulk velocity at
  the crest.
- Hill-width factor α = 0.5, 0.75, 1, 1.25 and 1.5; flat length L_f = 2.142, 5.142 and 8.142; domain height
  L_y = 2.024, 3.036 and 4.048.
- File name alphXX-YYYY-ZZZZ.

**Provenance.** Downloaded 2026-12-12 UTC by an unauthenticated HTTPS GET of
https://www.nasa.gov/wp-content/uploads/2025/10/dns-29-periodic-hills.zip: 1,210,571,206 bytes, sha256
e3a1ba3aa5d50430fcbe1e2d331836159dc690824a72147e131232f50a08b0db. The zip is not committed. It is kept in
gitignored `data/sources/periodic_hills_xiao2020/dns29.zip`.

**What is committed:** derived arrays only, `derived.npz` (plain float arrays, no pickle), made by `make_derived.py`.
For each case:
- the wall line: x, y_wall (the first fluid point per vertical column), and u_near, which is U interpolated at
  y_wall + 0.02 H vertically. The first fluid point itself is unreliable at the immersed boundary: it gives reversed
  flow at the crest in some cases.
- U_e, the column maximum of U.
- the negative-u_near regions, with sign flickers shorter than 0.05 H merged.
- the bubble: the first negative region starting at x > 0, i.e. the first downward zero crossing after the crest, up
  to the next upward crossing.
- x_prev_reat: the end of the last negative region before separation, going backward around the period.
- 21 columns at x_sep + k·L/20 (k = 0…20), each with y, U, V, uu, vv, ww, uv and dissipation (fluid points only).

**Near-detachment columns (added 2026-12-19, `derived_near.npz`).** `python -I make_derived.py --near` (log
`make_derived_near.log`) recomputes every array of `derived.npz`, checks them identical to the committed file (they
are: 319 arrays) and does not rewrite it; it writes `derived_near.npz` with, per case with a bubble: the period `Lx`;
`p_near`, p_mean at y_wall + 0.02 H along the wall line; five upstream columns at x_sep - k·L/20 (k = 1…5, nearest grid
column, periodic wrap); and every grid column with -dx ≤ x - x_sep ≤ 0.1 L + dx (7-41 per case). Each column carries
y, U, V, uu, vv, ww, uv, dissipation and p (fluid points only) and its signed distance xi = x - x_sep. The zip was
re-downloaded on 2026-12-19 from the same URL; sha256 matched the value above. Reader: `read_phx.case_near(name)`.

Readers: `read_phx.py` (`cases()`, `case(name)`, `case_near(name)`). Checks: `check_phx.py` / `.log`.

**Checks** (`check_phx.log`):
- ∫U dy is constant over every case's 21 columns.
- Points within ±δ_ω at the mid-bubble column: 51-79 for α = 0.5 crest bubbles, 175-278 otherwise.

**The bubbles depend on the definition.**
- For α = 0.5, the first downward crossing after the crest is a small crest bubble (L 0.52-0.68 H), followed by the
  main bubble (x ≈ 1.1-6.5).
- In one case (α = 0.5, L_x 10.071, L_y 2.024) the near-wall flow is already reversed at the crest, so the first
  downward crossing after it opens the main bubble (1.08-5.48).
- Users must state which bubble they mean.

**Uses.** A one-family dose-response in hill steepness for the wildcard K_max test (frozen at 47893b2 before these
data were seen).

**Consequence for scoring.** None.
