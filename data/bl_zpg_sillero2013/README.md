# ZPG turbulent boundary layer DNS, Re_tau 1307-1989 (Sillero, Jiménez & Moser 2013)

Source: J. A. Sillero, J. Jiménez & R. D. Moser (2013), "One-point statistics for turbulent wall-bounded flows at
Reynolds numbers up to δ+ ≈ 2000", Phys. Fluids 25, 105102, doi:10.1063/1.4823831. Code: Simens et al. (2009),
J. Comput. Phys. 228, 4218; Borrell, Sillero & Jiménez (2013), Comput. Fluids 80, 37. Data: Madrid DNS archive,
https://torroja.dmt.upm.es/turbdata/blayers/high_re/profiles/ (files `Re_theta.NNNN.prof`, created 3 Oct 2013),
downloaded 2026-12-11 into the gitignored `data/sources/sillero2013_profiles/`. The archive asks users to cite [3]
(the Phys. Fluids paper) and to check the site for an updated reference before publication.

Conversion: `make_profiles.py` (run with `python3 -I`; log `make_profiles.log`) writes `profile_ReTheta_NNNN.csv`
(y/δ99, y+, U+, dU+/dy+, u'u'+, v'v'+, w'w'+, u'v'+ (signed, negative), k+) and `cases.csv`. Wall units and values
as published: rms squared, no smoothing. Two of these six stations (4000 and 6500) were already committed as raw
files in `data/wall_budget_dns/zpg_sillero/`; the other four are new.

| Re_θ (nominal) | Re_τ | H12 |
|---|---|---|
| 4000 | 1306.9 | see cases.csv |
| 4500 | 1437.1 | |
| 5000 | 1571.2 | |
| 5500 | 1709.5 | |
| 6000 | 1847.7 | |
| 6500 | 1989.5 | |

Definitions:
- Edge: δ99 as written in the file header by the authors. The archive does not state how U∞ is taken; in this
  code the free stream is uniform, so U(δ99) = 0.99 U∞. Re_τ = u_τ δ99/ν (identity checked: y+/(y/δ99) equals the
  header Re_τ at every station).
- Friction velocity: from the DNS mean wall shear (file `dumdy` = 1.000 at the wall in wall units).
- Averaging: each profile is averaged over a short streamwise window around the nominal Re_θ (e.g.
  6463-6536 for 6500), stated in each header.
- Uncertainty: the files give none. Statistical convergence is discussed in the paper, which has not been
  read here. Spread against an independent simulation (Eitel-Amor et al. LES) at matched Re_τ: peak −uv+ within
  0.5-1%, l/δ99 within 1-3% at η = 0.3-0.7 (`validation/turbmom_highre_wall_targets.log`, spread block).

Consequence for scoring: these are the reference ZPG profiles with Reynolds shear stress for Re_τ 1300-2000. They
extend D41's committed ZPG range (Schlatter & Örlü, up to Re_τ about 1270).
