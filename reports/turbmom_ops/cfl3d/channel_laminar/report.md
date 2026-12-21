# CFL3D body-force patch and laminar checks

**Short answer: no patch is needed.** CFL3D at 776d516 already has a constant x body force, keyword `xdir_only_source`. It passed all the laminar checks below unchanged. I did not invent an `i_bodyforce`/`bodyfx` pair, because it would only duplicate this hook. Nothing in /home/user/transition-research was touched. If you still want the alias names, that is a few lines in readkey.F.

## The existing hook (no diff)
- **Keyword:** `xdir_only_source <value>` in the `>` ... `<` keyword block. It is parsed in `libs/readkey.F` (default 0.0, line 671; parse at line 1743). It is passed to the other blocks in `dist/trnsfr_vals.F` (work(nlast+107)).
- **Where it acts:** `libs/resid.F` lines 1168-1186, after the viscous fluxes and `resnonin`, on every multigrid level. The test is `|xdir_only_source| > 1e-12`. For every cell it does `res(:,2) += -F*vol` and `res(:,5) += -F*vol*u`. The minus sign is right because CFL3D's res is the outflow-minus-inflow residual. The `-F*vol*u` term is the f·u work in the energy equation. The edge cells it also touches are zeroed afterwards.
- **Units:** F is a force per unit volume in the nondimensionalisation ρ∞=1, a∞=1, lengths in grid units. The viscosity is μ = XMACH/REUE (REUE per grid unit, μ/μ∞ from Sutherland). So for a laminar plane channel of half-height H, the force for a target bulk velocity is F = 3 μ U_b / H², with U_b in a∞ units.
- **Limitation:** it is the grid x direction, and the comment in the source says the grid must be Cartesian.
- **mms.F:** it is not needed. Its `exact_flow_force` only subtracts manufactured-solution forcing.
- **Periodic BC 2005 (bc2005.F):** the data line is `BLNB DTHTX DTHTY DTHTZ` with NDATA=4. A block periodic with itself is `1 0 0 0` on both the J0 and JDIM faces.
- **Wall velocity:** BC 2034 applies a wall velocity from the keywords `uub_2034`, `vvb_2034`, `wwb_2034`. The value is global to all 2034 segments and is in a∞ units. BC 2004 has no velocity input.

## How to select it
- Keywords: `ifullns 1`, `xdir_only_source 6.0e-6`, and `uub_2034 0.01` for a Couette lid.
- Boundary conditions: J0 and JDIM are 2005 with `1 0 0 0`, the I faces are 1001 (symmetry), the bottom wall is 2004, and the top wall is 2004 or 2034 (both with TWTYPE 1.0).
- Isothermal walls (TWTYPE>0) are mandatory. Adiabatic walls would heat the fluid without limit, because the force does work and nothing removes the heat.
- Reference input: `runs/p129_a/cfl3d.inp`. The generator is `tools/mkchan.py`.

## Defaults comparison (TMR flat plate 137x97, SA)
I ran the case for 500 iterations in total, with mesh sequencing at 200/150/150. The input is the sa_137 input with only those three NCYC lines changed. Compared with `cmp` on `cfl3d.res`:

| run | result |
|---|---|
| A: no keyword | reference |
| A2: A repeated | byte-identical to A |
| B: `xdir_only_source 0.0` written explicitly | byte-identical to A |
| C: `xdir_only_source 1e-9` | differs from A, and the log prints "Adding x-dir source term", so the hook is live |

- I also ran `make cfl3d_seq` in the copied tree (src_new). It relinked in 10 s and the binary is `cmp`-identical to the original `cfl3d_seq`. No source was changed, so the "patched" and original binaries are the same file.
- Final residual line, runs A, A2 and B: `500 -0.8629055E+01 ...`.
- Runs are in `runs/sa500_{A,A2,B,C}`.

## Laminar checks
**Setup**
- 2-D slab, H=1, z in [0,2], x length 1, J0/JDIM periodic (BC 2005), walls isothermal (Tw=T∞).
- M∞=0.02, ReUE=100 per unit length, so μ=2e-4. F=6e-6, so exact U_b=0.01. Re_b=ρU_b·2H/μ=100, and U_b/a∞=0.01.
- Solver settings: ifullns 1, laminar, no multigrid, local time step with DT=-20, 400000 iterations. Residual fell to 1e-16.
- Convergence: 33 points, U_b is identical to 10 digits at 100k and 400k iterations.
- j cells: 2 (jdim=3).

**Plane Poiseuille, exact U_b = F·H²/(3μ) = 0.01, τ_w = F·H = 6e-6**

| grid (k points) | uniform: U_b rel. error | observed order | stretched (tanh 1.0): U_b rel. error | observed order |
|---|---|---|---|---|
| 33 | 1.941e-3 | | 2.279e-3 | |
| 65 | 4.763e-4 | 2.03 | 5.609e-4 | 2.02 |
| 129 | 1.101e-4 | 2.11 | 1.313e-4 | 2.09 |

- The finest-grid error is 0.011% uniform and 0.013% stretched, against the 0.1% target.
- Max profile error on 129 points: 9.2e-5 of U_b (uniform).
- Variable-property reference: the exact solution above assumes constant μ. A variable-property solution (Sutherland μ(T), viscous heating, Pr=0.72; `tools/varprop.py`) gives U_b lower by 1.2e-5 relative. Richardson extrapolation of the uniform runs gives about -2e-5, so the leftover is the physics, not a discretisation error.

**Momentum balance**
- CFL3D's own printed C_f at the bottom wall on 129 points is 0.0299999993. Times ½M∞² this gives τ_w=5.99999986e-6.
- The sum of the two wall shears divided by F·2H, using the one-sided wall gradient, is 0.99999997 (65 points) and 0.99999999 (129 points).
- This closure is a discrete-conservation identity and holds on any grid, so it is not an accuracy test. U_b and the profile are the real accuracy checks.

**Couette (works), wall velocity via BC 2034 on the top wall, Uw=0.01**

| case | grid | U_b rel. error | wall shear rel. error |
|---|---|---|---|
| pure Couette (F=0), exact U_b=0.005 | 33 / 65 / 129 | 4.8e-9 (all three) | 1.8e-6 |
| Couette+F, exact U_b=0.015, τ_bottom=7e-6, τ_top=5e-6 | 33 | 1.293e-3 | |
| | 65 | 3.167e-4 | 3.1e-6 / -5.0e-6 |
| | 129 | 7.250e-5 | 3.3e-6 / -4.9e-6 |

- Pure Couette is linear, so it is reproduced essentially exactly (1.8e-6 on wall shear, which is a post-processing extrapolation).
- Couette+F is second order, observed order 2.03 then 2.13. Wall-shear sum over F·2H is 0.99999992 on 129 points.

## j cells needed
- Minimum is 2 cells (jdim=3).
- jdim=2 is rejected by precfl3d: "Neither JDIM nor KDIM can be 2".
- jdim=5 gives the same result as jdim=3 to 8e-9 in U_b.

## Runtimes (1 thread, one run on a loaded 4-core machine)
- Poiseuille at 400k iterations: 33 points 17 s, 65 points 31 s, 129 points 57 s. Couette runs are similar, about 20 s to 60 s.
- SA flat plate, 500 iterations: about 4 s.
- The build step in the copied tree took 10 s (relink only).

## Problems and caveats
- Mean density drifts slightly: ρ_mean is 1.00001 to 1.00008, coarser grids drifting more. Mass is not exactly conserved at the walls. It does not affect the laminar U_b, which does not depend on ρ.
- The 1e-12 threshold on |F| silently ignores forces below it. Check this if you work at very low nondimensional force.
- Isothermal walls only (see above), and the force is x only.
- 2-D channel only. In 3-D it should act the same way, since the hook loops over all i, but I did not test 3-D.

## Files (all in /tmp/claude-0/s/755704392552/scratchpad/cfl3d_bf/)
- `results_all.txt`: every analysis printout.
- `tools/`: `mkchan.py` (grid and input generator), `anal.py` (exact comparison), `readq.py` (restart reader), `varprop.py`, `runc.sh`.
- `runs/`: `p33_400000`, `p65_a`, `p129_a` (uniform Poiseuille); `s33`, `s65`, `s129` (stretched); `c0_*` and `cp_*` (Couette); `j5_33`; `sa500_A`, `sa500_A2`, `sa500_B`, `sa500_C` (defaults check).
- `bin/cfl3d_seq_orig`: the binary used for all runs.
- `src_new/`: an unmodified copy of the source tree, rebuilt.
- `rebuild_seq.log`: the rebuild log.

---
Committed by the coordinator. The report is reproduced verbatim. Scripts are in tools/cfl3d/channel/. The analysis printouts are in results_all.txt and the 129-point input is in p129_cfl3d.inp. No CFL3D source was changed.
