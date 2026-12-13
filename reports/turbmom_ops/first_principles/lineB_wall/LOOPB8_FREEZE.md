# LOOPB8: where the one-sided bias of LOOPB3 comes from, and a check on budgets never opened (derivation and freeze)

Owner sandbox, line B (wall), 2026-12-13. Screen-grade. Committed and pushed before `fpB8_bias_transport.py`
exists, and before any row of a dissipation or budget file is read in this line (READMEs and header lines only).
NOT BLIND for the ratios `-uv/vv` of the sets in B8-a (window medians seen in LOOPB3/LOOPB6); blind for their
local production-to-dissipation ratio `r = P/eps`, which enters the prediction and has never been read. B8-c is
blind in full: no row of `data/wall_budget_dns/pipe_el_khoury/pipe_1000.dat` has been read.

## What has to be explained (seen)
LOOPB3: 15 of 16 sets above 0.698, by 1 to 10%, largest in Couette flow. LOOPB6: the inner sub-window gives about
0.744 in every flow (spread 2.5%); the outer sub-window is lower in pipe (0.699) and boundary layer (0.703), less so
in channel and open channel (0.734), and not in Couette flow (0.751). LOOP10 (seen): the measured high-Reynolds-
number homogeneous shear flow of Tavoularis & Corrsin has `vv/q^2 = 0.188`, `-uv/q^2 = 0.139`, ratio 0.74, against
LOOP4's 0.698.

## Derivation

1. Attribution (from committed numbers, no new assumption): the inner offset (+6.6%) is the same as LOOP4's own
   offset against measured homogeneous shear (+6%). It is therefore an error of the wall-free state, not a wall
   effect; LOOP4's `-uv/vv` is sensitive to its one number (`0.746` at `s = 0.40`, `0.698` at `0.45`, `0.646` at
   `0.50`; fp7 table) and maximum growth fixes `s` only to about 10% (growth 0.2520 at 0.40 against 0.2531 at 0.45).
   Closure Z1: the local log-layer eddies are in the state of measured homogeneous shear, `rho_0 = -uv/vv` of
   Tavoularis & Corrsin (last three stations, computed from the committed file as in fp14: about 0.74). This is a
   borrowed measured number, not LOOP4 and not fitted to any wall flow.
2. Exact: the local kinetic-energy balance of a stationary parallel wall flow is `P - eps + T = 0`, `T` the
   transport (turbulent, pressure and viscous) from other heights. In the log layer `P = -uv dU/dy` with `-uv`
   fixed by the mean momentum balance.
3. Closure Z2 (import). Where `r = P/eps < 1` the height imports energy. Eddies arriving from other heights were
   not made by the shear at this height and have outlived the local turnover; they are taken to carry energy in the
   same component split as the local eddies (so their `vv` share equals their energy share) but no shear stress.
   With equal lifetimes for local and imported eddies (both dissipate at the same rate), the energy share is the
   supply share: imported fraction `1 - r`. Then `vv = vv_local / r` and `-uv = -uv_local`, so
   `-uv/vv = rho_0 r`.
4. Closure Z3 (export). Where `r >= 1` transport removes eddies without regard to their shape (random loss), which
   leaves the shape unchanged: `-uv/vv = rho_0`.
5. Prediction, no fitted number: at each height `-uv/vv = rho_0 * min(1, P/eps)`. Consequences, read before any
   budget is opened: Couette flow (constant total stress, sheared core) should have `r` near 1 across the log layer
   and the largest ratio; flows whose outer region is fed by transport (`r < 1` toward `delta`) are lowered at the
   top of the window. The ordering of LOOPB6 follows if `r` is lower at `y/delta` 0.1 to 0.15 in pipes and boundary
   layers than in channels, and near 1 in Couette flow. I do not know whether it is.

## Data and scoring
Window `3 sqrt(Re_tau) < y+ < 0.15 Re_tau` (LOOPB3); boundary layers use `delta_99`. At each point of the window
`r = (-uv+)(dU+/dy+)/eps+` with `-uv+`, `dU+/dy+` from the matching mean/stress file and `eps+` (positive) from the
published dissipation of the same run; predicted and measured `|uv|/vv` are medians over the window.

Scored sets (dissipation published as data, not digitised; `Re_tau >= 900`):
channel Lee-Moser 1000 and 5200 (`data/wall_budget_dns/channel_lee_moser`: budget column 8 dissipation);
Couette Hoyas-Oberlack 2000 (`data/couette_budget_hoyas2024`, `eps = ` half the sum of the uu, vv, ww dissipation
columns, used by the data audit as usable to about 5%; stresses and mean from `data/couette_dns/Cou2000.16pi.avg.txt`);
boundary layer Schlatter-Orlu (`data/wall_budget_dns/zpg/bud_*_dns_k.prof` with `data/bl_dns/vel_*_dns.prof`,
the five files with `Re_tau >= 900`: 3030, 3270, 3630, 3970, 4060); boundary layer Sillero (`data/wall_budget_dns/zpg_sillero`,
Re_theta 4000 and 6500: `eps` = minus half the sum of column 7 of the three diagonal budgets).

- **B8-a:** every scored set within 4% of its measured median.
- **B8-b:** the mean absolute error over the scored sets is at most 0.75 of the same mean for the constant `rho_0`
  (the rival "no transport effect"). This is the part that tests Z2.
- **B8-c (blind):** pipe El Khoury `Re_tau` 1000 (`pipe_1000.dat`: `-uv+` = `uzur+`, `dU+/dy+` = `-dUzdr+`,
  `eps+ = -(D_RR + D_TT + D_ZZ)/2`, `vv+` = `ur_rms+` squared) within 4%. If the window holds fewer than 3 points,
  B8-c is reported as not scorable and the verdict rests on B8-a and B8-b.
- PASS only if all scorable parts hold. Reported, not scored: the inner and outer sub-windows of LOOPB6 for the
  `Re_tau >= 1900` sets with budgets; `r` medians per window; Lee-Moser Couette 500 (100 pi box, unused) if its
  window has at least 3 points; the digitised pipe (Pirozzoli 2021) and Couette (Pirozzoli 2014) reconstructions
  under the same formula; a thinning check (every second source point) that changes no median by more than 2%.

## Seen, expectations, rivals and weak points stated in advance
- Seen: the measured medians of all B8-a sets (Sillero 4000 and 6500 full window 0.707 and 0.711 from the
  `bl_zpg_sillero2013` profiles in LOOPB6; Lee-Moser 1000 about 0.744 from the LOOPB1 ratios). Stresses and mean
  for Sillero are taken from `zpg_sillero/Re_theta.*.prof` (same runs as the budgets). Not seen: any `P/eps` value.
- Expectation: `r` in the log layer is close to 1, perhaps 1.0 to 1.1 near `y+ = 100` at these Reynolds numbers.
  If so, the prediction is 0.74 nearly everywhere; the boundary layers (measured 0.705 to 0.71) then fail B8-a by
  about 4 to 5% unless their `r` falls below 0.96 in the window. I think a FAIL is at least as likely as a pass.
- Z2 is the weak point: eddies imported from neighbouring heights were made by shear of the same sign and do carry
  some `-uv`; Z2 takes none, so it over-predicts the lowering where `r` is well below 1.
- Rival for the inner offset: finite Reynolds number (low-`Re` sets are higher still: Couette 507 +15%, channel 550
  +12%, LOOPB3). Z1 does not address it; a pass of B8 says nothing about it.
- Rival for the ordering: the outer eddies of size `delta` (LOOPB6 step 3), which differ between flows; Z2 and that
  rival both act at the top of the window and are not separated by medians. The sub-window values are printed.
