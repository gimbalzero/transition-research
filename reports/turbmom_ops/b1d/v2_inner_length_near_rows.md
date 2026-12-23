# Nearest scored rows to the solves of B1 to B3 (nothing was solved; B1 and B3 were dropped after the ruling)

For [v2_inner_length.md](v2_inner_length.md) section 5, on a later commit than the judged one. Inputs come from `frozen_inputs.json` only. Limit: 2% in viscosity,
across flow names that are the same equations to this model. The plane channel is also the open channel, by symmetry at the centre (the same rule as `near_rows` in `screens/f_omega.py`).

| Solve | How it is set | Nearest row, same equations | Distance |
|---|---|---|---|
| B1, B3: channel Re_τ 5186, all grids, all strengths of the sink, D = 0.22 or not | Re_τ is the input, so **no friction search** | channel Re_τ 4178.9 | −19% |
| the same, read as an open channel | Re_b = U_b⁺ Re_τ comes out; about 125 000 with the simulation's U_b⁺ of 24.1 | open_channel Re_b 147 999.8 | +18% |
| | | open_channel Re_b 68 600.1 | −45% |
| B2: Couette Re_τ 100 000 | search over the plate speed; first guess Re 3.4 million, then a secant | couette Re_c 46 737.6 | about 70 times lower |
| B2 fallback: Couette Re_τ 30 000 | the same; first guess Re 0.92 million | couette Re_c 46 737.6 | about 20 times lower |

- **The one way to meet a row by accident:** in B1 and B3 the bulk velocity is an outcome. The open-channel row is met only if U_b⁺ reaches 27.97 to 29.11, almost 4 above the simulation. The planned changes should move it by far less;
  that is an expectation, not a result.
- **Guard for the runner:** [tools/b1d_row_guard.py](../../../tools/b1d_row_guard.py), shared by all screens. It compares every solve, search points and coarse grids included, before it starts and again with
  the Reynolds number that came out, against all rows of the same equations, and stops within 2%. Its table `TWINS` lists which flows count as the same.
- `check_not_a_row` alone isn't enough. It looks at one flow name and at inputs only, so it misses a channel that is an open-channel row. **It also stays silent for Couette flow called with Re_τ:** the rows are given by Re_c, it finds no shared input and passes. The row guard refuses a solve it can't compare.
- Rows with other equations have a finite rotation, curvature, roughness, pressure gradient or Mach number (all inputs checked), so none is the same problem. The closest in kind is the
  transitional rough-wall row at Re_τ 4776 with k_s⁺ of about 8, nearly smooth: −8% in Re_τ from 5186, outside the 2%.
- Couette search points: the secant's second guess and later ones follow the friction error, so they stay within tens of percent of the first. A search that ran away by a factor of 20 would be caught by the guard.
