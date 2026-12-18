# Why k is clipped in the D81 K2c channel jobs (diagnostic, screen-grade)

This is an assumption test of the solver numerics (D81 §10-§10.4, K2c channel jobs). It is **not evidence for or
against any law**. Every number below is screen-grade: short windows, one state per grid.

## Answer in plain language

The negative k values are **numerical**. They come from the **hz_imp correction**, the Douglas-Dupont x-z step that
`komega_step` applies to the k increment after the column solve. They do not come from advection, from the explicit
x-z diffusion or from the column solve. They occur only at the **first interior Chebyshev node next to a wall**: node
j = 2 (d+ ≈ 2.4) on R1 and node j = 1 (d+ ≈ 0.3) on R2. None occur at the centre or in the outer layer.

The mechanism: the correction smooths the increment `k_col − k` in z with the filter `1/(1 + a k_z²)`. It uses one
width, `a = dt · max Γ`, for the whole box, and max Γ comes from the core (|y| ≈ 0.12–0.13). Next to the wall Γ is
about ν, roughly 0.4% of Γ_max. So the near-wall rows are smoothed over about one to two z cells, although their own
x-z diffusion over one step is negligible (a k_z,max² is 13 to 30 globally, against 0.05 to 0.12 for each row's own
Γ). On those rows k is tiny and varies strongly in z (R2 row 1: min 7.7e-6, mean 1.7e-4). A node with almost no k
therefore receives part of its neighbours' negative increments, which is more than the k it has. The column solve
never gives a negative value there: in every clip k_col > 0, and its right-hand side is positive too. The clipped node
then sits at 0, and the same few nodes are clipped again and again (median k_old = 0).

The Reynolds stress is realizable. In the solver's own step the smallest eigenvalue of R/2k = b + I/3 stays positive
in the interior over the whole window: 0.053 on R1 and 0.0087 on R2. At the clipped nodes it is about 0.29–0.33,
close to isotropic.

## Numbers (screen-grade)

All runs start from the t = 300 checkpoints. They use dt 0.005 and the checkpoint's nu_imp, held fixed (the K2c
controller is not run here). The copy of `komega_step` matches the solver's own step to max |Δk| 7e-12 after 20
steps (`logs/R1_base.log`).

| run | grid, steps (time) | k clips | where (node from wall) | k_col < 0 | note |
|---|---|---|---|---|---|
| base | R1, 2000 (10) | 72 (0.036/step; K2c 1170/40000 = 0.029) | all j = 2, 5 distinct nodes | 0 | kn median −7.3e-4 |
| base | R2, 400 (2) | 432 (1.08/step; K2c ~32000/40000 = 0.8) | all j = 1, 28 distinct nodes | 0 | kn median −1.2e-6 |
| hzrow: hz with row-wise a = dt max_z Γ(y) | R1, 2000 | **0** | – | 0 | |
| hzrow | R2, 400 | **0** | – | 0 | |
| nohz (hz off) | R2, dt 0.005 | blows up at step 7 | everywhere | | explicit x-z diffusion unstable, as the solver docstring states |
| nohz | R2, dt 0.00025, 1000 (0.25) | **0** | – | 0 | stable at the small dt |
| base | R2, dt 0.00025, 1000 (0.25) | 0 (≈ 54 expected at the dt-0.005 rate) | – | 0 | a ∝ dt, so the smoothing shrinks |
| noadv (k advection off) | R2, 400 | 50 | all j = 1 | 0 | advection is positive at the clipped nodes; removing it changes the z-structure, not the mechanism |
| nodxz (explicit x-z diffusion of k off) | R1, 2000 | 2874 | j = 1–6 | 149 | k_dxz is a positive source at the clipped nodes; removing it makes things worse |

Terms at the clipped nodes (base; median values): R1 k_adv +0.39, k_dxz +0.40, P 0, destruction 0 (k_old = 0),
rhs·dt +4.1e-3, k_col +9.0e-3, kn −7.3e-4. R2 k_adv +1.2e-3, k_dxz +1.2e-3, rhs·dt +1.2e-5, k_col +2.6e-5,
kn −1.2e-6. In every clip k_col > 0 and rhs > 0 (fraction 0.000 on both grids).

Width of the smoothing (`logs/R*_hz_width.log`): R1 sqrt(a) = 1.14 dz and a k_z,max² = 12.8; R2 sqrt(a) = 1.73 dz and
a k_z,max² = 29.6. On the first five rows, max_z Γ is (0.39–2.3)·10⁻² Γ_max.

Why R2 clips about 30 times more often: its first node is closer to the wall (d+ 0.27 against 0.60, so k there is
smaller by a factor of about 5), and with the same a, its finer z grid makes the smoothing stronger (a k_z,max² 30
against 13).

## Caveats

- hzrow removes the clips, and it keeps the stability argument (a ≥ dt Γ on every row) and the steady states. It is
  **not** shown to be equivalent in time, and the K2c jobs are time-accurate. Over 10 time units on R1, max k reached
  3.65 against 3.41 for base, and the R1 hzrow run had 66 unrealizable node-steps in the outer layer (min eigenvalue
  −0.097 at y −0.67; base had 0). The noadv and nodxz variants also produced unrealizable nodes (rdt2's b depends on
  A and ω, not on k). These variants are perturbations used for diagnosis, not proposals.
- The windows are short (2–10 time units, one state per grid). nu_imp is frozen. The small-dt pair covers only 0.25
  time units.
- The clipped amounts are tiny (|kn| about 10⁻⁶ on R2 and 10⁻³ on R1 at those nodes). Whether that matters for the
  frozen K2c "bad job" rule is the coordinator's call, not a finding of this report.

## Files

`clip_diag.py` (step with a copy of `komega_step`; variants base, nohz, noadv, nodxz, advimp, nohz_advimp, hzrow;
optional dt factor) and `hz_width.py` (filter width against Γ per row). The logs are in `logs/`, one per run named
`<grid>_<variant>[_dt<factor>].log`. Reproduce a run with
`OMP_NUM_THREADS=1 python3 data/d81_k2c_diag/clip_diag.py channel_D81_R2_a base 400` (the extra arguments for each
run are in the table above). The advimp variants are in the script but were not run, because advection is positive at
every clipped node. `src/`, `tools/` and the frozen K2c files were not changed.

## Follow-up: the hz_row option (2026-12-18, screen-grade numerics)

`RansParams.hz_row` (new, default off; hz_imp unchanged) uses the row-wise width a(y) = dt max_{x,z} Γ(y) for k and
Lam. Check: `validation/turbmom_flow3d_hz_fix_check.py` (+ `.log`; criteria frozen in its docstring before the run).
From the t = 300 checkpoints, dt 0.005, nu_imp fixed:

- k clips over 10 units: R1 0, R2 0 (hz_imp: 72, 1406). Stable on R2 at dt 0.005. 1D C0 base identical bit for bit;
  resume bit-identical; C++ backend agrees to round-off (the option is in the shared Python komega_step).
- Realizability: the time-accurate reference (hz off, dt/20) is itself unrealizable on R2 in the same outer band
  (51 node-steps from t+3.7 at y ≈ −0.71). hz_row has 10× its node-time over 4 units (0.125 against 0.013; criterion
  FAIL), but less than hz_imp over 10 units (1.04 against 1.69); hz_imp and hz_row at dt/4 are unrealizable there
  too. On R1 there are none in any run. The outer-layer unrealizability of the earlier hzrow run is therefore a property of
  the rdt2 trajectory near its realizability boundary, which the time step and the smoothing make more or less frequent. It
  is not caused by the row-wise width.
- Time accuracy over 1 unit on R1 (against hz off at dt/20): hz_row 0.5% U, 3.2% k, 10.2% v_rms; hz_imp 0.5%, 3.4%,
  12.5% (criterion 1%: FAIL for both). The error falls about linearly with dt and is mostly not from hz: at dt/10 the
  hz part (difference from hz off at the same dt) is 0.05% in v_rms for hz_row and 0.67% for hz_imp.

Verdict against the frozen criteria (verbatim from the check log): `Summary: (1) PASS, (2) FAIL, (3) FAIL, (4) PASS,
(5) PASS, (6) PASS, (7) PASS`. (2) and (3) stand as FAIL. Diagnosis beside them: the time error is mostly the
first-order Lie splitting (hz part 0.05% for hz_row against 0.67% for hz_imp at dt/10), and the dt/20 reference is
itself unrealizable in the outer band. hz_row removes the clips, which was the defect. Coordinator decision
(2026-12-18): it is to be merged as an option with defaults unchanged once K2d finishes. Any channel re-run gets its
own freeze, with dt refinement and these limits, and goes to the judge.
