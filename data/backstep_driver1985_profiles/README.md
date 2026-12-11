# Driver & Seegmiller 1985: backward-facing step, mean-velocity and Reynolds-stress profiles

Source: D. M. Driver & H. L. Seegmiller, "Features of a reattaching turbulent shear layer in divergent channel
flow", AIAA J. 23(2), 163-171 (1985), doi:10.2514/3.8890. The paper itself is not open and was not read; the numbers
come from the original data tables distributed by NASA:

- `raw/bakstp1.dat`, `raw/bakstp2.dat`: verbatim copies (CRLF line ends kept) of the files "Backstep with Roof Angle 0
  and 6 Degrees (Driver and Seegmiller)" and "... Auxiliary Data" on the NASA Turbulence Modeling Resource page
  "Collaborative Testing of Turbulence Models" (the Bradshaw et al. data disks, disk d4),
  https://tmbwg.github.io/turbmodels/bradshaw.html, files `Bradshaw/d4/bakstp1.dat` and `bakstp2.dat`, downloaded
  2026-12-11 (the TMR 2DBFS page says "the complete original data from this experiment are included on this site"
  there). US-government work (NASA Ames experiment, NASA-hosted files).
- `raw/tmr_profiles.exp.dat`: verbatim copy of the TMR 2DBFS extract `Backstep_validation/profiles.exp.dat`
  (5 stations), used only as a cross-check: all 129 of its points are identical to `bakstp1.dat`
  (`make_profiles.log`).
- The same tables are served by the ERCOFTAC Classic Collection, case C.30
  (http://cfd.mace.manchester.ac.uk/ercoftac/doku.php?id=cases:case030, openly downloadable, checked 2026-12-11):
  its `bkst-ldv-00.dat` is line-for-line identical to the alpha = 0 part of `bakstp1.dat` (checked in the session,
  not committed). The measurement descriptions and uncertainties quoted below are from that ERCOFTAC page.
- `bakstp3.dat` (third file at TMR and ERCOFTAC) is the same LDV data regridded by (y, x) with wall rows added; not
  used.

SHA-256 of the raw copies:
`bakstp1.dat` 6ed42554f99e1ba5b7b22284cdc0f368cf0683382e0e9bcc15728b350205d7e5,
`bakstp2.dat` 33de6ed00fa208cdfbd09710127854f53be7dae7bf4b0cc14da98a4430a5a58a,
`tmr_profiles.exp.dat` 23e8b44db52bfc36c66af6b743a4080c34f0165eb213a3db29c0914e12cf598d.

## Flow and coordinates

Step height H = 12.7 mm; inlet duct 10.1 cm high, 15.1 cm wide (aspect ratio 12); expansion ratio 1.125; free stream
44.2 m/s, M = 0.128, Re_H about 36,000 (TMR, after D. M. Driver's correction of the earlier 50,000). Boundary layer
tripped 1.0 m upstream; delta about 1.9 cm and Re_theta about 5000 at x/H = -4 (ERCOFTAC). Two cases: parallel
walls (roof angle alpha = 0, the TMR case, x_r/H = 6.26 +- 0.10) and opposite wall deflected 6 deg (adverse pressure
gradient, x_r/H = 8.30 +- 0.15).

x from the step face; y/H from the step-side (lower) wall downstream of the step, so the upstream wall is at
y/H = 1 and the opposite wall near y/H = 9. U_ref is the centre-channel velocity near x/H = -4; every velocity and
stress in the LDV files is over U_ref (Ue_Uref is the local free-stream value per station).

## Files

| File | Content |
|---|---|
| `profiles_alpha0.csv` | LDV, alpha = 0: 22 stations x/H = -4, -2, -1, 0, 1, 1.5, 2, 2.5, 3, 4, 5, 5.5, 6, 6.5, 7, 8, 10, 12, 14, 16, 20, 32; 569 points; U, V, uu, vv, uv, and triple moments uuu, uvv, vuu, vvv |
| `profiles_alpha6.csv` | LDV, alpha = 6 deg: 22 stations x/H = -4 ... 32 (incl. 7.1, 7.6, 8.1, 8.6, 9.1); 534 points |
| `stations.csv` | station list, Ue/U_ref, tunnel run number |
| `pitot_table4.csv`, `pitot_theta_ue.csv` | Pitot profiles at x/H = -4 and 36 on both walls (centre line and z/H = +-2), with the source's momentum thickness and edge velocity |
| `cf_table3.csv` | step-side wall C_f (oil-flow interferometry) with the source's relative uncertainty per point, alpha = 0 and 6 |
| `cp_table2.csv` | wall C_p, step side and opposite wall, alpha = -2, 0, 6, 10 deg (unshifted, referenced near x/H = -4) |
| `reattachment_table1.csv` | x_r/H and its uncertainty for roof angles -2 ... 10 deg |
| `make_profiles.py` / `.log` | the conversion (`python -I data/backstep_driver1985_profiles/make_profiles.py`), with the TMR cross-check |

Conversions: the source stores uu, vv, uv as 1000 x (value)/U_ref^2 and triple moments as 10000 x (value)/U_ref^3
(header of `bakstp1.dat`; `bakstp3.dat` labels the triples "x 1000", the TMR extract confirms 10000). The CSVs hold
plain values (uv = u'v', negative in the shear layer). Some source rows run two numbers together
("18.47-10.35"); the parser splits them by number pattern and checks there are 10 per row.

The lowest LDV point is y/H = 0.10 (1.27 mm) at every downstream station: the near-wall backflow layer below that is
not measured. At x/H = -4 the LDV starts at y/H = 1.10; use the Pitot profile for the upstream boundary layer.

## Measurement uncertainty (from the source)

- C_f: +-8% (95%), +-15% in the separated region (ERCOFTAC); per-point dCf/Cf in Table 3 (0.06-0.37; 0.28 and 0.37
  at the two points that bracket reattachment).
- C_p: +-0.009 (95%) (ERCOFTAC).
- x_r: +-0.10 H (Table 1).
- LDV mean velocities and stresses: **the open sources give no uncertainty.** ERCOFTAC states: two-colour LDV,
  probe volume < 0.3 mm diameter and 1.0 mm span, more than 10,000 samples per point (50/s in the bubble to
  2000/s at the edge), ensemble averages without velocity-bias correction ("determined to be inappropriate").
  `validation/turbmom_step_profile_targets.log` computes the sampling error for N = 10,000 independent samples:
  about 2-2.6% of peak -uv and 0.001 U_ref in U_min. This is a lower bound (no bias, alignment or seeding error).
- Internal check: LDV vs Pitot U/Ue at x/H = -4 differ by -0.010 on average (max 0.020) over 10 heights.
- Two-dimensionality: Pitot theta at x/H = -4 is 1.90, 1.85, 1.83 mm at z/H = 0, -2, +2 (spread 4%); at x/H = 36
  4.09, 3.83, 3.84 mm (7%).

## Upstream boundary layer at x/H = -4 (alpha = 0)

| Quantity | Value | Source |
|---|---|---|
| theta | 1.90 mm = 0.150 H (centre line; 1.83-1.85 mm at z/H = +-2) | Table 4a |
| theta, recomputed from the Pitot points | 1.94 mm (wall-to-first-point linear segment) | targets log |
| delta_99 | 16.9 mm = 1.33 H (z/H = +-2: 1.21-1.29 H) | targets log, Pitot |
| delta* , H12 | 2.62 mm, 1.35 | targets log |
| C_f | 0.00288 +- 7% at x/H = -3.956 | Table 3 |
| Ue | 44.88 m/s | Table 4a |
| Re_theta | about 5000 (stated); 5386 from Re_H 36,000 x theta/H | ERCOFTAC/TMR; targets log |

## Derived shear-layer targets (alpha = 0), from `validation/turbmom_step_profile_targets.log`

Vorticity thickness delta_omega = (U_max - U_min)/max(dU/dy) at each station (estimators E1 central difference,
E2 adjacent slope, E3 erf fit; see the script docstring).

| Target | Value | Spread |
|---|---|---|
| d(delta_omega)/dx, 1 <= x/H <= 5 (7 stations) | **0.154** (E1) | estimators 0.154-0.176; LSQ s.e. 0.025; ranges 1-4, 1.5-5, 2-5 give 0.104-0.207 (delta_omega(x) is concave) |
| delta_omega/H at x/H = 1, 2, 3, 4, 5 (E1) | 0.477, 0.771, 0.980, 1.019, 1.130 | E1-E3 differ by up to 0.06 H |
| peak -uv/U_ref^2 at x/H = 1, 2, 3, 4, 5, 6, 8, 10 | 7.05, 6.89, 10.16, 12.02, 11.50, 8.24, 6.57, 4.61 (x 1e-3) | sampling 2-2.6% (lower bound) |
| maximum of peak -uv/U_ref^2 | 12.0e-3 at x/H = 4, y/H = 0.40 | |
| maximum backflow U_min/U_ref | -0.198 at x/H = 3, y/H = 0.10 (the lowest measured height) | sampling 0.001 |
| U_min/U_ref at x/H = 1, 2, 3, 4, 5 | -0.035, -0.132, -0.198, -0.171, -0.032 | |
| U(y/H = 0.1) sign change | x/H = 5.19 (vs wall-shear x_r = 6.26: a thin reverse layer below 1.27 mm persists to 6.26) | |

alpha = 6 deg: d(delta_omega)/dx = 0.195 (E1; estimators 0.187-0.219; s.e. 0.036; range envelope 0.138-0.259); peak
-uv/U_ref^2 10.4e-3 at x/H = 5; U_min/U_ref = -0.152 at x/H = 4.

Posted SA (TMR CFL3D) at the same stations, `validation/turbmom_step_profile_sa_baseline.log`: x/H = 1 U_min -0.19
(data -0.035), peak -uv 9.3e-3 (data 7.1e-3); x/H = 4 peak -uv 11.0e-3 (12.0e-3) at y/H 0.70 (0.40); x/H = 10 U at
y/H 0.1 0.33 (0.42). SA two-station growth (x/H 1 to 4) 0.219 vs data 0.181 on the same stations.

Consequence for scoring: score the alpha = 0 geometry (TMR 2DBFS) at the LDV stations. Proposed bands, with the
measurement and estimation spread kept apart: d(delta_omega)/dx over 1 <= x/H <= 5 = 0.104-0.226 by E1 on the
model profile sampled at the LDV heights (estimator spread widened by 2 LSQ standard errors; SA's two-station
value sits inside, so this row alone does not discriminate); peak -uv/U_ref^2 at x/H = 4 = 12.0e-3 +- 10%
(sampling 2.3% plus an unquantified LDV error; SA 11.0e-3 is inside, does not discriminate); y of peak -uv at
x/H = 4-10 (data 0.40-0.60 H, SA 0.68-0.75 H) and U_min at x/H = 1 (data -0.035, SA -0.19) separate SA from the
data and are the discriminating rows. alpha = 6 deg is a second, adverse-gradient geometry with the same
instrumentation.
