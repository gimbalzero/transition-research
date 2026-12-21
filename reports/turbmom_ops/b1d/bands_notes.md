# B1D bands: reading notes (hand-written; the numbers are in bands_proposal.md and .json)

## Result of the rule
108 rows: band set by the source (a) 11, by a partial figure 2, by independent sources (b) 10, by the source against
itself (c) 4, by the present floor 81. Against `rows.json` as of SPEC draft 4, 12 rows get wider and 15 narrower.
c is read from `validation/turbmom_b1d_targets.log` (SPEC section 5): the largest difference over its "second" routes.
The rough-channel window lines there are labelled "reading only" (another definition) and are not counted; counting
them would not change a band under the primary reading. Most sources state nothing for the
scored quantity, and few rows have another group's run within 2% of their parameter.

## Open readings (none chosen silently; every alternative band is in the tables)
| Rows | Primary reading used | Other readings |
|---|---|---|
| pipe U_b+ (6) | Pirozzoli 2024 states no uncertainty of U_b+ or C_f; its "well below 1%" is a box and grid sensitivity of one-point statistics: recorded, not w_i | (i) w_i = 1% (bands 1%, loosens 6 rows); (ii) transfer the 2021 paper's 0.3% on C_f (same code, other runs) |
| channel Re_tau 2004 | the 1% split-half difference of "one-point statistics" is not a statement on U_b | partial 1% x 2 = 2% |
| open channel (6) | "at most 0.3%" (no level) is doubled | taken as 95% |
| Superpipe (6) | +-1.1% (no level) is doubled: 2.2% | taken as 95%: 1.1%, below the old floor of 2% |
| Couette Re 1033, 1975 | standard error 0.1% is the uncertainty of the mean | standard deviation 0.4% of the data: C_f 1.6% |
| rough channel dU+ (2) | "+-5% accuracy" in minimal channels (no level) is doubled: 0.80, 0.89 | 5% as stated (0.40, 0.44); the 99% realisation interval 0.31; sampling only |
| CPQS Re_tau (C3000a, C6000a/b) | codes A, B, C of the paper impose the same pressure gradient, which fixes Re_tau by the force balance: not independent evidence; floor | count them: bands of 0 to 0.08% |
| annulus alpha 0.5 | Wang case 2 (R_b 4900) is 2.2% from the row's R_b 5010: excluded | at the nominal R_b 5000 it is 2.0% and would count |
| all of part b | "half the range" includes the row's own value | independent values only: with one of them the range is zero |

## Choices made in applying part b
- The parameter is the row's input: Re_tau for channel, Re_b for pipe and open channel, Re_c for Couette, R_b and
  alpha for the annulus. "Within 2%" is applied to it.
- The trend used for the correction is the slope between the two rows of the same flow that bracket the row (for the
  annulus, Wang's own two Reynolds numbers at eta 0.1). Every correction is printed.
- Integer Re_tau in Yao's open-channel table (0.27% at 182) and in Wang's table (0.6% in C_f) limit those values.

## Findings from the papers that the parent should see
1. **Modesti & Pirozzoli 2016 use Pr = 0.72** (section 2 of the authors' preprint). SPEC section 4 assumes 0.71 for
   the supersonic channel. The pipe paper's 0.71 is correct.
2. **C_f in the channel file headers is not defined in that paper** (it gives no C_f formula or table). No standard
   definition reproduces the header: 2 tau_w/(rho_b u_b^2) from the profile is 1.28 times the header at Mach 1.5 and
   0.71 times at Mach 3. The centre from the profile stands.
3. **Open channel Re_tau 994:** table 1 of Pirozzoli 2023 gives Re_b = 20000, which agrees with the profile; the
   flowprop file's 20139 does not. (The table's caption writes Re_b = 2 h u_b/nu; the numbers are h u_b/nu.)
4. **couette.Cf.Re509:** the centre is Lee & Moser's value at Re_c = 9992, not reduced to the row's input
   Re_c = 10133. Reduced with the flow's trend it is 0.005013 (0.28% lower). rows.json was not edited.
5. **Rotating pipe:** the source's own checks at Re_b 44000, N = 4 move lambda by about 3% (30R pipe or doubled radial
   grid, same table as the standard uncertainties). The scored rows are at Re_b 133000, where no such check is given.
   Not used as a band.

## Papers
Read or text-searched for this proposal (open copies; PDFs stay in the gitignored data/sources/): the sources of the
quote table in bands_proposal.md. "Text searched" there means the statement of absence rests on a text search plus the
numerics section, not on a full reading.

Not obtained (primary): Kuroda et al. 1993; Corenflos 1993 (ERCOFTAC answered 503, so its pages were not read either);
Cheng et al. 2023; Porpora et al. 2026; Sumitani & Kasagi 1995. These cover 25 rows.

Not obtained or not sought (possible independent sources, so b may be incomplete): Lee & Moser 2015 profiles at Re_tau
180, 550, 2000 (the server's TLS certificate does not verify); Wu & Moin 2008 (pipe 1142) and Ahn et al. 2015 (pipe
3008), which would add b to two pipe rows; Furuichi et al. 2015 (Superpipe rows); McKeon et al. 2004, JFM 511;
Coleman, Kim & Moser 1995 (supersonic channel: the CTR brief on NTRS matches CH15A and CH3 in Re and Mach number but
gives no C_f, and uses Pr 0.7 and a power-law viscosity); supersonic pipe (Ghosh et al. 2010); annulus DNS of other
groups at other alpha; rotating and curved flows; sink-flow experiments (Jones & Launder 1972).
