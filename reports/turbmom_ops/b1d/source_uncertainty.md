# B1D: what the sources say about the rows whose limit is the floor

## Handover (2026-12-22)

**State.** Evidence only; no frozen file, limit, centre or row changed, and no limit is proposed. The judge's ruling
(`judge/b1d_limits_rulings.md` on `claude/upbeat-ptolemy-prz23u`) lets none of it into the limits; the coordinator
accepted the three follow-ups (pipe law, scan check, scatter measure in words) as evidence.

**Scan readings closed.** Two independent readings of the quadratic range agree (header of
`data/rough_wall/nikuradse_friction_v2.dat` on `claude/b1d-rough-wall`). Below k_s+ 70, this session's reading
(`data/rough_wall/nikuradse_scan_below70.dat`, committed before opening that file) matches all 214 rows of it in log Re,
log(100 lambda) and log(v* k/nu); u/U was not read here.

**Open.**
- Curved-channel imbalance at Re_b 87000: cause not established (averaging time of P26's profiles not printed).
- The scatter measure is a proposal in words; nothing was computed with it.
- Papers and files wanted: last section.

**Logs** (each beside its script in `validation/`):
- `turbmom_b1d_stress_route.log`: stress balance, the rule in [stress_route.md](stress_route.md).
- `turbmom_b1d_nikuradse_scan.log`: recognised values against the scan reading.
- `turbmom_b1d_source_routes.log`: curved-channel closure, S25, Coleman-Kim-Moser. Its rough-pipe part uses the
  recognised text and is superseded by the scan log.

Evidence for a later judged amendment. **No frozen file, limit, centre or row is changed.** Data and papers only: no
model was run or looked at.

## Short answer

64 floor rows were in scope. **No limit from this page is in force or proposed** (ruling
`judge/b1d_limits_rulings.md` on `claude/upbeat-ptolemy-prz23u`: the evidence goes to SPEC section 13 as "limits not
confirmed").

- **No source gives a full uncertainty for any of them.** 6 have a sampling-only (partial) figure, all already known and
  all inside the floor. 58 have nothing for the scored quantity. No row's primary source was unobtainable.
- **Evidence that a floor may be too tight**, after the corrections made since the ruling: curved channel (the profiles
  do not balance; not a friction value), rough pipe r/k 30.6 and 60 (the source's own scatter), rotating pipe N 2 and
  CH15A (stress balance or an independent simulation). r/k 15 no longer shows any: its outliers were recognition errors.
- The target amendment on `claude/upbeat-ptolemy-prz23u` (not on main) widens three of the 64 by part b: channel 934,
  annulus outer 0.111, Cheng Re4000.

## Scope

78 wall-bounded rows are set by the floor in `bands.json`. Left out: Couette-Poiseuille KKH (3) and Corenflos (5), pipe
simulations (4; no Superpipe row is on the floor), and injection-suction (2, data not opened; their centres and limits
are printed in `bands.md` and `validation/turbmom_b1d_targets.log`, both read for this page).

**Outcomes:** **stated**: the source gives an uncertainty of the row's quantity (all are partial). **none stated**: read
or text-searched, nothing for this quantity. **not obtainable**: the primary could not be read (no row). "Text searched"
means a search of the text layer for uncertainty, error, sampling, convergence, resolution and domain, and reading the
passages found, not a full reading. A quote marked "not reread" comes from `bands.md`.

Differences "implied" are relative to the row's centre; "present" is the limit in `bands.json` on main. The stress
balance follows one rule, fixed in [stress_route.md](stress_route.md), in `validation/turbmom_b1d_stress_route.py`;
other routes are in `validation/turbmom_b1d_source_routes.py` and the Nikuradse check in
`validation/turbmom_b1d_nikuradse_scan.py` (logs beside each).

## Table

| Row | Present | What the source says (page) | Outcome |
|---|---|---|---|
| channel.Ub.Re934 | 0.5% | HJ06/HJ08 (quotes in bands.md, not reread): nothing on U_b. Total stress implies -0.0%. Nearest other DNS are at Re_tau 1000 (7% away). Widened by the target amendment (not on main) | none stated |
| annulus_axial.Cf_i.alpha0.0244 | 1% | O25 (A29-6 table 1, A29-8): no number for C_f; no profiles or pressure gradient, so no second route | none stated |
| annulus_axial.Cf_i.alpha0.0476 | 1% | O25 (A29-6 table 1, A29-8): no number for C_f; no profiles or pressure gradient, so no second route | none stated |
| annulus_axial.Cf_i.alpha0.111 | 1% | O25 (A29-6 table 1, A29-8): no number for C_f; no profiles or pressure gradient, so no second route | none stated |
| annulus_axial.Cf_i.alpha0.2 | 1% | O25 (A29-6 table 1, A29-8): no number for C_f; no profiles or pressure gradient, so no second route | none stated |
| annulus_axial.Cf_i.alpha0.5 | 1% | O25 (A29-6 table 1, A29-8): no number for C_f; no profiles or pressure gradient, so no second route. Nearest other DNS (W26, R_b 4900) is 2.2% away | none stated |
| annulus_axial.Cf_o.alpha0.0244 | 1% | O25 (A29-6 table 1, A29-8): no number for C_f; no profiles or pressure gradient, so no second route | none stated |
| annulus_axial.Cf_o.alpha0.0476 | 1% | O25 (A29-6 table 1, A29-8): no number for C_f; no profiles or pressure gradient, so no second route | none stated |
| annulus_axial.Cf_o.alpha0.111 | 1% | O25 (A29-6 table 1, A29-8): no number for C_f; no profiles or pressure gradient, so no second route. Widened by the target amendment (not on main) | none stated |
| annulus_axial.Cf_o.alpha0.2 | 1% | O25 (A29-6 table 1, A29-8): no number for C_f; no profiles or pressure gradient, so no second route | none stated |
| annulus_axial.Cf_o.alpha0.5 | 1% | O25 (A29-6 table 1, A29-8): no number for C_f; no profiles or pressure gradient, so no second route. Nearest other DNS (W26, R_b 4900) is 2.2% away | none stated |
| couette.Cf.Re170 | 1% | PBO14 (PDF p. 3): "running average of the streamwise velocity variance" within 1%; nothing on C_f or U. Total stress implies -0.0% | none stated |
| couette.Cf.Re258 | 1% | PBO14 (PDF p. 3): "running average of the streamwise velocity variance" within 1%; nothing on C_f or U. Total stress implies -0.1% | none stated |
| couette.Cf.Re509 | 1% | LM18 (PDF p. 4): total stress within 0.2%, "less than the estimated sampling uncertainty"; C_f sampling 0.9% read from its figure 10a (already in bands, partial). Total stress implies -0.0% | stated, partial |
| couette.Cf.Re989 | 1% | PBO14 (PDF p. 3): "running average of the streamwise velocity variance" within 1%; nothing on C_f or U. Total stress implies -0.2% | none stated |
| couette.Cf.Re1033 | 1% | HO24 (R9-4, quote in bands.md, not reread): standard error below 0.1% in U (sampling only). Total stress implies +0.1% | stated, partial |
| couette.Cf.Re1975 | 1% | HO24 (R9-4, quote in bands.md, not reread): standard error below 0.1% in U (sampling only). Total stress implies +0.2% | stated, partial |
| cp_cpqs.Retau_fpg.C3000a | 0.5% | C17 (PDF p. 6): no number for u_tau; wall-to-wall momentum balance 0.998 to 1.006 over all cases. Force balance within 0.3%; total stress within 0.12% | none stated |
| cp_cpqs.Retau_fpg.C6000a | 0.5% | C17 (PDF p. 6): no number for u_tau; wall-to-wall momentum balance 0.998 to 1.006 over all cases. Force balance within 0.3%; total stress within 0.12% | none stated |
| cp_cpqs.Retau_fpg.C6000b | 0.5% | C17 (PDF p. 6): no number for u_tau; wall-to-wall momentum balance 0.998 to 1.006 over all cases. Force balance within 0.3%; total stress within 0.12% | none stated |
| cp_cpqs.Retau_fpg.C12000a | 0.5% | C17 (PDF p. 6): no number for u_tau; wall-to-wall momentum balance 0.998 to 1.006 over all cases. Force balance within 0.3%; total stress within 0.12% | none stated |
| cp_cpqs.Retau_fpg.C12000b | 0.5% | C17 (PDF p. 6): no number for u_tau; wall-to-wall momentum balance 0.998 to 1.006 over all cases. Force balance within 0.3%; total stress within 0.12% | none stated |
| cp_cheng.Retau_top.Re4000 | 0.5% | Ch23 (A4-6, A4-26): averaging about 20 h/u_tau; bottom-wall zero stress held to order 1e-3; nothing on Re_tau,t. Widened by the target amendment (not on main) | none stated |
| cp_cheng.Retau_top.Re6000 | 0.5% | Ch23 (A4-6, A4-26): averaging about 20 h/u_tau; bottom-wall zero stress held to order 1e-3; nothing on Re_tau,t | none stated |
| rotating_channel.Retau_unstable.Reb31600.Ro0.45 | 0.5% | B17 (PDF pp. 6, 12; table I p. 7): nothing on u_tau. Walls agree with the tabulated mean within 0.31% | none stated |
| rotating_channel.Retau_unstable.Reb31600.Ro0.9 | 0.5% | B17 (PDF pp. 6, 12; table I p. 7): nothing on u_tau. Walls agree with the tabulated mean within 0.31% | none stated |
| rotating_channel.Retau_unstable.Reb31600.Ro1.2 | 0.5% | B17 (PDF pp. 6, 12; table I p. 7): nothing on u_tau. Walls agree with the tabulated mean within 0.31% | none stated |
| rotating_channel.Retau_unstable.Reb30000.Ro1.5 | 0.5% | B17 (PDF pp. 6, 12; table I p. 7): nothing on u_tau. Walls agree with the tabulated mean within 0.31% | none stated |
| rotating_channel.Retau_unstable.Reb30000.Ro2.1 | 0.5% | B17 (PDF pp. 6, 12; table I p. 7): nothing on u_tau. Walls agree with the tabulated mean within 0.31% | none stated |
| rotating_channel.Retau_unstable.Reb30000.Ro2.7 | 0.5% | B17 (PDF pp. 6, 12; table I p. 7): nothing on u_tau. Walls agree with the tabulated mean within 0.31% | none stated |
| rotating_channel.Retau_stable.Reb31600.Ro0.45 | 0.5% | B17 (PDF pp. 6, 12; table I p. 7): nothing on u_tau. Walls agree with the tabulated mean within 0.31% | none stated |
| rotating_channel.Retau_stable.Reb31600.Ro0.9 | 0.5% | B17 (PDF pp. 6, 12; table I p. 7): nothing on u_tau. Walls agree with the tabulated mean within 0.31% | none stated |
| rotating_channel.Retau_stable.Reb31600.Ro1.2 | 0.5% | B17 (PDF pp. 6, 12; table I p. 7): nothing on u_tau. Walls agree with the tabulated mean within 0.31% | none stated |
| rotating_channel.Retau_stable.Reb30000.Ro1.5 | 0.5% | B17 (PDF pp. 6, 12; table I p. 7): nothing on u_tau. Walls agree with the tabulated mean within 0.31% | none stated |
| rotating_channel.Retau_stable.Reb30000.Ro2.1 | 0.5% | B17 (PDF pp. 6, 12; table I p. 7): nothing on u_tau. Walls agree with the tabulated mean within 0.31% | none stated |
| rotating_channel.Retau_stable.Reb30000.Ro2.7 | 0.5% | B17 (PDF pp. 6, 12; table I p. 7): nothing on u_tau. Walls agree with the tabulated mean within 0.31% | none stated |
| rotating_pipe.lambda.Re0_3020.16.N0.25.case31 | 1% | X24 (PDF p. 4): standard uncertainty of lambda by batch means (sampling only), 0.74% as used. Total stress implies -0.1% | stated, partial |
| rotating_pipe.lambda.Re0_3020.16.N0.5.case32 | 1% | X24 (PDF p. 4): standard uncertainty of lambda by batch means (sampling only), 0.54% as used. Total stress implies -0.1% | stated, partial |
| rotating_pipe.lambda.Re0_3020.16.N2.case34 | 1% | X24 (PDF p. 4): standard uncertainty of lambda by batch means (sampling only), 0.6% as used. Total stress implies -1.15% | stated, partial |
| curved_channel.Cf_convex.R10.Re87000 | 1% | P26 (PDF p. 16): domain test on wall pressure only. Total stress of the row's profile implies C_f +2.9% | none stated |
| curved_channel.Cf_convex.R20.Re87000 | 1% | P26 (PDF p. 16): domain test on wall pressure only. Total stress of the row's profile implies C_f +3.2% | none stated |
| curved_channel.Cf_convex.R3.Re87000 | 1% | P26 (PDF p. 16): domain test on wall pressure only. Total stress of the row's profile implies C_f +7.3% | none stated |
| curved_channel.Cf_convex.R40.5.Re87000 | 1% | P26 (PDF p. 16): domain test on wall pressure only. Total stress of the row's profile implies C_f +2.7%; S25 (A28-7, same group, not counted) gives +1.2% | none stated |
| curved_channel.Cf_convex.R6.Re87000 | 1% | P26 (PDF p. 16): domain test on wall pressure only. Total stress of the row's profile implies C_f +1.0% | none stated |
| curved_channel.Cf_concave.R10.Re87000 | 1% | P26 (PDF p. 16): domain test on wall pressure only. Total stress of the row's profile implies C_f -1.0% | none stated |
| curved_channel.Cf_concave.R20.Re87000 | 1% | P26 (PDF p. 16): domain test on wall pressure only. Total stress of the row's profile implies C_f -0.4% | none stated |
| curved_channel.Cf_concave.R3.Re87000 | 1% | P26 (PDF p. 16): domain test on wall pressure only. Total stress of the row's profile implies C_f -1.2% | none stated |
| curved_channel.Cf_concave.R40.5.Re87000 | 1% | P26 (PDF p. 16): domain test on wall pressure only. Total stress of the row's profile implies C_f -0.1%; S25 (A28-7, same group, not counted) gives +0.3% | none stated |
| curved_channel.Cf_concave.R6.Re87000 | 1% | P26 (PDF p. 16): domain test on wall pressure only. Total stress of the row's profile implies C_f -0.3% | none stated |
| rough_pipe.lambda.rk15.logRe6.006 | 2% | N33: no accuracy of lambda. Farthest of its other fully rough points, read from the scan: -1.8% | none stated |
| rough_pipe.lambda.rk30.6.logRe6.000 | 2% | N33: no accuracy of lambda. Farthest of its other fully rough points, read from the scan: -2.7% | none stated |
| rough_pipe.lambda.rk60.logRe5.962 | 2% | N33: no accuracy of lambda. Farthest of its other fully rough points, read from the scan: -4.1% | none stated |
| rough_pipe.lambda.rk126.logRe5.970 | 2% | N33: no accuracy of lambda. Farthest of its other fully rough points, read from the scan: -1.1% | none stated |
| rough_pipe.lambda.rk252.logRe5.991 | 2% | N33: no accuracy of lambda. Farthest of its other fully rough points, read from the scan: -1.3% | none stated |
| compressible_channel.Cf.CH15A | 1% | MP16 (PDF text searched): nothing on C_f. Total stress implies +1.6%. **Independent DNS CKM95 (Re_b within 0.9%, Pr and viscosity law differ): +3.1%** | none stated |
| compressible_channel.Cf.CH15B | 1% | MP16 (PDF text searched): nothing on C_f. Total stress implies +0.7% | none stated |
| compressible_channel.Cf.CH15C | 1% | MP16 (PDF text searched): nothing on C_f. Total stress implies -0.4% | none stated |
| compressible_pipe.Cf.P15A | 1% | MP19 (PDF text searched): nothing on C_f. Total stress within 0.7%. No independent case within 2% found | none stated |
| compressible_pipe.Cf.P15B | 1% | MP19 (PDF text searched): nothing on C_f. Total stress within 0.7%. No independent case within 2% found | none stated |
| compressible_pipe.Cf.P15C | 1% | MP19 (PDF text searched): nothing on C_f. Total stress within 0.7%. No independent case within 2% found | none stated |
| sink_flow.Re_theta.K1.5e-06 | 3% | Sp86 (text searched earlier, not reread): nothing on R_theta or H. No other source within 2% of K obtained | none stated |
| sink_flow.Re_theta.K2.75e-06 | 3% | Sp86 (text searched earlier, not reread): nothing on R_theta or H. No other source within 2% of K obtained | none stated |
| sink_flow.H.K1.5e-06 | 1% | Sp86 (not reread): nothing stated; its beta route (0.66%) and J&L (0.7%) are already in bands | none stated |
| sink_flow.H.K2.75e-06 | 1% | Sp86 (text searched earlier, not reread): nothing on R_theta or H. No other source within 2% of K obtained | none stated |

## Sources

| Key | Source | Read from |
|---|---|---|
| B17 | Brethouwer 2017, J. Fluid Mech. 828, 424 | arXiv:1612.00254 |
| O25 | Orlandi, Soldati & Pirozzoli 2025, J. Fluid Mech. 1009, A29 | publisher PDF, project Drive |
| W26 | Wang, Zhang & Zhao 2026, J. Fluid Mech. 1037, A18 | committed data |
| S25 | Soldati, Orlandi & Pirozzoli 2025, J. Fluid Mech. 1007, A28 | publisher PDF, project Drive |
| P26 | Porpora et al. 2026, AIAA J. | publisher PDF, project Drive; archive README |
| PBO14 | Pirozzoli, Bernardini & Orlandi 2014, J. Fluid Mech. 758, 327 | authors' manuscript on newton.dma.uniroma1.it |
| LM18 | Lee & Moser 2018, J. Fluid Mech. 842, 128 | arXiv:1706.09800 |
| HO24 | Hoyas & Oberlack 2024, J. Fluid Mech. 987, R9 | quote in `bands.md` |
| C17 | Coleman et al. 2017, Flow Turbul. Combust. 99, 553 | Politecnico di Milano repository |
| Ch23 | Cheng et al. 2023, J. Fluid Mech. 955, A4 | publisher PDF, project Drive |
| HJ06, HJ08 | Hoyas & Jimenez 2006, 2008, Phys. Fluids | quotes in `bands.md` |
| MP16, MP19 | Modesti & Pirozzoli 2016, 2019, Int. J. Heat Fluid Flow | authors' manuscripts on newton.dma.uniroma1.it |
| CKM95 | Coleman, Kim & Moser 1995 DNS | profile files on the NASA Turbulence Modeling Resource, `data/compressible_dns_ckm1995/`; paper not read |
| N33 | Nikuradse 1933, NACA TM 1292 | NTRS scan |
| X24 | Xiao et al. 2024, J. Fluid Mech. 996, A24 | authors' copy on newton.dma.uniroma1.it |
| Sp86 | Spalart 1986, NASA TM-88220 | quote in `bands.md` |

## Notes for the judge, by finding

### Stress balance: one rule for every flow with profiles
- [stress_route.md](stress_route.md) was fixed after the figures of an earlier definition had been seen; the window is
  the judge's (`b1d_target_amendment_gate2.md`). Script and log give every row, with the other windows.
- Channel, open channel, Couette and Couette-Poiseuille CPQS: all within 0.21%, nothing changes.
- **No route (no committed profile), so their limits are not confirmed:** annulus (12 rows), rotating channel (12),
  Cheng (2), rough pipe (5), rough channel (2), sink flow (6, and no exact stress law), Superpipe (6).

| Exceeds the present limit | Now | Implied | Other windows (not counted) |
|---|---|---|---|
| curved convex R 3 | 1.0% | +7.26% | +3.8 to +13.7% |
| curved concave R 3 | 1.0% | -1.17% | -3.9 to -0.3% |
| curved convex R 10 | 1.0% | +2.90% | +1.4 to +5.4% |
| curved concave R 10 | 1.0% | -1.02% | -3.0 to -0.5% |
| curved convex R 20 | 1.0% | +3.24% | +1.4 to +5.7% |
| curved convex R 40.5 | 1.0% | +2.67% | +0.9 to +5.0% |
| supersonic channel CH15A | 1.0% | +1.63% | +0.7 to +2.1% |
| supersonic channel CH3 | 2.34% | +3.81% | +3.0 to +4.3% |
| rotating pipe N 1 | 1.08% | -1.23% (first version -1.01%) | -2.6 to -1.0% |
| rotating pipe N 2 | 1.0% | -1.15% (first version -0.90%) | -2.6 to -0.9% |
| rotating pipe N 4 | 1.46% | -4.05% (first version -3.31%) | -9.3 to -3.2% |

- **Pipe law corrected** (ruling 2a): regular at the axis, tau = a r. The first version (a r + b / r) is shown beside.
  Compressible pipe P15A, B, C: +0.64, -0.01, +0.01% (first version +0.68, +0.02, +0.01%), inside 1%.
- Pipe simulation rows are not in this page's scope and were not computed.
- The curved and N 4 figures depend strongly on the window: the balance is not a sharp measure there.

### Same run and averaging time
- Channel, Couette, CPQS, supersonic: the centre comes from, or is reproduced by, the profile file used.
- Open channel: the profile's U_b+ matches the centre within 0.02%, except Re_tau 1996 (0.15%). At 994 the flow-property
  file disagrees with the profile, as SPEC section 12 already records.
- Rotating pipe: the profile's U_b+ matches the summary file's Re_b and Re_tau (to 0.001 in U_b+). Averaging times of
  the profile files are not stated separately.
- Curved channel: wall slopes of the profile files match the centres within 0.03%, and the bulk mean of U is 0.998 to
  1.000 of the set value. **No averaging time is printed for U or for the Reynolds stress**, so that they share it is
  not verified.

### Curved channel: closure at lower Re_b, and the second paper
- The largest difference between a profile's total stress and the line fixed by its two wall values, in % of the mean
  wall stress, is 1.3 to 1.5 at Re_b 5000, falling to 0.4 to 0.6 at 40000, then 4.3 (R 3), 0.8 (R 6), 2.3 (R 10),
  2.5 (R 20) and 2.2 (R 40.5) at 87000. The cause is not established (short averaging is one possibility, not checked).
- S25 (same group, earlier paper, same grid) prints Re_tau 1824 and 2177 at R 40.5; the rows' archive has 1813 and 2173.
  **Listed, not counted:** the same group is not independent. S25 A28-9 calls 2% "an amount higher than the uncertainty
  of time-averaged measurements" (no number, no level).

### Which weighting gave which figure (convex wall; rows R 3, 10, 20, 40.5)
| Order | Definition | R 3 | R 10 | R 20 | R 40.5 |
|---|---|---|---|---|---|
| 1st | r²τ fit, whole gap, one weight per cell (not the judge's rule) | +5.2 | +2.0 | +1.9 | +1.5 |
| 2nd | r²τ fit, whole gap, integral in y; quoted at commit 0187211e (not the judge's rule) | +6.5 | +2.4 | +2.4 | +1.9 |
| 3rd | **The fixed rule** (window 0.1 to 0.9, one weight per point), committed before computing it | **+7.3** | **+2.9** | **+3.2** | **+2.7** |
| with 3rd | same window, weights by point spacing; printed, not counted | +7.4 | +3.0 | +3.4 | +2.8 |

Commit 0187211e did **not** use the judge's window or law. Rotating pipe N 4: -5.7% there (y/R > 0.2), -3.3% with the first version of the rule, -4.05% with the corrected pipe law.

### Curved channel: possible causes of the imbalance, by data only
- **Friction definition or radius: ruled out as the cause.** The wall values used agree with the row centres within
  0.03%, and R 40.5, where the two radii differ by 2.5%, shows the same hump.
- **Scaling of the stress column: ruled out.** The best single factor (0.9995 to 1.014) still leaves 2.2 to 4.0%.
- **Shape:** at 87000 (not R 6) the excess is one broad hump, largest near y/H 0.35; at 40000 it is flat, 0.3 to 0.6%.
- **Averaging time or a slowly changing mean: fits that shape, not shown.** P26 gives no averaging time for the profiles
  (its T U_b/H of about 150 is for the wall-pressure spectra).
- **Missing roll or dispersive stress: not testable** from plane-averaged profiles. The same files close to 0.6% at
  40000, so a fixed omission in the processing is unlikely.

**What the sources' text adds.** S25 (same group, earlier runs) states averaging over T = 600 delta/u_b after a 600
transient (A28-6) and verifies convergence by this same total-stress comparison, shown as a figure with no number
(appendix C, A28-35). It splits off a coherent part due to streamwise vortices (A28, section 3.4), which depends on
domain length. P26 states only a "sufficiently long time interval"; its one duration, T U_b/H of about 150, is given for
the wall-pressure spectra (PDF text). If the profiles use that window it is a quarter of S25's, which would fit the hump;
the text does not say so. **The cause is not established.** It would take P26's averaging time for the profiles, or the
statistics from two halves of the run.

### Rough pipe: checked against the scan
- All table rows in the range log10(v* k/nu) > 1.83 of r/k 15 to 252 (tables 3 to 7) were read by eye from page images,
  once: `data/rough_wall/nikuradse_scan_quadratic.dat`. 12 of the 133 recognised rows are wrong (the list, old beside
  new, is in the log) and 18 printed rows were missing. No frozen file or target changes.
- **r/k 15: the four -4.3% points are misreadings** (printed .781, recognised .761); a fifth is +4.7% (.785 as .765).
  The farthest point is now -1.8%, inside 2%.
- **r/k 30.6 and 60: the outliers are printed as recognised** (-2.7% and -4.1%; rms 1.2% and 1.6%).
- Row `rk15.logRe6.006` carries log Re 6.006; the scan reads 6.008 with the same lambda. Not changed.
- **Proposed scatter measure (words only).** Take the source's points of the same r/k in its stated range, from the
  checked reading, and use twice the root-mean-square of their differences from the row's centre. It includes the row's
  own offset, settles to a value as points are added instead of growing, and follows section 5a's doubling of a standard
  deviation. Fix the range and a least number of points beforehand; below that number, leave the row unconfirmed.

### Supersonic channel: an independent source exists
- CKM95 files: case A has Re_b 6010 against 5958, case B 9696 against 9657, at the same Mach numbers. C_f from the
  wall slope and bulk integrals, moved to the row's Re_b with the slope of CH15A to CH15B: +3.1% (CH15A) and +2.8%
  (CH3). With the wall stress from the header's rounded u_tau instead: +3.3% and +3.7%. The CH3 stress balance gives
  +3.8%, the same sign.
- It is another group and code, but uses Pr 0.7 and mu ~ T^0.7 where MP16 uses Pr 0.72 and Sutherland's law. "Within
  2% of the row's parameter" holds for Re_b and M_b, not Pr. The judge must say whether it counts.
- The paper was not read; Mach numbers and case names are the files' and the hosting page's.

### Couette, Couette-Poiseuille, annulus, rotating channel, sink flow
- Independent data within 2% were looked for by web search (not exhaustive) and none was added. Couette: the cases of
  Avsarkisov et al. 2014 listed in LM18 table 1 (Re_tau 177, 244, 553) are 3% or more from the rows. Annulus: the Re_Dh
  8900 studies are at R_b of about 4450, 11% below.
- None of the archives used here gives a sampling error of the scored quantity, except X24 (summary); the LM18 stdev
  files cover fluctuations and budgets, and the mean velocity's is printed only as a figure.

## Papers and files wanted (all in `papers.md`)

| Wanted | Would settle | Why not obtained |
|---|---|---|
| Gerolymos & Vallet channel database, global-data files (Mendeley, doi 10.17632/wt8t5kxzbs.1) | possibly CH15A, B, C (part b); match of Re_b not yet known | file download refused (403) |
| Yao & Hussain 2020, Phys. Rev. Fluids 5, 084603, or its Texas Data Repository files | possibly CH15A, B, C; its Re_b not confirmed | repository refused (403); paper not searched further |
| Coleman, Kim & Moser 1995, J. Fluid Mech. 305, 159 | CH15A, CH3: Reynolds numbers and C_f as published | publisher |
| Morinishi, Tamano & Nakabayashi 2004, J. Fluid Mech. 502, 273 | CH15A (Re_b 6000, M 1.5) | publisher |
| Dixit, IISc thesis (etd.iisc.ac.in/handle/2005/1098) | possibly 4 to 6 sink rows: experiments over K 0.8e-6 to 4.5e-6 | server answered 502 twice |
| Jones & Launder 1972, J. Fluid Mech. 56, 337 | sink rows at K 1.5e-6, 2.5e-6: their stated accuracy | publisher |

No paper found would give the source's own uncertainty for the other floor rows: their primaries were read.
