# Proposal: benchmark v2 rows for "Separated flows: stall, bluff bodies"

Status: PROPOSAL from an infra (data-only) session, 2026-12-11, base commit d00d232. No solver was run, no rule was
tested, and `progress_benchmark.json` / `tools/progress.py` are unchanged. The parent decides benchmark v2.

The family scores 0 because it has no rows. Below are five cases with citable targets, each recorded in its own data
directory (citation, definitions, values from every source read, spread, "Consequence for scoring"). Every number
was read from a document or open data file in this session; numbers that could only be recalled were left out.

## Proposed rows

| # | Row name | Quantity (definition) | Target band | Measured / reference values | Source (data directory) |
|---|---|---|---|---|---|
| 1 | backward-facing step, x_r | x_r/H, mean zero of bottom-wall C_f behind the step | **6.0-6.6** | 6.26 +- 0.10 (oil flow); 6.28 from committed C_f; 6.0 and DNS 6.28 at Er 1.2 | Driver & Seegmiller 1985 (`data/backstep_driver1985`) |
| 2 | periodic hill Re_H 10595, x_reat | x_reat/H, zero of lower-wall shear behind the crest | **4.4-4.8** | DNS 4.51; LES 4.69 | Krank et al. DNS; Breuer et al. 2009 LES (`data/periodic_hill_breuer2009`) |
| 3 | periodic hill Re_H 10595, x_sep | x_sep/H, zero of lower-wall shear on the lee of the crest | **0.14-0.26** | DNS 0.19; LES 0.19 | same |
| 4 | NASA hump, bubble length | L_b/c = x_reat - x_sep (zeros of C_f) | **0.40-0.49** | exp 0.445; WRLES 0.43; RANS about +35% | Greenblatt et al. 2006; Uzun & Malik (`data/hump_greenblatt2006`) |
| 5 | NASA hump, x_reat | x_reat/c | **1.06-1.15** | exp 1.11 +- 0.003; WRLES 1.06-1.095 | same |
| 6 | NACA 4412 near max lift, x_sep | x_sep/c, upper-surface mean separation, alpha 13.87 deg, Re 1.52e6 | **0.78-0.87** | 0.85 (Caltech flying hot wire); 0.80 (RAE LV) | Coles & Wadcock 1979; Wadcock 1987 (`data/naca4412_coles_wadcock1979`) |
| 7 | circular cylinder Re_D 3900, L_r | L_r/D, base to zero of mean centreline velocity | **1.3-1.6** | 1.51 +- 0.02 (PIV); 1.33 +- 0.2; outlier 1.19 | Parnaudeau et al. 2008 via Pereira et al. and Ali et al. (`data/cylinder_re3900_parnaudeau2008`) |
| 8 | circular cylinder Re_D 3900, C_d | mean drag coefficient | **0.96-1.00** | 0.98 +- 0.01 (Norberg); 0.98 +- 0.005; 0.99 | same |

Why each band (one line each; the full reasoning is in each README):
1. Measured +-0.10 widened to the 6.0-6.3 cross-experiment spread at similar expansion ratio and inflow sensitivity.
2. DNS-to-LES range (4%) widened by about 2%; experiment gives no number in a source read.
3. Two resolved simulations agree at 0.19; +-0.05H because crest separation is weak and resolution-sensitive.
4. +-10% of the measured 0.445; standard RANS (+35%, about 0.60) falls outside, so the row discriminates.
5. LES set-up sensitivity below, +3.5% above the measured 1.11.
6. Two-facility range plus 1.5% c (one degree of effective incidence; Wadcock 1987).
7. Modern experiments with stated uncertainty; the 1.19 value (Lourenco & Shih) is outside, for the parent to rule.
8. Every experiment listed gives 0.98-0.99; widened by 1%.

Suggested weighting if the parent wants one case = one row: use rows 1, 2, 4, 6, 7 (one geometric length per case).
Row 4 is preferred to row 5 because the bubble length is what RANS gets wrong and is less sensitive to the
end-plate question.

Every band mixes measurement spread with set-up sensitivity (inflow boundary layer, tunnel walls, inflow
disturbances). The READMEs keep the parts separate (lessons: keep prediction, measurement and numerical uncertainty
apart). A frozen prediction still has to state its own numerical error.

## Dropped or deferred, and why

- **Square cylinder (Lyn et al. 1995):** no open source was read this session; nothing recorded.
- **NACA 0012 C_l,max (Ladson 1988, NASA TM-4074):** the open NTRS PDF is above the fetch size limit and was not
  read. It can be added later by a direct download and `pdftotext`.
- **NACA 4412 C_l:** not stated numerically in the pages read. The surface C_p file is committed if the parent wants a
  C_p row (TMR calls the case "somewhat weak": tunnel influence and a velocity-normalisation inconsistency).
- **Periodic hill experiment (Rapp & Manhart 2011):** only plotted reattachment values in the sources read; Fröhlich
  et al. 2005 LES values were not read either. Neither is a target.
- **Cylinder:** the Parnaudeau PIV value appears as 1.51 +- 0.02 in one secondary source and 1.56 +- 0.21 in another.
  Add Parnaudeau et al. 2008 (Phys. Fluids 20, 085101) to the wanted-papers list and check it before freezing row 7.

## Can any current solver run these cases? No.

The solvers in `src/turbmom/` are 1-D similarity solvers (`freeshear.py`, `wake.py`, `walljet.py`, `sigma.py`
similarity mode), wall-normal 1-D solvers for parallel flows (`rans1d.py`, `cpflow.py`, `principle.py`, `sa.py`, `komega.py`),
downstream-marching boundary-layer solvers (`bl.py`, `klbl.py`, `sigma.march`), and one 2-D cross-section solver
for streamwise-invariant duct flow (`duct.py`, `compressible_duct.py`). None can represent reversed mean flow along
the stream: a marching boundary-layer method breaks down at separation (the Goldstein singularity), and the duct
solver has no streamwise direction. So every proposed row would score "cannot run = failed" today.

Needed capability, in order of increasing cost:

| Capability | Rows it opens | Notes |
|---|---|---|
| Steady 2-D incompressible RANS on a Cartesian grid (elliptic, pressure-velocity coupled), with the principle as the stress closure | 1 | Simplest geometry (straight walls, a step); inflow profile from the existing ZPG marcher matched to the measured upstream C_f. Recommended first. |
| The same on a body-fitted (curvilinear) structured grid | 2, 3, 4, 5 | Periodic hill has periodic BCs (no inflow ambiguity); the hump needs the TMR grid and contoured top wall. TMR provides grids. |
| C-grid around an airfoil with far-field BCs | 6 | TMR provides NACA 4412 grids; free-air versus tunnel conditions remain an open issue. |
| Unsteady (URANS 2-D or 3-D, or scale-resolving) solver | 7, 8 | The cylinder mean wake is an average of vortex shedding; a steady RANS solution is a different quantity. |

The principle is defined pointwise from local stress and wall distance (see `duct.py`, which already applies it with
the nearest-wall distance in 2-D), so the closure itself carries over to these geometries. The cost is the elliptic
mean-flow solver. Building one is an infrastructure task in its own right and needs its own convergence and
verification standard (for example, reproduce the TMR SA results for the step before using it for the principle).
