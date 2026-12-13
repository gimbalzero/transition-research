# LOOPC6 freeze: flow 5, straight shear switched on over isotropic turbulence, at low and at high shear number
# (DNS: HOM24, Sarkar 1995; HOM25, Lee, Kim & Moin 1990)

Line C sandbox, 2026-12-13. Screen-grade. Model, rate rules, numerics, scoring and what has been seen: sections 0 to
5 of `LOOPC2_FREEZE.md`, unchanged. Written and pushed before any solver exists and before the stresses are opened.
Straight shear is the flow the model was built on (HOM23, HOM21); what is unseen here is the transient from isotropy
and its dependence on the ratio of the shear to the eddy turnover rate.

`A_xy = S`. Initial state: isotropic (both simulations start from isotropic fields). Time `St`.
- HOM24: `velocity.dat` gives `St`, `K`, `eps`, `b11`, `b22`, `b12`, `SK/eps`. Initial `SK/eps` of order 2 to 3
  (the sheet's number is garbled in the text copy), 13 rows.
- HOM25: `moonlee.dat` gives blocks at `St = 0, 2, ..., 16` with `Rij`, `Dij` and the budgets; the sheet gives an
  initial `S q^2/eps` of about 35. `c_inputs.py` takes `q^2 = R11 + R22 + R33` and `2 eps = D11 + D22 + D33`, the
  sign of `Dij` being fixed by whichever of `dq^2/dt = P_ii - D_ii` or `P_ii + D_ii` the file's own budget satisfies.

- **Rule E (primary):** `sigma0/S = 2.540 x 2 eps/(S q^2)`, measured input, linear in `St` between rows.
- **Rule S (second verdict):** `sigma0/S = 0.45`. Under Rule S the model gives one and the same curve against
  `St` for HOM24 and HOM25; under Rule E the high-shear case is close to pure rapid distortion.
- Scored, all rows with `St > 0`: `uu/q^2`, `vv/q^2`, `ww/q^2`, `-uv/q^2` (from `b_ij + delta_ij/3`;
  `b33 = -b11 - b22`).
- Response quantities (K2): `-uv/q^2` and `uu/q^2`, from the first row to the last.
- Verdict per simulation and per rule. The flow counts as passed for a rule only if both simulations pass.
- Limit stated in advance: both simulations are at low Reynolds number (HOM24 starts at a microscale Reynolds
  number near 24), and the model is inviscid apart from the uniform-damping assumption.
