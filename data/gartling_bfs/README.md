# Laminar backward-facing step, Re = 800 (Gartling 1990 benchmark)

Reference: D. K. Gartling, "A test problem for outflow boundary conditions - flow over a backward-facing step",
Int. J. Numer. Methods Fluids 11(7), 953-967, 1990.

Setup used by the benchmark (and by validation/turbmom_rans2d_laminar.py): expansion ratio 2, channel height
H = 1 downstream of the step, step height h = H/2, parabolic inlet over the upper half with mean velocity 1
(u_max = 1.5), Re = U_mean H / nu = 800, outlet 30 H downstream (Gartling's domain).

Values (not checked against the original paper, which was not obtained; quoted from Katsoudas, Chrimatopoulos,
Xenos & Tzirtzilakis, "A Finite Volume and Levenberg-Marquardt Optimization Framework for Benchmarking MHD
Flows over Backward-Facing Steps", Mathematics 13 (2025) 2953, arXiv:2507.16509, Table 2, Re = 800;
lengths in step heights h):

| source | lower-wall reattachment x_r/h | upper-wall bubble length (x_rs - x_s)/h |
|---|---|---|
| Gartling (1990) | 12.20 | 11.26 |
| Gresho et al. | 12.20 | 11.26 |
| Erturk (2008) | 11.834 | 11.077 |
| Kim & Moin | 11.90 | 11.50 |
| Lee & Mateescu | 12.00 | 11.00 |
| Rogers & Kwak | 11.48 | 11.07 |
| Barton | 11.51 | 11.52 |
| Katsoudas et al. (2025) | 11.55 | 11.10 |

Conversion: in channel heights (H = 2h) Gartling's lower reattachment is 6.10 H and the upper bubble 5.63 H.
Note: the launch brief quoted "~6.0 h"; the benchmark value is 6.1 H = 12.2 h (step heights). The published
numerical values spread from 11.48 h to 12.20 h (about +-3%), which bounds what "agreement" means here.
