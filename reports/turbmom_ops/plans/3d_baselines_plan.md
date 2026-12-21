# Plan: 3-D baseline reproduction in SU2 (owner request 2026-12-20), step 1: TMR 3-D bump-in-channel

Branch `claude/3d-baselines`. Frozen BEFORE any scored SU2 run. No scored run has been made: only cost runs of 12
iterations on the SA model that read s/iteration and memory and nothing else (their C_D was not read). The reference
files are in `data/tmr_bump3d/` (README: citation, URLs, checksums).

## 0. Revision after the judge GATE of commit 0cbf168 (reports/turbmom_ops/judge/3d_baselines_plan_gate.md)
Revision 1 made the 8 required changes of the first gate (marks "(R1)" ... "(R8)"); revision 2 (after `judge/3d_baselines_plan_gate_rev1.md`) makes the five changes of the re-gate (marks "(G1)" ... "(G5)"). Still true: no scored run exists.

**Overall statement (R1).** "SU2 reproduces the TMR 3DB baselines" is claimed if and only if SA AND Wilcox2006-klim-m
(the owner's baselines) each pass all four quantities of section 6 at BOTH L9 and L17, from iteratively converged runs
(section 4). SST-Vm is in scope as a reported extra: its result is shown but does not enter the statement. Any other
outcome is reported per model, level and quantity, with the failing items named, and the statement is "not reproduced"
(or "partly reproduced: ..." listing them).

**Label (R8).** Every C_D and C_D,p number (and any other number that fails the 2% two-resolution rule) is written
"same-grid code-to-code verification, grid-unconverged (2% rule not met)". This is a recorded exception to the
two-resolution rule, granted by the coordinator for code-to-code verification on identical grids; it is not a
convergence claim and no grid-converged C_D or C_D,p is claimed. The result may claim only that SU2's forces agree or
disagree with CFL3D and FUN3D on the same grid within the stated bands. It may not claim model-specific verification from
C_L or C_D,p (those bands do not separate the models, see section 6), or that the 3-D k-omega f_beta term is verified.

## 1. Case and tools
TMR VERIF/3DB, https://tmbwg.github.io/turbmodels/bump3d.html: M 0.2, Re 3e6 on length 1, T = 300 K, adiabatic
no-slip bump wall, symmetry on the flat lower wall, top and sides, total-condition inflow (Pt/Pref 1.02828, Tt/Tref
1.008), static-pressure outflow, reference area 1.5 and length 1, SU2 8.5.0 patched build `/opt/su2/patched-haswell`
(serial: no MPI in this build; 4 cores). Mesh: `tools/su2_tmr_bump3d_mesh.py` builds the TMR grid from the TMR 2-D
PLOT3D files exactly as TMR's `make3d_bump.f90` (viscous wall j = 49..129 of 177 as in the TMR neutral map; boundary
quads outward, checked). Driver: `tools/su2_tmr_bump3d_run.py` (chunked, resumable, run with `tools/run_resumable.sh`).

## 2. Models (SU2 options, named exactly; the TMR variant is the same in all three)
| Model | SU2 options | TMR model |
|---|---|---|
| SA | `KIND_TURB_MODEL= SA`, `SA_OPTIONS= WITHFT2`, `FREESTREAM_NU_FACTOR= 3` | SA (with f_t2) |
| Wilcox k-omega | `KIND_TURB_MODEL= KW2006`, `KW2006_KLIM= YES` (patch 0002-wilcox2006-komega, `tools/su2_patches`), Tu 0.0387298 %, mu_t/mu 0.009 | Wilcox2006-klim-m (the TMR k-omega page, exactly) |
| SST | `KIND_TURB_MODEL= SST`, `SST_OPTIONS= V1994m, VORTICITY`, same inflow turbulence | SST-Vm (extra; uses the third core) |
**Variant evidence (R4).** The committed TMR page texts (`data/tmr_bump3d/pages_text/`) say: SA page "version SA - see full
description on Spalart-Allmaras page" (the f_t2 statement is the flat-plate audit's, `solver_audit/su2_tmr_flatplate.md`,
not this page's: the SA option WITHFT2 is therefore supported by that audit only); SST page "version SST-Vm ... in the
production the second term is not included"; Wilcox page "Wilcox2006-klim-m ... the production term is approximated by
[equation image] which is exact for incompressible flow ... the term is ignored in tau_ij in the momentum and energy
equations" (the equation itself is an image and is not in the committed text). The force files label the runs only
"sst" and "w06". **Disclosure:** the KW2006 patch has a branch active only in 3-D, Pope's f_beta with chi != 0 (patch 0002
lines 281-296). No committed check has ever run it (su2_kw06.md checked 2-D only, where chi = 0), and nothing on the TMR
pages says whether CFL3D and FUN3D included f_beta in 3-D. A k-omega mismatch may therefore come from this term; the
k-omega result is reported with this caveat, and if it fails, one extra run of the same grid with the f_beta branch
switched off is allowed as a diagnostic, labelled as such (not scored).

Numerics as `tools/su2_tmr_run.py` (the TMR flat plate, already reproduced there): Roe, MUSCL without limiter on the
mean flow, first-order upwind turbulence, implicit Euler, weighted least squares gradients; here `LINEAR_SOLVER_ITER= 8`
(a numerical choice, measured 3x cheaper per iteration; the residual agrees with the 25-iteration setting to about three digits for the
first three iterations and then differs, so this is a numerical choice, not an equivalence; logs in
`reports/turbmom_ops/solver_audit/su2_bump3d_runs/cost/`). CFL starts at 50 (the driver default) and is raised only if
the run is stable; every CFL used is logged and the frozen criteria below do not depend on it. SU2 build:
`cost/su2_build_info.txt` (SU2 8.5.0 commit 12eb826f, patches 0001-user-algebraic-stub sha256 7b8c6e51..., 0002-wilcox2006-komega
sha256 dd09ced1...). No SU2 source change except these patches.

## 3. Grid levels and measured cost
Cells (i x j x k nodes): L9 = 9x89x41 = 28 160; L17 = 17x177x81 = 225 280; L33 = 33x353x161 = 1 802 240 (TMR names the
levels by spanwise nodes). Measured here (serial, SA, 2 jobs at a time, 12 iterations, `LINEAR_SOLVER_ITER= 8`; logs committed in `solver_audit/su2_bump3d_runs/cost/` (R5)):

| Level | cells | s/iteration | peak RSS |
|---|---|---|---|
| L5 (informational) | 3 520 | 0.025 | 0.04 GB |
| L9 | 28 160 | 0.28 | 0.21 GB |
| L17 | 225 280 | 2.05 | 1.44 GB |
| L33 | 1 802 240 | not measured | projected 11.5 GB by linear scaling of the L9/L17 values (container has 15 GB): too risky to measure alongside other jobs |

Run: L9 and L17 for SA, k-omega and SST-Vm (6 runs; L5 as a free third level, informational only). Iterations needed
are unknown until run; cap 8000 (the driver default, R6), i.e. at most 4.6 h per L17 run. L33 (SA only, alone in the container, about 16 s/iteration
extrapolated from L17 x 8 cells: an extrapolation, not a measurement) is a stretch goal that I will attempt only if the
coordinator asks after L9 and L17 are done. The finest published grid (65x705x321, 14.4 M cells) is out of reach (about 90 GB).

## 4. Iterative convergence criteria (frozen)
Chunks of 500 iterations from uniform free stream, restart between chunks. A run is converged when, over the last 500
iterations, C_D, C_L and C_D,v each change by less than 1e-6 relative, i.e. |q(n) - q(n-500)| / |q(n)| < 1e-6 (q at
iteration n over its value 500 iterations earlier), AND rms[Rho] is at least 6 orders below its peak. A run that
reaches the cap, diverges or produces NaN may be retried (G1), at most 3 attempts per model and level, in this fixed
order: (1) CFL 50, LINEAR_SOLVER_ITER 8; (2) CFL 20, LINEAR_SOLVER_ITER 8; (3) CFL 10, LINEAR_SOLVER_ITER 25. Each
attempt restarts from uniform free stream, all attempts are logged in the run summary, and the first attempt that meets
the criterion is the one scored (no choosing among converged attempts by their values). A run that fails all three, or
that reaches the cap without this, is "iteratively unconverged": its last value and drift are reported, it is NOT scored
against the bands, and that model and level count as NOT VERIFIED (so the overall statement of section 0 fails). Residual history, C_D and C_L per
chunk are committed (`reports/turbmom_ops/solver_audit/su2_bump3d_runs/`).

## 5. Reference values per grid level (from `force_convergence_*.dat`, published CFL3D | FUN3D)
SA: L9 C_D 5.1687e-3 | 5.2334e-3, C_D,p 1.9810e-3 | 2.1451e-3, C_D,v 3.1877e-3 | 3.0883e-3, C_L 2.3469e-2 | 2.4413e-2.
L17 C_D 3.8918e-3 | 3.8597e-3, C_D,p 6.961e-4 | 7.169e-4, C_D,v 3.1958e-3 | 3.1428e-3, C_L 2.4611e-2 | 2.4816e-2.
SST-Vm and Wilcox2006-klim-m values are in the same files (L9 and L17 rows, `ref/force_convergence_sstv.dat`, `_w06.dat`).
Finest published (65x705x321) SA: C_D 3.5897e-3 | 3.5741e-3, C_L 2.5006e-2 | 2.5046e-2 (grid-trend report only).

## 6. Reproduction criterion (frozen; applied separately to each model, level L9 and L17, quantity q)
m = mean of the CFL3D and FUN3D values of that model on that level, s = |CFL3D - FUN3D|. PASS if
|q_SU2 - m| <= max(s, f_q |m|), with f = 1% for C_D, 1.5% for C_D,v, 1.5% for C_L and 3% for C_D,p
(the larger of the published code-to-code gap and a floor). The model passes a level if all four quantities pass.
**The floors were chosen (R7) after the published gaps were seen** (L17 SA gaps: C_D 0.83%, C_D,v 1.7%, C_L 0.8%, C_D,p
2.9%) and before any SU2 value of this plan exists; each is the width one would call code-to-code agreement for that quantity, and
the floor is only a floor because the criterion uses max(gap, floor) (G5). L17 gaps of the three models (SA/SST/W06):
C_D 0.8/1.0/0.5% against floor 1%; C_L 0.8/2.2/1.2% against 1.5%; C_D,v 1.7/1.9/0.1% against 1.5%; C_D,p 3.0/3.1/2.9%
against 3%. For SST the L17 gaps of C_L, C_D,v and C_D,p exceed the floors, so there the published gap, not the floor,
sets the band; the floors bind only where the two codes happen to agree closely (C_D, and W06 C_D,v).
They are limitations of the plan, not derived numbers. Discrimination (judge): C_L and C_D,p bands do not separate the
three models at either level, and C_D,v does not separate SA from SST at L17; only C_D (and C_D,v at L9) does. The bands
are tight enough to reject a solution one grid level off (SA L33 C_D is 6.7% from the L17 mean).
Quantity definitions: C_D and C_L are the SU2 wall-marker forces over reference area 1.5 (drag along x, lift along z);
C_D,v is the integral of the SU2 wall skin-friction vector (x component) over the wall using dual-cell areas
(1/4 of each adjacent quad's area vector), C_D,p = C_D - C_D,v. C_D,v is divided by the reference area 1.5 (G2), like C_D.
Check: the same integration of the pressure must agree with C_D,p to 0.5% of C_D; if not, the split is "unresolved",
C_D,p and C_D,v are NOT scored, and that model-level is NOT VERIFIED (strict reading: a pass needs all four quantities scored).
Surface pressure (informational only, R3; it never enters the pass/fail statement and a miss is not a model verdict):
SU2 L17 wall Cp at the viscous-wall nodes is compared with the published L33 Cp at the same (x, y) positions. Every
L17 node is also an L33 node (the grids are nested, every second node). Matching is by coordinates, not index: each SU2
wall node is matched to the published node of the same code and model with |dx|, |dy| < 1e-6 (CFL3D: the ordered
`cp_surface` zone; FUN3D: the zone "4000_QUAD" viscous wall, 5313 nodes; unmatched nodes are counted and printed).
Reported per code: the relative L2 difference ||Cp_SU2 - Cp_ref||_2 / ||Cp_ref||_2 over the matched nodes (plain
unweighted sum over nodes), the difference of the minimum Cp, and the location of the minimum. `cp_y0` is a vertical-plane
slice, not used. Context for reading it: L17 vs L33 differ by the grid alone.

## 7. Grid check (honest statement of what is possible; exception recorded by the coordinator, R8)
The owner's rule is two resolutions within 2%. It cannot hold on L9 and L17 for the force coefficients: the published
values move from L9 to L17 by C_D -25% (SA CFL3D), C_D,p -65%, C_L +4.6% (SA; SST +4.8%, W06 +4.7%) and C_D,v +0.3% (SA)
but +2.2% to +4.4% for SST and W06. So (G3) every force number of this case, C_D, C_D,p, C_L and C_D,v alike, is labelled
"same-grid code-to-code verification, grid-unconverged (2% rule not met)" unless the SU2 L9 -> L17 change of that quantity
is itself within 2%, in which case it is marked converged by the 2% rule. The coordinator's recorded exception is asked
to cover every quantity that fails the 2% rule, not only C_D and C_D,p. A grid-sequence check (the SU2 difference L9 -> L17
against the published difference of the same model) and a Richardson estimate with L5, L9, L17 are reported beside it.
If L33 is run, the 2% rule is tested on it too.

## 8. Outputs
`validation/turbmom_su2_bump3d.py` plus `.log` (reads the committed run summaries, applies sections 5 and 6, prints the
table), the comparison in `reports/turbmom_ops/solver_audit/su2_bump3d.md`, state in `3d_baselines_STATE.md`. Negative
results are reported as negative. Any deviation from this plan (CFL, a restart, a changed grid level) is logged there.

## 9. Amendment 1 (after the failure of the frozen numerics; coordinator approval in principle 2026-12-21)
Observed (not scored; `solver_audit/su2_bump3d_numerics_diag.md`, commit 34e36d3): the section 2 numerics (Roe, unlimited
2nd-order MUSCL, weighted-least-squares gradients) do not converge on this 3-D grid at any CFL of the ladder; first-order
converges but is far from the references. Section 2 is amended by choosing the flow scheme by convergence ONLY:
- Candidates, tried in this order on the L9 SA case (CFL 20, LINEAR_SOLVER_ITER 8, Green-Gauss gradients, 3000
  iterations from uniform flow) with `tools/su2_bump3d_select.py`, which prints only the orders of rms[Rho] drop. A
  candidate passes with at least 6 orders. Forces of these selection runs are not read until the choice is committed.
  1. JST central scheme, default sensor coefficients (0.5, 0.02), unlimited, no MUSCL.
  2. Roe with unlimited 2nd-order MUSCL and first-order turbulence convection. NOTE: this is already the section 2 setting
     (MUSCL_TURB = NO in `su2_tmr_run.config`); it was tried with Green-Gauss in the diagnostics (res about -3.5, limit
     cycle) and is recorded as failed; it is re-run only to put the line in the selection record.
  3. Roe + MUSCL + Green-Gauss + Venkatakrishnan limiter, K from the fixed list {50, 10, 5, 1}, the largest K that passes.
     Disclosure: the diagnostics already showed K = 5 converges (-6.3) and K = 50 does not (-5.0), and the L9 forces of K = 0.05,
     5, 50, 500 were seen then; K = 10 and K = 1 have not been run.
- The first candidate that passes is used for EVERY model and level; then the section 4 ladder (CFL 50/8, 20/8, 10/25) applies
  to that scheme unchanged. If SST or k-omega or L17 does not converge with it, that model-level is NOT VERIFIED (no second
  selection).
- Gradients are Green-Gauss in all attempts of this amendment (the diagnostics with unlimited MUSCL were better with it).
- Labels: a result from candidate 1 or 3 is labelled "scheme differs from the references (CFL3D, FUN3D: Roe UMUSCL)";
  candidate 3 also "limited, so first-order-accurate at extrema"; candidate 2 would need no label but already failed.
  The criteria of sections 5 and 6 are unchanged; the bands are NOT adjusted to the scheme.
Selection outcome and the chosen scheme are recorded below before any scored run is launched.

### 9.1 Selection outcome (2026-12-21, `tools/su2_bump3d_select.py`, L9 SA, CFL 20, 3000 iterations, forces not read)
rms[Rho] peak-to-final drop in orders: JST 3.97; Roe unlimited MUSCL 2.96; Venkat K = 50 2.53, K = 10 3.39, K = 5 3.81, K = 1 3.87.
By the amendment's rule (at least 6 orders from the peak) NO candidate passes. Cause: this case starts from a uniform stream whose
first-iteration residual is already small (rms[Rho] about -2.5, which is the peak), so a 6-order drop would need rms[Rho] about
-8.5, which the earlier diagnostics never reached even for the limited scheme (-6.4). The same 6-orders-from-peak criterion is in
section 4 and would fail every run for the same reason. No scheme is chosen and no scored run is launched; the criterion
needs the coordinator's decision (for example: final rms[Rho] at most -6 absolute, together with the section 4 force-drift test).

### 9.2 Convergence criterion for selection and for section 4 (coordinator decision 2026-12-21; replaces "6 orders from the peak")
A run is converged when its final rms[Rho] <= -6.0 (absolute log10) AND the relative change of C_D and C_L over the last
1000 iterations is < 1e-6, |q(n) - q(n-1000)| / |q(n)|. (Section 4's "500 iterations" and "6 orders below the peak" are replaced by
this; its retry ladder, cap and scoring rules stay.) The -6.0 threshold was set AFTER the selection residuals of 9.1 were seen
(residuals only, no forces). Forces are read only for the drift test, not their values, until the scheme is fixed.
Evaluation of the existing 3000-iteration selection runs (`tools/su2_bump3d_select.py --evaluate-only`): final rms[Rho] / drift:
JST -6.48 / 3.1e-2; Roe unlimited -3.50 / 7.6e-1; Venkat K=50 -5.04 / 2.9e-2; K=10 -5.90 / 2.9e-2; K=5 -6.32 / 2.4e-2; K=1 -6.37 / 2.1e-2.
None passes at 3000 iterations: the residual is below -6 for JST, K=5 and K=1 but C_D and C_L are still drifting by 2-3% per 1000
iterations. Decision (mine, after seeing these drifts; to be re-gated): the selection runs are extended to the section 4 cap of 8000
iterations (fresh runs, same settings, JST, K = 50, 10, 5, 1; Roe unlimited is excluded: it limit-cycles at -3.5), and the rule of 9
applies unchanged to the 8000-iteration outcome (first candidate in the order JST, Roe, K = 50, 10, 5, 1 that passes 9.2).

### 9.3 Selection outcome at 8000 iterations (2026-12-21; 9.2 criterion; residuals and drift only, forces' values not read)
Final rms[Rho] / max relative drift of C_D, C_L over the last 1000 iterations: JST -7.39 / 8.8e-3; Venkat K=50 -5.05 / 9.2e-3;
K=10 -5.94 / 8.5e-3; K=5 -6.44 / 8.8e-3; K=1 -6.70 / 9.1e-3. NO candidate passes (the drift test needs < 1e-6).
Observation: the drift is the same, about 0.9% per 1000 iterations, for schemes whose residuals differ by 2.3 orders (JST -7.4, K=50
-5.05), and it fell from 2-3% at 3000 iterations to 0.9% at 8000. So it is a slow mode common to all schemes (the solution
approaching its steady state, probably the wall layer and far field under local time stepping at CFL 20), not a limit cycle.
At that rate (about 1/n^2) a 1e-6 drift needs many tens of thousands of iterations: not affordable at L17 (2.05 s per iteration,
8000 iterations = 4.6 h; 1e-6 would be of order 1e5 iterations). The 1e-6 force-drift test of 9.2 cannot be met here. No scheme is
chosen; no scored run launched; the criterion and the budget need a decision.

## 10. Amendment 2 (coordinator decision 2026-12-21: JST selected; CFL adaptation; drift 1e-4; caps) and its test
Frozen numerics for every model and level, replacing section 2's flow scheme and section 4's criterion and caps:
- Flow: JST central flux, `JST_SENSOR_COEFF= ( 0.5, 0.02 )`, no MUSCL, Green-Gauss gradients; turbulence equations first-order
  upwind as before. Label on every result: "scheme differs from the references (CFL3D, FUN3D: Roe UMUSCL)".
- CFL adaptation (`CFL_ADAPT= YES`, `CFL_ADAPT_PARAM= ( 0.5, 1.5, 10, CFLmax )`; factors 0.5 and 1.5 and the minimum 10 are my choice,
  disclosed). Ladder attempts: (start 50, max 1000, lin 8), (20, 200, 8), (10, 50, 25).
- Converged when final rms[Rho] <= -6.0 AND C_D, C_L and C_D,v each change by < 1e-4 relative over the last 1000 iterations
  (C_D,v added to the coordinator's "every force coefficient"; the side force is zero by symmetry). Caps: 30000 iterations at L5 and L9, 20000 at L17.
  If a cap is hit: the value is reported with a fit C(n) = C_inf + a / n^p to the last chunks, with its spread, labelled
  "iteration-unconverged", and is NOT scored as verified.
Test (L9 SA, the driver of commit 3d59222, 6000 iterations, `/tmp` scratch, not a scored run): the residual reaches -5.9 after 500
iterations and -7.5 after 6000 (adaptation works, no NaN). C_D is settled (relative change 1.5e-4 per 500 iterations at 3500
falling to 2e-5 at 6000), C_D,v likewise, but C_L is still falling by 1.3% per 1000 iterations at 6000 (0.0265 at 1000, 0.0249 at 6000),
so the 1e-4 test is not yet met and the cap of 30000 decides whether it will be. Forces were seen in this test (C_D about 4.36e-3, C_L about
2.49e-2 at 6000 iterations, against published L9 values 5.2e-3 and 2.4e-2): the scheme was already fixed, but the numbers are
disclosed and the bands of section 6 are not changed.
