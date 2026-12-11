# Scorecard K: the K-series with standard-model baselines on every row

Infra task ([assignment](../turbmom_ops/infra_scorecard_baselines.md)); not a numbered result. Every number below is
copied from `validation/turbmom_scorecard_k.log`, which `tools/verify_logs.py` replays. Command:
`python validation/turbmom_scorecard_k.py --jobs 2` (33 min on 2 CPUs). No physics or constants changed.
PROVISIONAL until `reports/turbmom_ops/verification.md` records PASS.

## What was run
- **Baselines:** the principle, Wilcox k-ω 2006, Spalart–Allmaras. S–A is new in the scorecard (path `sa`): `sa.solve` for
  parallel flows, `bl.march(closure="sa")` for boundary layers (as Result 77), `sigma.march`/`similarity` `"sa"` for free shear.
- **K-series (path `kl`, Results 95–97's own solvers and grids):** the Result 74 constants (free shear as Result 74:
  no c_n, no G, mixing layer W = T/2; walls D7), K1 (Result 96), and K2 (Result 97) with the outer cap Λ_c = c × width as an
  explicit parameter, `scorecard.k2(cap, damped)`. K2 was run at c = 1.0 and 1.65 (Φ from the undamped Λ, primary; Result 97
  found the boundary layer needs about 1.0 T and the ducts about 1.65 W) and at c = 1.0 with Φ from the damped Λ (reading B).
  **No cap is adopted:** these columns are measurements at chosen caps.
- **Rows:** all 74 rows of `scorecard.ROWS` (full mode, the published grids), plus `scorecard.ROWS_K`: the high-Re boundary
  layer at Re_θ 15000/27000/50000 against Result 95's target (`data/bl_zpg_oilfilm_nagib2007`; C_f ±1.5%, H ±2%) and r_m of the
  co-flow mixing layers at r 0.6 and 0.9 (0.014–0.022). Plane Couette at all six Re_τ, the co-flow mixing layers (S), the
  wall jet and the plane wake (marched and similarity) were already rows; they now carry the baselines and the K-series
  where a solver exists.
- **Grid check:** each model is run twice, at the primary configuration and a coarse one with every grid or step about
  halved (ducts 1600/800, similarity 2001/1001 or 1001/501, BL Result 95 grid C/A, mixing layer 2401+4801/1201+2401, etc.).
  † marks a row where the two differ by more than 2% (on 1 + error for error rows).
- **discriminating** = rows k-ω 2006 fails (outside the band; it scores every row). There are 50 such rows of 82.

## Caveats for reading the table
- **The duct and Couette rows are drag errors with the harness ±3%.** The K-series results used U_b (or U_c) errors with ±2%.
  A drag error of −7.4% is a U_b error of +3.9% (Result 96's channel 550).
- **"–" means no solver on main for that path:** K-series APG boundary layers, marched wake and wall jet (no k-L closure in
  `sigma.march` or `walljet.march`); K2 Couette and Couette–Poiseuille (`cpflow` has no share option); S–A
  Couette–Poiseuille and wall jet. Filling them would need new solver code, which this task excluded.
- **The S–A boundary-layer march is not grid-converged** (†; Result 77 found the same), so its ZPG and high-Re C_f are not
  usable numbers. S–A similarity jets and wakes do not converge (*, as in Result 62).
- **The low-Re ZPG inflow differs:** the K-series rows march from the Re_θ 670 DNS (Result 88/95 inflow), the other paths
  from 677.

## What the table shows
- **Defaults are unchanged.** The principle and k-ω 2006 are bit-identical to `turbmom_scorecard_unified.json` on all 74
  existing rows. Every K-series row with a published value agrees with the Result 74/96/97 json (79/79 within the
  verify_logs tolerance).
- **50 of the 82 rows are discriminating.** k-ω 2006 fails all of plane Couette, two KKH moving-wall rows, the ZPG rows at
  Re_θ ≥ 3000, most APG rows, the plane wake (similarity and marched), all mixing layers, the wall jet, the high-Re boundary
  layer (C_f +3.3 to +4.0%, H −2.6 to −2.7%) and r_m. It passes both jets and both ratios: **the jet rows are not
  discriminating** (as the R97 audit noted).
- **Discriminating rows passed:**
  - **K2 c 1.0 (Φ undamped): 14/19.** The ZPG rows at Re_θ ≥ 3000, every mixing-layer S row, and all six high-Re
    boundary-layer rows.
  - **K1: 9/27.** The plane wake (its calibration row), the mixing layers (S and r_m) and the high-Re H rows.
  - **Principle: 18/50**, including all six high-Re boundary-layer rows.
  - **S–A: 22/46.** Most of these are APG rows (grid-converged) and mixing layers. Its boundary-layer C_f is not usable (†).
- **Each K2 cap fails a different family.** No single cap passes both ducts and boundary layer:
  - c 1.0 fails every duct row (drag −7.4 to −13.7%, U_b +4 to +8%).
  - c 1.65 passes the ducts but its boundary layer is +9.5 to +10% in C_f.
  - Reading B at c 1.0 passes the ducts but misses the boundary-layer C_f by +7.4 to +8%.
  This is Result 97's measured cap ratio, now visible row by row.
- **Rows every model fails:** plane Couette (all six Re_τ, apart from the principle at Re_τ 1975), the KKH moving wall
  for CP2/CP3, the APG x = 600 station, and the wall jet. These are where every candidate and every baseline is missing
  physics.

## Rows

| Row | Quantity | Target | discriminating | Principle | k-w 2006 | S-A | R74 consts | K1 | K2 c1.0 | K2 c1.65 | K2B c1.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| channel, Re_tau 186 | drag error % | DNS (±3%) | yes | +1.7% ✓ | +6.6% ✗ | -3.0% ✗ | +1.0% ✓ | -6.3% ✗ | -12.8% ✗ | +0.7% ✓ | -2.5% ✓ |
| channel, Re_tau 550 | drag error % | DNS (±3%) | no | -1.7% ✓ | -0.5% ✓ | -1.4% ✓ | -1.8% ✓ | -7.4% ✗ | -12.4% ✗ | -2.1% ✓ | -2.8% ✓ |
| channel, Re_tau 934 | drag error % | DNS (±3%) | no | +0.2% ✓ | +0.6% ✓ | +1.5% ✓ | +0.1% ✓ | -5.1% ✗ | -10.0% ✗ | -0.1% ✓ | -0.6% ✓ |
| channel, Re_tau 2000 | drag error % | DNS (±3%) | no | +0.6% ✓ | +0.2% ✓ | +2.5% ✓ | +0.5% ✓ | -4.3% ✗ | -8.8% ✗ | +0.3% ✓ | -0.1% ✓ |
| channel, Re_tau 4179 | drag error % | DNS (±3%) | no | -0.5% ✓ | -1.2% ✓ | +1.8% ✓ | -0.6% ✓ | -5.0% ✗ | -9.2% ✗ | -0.8% ✓ | -1.1% ✓ |
| pipe, Re_tau 496 | drag error % | DNS (±3%) | no | +0.1% ✓ | +2.9% ✓ | +1.3% ✓ | -0.9% ✓ | -7.7% ✗ | -13.7% ✗ | -1.1% ✓ | -4.0% ✗ |
| pipe, Re_tau 1132 | drag error % | DNS (±3%) | no | +1.4% ✓ | +2.6% ✓ | +4.5% ✗ | +0.6% ✓ | -5.4% ✗ | -10.8% ✗ | +0.4% ✓ | -1.5% ✓ |
| pipe, Re_tau 1972 | drag error % | DNS (±3%) | no | +1.9% ✓ | +2.4% ✓ | +5.5% ✗ | +1.0% ✓ | -4.6% ✗ | -9.7% ✗ | +0.9% ✓ | -0.8% ✓ |
| pipe, Re_tau 3027 | drag error % | DNS (±3%) | no | +1.4% ✓ | +1.6% ✓ | +5.2% ✗ | +0.6% ✓ | -4.7% ✗ | -9.6% ✗ | +0.5% ✓ | -1.1% ✓ |
| pipe, Re_tau 6008 | drag error % | DNS (±3%) | no | +1.4% ✓ | +1.1% ✓ | +5.4% ✗ | +0.6% ✓ | -4.4% ✗ | -8.9% ✗ | +0.5% ✓ | -0.9% ✓ |
| pipe, Re_tau 12055 | drag error % | DNS (±3%) | no | +0.8% ✓ | +0.3% ✓ | +4.9% ✗ | +0.1% ✓ | -4.5% ✗ | -8.8% ✗ | -0.0% ✓ | -1.3% ✓ |
| open channel, Re_tau 181 | drag error % | DNS (±3%) | yes | +3.5% ✗ | +8.6% ✗ | -1.5% ✓ | +2.8% ✓ | -4.7% ✗ | -11.4% ✗ | +2.4% ✓ | -0.9% ✓ |
| open channel, Re_tau 541 | drag error % | DNS (±3%) | no | +1.0% ✓ | +2.3% ✓ | +1.2% ✓ | +0.9% ✓ | -4.8% ✗ | -10.1% ✗ | +0.6% ✓ | -0.1% ✓ |
| open channel, Re_tau 994 | drag error % | DNS (±3%) | no | +1.5% ✓ | +1.8% ✓ | +2.8% ✓ | +1.4% ✓ | -3.9% ✗ | -8.8% ✗ | +1.1% ✓ | +0.7% ✓ |
| open channel, Re_tau 1996 | drag error % | DNS (±3%) | no | +1.4% ✓ | +1.0% ✓ | +3.3% ✗ | +1.2% ✓ | -3.6% ✗ | -8.1% ✗ | +1.0% ✓ | +0.6% ✓ |
| open channel, Re_tau 3009 | drag error % | DNS (±3%) | no | +0.4% ✓ | -0.3% ✓ | +2.5% ✓ | +0.2% ✓ | -4.4% ✗ | -8.7% ✗ | +0.0% ✓ | -0.3% ✓ |
| open channel, Re_tau 6010 | drag error % | DNS (±3%) | no | +1.1% ✓ | +0.2% ✓ | +3.5% ✗ | +1.0% ✓ | -3.3% ✗ | -7.4% ✗ | +0.8% ✓ | +0.5% ✓ |
| plane Couette, Re_tau 170 | drag error % | DNS (±3%) | yes | -3.5% ✗ | -9.8% ✗ | -16.9% ✗ | -14.4% ✗ | -20.5% ✗ | – | – | – |
| plane Couette, Re_tau 258 | drag error % | DNS (±3%) | yes | -3.9% ✗ | -10.4% ✗ | -15.7% ✗ | -14.1% ✗ | -19.8% ✗ | – | – | – |
| plane Couette, Re_tau 509 | drag error % | DNS (±3%) | yes | -7.0% ✗ | -13.3% ✗ | -16.8% ✗ | -16.0% ✗ | -21.2% ✗ | – | – | – |
| plane Couette, Re_tau 989 | drag error % | DNS (±3%) | yes | -6.3% ✗ | -12.5% ✗ | -15.1% ✗ | -14.8% ✗ | -19.6% ✗ | – | – | – |
| plane Couette, Re_tau 1033 | drag error % | DNS (±3%) | yes | -5.5% ✗ | -11.8% ✗ | -14.4% ✗ | -14.0% ✗ | -18.9% ✗ | – | – | – |
| plane Couette, Re_tau 1975 | drag error % | DNS (±3%) | yes | -2.7% ✓ | -8.9% ✗ | -11.0% ✗ | -10.9% ✗ | -15.7% ✗ | – | – | – |
| Couette-Poiseuille (KKH), CP1 | Re_tau error % (fixed wall) | Re_tau 148 | no | -0.1% ✓ | -0.3% ✓ | – | +0.2% ✓ | -0.5% ✓ | – | – | – |
| Couette-Poiseuille (KKH), CP1 | Re_tau error % (moving wall) | Re_tau 79.0 | no | +0.1% ✓ | +0.8% ✓ | – | -0.9% ✓ | +1.7% ✓ | – | – | – |
| Couette-Poiseuille (KKH), CP2 | Re_tau error % (fixed wall) | Re_tau 152 | no | -0.3% ✓ | -0.1% ✓ | – | -0.1% ✓ | -1.2% ✓ | – | – | – |
| Couette-Poiseuille (KKH), CP2 | Re_tau error % (moving wall) | Re_tau 49.0 | yes | +11.2% ✗ | +9.0% ✗ | – | +9.5% ✗ | +18.2% ✗ | – | – | – |
| Couette-Poiseuille (KKH), CP3 | Re_tau error % (fixed wall) | Re_tau 154 | no | -1.1% ✓ | -1.5% ✓ | – | -0.7% ✓ | -2.6% ✓ | – | – | – |
| Couette-Poiseuille (KKH), CP3 | Re_tau error % (moving wall) | Re_tau 17.7 | yes | +55.3% ✗ | +72.6% ✗ | – | +32.7% ✗ | +114.0% ✗ | – | – | – |
| ZPG boundary layer (marched from Re_theta 677), Re_theta 1007 | C_f error % | DNS (±3%) | no | -6.3% ✗ | -2.8% ✓ | -7.0% ✗ | +3.5% ✗ | -12.5% ✗ | -8.3% ✗ | +3.5% ✗ | +0.1% ✓ |
| ZPG boundary layer (marched from Re_theta 677), Re_theta 1421 | C_f error % | DNS (±3%) | no | -5.3% ✗ | -1.3% ✓ | -4.4% ✗ | +5.2% ✗ | -10.3% ✗ | -6.2% ✗ | +5.1% ✗ | +2.3% ✓ |
| ZPG boundary layer (marched from Re_theta 677), Re_theta 2001 | C_f error % | DNS (±3%) | no | -3.5% ✗ | +1.5% ✓ | -1.2%† ✓ | +7.1% ✗ | -8.1% ✗ | -4.0% ✗ | +7.0% ✗ | +4.4% ✗ |
| ZPG boundary layer (marched from Re_theta 677), Re_theta 2537 | C_f error % | DNS (±3%) | no | -2.2% ✓ | +2.9% ✓ | +1.1%† ✓ | +8.3% ✗ | -6.7% ✗ | -2.6% ✓ | +8.2% ✗ | +5.7% ✗ |
| ZPG boundary layer (marched from Re_theta 677), Re_theta 3032 | C_f error % | DNS (±3%) | yes | -1.5% ✓ | +3.5% ✗ | +2.7%† ✓ | +9.0% ✗ | -5.9% ✗ | -1.8% ✓ | +8.9% ✗ | +6.4% ✗ |
| ZPG boundary layer (marched from Re_theta 677), Re_theta 3274 | C_f error % | DNS (±3%) | yes | -0.9% ✓ | +4.1% ✗ | +3.8%† ✗ | +9.6% ✗ | -5.2% ✗ | -1.2% ✓ | +9.5% ✗ | +7.0% ✗ |
| ZPG boundary layer (marched from Re_theta 677), Re_theta 3626 | C_f error % | DNS (±3%) | yes | -0.7% ✓ | +4.1% ✗ | +4.6%† ✗ | +9.7% ✗ | -5.0% ✗ | -1.0% ✓ | +9.6% ✗ | +7.2% ✗ |
| ZPG boundary layer (marched from Re_theta 677), Re_theta 3969 | C_f error % | DNS (±3%) | yes | -0.2% ✓ | +4.6% ✗ | +5.7%† ✗ | +10.3% ✗ | -4.4% ✗ | -0.4% ✓ | +10.1% ✗ | +7.7% ✗ |
| ZPG boundary layer (marched from Re_theta 677), Re_theta 4061 | C_f error % | DNS (±3%) | yes | -0.1% ✓ | +4.6% ✗ | +6.0%† ✗ | +10.3% ✗ | -4.3% ✗ | -0.3% ✓ | +10.2% ✗ | +7.8% ✗ |
| APG boundary layer (marched from x = 347), b1n x = 600 | C_f error % | LES (±5%) | yes | -16.2% ✗ | -9.5% ✗ | -16.0% ✗ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), b1n x = 1500 | C_f error % | LES (±5%) | no | -8.7% ✗ | +3.3% ✓ | -4.3% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), b1n x = 1800 | C_f error % | LES (±5%) | yes | -7.1% ✗ | +5.9% ✗ | -2.1% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), b1n x = 2100 | C_f error % | LES (±5%) | yes | -6.4% ✗ | +6.9% ✗ | -0.9% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), b1n x = 2300 | C_f error % | LES (±5%) | yes | -5.8% ✗ | +7.6% ✗ | +0.0% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), b2n x = 600 | C_f error % | LES (±5%) | yes | -19.0% ✗ | -10.9%† ✗ | -19.2% ✗ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), b2n x = 1500 | C_f error % | LES (±5%) | yes | -8.4%† ✗ | +8.5% ✗ | -5.2% ✗ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), b2n x = 1800 | C_f error % | LES (±5%) | yes | -7.2%† ✗ | +11.1% ✗ | -3.1% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), b2n x = 2100 | C_f error % | LES (±5%) | yes | -7.2%† ✗ | +11.5% ✗ | -2.1% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), b2n x = 2300 | C_f error % | LES (±5%) | yes | -6.1%† ✗ | +12.2% ✗ | -0.8% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m13n x = 600 | C_f error % | LES (±5%) | yes | -18.8%† ✗ | -11.7%† ✗ | -19.3% ✗ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m13n x = 1500 | C_f error % | LES (±5%) | no | -8.4% ✗ | -4.0% ✓ | -3.5% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m13n x = 1800 | C_f error % | LES (±5%) | no | -8.1% ✗ | -0.8% ✓ | -2.2% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m13n x = 2100 | C_f error % | LES (±5%) | no | -7.3% ✗ | +2.2% ✓ | -0.7% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m13n x = 2300 | C_f error % | LES (±5%) | no | -7.9% ✗ | +2.5% ✓ | -1.1% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m16n x = 600 | C_f error % | LES (±5%) | yes | -21.8%† ✗ | -10.5%† ✗ | -22.4% ✗ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m16n x = 1500 | C_f error % | LES (±5%) | yes | -7.8%† ✗ | +12.8%† ✗ | -4.3% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m16n x = 1800 | C_f error % | LES (±5%) | yes | -7.4%† ✗ | +14.0% ✗ | -2.6% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m16n x = 2100 | C_f error % | LES (±5%) | yes | -7.8% ✗ | +13.3% ✗ | -1.5% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m16n x = 2300 | C_f error % | LES (±5%) | yes | -8.4%† ✗ | +11.5% ✗ | -2.0% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m18n x = 600 | C_f error % | LES (±5%) | yes | -21.2%† ✗ | -10.0%† ✗ | -21.5% ✗ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m18n x = 1500 | C_f error % | LES (±5%) | yes | -5.1%† ✗ | +20.6%† ✗ | -5.2% ✗ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m18n x = 1800 | C_f error % | LES (±5%) | yes | -4.1%† ✓ | +22.6%† ✗ | -2.3% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m18n x = 2100 | C_f error % | LES (±5%) | yes | -2.9% ✓ | +23.4%† ✗ | +0.3% ✓ | – | – | – | – | – |
| APG boundary layer (marched from x = 347), m18n x = 2300 | C_f error % | LES (±5%) | yes | -8.8%† ✗ | +14.0% ✗ | -4.9% ✓ | – | – | – | – | – |
| plane jet, self-similar | spreading rate S | 0.100-0.110 | no | 0.1814 ✗ | 0.1069* ✓ | 0.1434 ✗ | 0.1751 ✗ | 0.1343 ✗ | 0.1031 ✓ | 0.1031 ✓ | 0.1031 ✓ |
| round jet, self-similar | spreading rate S | 0.086-0.102 | no | 0.1239 ✗ | 0.0913* ✓ | 0.3738*† ✗ | 0.2330 ✗ | 0.1256 ✗ | 0.0953 ✓ | 0.0953 ✓ | 0.0953 ✓ |
| plane wake, self-similar | spreading rate S | 0.060-0.105 | yes | 0.0695 ✓ | 0.1103* ✗ | 0.3108*† ✗ | 0.0850 ✓ | 0.0716 ✓ | 0.0534 ✗ | 0.0534 ✗ | 0.0534 ✗ |
| plane wake, marched in physical coordinates, y_1/2 15-30 | spreading rate S | 0.060-0.105 | yes | 0.0684 ✓ | 0.0370 ✗ | 0.1189 ✗ | – | – | – | – | – |
| mixing layer, r = 0 (marched) | spreading rate S | 0.06-0.11 | yes | 0.0769† ✓ | 0.1338† ✗ | 0.1533† ✗ | 0.0514 ✗ | 0.0826 ✓ | 0.0642 ✓ | 0.0642 ✓ | 0.0642 ✓ |
| mixing layer, r = 0.6 (marched) | spreading rate S | 0.06-0.11 | yes | 0.0580 ✗ | 0.0458 ✗ | 0.0672 ✓ | 0.0521 ✗ | 0.0832 ✓ | 0.0648 ✓ | 0.0648 ✓ | 0.0648 ✓ |
| mixing layer, r = 0.9 (marched) | spreading rate S | 0.06-0.11 | yes | 0.0580 ✗ | 0.0435 ✗ | 0.0666 ✓ | 0.0521 ✗ | 0.0832 ✓ | 0.0649 ✓ | 0.0649 ✓ | 0.0649 ✓ |
| wall jet, marched | spreading rate S | 0.073-0.081 | yes | 0.0694 ✗ | 0.0991 ✗ | – | – | – | – | – | – |
| wall jet, marched | y_m/y_1/2 | 0.13-0.17 | yes | 0.117† ✗ | 0.103† ✗ | – | – | – | – | – | – |
| ratio, self-similar | S_wake / S_plane jet | 0.55-1.05 | no | 0.38 ✗ | 1.03* ✓ | 2.17*† ✗ | 0.49 ✗ | 0.53 ✗ | 0.52 ✗ | 0.52 ✗ | 0.52 ✗ |
| ratio, self-similar | S_round / S_plane | 0.82-1.0 | no | 0.68 ✗ | 0.85* ✓ | 2.61*† ✗ | 1.33 ✗ | 0.94 ✓ | 0.92 ✓ | 0.92 ✓ | 0.92 ✓ |
| ZPG boundary layer, high Re, Re_theta 15000 | C_f error % | oil film (±1.5%) | yes | -0.0% ✓ | +3.3% ✗ | +10.6%† ✗ | +9.6% ✗ | -3.5% ✗ | +0.1% ✓ | +9.5% ✗ | +7.4% ✗ |
| ZPG boundary layer, high Re, Re_theta 27000 | C_f error % | oil film (±1.5%) | yes | +0.6% ✓ | +3.6% ✗ | +17.3%† ✗ | +9.8% ✗ | -2.7% ✗ | +0.7% ✓ | +9.8% ✗ | +7.7% ✗ |
| ZPG boundary layer, high Re, Re_theta 50000 | C_f error % | oil film (±1.5%) | yes | +1.2% ✓ | +4.0% ✗ | +26.1%† ✗ | +10.0% ✗ | -2.0% ✗ | +1.3% ✓ | +10.0% ✗ | +8.0% ✗ |
| ZPG boundary layer, high Re, Re_theta 15000 | H error % | H fit (±2%) | yes | -1.1% ✓ | -2.7% ✗ | -1.1% ✓ | -5.0% ✗ | +0.2% ✓ | -1.2% ✓ | -5.1% ✗ | -0.2% ✓ |
| ZPG boundary layer, high Re, Re_theta 27000 | H error % | H fit (±2%) | yes | -1.1% ✓ | -2.7% ✗ | -0.4% ✓ | -4.9% ✗ | +0.2% ✓ | -1.2% ✓ | -4.9% ✗ | -0.3% ✓ |
| ZPG boundary layer, high Re, Re_theta 50000 | H error % | H fit (±2%) | yes | -1.0% ✓ | -2.6% ✗ | +0.5% ✓ | -4.7% ✗ | +0.2% ✓ | -1.1% ✓ | -4.7% ✗ | -0.3% ✓ |
| mixing layer, r = 0.6 | momentum-thickness growth r_m | 0.014-0.022 | yes | 0.0122 ✗ | 0.0095 ✗ | 0.0142 ✓ | 0.0110 ✗ | 0.0176 ✓ | 0.0137 ✗ | 0.0137 ✗ | 0.0137 ✗ |
| mixing layer, r = 0.9 | momentum-thickness growth r_m | 0.014-0.022 | yes | 0.0122 ✗ | 0.0091 ✗ | 0.0141 ✓ | 0.0110 ✗ | 0.0176 ✓ | 0.0137 ✗ | 0.0137 ✗ | 0.0137 ✗ |

## Counts

| Model | passed / scored | discriminating: passed / scored | passed and grid-converged | rows not grid-converged |
|---|---|---|---|---|
| Principle | 38/82 | 18/50 | 36 | 15 |
| k-w 2006 | 32/82 | 0/50 | 32 | 10 |
| S-A | 37/74 | 22/46 | 34 | 15 |
| R74 consts | 22/54 | 3/27 | 22 | 0 |
| K1 | 14/54 | 9/27 | 14 | 0 |
| K2 c1.0 | 18/42 | 14/19 | 18 | 0 |
| K2 c1.65 | 23/42 | 5/19 | 23 | 0 |
| K2B c1.0 | 27/42 | 8/19 | 27 | 0 |

## Discriminating rows passed (rows k-ω 2006 fails)

```
   Principle  par:channel186, par:couette1975, zpg:3032, zpg:3274, zpg:3626, zpg:3969, zpg:4061, apg:m18n:1800, apg:m18n:2100, S:plane_wake, S:wake_march, S:mix0, bhi:cf:15000, bhi:cf:27000, bhi:cf:50000, bhi:H:15000, bhi:H:27000, bhi:H:50000
   S-A        par:open_channel181, zpg:3032, apg:b1n:1800, apg:b1n:2100, apg:b1n:2300, apg:b2n:1800, apg:b2n:2100, apg:b2n:2300, apg:m16n:1500, apg:m16n:1800, apg:m16n:2100, apg:m16n:2300, apg:m18n:1800, apg:m18n:2100, apg:m18n:2300, S:mix0.6, S:mix0.9, bhi:H:15000, bhi:H:27000, bhi:H:50000, rm:mix0.6, rm:mix0.9
   R74 consts par:channel186, par:open_channel181, S:plane_wake
   K1         S:plane_wake, S:mix0, S:mix0.6, S:mix0.9, bhi:H:15000, bhi:H:27000, bhi:H:50000, rm:mix0.6, rm:mix0.9
   K2 c1.0    zpg:3032, zpg:3274, zpg:3626, zpg:3969, zpg:4061, S:mix0, S:mix0.6, S:mix0.9, bhi:cf:15000, bhi:cf:27000, bhi:cf:50000, bhi:H:15000, bhi:H:27000, bhi:H:50000
   K2 c1.65   par:channel186, par:open_channel181, S:mix0, S:mix0.6, S:mix0.9
   K2B c1.0   par:channel186, par:open_channel181, S:mix0, S:mix0.6, S:mix0.9, bhi:H:15000, bhi:H:27000, bhi:H:50000
```

## Grid check (rows differing by more than 2% between the primary and coarse configurations)

```
   Principle  apg:b2n:1500 -8.4% / -11.4%; apg:b2n:1800 -7.2% / -9.9%; apg:b2n:2100 -7.2% / -9.7%; apg:b2n:2300 -6.1% / -8.4%; apg:m13n:600 -18.8% / -20.6%; apg:m16n:600 -21.8% / -24.3%; apg:m16n:1500 -7.8% / -11.8%; apg:m16n:1800 -7.4% / -11.0%; apg:m16n:2300 -8.4% / -5.9%; apg:m18n:600 -21.2% / -23.2%; apg:m18n:1500 -5.1% / -11.0%; apg:m18n:1800 -4.1% / -10.2%; apg:m18n:2300 -8.8% / -6.0%; S:mix0 0.0769 / 0.0274; ym:wall_jet 0.117 / 0.122
   k-w 2006   apg:b2n:600 -10.9% / -8.1%; apg:m13n:600 -11.7% / -9.6%; apg:m16n:600 -10.5% / -5.3%; apg:m16n:1500 +12.8% / +15.4%; apg:m18n:600 -10.0% / -4.5%; apg:m18n:1500 +20.6% / +25.6%; apg:m18n:1800 +22.6% / +26.0%; apg:m18n:2100 +23.4% / +26.0%; S:mix0 0.1338 / 0.1440; ym:wall_jet 0.103 / 0.100
   S-A        zpg:2001 -1.2% / +1.7%; zpg:2537 +1.1% / +5.0%; zpg:3032 +2.7% / +7.4%; zpg:3274 +3.8% / +8.8%; zpg:3626 +4.6% / +10.1%; zpg:3969 +5.7% / +11.8%; zpg:4061 +6.0% / +12.1%; S:round_jet 0.3738 / 0.5574; S:plane_wake 0.3108 / 0.0584; S:mix0 0.1533 / 0.1900; ratio:wake_jet 2.17 / 0.41; ratio:round_plane 2.61 / 3.89; bhi:cf:15000 +10.6% / +19.2%; bhi:cf:27000 +17.3% / +28.3%; bhi:cf:50000 +26.1% / +34.8%
   R74 consts none
   K1         none
   K2 c1.0    none
   K2 c1.65   none
   K2B c1.0   none
```

## Reproduction (defaults and published numbers)

```
   Principle  against turbmom_scorecard_unified.json: bit-identical on 74/74 existing rows, within the verify_logs tolerance on 74/74
   k-w 2006   against turbmom_scorecard_unified.json: bit-identical on 74/74 existing rows, within the verify_logs tolerance on 74/74
   K-series against the published json (Results 74, 96, 97; verify_logs tolerance 0.1 point or 1%; U_b errors converted to drag errors, (1 + e)^-2 - 1):
   R74 consts 7/7 rows agree
   K1         27/27 rows agree
   K2 c1.0    20/20 rows agree
   K2 c1.65   5/5 rows agree
   K2B c1.0   20/20 rows agree
```
