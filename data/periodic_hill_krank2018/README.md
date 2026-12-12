# Periodic hill, DNS at Re_H 5600 and 10595 (Krank, Kronbichler & Wall 2018): mean and Reynolds-stress profiles

**Source.** B. Krank, M. Kronbichler & W. A. Wall, "Direct numerical simulation of flow over periodic hills up to
Re_H = 10595", Flow Turbul. Combust. 101, 521-551 (2018), doi:10.1007/s10494-018-9941-3. The paper is not read here
and not redistributed. Data set: "DNS reference data of flow over periodic hills at Re=5600 and 10595", mediaTUM,
doi:10.14459/2018mp1415670, licence **CC BY 4.0** (http://creativecommons.org/licenses/by/4.0), as stated on the
landing page. The files here are redistributed unmodified under that licence, with this attribution. The file
headers ask that the FTC 2018 paper be cited when the data are used.

**Provenance.** Downloaded 2026-12-12 UTC by an unauthenticated HTTPS GET of the public share
https://dataserv.ub.tum.de/index.php/s/m1415670/download (linked from https://mediatum.ub.tum.de/1415670).
- The outer zip is 389,745 bytes, sha256 149dd992196111de619079b065be892fba24eb999582c7a37c2345499bbaf0a3. It holds
  `KKW_DNS_Periodic_Hill_Re{5600,10595}.zip` and their `.sha512` files.
- The inner zips match the distributed sha512 sums, which are committed here as `KKW_DNS_Periodic_Hill_Re*.sha512`.
- The `.dat` files are the inner zips' members, byte-identical. The zips are not committed.

**Flow.** ERCOFTAC UFR 3-30 geometry. The hill height is H; the domain is 9H × 3.036H × 4.5H (streamwise × height ×
span), periodic in x. Re_H = u_b H/ν, with u_b the bulk velocity over the crest section. The simulation is a DNS
with a high-order discontinuous Galerkin method. At 10595 the grid is 896 × 448 × 448 points, polynomial degree 6.

**Files.**

| File | Content |
|---|---|
| `KKW_DNS_Periodic_Hill_Re{re}_Station{01..10}.dat` | profiles at x/H 0.05, 0.5, 1, 2, 3, 4, 5, 6, 7, 8. Columns: y/H, u/u_b, v/u_b, w/u_b, u'u', v'v', w'w', u'v' (over u_b²), TKE = ½(u'u'+v'v'+w'w')/u_b². 193 rows (5600) or 385 rows (10595), bottom wall to top wall (y/H 3.036) |
| `KKW_DNS_Periodic_Hill_Re{re}_cf_cp_{bottom,top}.dat` | c_f = τ_w/(½ρu_b²) and c_p against x/H, x/H = 0 at the crest |
| `read_krank.py` | reader: `station(re, n)`, `wall(re, side)` |
| `check_krank.py` / `.log` | checks (below) |

Coordinates: x/H = 0 is at the hill crest and y/H = 1 on the crest. The first row of each station is the bottom
wall: y/H 1.0 at x/H 0.05, 0.857 at 0.5, 0.448 at 1 and 8, and 0 on the flat floor. uv is u'v' (negative in the
separated shear layer).

**Checks** (`check_krank.log`):
- k = ½ trace to within 6e-9 on every row.
- |W| ≤ 0.012 u_b, which is the statistical averaging error.
- ∫U dy = 2.036 at every station, to 4 digits. That is mass conservation with u_b defined at the crest.
- The bottom-wall c_f sign changes at 10595 are at x/H 0.195 and 4.508. The header values are separation 0.20 and
  reattachment 4.51 ± 0.06.
- At 5600 the main bubble runs from 0.156 to 5.031 (header 0.17 and 5.04 ± 0.09).
- The other sign changes are the small secondary bubbles near the crest (x/H 0-0.08 at 10595) and at the windward
  foot (x/H 7.0-7.3).

**Uses.** Two separated shear layers with stresses, with no measurement error in the usual sense; the statistical
error is shown by |W|. It is a candidate third flow for D53, the separated-layer class statement. Its first
stations (x/H 0.5-2) sample the young separated layer under adverse pressure gradient. Any use in D53 needs the
choice declared before running. There is a periodic-hill row in `tools/unfinished/scorecard_sep_unfinished.py`;
`data/periodic_hill_breuer2009/README.md` gives the separation and reattachment values.

**Consequence for scoring.** None yet. These are profile data only. They give hill-row targets for reattachment
(4.51 ± 0.06 H at 10595) and stress profiles.
