# B1D stage two: state (branch claude/b1d-rows)

## HANDOVER (read this first)
- **Task.** Rows for the B1D 1-D benchmark from committed data, per `benchmark_1d_design.md` (93ff30f, frozen with
  limits, amendment 1 sections 16-17). No turbulence model is run on any row; our own rules are never run.
- **Done (deliverables 1-4).**
  - `tools/b1d_rows.py` writes `reports/turbmom_ops/b1d/rows.json` (110 rows, 14 flows; F1 35, F2 26, F3 27, F4 2,
    F5 7, F6 7, F8 6). `--check` rebuilds and compares.
  - `tools/b1d_seen.py` writes `reports/turbmom_ops/b1d/seen.json` (section 5.2 scope; 13 of 14 flows seen,
    only `injection_suction` not seen).
  - `validation/turbmom_b1d_rows.py` and `.log`; `tools/verify_logs.py` reproduces it. It reproduces every list of
    design section 16: rotating channel, curved channel, rotating pipe, Superpipe, Cheng and the annulus alpha reading.
  - F7 and F5 transitional roughness: not read, no rows. The F5 fully rough rows (Nikuradse, Yang 2022) are in.
- **Feasibility smokes (a)-(c) done** (`smokes/smokes.md`, script and three logs; SU2 8.5.0 vanilla, 2-D slabs, no
  number used): (a) spanwise rotation + streamwise periodic **does not work** (absolute-velocity rotating frame gives the walls
  the rigid-rotation velocity); (b) compressible body force + periodic markers **works** (wall shear balances force to 0.2%;
  needs an outer loop for constant mass flow); (c) transpiration via velocity-inlet markers **does not work as designed**
  (normal velocity exact, but no no-slip / wall shear: +7.7% on U_b in the laminar exact check). F3 rotating channel and F4
  are blocked R11 items for SU2 until a source patch or an owner decision.
- **Not done / not claimed.** Rows are not gated. rows.json is not blind. Floors were written knowing the S-A and
  k-omega 2006 v7 outcomes. No SU2 path is claimed except as `smokes.md` states.

## Readings I had to choose (for the row-list GATE; each is flagged in rows.json notes)
1. **Couette C_f at Re_tau 509 (P14 Re_c 10133).** Lee & Moser 2018 (Re_tau 502.6, 1.3% away) matches within 2% and
   is a more recent DNS with no stated uncertainty for either, so the fixed order of 4.1 makes it the *primary*;
   the centre is its value (0.0050528) instead of the row source's (0.0050555), and w_ii = 0.027%. The floor (1%)
   still sets w. This is the only row where the primary is not the row source. Alternative reading: the row source
   always supplies the centre (difference 0.05%).
2. **Corenflos pure Poiseuille case** (Uw = 0, `poispur1`) is a row (the source lists it as a case). An F1 reading
   would drop it. Affects 2 of 7 Corenflos rows.
3. **Corenflos Couette-type** uses station 5 (`typcou5`); station 4 (`typcou4`) is the same case at another station
   and is not a row (duplicate by parameters).
4. **CP w_ii.** No cross-data-set matching among KKH, Corenflos, CPQS and Cheng: their input parameters are defined
   differently (wall speed convention, Re = Uw h/nu vs sqrt(Re_c^2+Re_M^2)), so no reference has a matching parameter.
5. **Annulus near miss.** Wang et al. 2026 (alpha 0.5, Re_f 2450) vs Orlandi 2025 alpha 0.5 (R_b 5010, Re_f 2505):
   Re differs by 2.2%, outside the 2% match, so w_ii = 0. The C_f values differ by 2.4%. Printed in the log.
6. **Compressible pipe M_b = 3 (P3).** No committed numeric C_f (file has no header; README row has none): the row is
   not made, as section 3 says. Pipe has 3 rows, channel 4.
7. **Nikuradse.** r/k = 507 never reaches k_s+ >= 70, so it has no row (5 rows). Yang 2022: k_s+ 78.75 and 105 only.
8. **Superpipe w_i = 0.** McKeon 2004 is not read; the data README gives velocity +-0.3% and U+ +-0.57% (95%) and a
   1% reprocessing spread, none stated for lambda. The 2% floor exceeds 2 x 0.57%, so w is the same either way.
9. **Sink flow w_i.** Digitisation errors in the README (R_theta 2% at K = 2.75e-6; H 0.01) have no stated level and
   are read as sigma (x2). Jones & Launder's R_theta is a figure reading in README text, not a committed numeric
   file, so it is not a band member.
10. **Zero-stress point per wall (T2 windows).** KKH and Corenflos: from the linear stress law of the two wall
    stresses (reproduces the README's 1.556, 1.813, 1.974 for KKH CP1-3 as 2/(1+r^2)); Couette-type: half gap per wall.
    Curved channel: zero of (dU/dr - U/r)/Re_b - <u'v'>. Injection: zero of <u'v'> (data README).
11. **b1d_seen.py** also excludes `reports/turbmom_ops/judge/b1d_*` (the judge's own B1D reports name every directory).
12. **Integral-only data** (rotating channel, annulus, Cheng, Nikuradse, Yang, sink flow): T2 is "unavailable".

## Calibration flows read from the defining papers (section 5.1)
- **S-A (Spalart & Allmaras 1992/1994): NOT READ.** No lawful copy (papers.md SpalartAllmaras1992). All rows 'not read'.
- **k-omega 2006 (Wilcox 2008, AIAA J. 46): read in full** (owner's Drive copy). Named basis: S_R (sand-grain roughness
  omega condition) 'chosen to provide a close match to measured rough-surface data of Nikuradse' -> the Nikuradse
  rows are 'cal'. Free-shear spreading rates (far wake, mixing layer, plane jet, round jet, radial jet) set the
  cross-diffusion and sigma values (F7: not in this list). The blowing condition S_B is matched to Andersen-Kays-Moffat
  boundary layers, not to the F4 DNS. The wall flows behind beta*, beta_0, kappa, alpha are not named in the paper
  (earlier papers/book, not read): those rows are 'no' for lack of a named flow.
- **SST (Menter 1994, AIAA J. 32): NOT OBTAINED.** NASA TM-103975 (Menter 1992, NTRS 19930013620) read as the
  nearest open source: validation flows are a flat plate, Fage-Falkner far wake, a Wygnanski-Fiedler flow, the
  Liepmann-Laufer mixing layer, Samuel-Joubert and Driver adverse-pressure-gradient layers, a backward-facing step
  and an airfoil; none is a B1D row in this list. All rows 'no' under that source; the 1994 paper may differ.

## Papers to register / upload (parent, at merge)
Wilcox 2008 is in Drive already (id 1w-zouy5w0u9ynjGMNd-ncitxWwrp-Qxf). Menter TM-103975 is open at
https://ntrs.nasa.gov/citations/19930013620 (already in papers.md as Menter1992TM). Not obtained: Spalart & Allmaras
1992/1994, Menter 1994 (AIAA J.), McKeon et al. 2004 (JFM, second-hand through the data README).
