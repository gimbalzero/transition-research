# Screen S-RSM: the published transported-stress model on four flows

Plan: [screen_rsm_plan.md](screen_rsm_plan.md). Screen-grade: not evidence, no score. Model:
`src/turbmom/b1d_rsm.py`, the published constants. Points and status rules: `src/turbmom/b1d_rsm_screen.py`.

## Definitions, committed before any of these points was solved

- **Friction** is the wall stress; each wall by itself. Error = model / simulation - 1.
- **Rotating channel:** Re_b = 20000, Ro = 0.15, 0.45, 0.9, 1.5 (`brethouwer2017_table1.dat`); friction u_tau^2/U_b^2 =
  (Re_tau/Re_b)^2. Flow rate fixed, pressure gradient solved for.
- **Curved channel:** Re_b = 40000; C_f = 2 |column 10 at the wall row| / Re_b, as `tools/b1d_rows.py`. Flow rate fixed,
  K solved for. **U_b is the area (r-weighted) mean**, which the simulation held fixed (the files give 1.000005; the
  plain gap mean gives 0.998-0.99997, although the data README and `b1d.py` use it). The gap mean is solved too, with the
  same grids and starts, and printed beside. *History:* this page first made the gap mean primary; the coordinator, who
  checked the files, changed it after both had been run once. The two differ by at most 0.4% in C_f.
- **Rotating pipe:** the Re_tau0 1140 series (Re_b 44001), N = 0 to 4, the run of each N in Table 1 of the paper (N = 4:
  the first 15R run). lambda = 8 tau_w/U_b^2, relative to the model's own N = 0; simulation value lambda(N)/lambda_0
  with lambda_0 = 21.352e-3 (column 17, the paper's reference). The N = 0 file of that series gives 21.188e-3 (column
  12), printed beside. Frame rotating with the pipe. **Swirl exponent:** least-squares slope of ln V against ln r over
  0.3 <= r/R <= 0.7, V the absolute azimuthal velocity (the rotating-frame value plus Omega r).
- **Plane Couette** (*correction made by the coordinator before any Couette solve*): the plan's "Lee & Moser cases 507
  and 986" are Pirozzoli, Bernardini & Orlandi (2014), `coue507.dat` and `coue986.dat`. C_f = 2/u_c+^2 as
  `tools/b1d_rows.py` (u_c+ extrapolated to the centreline), interpolated log-log between the files' own Re_tau 509.47
  and 989.39. The model is solved at Re_tau = 700 (wall stress fixed, wall speed solved for). **Not blind:** the two end
  points are flows of benchmark rows.
- **Numerics:** n = 200 and 400 intervals (doubling on to 3200 until every wall's friction changes by less than 0.5%),
  starts nu_t x 1 and x 10 on the finest grid, tolerance ten times tighter moving friction by less than 0.05%.
  Status, in order: unconverged; laminar (both starts, largest nu_t/nu below 1); not unique; ok.
