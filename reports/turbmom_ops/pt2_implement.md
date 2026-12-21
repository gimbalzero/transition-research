# principle-pt2 implementation (helper session `claude/pt2-implement`)

Engineering only, no new physics, no fitting, frozen set `principle-c1`. Rule: D87 (`reports/turbmom_derivations.md`,
§12-§15 over §4); judge `judge/D87_derivation_rev2.md`, referee `referee/D87.md`. Held-out P87c rows (step, cylinder,
NACA 4412, hill, hump) are NOT run here. Does not touch `reports/turbmom_ops/v8/` or the v8 tools.

## Plan and state (updated at each milestone)
| # | item | state |
|---|---|---|
| 1 | shared evaluator `src/turbmom/pt2.py` (+ `pt2_fields.py`, `tests/test_pt2_field_operator.py`) | done: 10 tests reproduce the D87 `.log` (W1, W2, R2f, W3, W4, W4b) as text |
| 2 | rans2d closure option `rans2d.PT2` (new class, nothing else in `rans2d.py` changes) | done; `tests/test_rans2d_pt2.py`; verify_logs on touched scripts: see below |
| 3 | SU2 patch `tools/su2_patches/0003-principle-pt2.patch` (applies on 0001+0002), build `/opt/su2pt2/patched-haswell` (`CPU_ARCH=haswell`, serial) | done |
| 4 | cross-check channel Re_tau 550 and ZPG plate (scripts + logs) | done: channel and plate scripts, logs (`validation/turbmom_pt2_{channel,zpg}.log`), verify_logs OK on both; pytest pt2 tests 13 passed |

## Scope notes (stated, not chosen)
- 3-D: D87 §10/§14.2 define 3-D only as a definition and ran nothing. Implemented: the 3x3 conditioning g (E87.2) and
  the reduction of a z-extruded state to its 2-D section; a general 3-D chord/foot evaluation is not implemented.
- Sampling: `Field(sampler="uniform")` is the check script's fixed step (used to reproduce its log);
  `sampler="mesh"` is D87 §12.6 (grid-line crossings plus the midpoint of each piece, Q1) and is the one used on
  SU2 meshes (the fixed step would need ~10^6 samples per chord at y1+ = 0.5).

## Choices that are D87's, as implemented
- A = SU2's nodal **Green-Gauss** gradient (D87 §12.6); cfg `NUM_METHOD_GRAD= GREEN_GAUSS`. The v8 wall rows use
  `WEIGHTED_LEAST_SQUARES`; a first set of channel runs with WLS is kept in `reports/turbmom_ops/pt2_su2/wls_variant/` as a
  sensitivity (their C_f is in the channel log). On a tensor grid GG is the central difference inside and one-sided at
  boundary nodes; the evaluator's copy reproduces SU2's |S| (mu_t = rho l^2 |S|, 1e-9 relative, column `mu_t_check` of the
  `_track.csv` files).
- Owner rule: §4 item 4's field rule (§15.1), no crossing-node branch. Streams, 1% levels, g* = 2/3, tie rules: as D87.
- Plate: inflow, outflow and top are 'stream' by type (§12.5); the wall begins at the inflow plane (as §15.2 for the step).

## Findings worth the coordinator's eye (not ambiguities of D87)
- At a stress zero l ~ tau_hat^p (p = 0.639) with tau_hat -> 0, so l is not Lipschitz there. In the 2-D channel the centre
  node's tau_hat is the mismatch between the numerical wall shear (SU2's wall-node gradient, 0.9995-0.9998 of the exact 1) and the
  body force, ~5e-4, giving l(centre) ~ 3e-3 against 0 in 1-D (max l 0.134). It converges with the flow; it slows the
  l-iteration (the stop test `dl < 1e-6` needs the flow converged to ~1e-12).

## Plate progress (2026-12-21)
- SU2 2-D G1: 30000 iterations, flagged NOT CONVERGED by the driver's own stop test (C_f(x) change < 1e-6 per chunk); the
  change per 1000-iteration chunk sat at 5e-4 to 1.5e-3 from iteration 8000 on (the ambient l toggles; D87 finding above), while
  the C_f(4061) read-out is stable to 4e-6 relative over the last 5000 iterations (0.0028845). Reported as such, not as converged.
- rans2d G1 (600 iterations, fixed budget, relax 0.3): done; spread over the last 5 blocks up to 3 % at Re_theta 4061.
- SU2 G2 starts from G1 with the new flag `--init-unconverged` (stated), fixed budget maxiter 8000 (G1's read-out was flat
  long before that); rans2d G2 running (about 15 min per block of 50).

## Plate result (2026-12-21; implementation check, not a scored row)
- Two-grid change (G2 vs G1) within 2 %: SU2 max 0.55 % (0.12 % at Re_theta 4061), rans2d max 1.4 %. SU2 G1 (30000 it) and G2 (8000 it, from
  G1) both ended at maxiter (driver stop test not met; read-out flat, see above); rans2d is a fixed 600-iteration budget with up to 3 % block spread.
- Solvers: SU2 G2 against the 1-D march: -2.9 % at Re_theta 4061 (max 12.8 % at the first station 1006, near the inflow); rans2d G2 is
  +11.5 % above the 1-D march at 4061 and +12.9 % above SU2 (DIFFER). Not diagnosed here: the rans2d plate run is a short fixed budget (still
  drifting), its top is a pressure outlet where SU2 has MARKER_FAR, and its tau_w is cell-centred. Reported, not tuned. Ask for the coordinator: whether
  rans2d on the plate is wanted as a cross-check at all or only SU2 vs the 1-D march.
- check_repo: the 9 `inputs` FAILs ("log reads file changed after the log") are on origin/main as well, none are pt2 files.

## WIP note: R11 findings from the plate cross-check and the rans2d-vs-SU2 gap (coordinator's request 2026-12-21; all G1)
Implementation findings, not scored rows, not evidence for the law.
1. **Marched rows (R11).** SU2 G2 against the 1-D march (`principle_lea`): -2.9 % at Re_theta 4061, up to 12.8 % at the first station
   (1006), where the 2-D flow is still adjusting from the inflow (both 2-D codes relaminarise the Re_theta 677 DNS inflow to Re_theta
   ~280-440 before it regrows; the 1-D march does not see this). So a marched 1-D row and its SU2 row differ by a few percent far downstream
   and by ~10 % near the inlet; a 1-D-only bar is not the SU2 bar for plates.
2. **SU2 stop test.** Neither SU2 grid met the driver's C_f(x) < 1e-6 test (G1 30000 it, G2 8000 it); C_f(4061) is flat (4e-6 relative over the
   last 5000 it on G1, 2e-4 per 1000 it on G2). The test is dominated by the ambient (free-stream) l toggling, as in the finding above.
3. **rans2d vs SU2, diagnosis (time-boxed ~2 h of runs).**
   (1) rans2d run to a stop test (2000 it, stop at 2e-4 over 3 blocks): **not met**; C_f(4061) wanders 0.00326-0.00338 (block-to-block l
   chatter); it does not settle, and the converged-or-not question does not remove the gap (still +14 to +22 % over SU2 at every station;
   `pt2_rans2d_zpg_G1_conv.csv`). (2) Same mesh, same inflow profile, same x origin by construction (`su2_pt2_run.plate_xy`,
   `inflow_profile`); the first-cell values differ only because rans2d's first point is a cell centre (y 5) and SU2's a node (y 10).
   (3) Profiles and l at x = 3e4, 1.9e5, 4.1e5, 8.2e5, 1.6e6 (SU2 final restart against rans2d dump): near the wall u and l agree to a few %
   at x <= 2e5 (identical C_f there); from x ~ 4e5 rans2d carries a **non-zero l in the free stream** (l = 3600 at y = 1e4, 1600 at y = 1e5;
   SU2: 0 there) and a free-stream velocity defect (u = 0.959 at y = 3e4, x = 1.6e6). The cause is the top boundary: rans2d's pressure
   outlet lets the free stream sag, the shear/pressure gradient it creates is read by the operator as an edge and a stress zero away from the
   wall, and the extra l thickens the layer (D87 finding: l is not Lipschitz at a stress zero). SU2's MARKER_FAR pins the free stream.
   **Test:** the same rans2d run with the top set to v = 0, u = U_e = 1 (`--top lid`, 1000 it, spread 2e-4): the gap falls from +14..+22 % to
   **+2.5 % at Re_theta 4061 (+8.3 % at 1006, +3 % from 3000)** (`pt2_rans2d_zpg_G1_lid.csv`). Cause found for the bulk of the gap: the top
   boundary condition; the remaining 2.5-8 % (largest near the inlet) is not diagnosed (cell-centred vs nodal A and tau_w, l relax 0.3 with
   refresh 10 against SU2's 1.0 with chunks of 1000).
   Not done: the dump of the operator's own inputs (tau_hat, owner, edge Y) at one station from both codes; profiles and l above are the
   substitute. The default rans2d plate runner (`--top outlet`) is unchanged, and the committed zpg log still uses the outlet-top G1/G2 files.
