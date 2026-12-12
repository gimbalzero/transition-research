# Greenblatt et al. 2006: NASA wall-mounted hump, no flow control, full 2-D PIV mean field (CFDVAL2004 Case 3)

Source: D. Greenblatt, K. B. Paschal, C.-S. Yao, J. Harris, N. W. Schaeffler & A. E. Washburn, "Experimental
investigation of separation control Part 1: baseline and steady suction", AIAA J. 44(12), 2820-2830 (2006),
doi:10.2514/1.13817 (open conference version: AIAA paper 2004-2220, NTRS 20040084074). Data set: CFDVAL2004
workshop (NASA Langley, Williamsburg VA, March 2004), Case 3, "Giveout_Case3_2DPIVnew" (posted 2004, turbulence data
added 20 September 2004). Paper not redistributed. The data files are US-government works distributed openly by
NASA; the data page states no other licence or terms.

Provenance (downloaded 2026-12-12 UTC, by an unauthenticated HTTPS GET, no login):
- Data page: https://tmbwg.github.io/turbmodels/Other_exp_Data/CFDVAL2004/case3expdata.html (NASA Turbulence
  Modeling Resource mirror of the CFDVAL2004 Case 3 page, "Last Updated: 01/11/2026"). The original
  https://cfdval2004.larc.nasa.gov/ host did not answer (proxy 502) on that date.
- File: https://www.nasa.gov/wp-content/uploads/2025/10/giveout-case3-2dpivnew.zip (linked from the data page, with
  the query `?emrc=695c189299916`), 1,461,593 bytes, sha256
  b2490323e5d585d06fcd4ec43889679dd0b767b39234d584dd40ca1ec7437a26. The zip holds 11 files (5.36 MB): the no-flow
  and steady-suction fields for 4 regions, `README` and `Coords_backend.dat`.

Files here (the no-flow-control files and the two auxiliary files, byte-identical to the zip members):

| File | Bytes | Content |
|---|---|---|
| `PIV_noflow_1all.dat` | 519,396 | region 1, 90 x 50 points, x/c 0.631-0.729 |
| `PIV_noflow_2all.dat` | 697,574 | region 2, 93 x 65, x/c 0.739-0.966 |
| `PIV_noflow_3all.dat` | 673,249 | region 3, 87 x 67, x/c 0.950-1.161 |
| `PIV_noflow_4all.dat` | 780,490 | region 4, 98 x 69, x/c 1.160-1.394 |
| `Coords_backend.dat` | 16,951 | aft hump surface, x/c 0.6585-1.0 (383 points) |
| `README_source.txt` | 3,233 | the zip's `README`, renamed |
| `read_2dpiv.py` | | reader: `load_region(n)` gives nondimensional (J, I) arrays and a usable-point mask |
| `check_2dpiv.py` / `.log` | | checks below (`python -I data/hump_greenblatt2006_2dpiv/check_2dpiv.py`) |

Full sha256 sums: `PIV_noflow_1all.dat` e9d4be515560487128eeadcaf4146c63468ec8ea6d158a3cac96297072ad69fa;
`PIV_noflow_2all.dat` 82be236b9f9d7c68714fd9c88b425ed4ad6289986d167bbc717067d6b2c4aba8;
`PIV_noflow_3all.dat` 6f7cbf0a238e52f8ad9feb753f07a0517f014b65fbce541044ed384b77e5e852;
`PIV_noflow_4all.dat` cb5f79b0d751515c339ea6f735fbdb60eedbcd066697e493c9cbaa48990987d9;
`Coords_backend.dat` a747c9e6d538f08c51753ed5261e3e039236aceb76bf5796c562b6df6b57cb5f;
`README_source.txt` b472611eece201fffffa719111828d4994e10d15bd2d6db4b68f30c4cd4b9b49.
The steady-suction files (`PIV_suck_*all.dat`) are not kept; they are in the same zip.

## Format, units and normalisation

Tecplot 10 ordered zones, `DATAPACKING=BLOCK`: after the header, 7 blocks of I x J values (i fastest) for
x/c, y/c, U [m/s], V [m/s], uu, vv, uv [m^2/s^2] (`README_source.txt`). uu, vv, uv are the Reynolds stresses
u'u', v'v', u'v' (uv negative in the shear layer). Tunnel centre plane (z = 0), single-camera 2-D PIV, time means.

- c = 420 mm (16.536 in). Coordinates are tunnel coordinates: x downstream, y up, origin on the splitter plate at
  the hump leading edge. **y is not wall distance**; the aft hump surface is in `Coords_backend.dat`
  (y/c = 0.1136 at x/c 0.6585 down to 0 at x/c 1.0); downstream of x/c = 1.0 the wall is the floor y = 0.
- U_inf = 34.6 m/s: `read_2dpiv.UINF`. It is the reference velocity of the NASA extract
  (`data/hump_greenblatt2006/noflow_vel_and_turb.exp.dat`): all 492 extract points coincide with grid points of this
  field, and U_dim/U_extract = sqrt(uv_dim/uv_extract) = 34.60000 on every one (`check_2dpiv.log`, item 2). This is
  the same normalisation as `data/hump_greenblatt2006/profiles_piv.csv`.
- Grids: regions 2-4 are Cartesian (x constant along j, y constant along i), spacing 0.00248 c (1.04 mm; region 4
  dy 0.00239 c). Region 1 is a finer (0.00112 c = 0.47 mm) grid tilted to follow the ramp (y changes by 0.040 c
  along a row, x by < 0.0004 c down a column). Regions 2 and 3 store x decreasing with i.

## Known limitations

- **Turbulence levels are qualitative** (source README): "the turbulence uv data has a maximum error of as much as
  20%, and urms and vrms have a maximum error of as much as 14% ... the turbulence data given here should not be
  taken as absolute levels, but rather should be used to assist in qualitative evaluation of turbulence models."
- **Masked points** (`load_region(n)["mask"]` is False): (a) points zeroed by the experimenters (all five quantities
  exactly 0): region 2, 31 points at x/c 0.739-0.761, y/c < 0.0141 (bottom left, inside the body); regions 3 and 4,
  65 and 44 points in the upper left corner (y/c > 0.155, "data could not be obtained reliably up to 70 mm");
  (b) region 2, 494 further points on or inside the hump body (x/c < 0.905). The source README says that data
  "within and near this region should be discounted"; the mask removes only points at or below the surface, so the
  first one or two rows above the surface near x/c 0.74-0.9 should also be treated with caution.
- **Near-wall reliability**: the lowest usable points are 0.1-1.4 mm above the wall; the PIV does not resolve the
  viscous layer of the reverse flow (e.g. x/c = 1.0: U/U_inf = -0.19 at 1.3 mm, the lowest point). Greenblatt et al.
  (AIAA 2004-2220, IV.B) state that neither PIV nor Pitot is reliable very near the wall. Do not take wall
  gradients or C_f from this field; use `data/hump_greenblatt2006/noflow_cf.exp.dat`.
- **Coverage**: region 1 covers 0.0855 <= y/c <= 0.158 at x/c 0.70 (it reaches 0.6 mm above the surface but only
  0.074 c, about 31 mm, above it), the other regions reach y/c about 0.16. There is a **gap 0.729 < x/c < 0.739**
  between regions 1 and 2; regions 2/3 overlap at 0.950-0.966 and 3/4 at 1.160-1.161. Upstream of x/c 0.6585
  (region 1 only) `Coords_backend.dat` gives no surface, so `wall_y` returns NaN there and no point is masked; the
  slot is at x/c about 0.65.
- **Region seams** (item 3 of the log): where regions overlap the two cameras differ by about 0.01 U_inf rms in U
  (max 0.04) and by 2-2.4e-3 U_inf^2 rms in uv (about 9% of the peak -uv, inside the 20% stated error). x-derivatives
  taken across a seam pick this up; difference within one region, or smooth across the seam.
- The stereo-PIV set (x/c 1.0-1.3, `Spiv_data.zip`) is not included: Greenblatt et al. (2006) found it biased low
  by about 3% U_inf (quoted on the data page). The data page's accuracy note on "Regions 1-4" (mean within 20% in the
  imaging-problem band x/c 0.65-0.76 of region 2; 2-3% in the mean at x/c 1.3 in regions 3-4) sits in the
  oscillatory-control (phase-averaged) section; its x/c 1.3 statement is also quoted for the steady 2-D PIV in
  `data/hump_greenblatt2006/README.md`. Treat the region 2 field near the wall at x/c 0.74-0.76 with caution.

## Check against the committed profile extract (`check_2dpiv.log`)

Field interpolated linearly in x (row by row) to the station, then in y onto the extract points of
`data/hump_greenblatt2006/profiles_piv.csv` (the extract columns are grid columns at x/c 0.80059, 0.89943, 0.99877,
1.09971, so the differences measure the 0.0003-0.0012 c x-offset, not a data discrepancy):

| x/c | region | U diff rms / max | uv diff rms / max (x 1e-3) | peak -uv field / extract (x 1e-3) | U_min field / extract |
|---|---|---|---|---|---|
| 0.8 | 2 | 0.0018 / 0.0074 | 0.065 / 0.153 | 20.43 / 20.34 | -0.128 / -0.129 |
| 0.9 | 2 | 0.0009 / 0.0021 | 0.081 / 0.193 | 22.57 / 22.45 | -0.258 / -0.258 |
| 1.0 | 3 | 0.0021 / 0.0045 | 0.191 / 0.476 | 30.26 / 30.41 | -0.193 / -0.195 |
| 1.1 | 3 | 0.0004 / 0.0009 | 0.051 / 0.104 | 27.28 / 27.32 | 0.003 / 0.002 |

New station x/c = 0.70 (region 1, not in the extract): 50 points, y/c 0.0855-0.158, wall at y/c 0.0841, U/U_inf
-0.047 to 1.127, peak -uv/U_inf^2 = 10.25e-3 at y/c 0.1091.

Consequence for scoring: the field is the same data as the committed extract (identical values at coincident
points), so nothing scored so far changes. It adds every x between 0.631 and 1.394 (except the 0.729-0.739 gap),
hence dU/dx, dV/dx and the full mean strain in the separated shear layer, and stations such as x/c 0.70. Stresses
carry the 20% (uv) and 14% (rms) maximum error stated by the source.
