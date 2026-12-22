# B1D: what the sources say about the rows whose limit is the floor

Evidence for a later judged amendment. **No frozen file, limit, centre or row is changed.** Data and papers only: no
model was run or looked at.

**Scope.** 78 wall-bounded rows are set by the floor in `bands.json`. Left out: Couette-Poiseuille KKH (3) and Corenflos
(5), pipe simulations (4; the Superpipe rows are not on the floor), and injection-suction (2, not opened; their centres
and limits are printed in `bands.md` and `validation/turbmom_b1d_targets.log`, both read for this page). 64 rows remain.

**Outcomes** (column "outcome"): **stated**: the source gives an uncertainty of the row's quantity. **none stated**:
read and searched, nothing for this quantity. **not obtainable**: the primary could not be read. "Read" means the
numerics, results and appendix passages found by a text search for uncertainty, error, sampling, convergence,
resolution and domain, not a full reading.

**"§5 would give"** is the limit under SPEC section 5 as written if the evidence in the row is admitted. Routes through
the source's own data are in `validation/turbmom_b1d_source_routes.py` (log beside it).

## Table

| Row | Present | What the source says (page) | Outcome | §5 would give |
|---|---|---|---|---|
| annulus_axial.Cf_i.alpha0.0244 | 1% | O25 (A29-6 table 1, A29-8): no uncertainty; no profiles or pressure gradient published, so no second route | none stated | 1% |
| annulus_axial.Cf_i.alpha0.0476 | 1% | O25 (A29-6 table 1, A29-8): no uncertainty; no profiles or pressure gradient published, so no second route | none stated | 1% |
| annulus_axial.Cf_i.alpha0.111 | 1% | O25 (A29-6 table 1, A29-8): no uncertainty; no profiles or pressure gradient published, so no second route | none stated | 1% |
| annulus_axial.Cf_i.alpha0.2 | 1% | O25 (A29-6 table 1, A29-8): no uncertainty; no profiles or pressure gradient published, so no second route | none stated | 1% |
| annulus_axial.Cf_i.alpha0.5 | 1% | O25 (A29-6 table 1, A29-8): no uncertainty; no profiles or pressure gradient published, so no second route; only other DNS near (Wang 2026, R_b 4900) is 2.2% away, outside the 2% | none stated | 1% |
| annulus_axial.Cf_o.alpha0.0244 | 1% | O25 (A29-6 table 1, A29-8): no uncertainty; no profiles or pressure gradient published, so no second route | none stated | 1% |
| annulus_axial.Cf_o.alpha0.0476 | 1% | O25 (A29-6 table 1, A29-8): no uncertainty; no profiles or pressure gradient published, so no second route | none stated | 1% |
| annulus_axial.Cf_o.alpha0.111 | 1% | O25 (A29-6 table 1, A29-8): no uncertainty; no profiles or pressure gradient published, so no second route | none stated | 1% |
| annulus_axial.Cf_o.alpha0.2 | 1% | O25 (A29-6 table 1, A29-8): no uncertainty; no profiles or pressure gradient published, so no second route | none stated | 1% |
| annulus_axial.Cf_o.alpha0.5 | 1% | O25 (A29-6 table 1, A29-8): no uncertainty; no profiles or pressure gradient published, so no second route; only other DNS near (Wang 2026, R_b 4900) is 2.2% away, outside the 2% | none stated | 1% |
| rotating_channel.Retau_unstable.Reb31600.Ro0.45 | 0.5% | B17 (pp. 6, 12; table I p. 7): no uncertainty; table values agree with their mean within 0.31% | none stated | 0.5% |
| rotating_channel.Retau_unstable.Reb31600.Ro0.9 | 0.5% | B17 (pp. 6, 12; table I p. 7): no uncertainty; table values agree with their mean within 0.31% | none stated | 0.5% |
| rotating_channel.Retau_unstable.Reb31600.Ro1.2 | 0.5% | B17 (pp. 6, 12; table I p. 7): no uncertainty; table values agree with their mean within 0.31% | none stated | 0.5% |
| rotating_channel.Retau_unstable.Reb30000.Ro1.5 | 0.5% | B17 (pp. 6, 12; table I p. 7): no uncertainty; table values agree with their mean within 0.31% | none stated | 0.5% |
| rotating_channel.Retau_unstable.Reb30000.Ro2.1 | 0.5% | B17 (pp. 6, 12; table I p. 7): no uncertainty; table values agree with their mean within 0.31% | none stated | 0.5% |
| rotating_channel.Retau_unstable.Reb30000.Ro2.7 | 0.5% | B17 (pp. 6, 12; table I p. 7): no uncertainty; table values agree with their mean within 0.31% | none stated | 0.5% |
| rotating_channel.Retau_stable.Reb31600.Ro0.45 | 0.5% | B17 (pp. 6, 12; table I p. 7): no uncertainty; table values agree with their mean within 0.31% | none stated | 0.5% |
| rotating_channel.Retau_stable.Reb31600.Ro0.9 | 0.5% | B17 (pp. 6, 12; table I p. 7): no uncertainty; table values agree with their mean within 0.31% | none stated | 0.5% |
| rotating_channel.Retau_stable.Reb31600.Ro1.2 | 0.5% | B17 (pp. 6, 12; table I p. 7): no uncertainty; table values agree with their mean within 0.31% | none stated | 0.5% |
| rotating_channel.Retau_stable.Reb30000.Ro1.5 | 0.5% | B17 (pp. 6, 12; table I p. 7): no uncertainty; table values agree with their mean within 0.31% | none stated | 0.5% |
| rotating_channel.Retau_stable.Reb30000.Ro2.1 | 0.5% | B17 (pp. 6, 12; table I p. 7): no uncertainty; table values agree with their mean within 0.31% | none stated | 0.5% |
| rotating_channel.Retau_stable.Reb30000.Ro2.7 | 0.5% | B17 (pp. 6, 12; table I p. 7): no uncertainty; table values agree with their mean within 0.31% | none stated | 0.5% |
| curved_channel.Cf_convex.R10.Re87000 | 1% | P26: nothing on friction (domain test, wall-pressure rms only, PDF p. 16). Own total stress implies C_f +2.4% | none stated | 2.4% (c; 2.0%) |
| curved_channel.Cf_convex.R20.Re87000 | 1% | P26: nothing on friction (domain test, wall-pressure rms only, PDF p. 16). Own total stress implies C_f +2.4% | none stated | 2.4% (c; 1.9%) |
| curved_channel.Cf_convex.R3.Re87000 | 1% | P26: nothing on friction (domain test, wall-pressure rms only, PDF p. 16). Own total stress implies C_f +6.5% | none stated | 6.5% (c; 5.2% with cell weights) |
| curved_channel.Cf_convex.R40.5.Re87000 | 1% | P26: nothing on friction (domain test, wall-pressure rms only, PDF p. 16). Own total stress implies C_f +1.9%; O-group paper S25 (A28-7 table 1) gives C_f +1.18% | none stated | 1.9% (c; 1.5%) |
| curved_channel.Cf_convex.R6.Re87000 | 1% | P26: nothing on friction (domain test, wall-pressure rms only, PDF p. 16). Own total stress implies C_f +0.8% | none stated | 1% |
| curved_channel.Cf_concave.R10.Re87000 | 1% | P26: nothing on friction (domain test, wall-pressure rms only, PDF p. 16). Own total stress implies C_f -0.9% | none stated | 1% |
| curved_channel.Cf_concave.R20.Re87000 | 1% | P26: nothing on friction (domain test, wall-pressure rms only, PDF p. 16). Own total stress implies C_f -0.5% | none stated | 1% |
| curved_channel.Cf_concave.R3.Re87000 | 1% | P26: nothing on friction (domain test, wall-pressure rms only, PDF p. 16). Own total stress implies C_f -1.0% | none stated | 1% |
| curved_channel.Cf_concave.R40.5.Re87000 | 1% | P26: nothing on friction (domain test, wall-pressure rms only, PDF p. 16). Own total stress implies C_f -0.3%; O-group paper S25 (A28-7 table 1) gives C_f +0.32% | none stated | 1% |
| curved_channel.Cf_concave.R6.Re87000 | 1% | P26: nothing on friction (domain test, wall-pressure rms only, PDF p. 16). Own total stress implies C_f -0.3% | none stated | 1% |

## Sources

| Key | Source | Read from |
|---|---|---|
| B17 | Brethouwer 2017, J. Fluid Mech. 828, 424 | arXiv:1612.00254 (PDF page numbers) |
| O25 | Orlandi, Soldati & Pirozzoli 2025, J. Fluid Mech. 1009, A29 | publisher PDF in the project's Drive |
| S25 | Soldati, Orlandi & Pirozzoli 2025, J. Fluid Mech. 1007, A28 | publisher PDF in the project's Drive |
| P26 | Porpora et al. 2026, AIAA J., doi 10.2514/1.J067160 | publisher PDF in the project's Drive; archive README |

## Findings, by flow

### Rotating channel (12 rows, floor stays)
- B17 p. 6: "The runs are sufficiently long to reach a statistically stationary state in all DNSs." Domain choice "has
  little effect on results presented here". No number. p. 12: burst periods are excluded at Ro >= 1.2.
- No archive statistics files are committed and none were found. No independent DNS within 2% of Re_b 30000 or 31600
  was found (web search, not exhaustive).

### Annulus (10 rows, floor stays)
- O25 A29-8: agreement with the analytic total stress indicates "well-converged statistics" (azimuthal flow, figure 3).
  No number for C_f.
- No independent DNS within 2% of both R_b and alpha was found (web search, not exhaustive). Chung et al. 2002 and the
  other Re_Dh 8900 studies are at R_b of about 4450, 11% below.

### Curved channel (10 rows; 4 would widen under part c)
- **The rows' own profiles do not close their momentum balance at Re_b 87000 as well as at lower Re_b.** The largest
  difference between the profile's total stress and the line fixed by its two wall values is, in % of the mean wall
  stress, 1.3 to 1.5 at Re_b 5000, falling to 0.4 to 0.6 at 40000, then 4.3 (R 3), 0.8 (R 6), 2.3 (R 10), 2.5 (R 20)
  and 2.2 (R 40.5) at 87000. The cause is not established (short averaging is one possibility, not checked).
- The stresses implied by a fit of that balance move C_f on the convex wall by up to +6.5% (R 3). The figure depends on
  the weighting of the fit (cell weights: +5.2%), which an amendment would have to fix. Part c already sets
  `compressible_channel.Cf.CH3` from a total-stress route.
- S25 (same group, earlier paper, same grid at R 40.5, Re_b 87000) prints Re_tau 1824 and 2177; the archive behind the
  rows has 1813 and 2173. In C_f that is +1.18% (convex), above the 1% floor. Same group, so not part b; whether it is
  "the source's own numbers" for part c is for the judge.
- S25 A28-9 calls 2% "an amount higher than the uncertainty of time-averaged measurements" (no number, no level).
- S25 appendix A tests the domain at Re_b 5000 only: profiles "nearly collapse". Appendix C verifies convergence by the
  total stress, without a number.
- Brethouwer 2022 has Re_b 40000, not within 2% of 87000.
