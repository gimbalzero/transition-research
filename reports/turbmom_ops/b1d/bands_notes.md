# B1D bands: reading notes (hand-written; the numbers are in bands.md and .json)

## Result of the rule
108 rows: band set by the source (a) 6, by a partial figure 2, by independent sources (b) 16, by the source against
itself (c) 4, by the present floor 80. 18 rows have an independent source. (Since 2026-12-22: b 18, floor 78, 22 rows.)
c is the row's own w_c, unrounded, computed in `tools/b1d_rows.py` for the four rows where it can set the band. For every
other row `validation/turbmom_b1d_targets.py` checks that no second route differs by more than the band.
The rough-channel window lines there are labelled "reading only" (another definition) and are not counted.

**b is the largest |corrected independent value - centre|** (`../judge/b1d_spec_draft4_gate.md`, ruling 1). The half
range, the rule's first wording, is printed beside it and not used. The judge upheld every primary reading below.

## Open readings (none chosen silently; every alternative band is in the tables)
| Rows | Primary reading used | Other readings |
|---|---|---|
| pipe U_b+ (6) | Pirozzoli 2024 states no uncertainty of U_b+ or C_f; its "well below 1%" is a box and grid sensitivity of one-point statistics: recorded, not w_i | (i) w_i = 1% (bands 1%, loosens 6 rows); (ii) transfer the 2021 paper's 0.3% on C_f (same code, other runs) |
| channel Re_tau 2004 | the 1% split-half difference of "one-point statistics" is not a statement on U_b | partial 1% x 2 = 2% |
| open channel (6) | "at most 0.3%" (no level) is doubled | taken as 95% |
| Superpipe (6) | +-1.1% (no level) is doubled: 2.2%. The row's own paper agrees (McKeon et al. 2004, J. Fluid Mech. 501, p. 142: "The experimental errors for U and U+ were estimated to be about +-0.3% and +-0.57%, respectively", no level) | taken as 95%: 1.1%, below the old floor of 2% |
| Couette Re 1033, 1975 | standard error 0.1% is the uncertainty of the mean | standard deviation 0.4% of the data: C_f 1.6% |
| rough channel dU+ (2) | "+-5% accuracy" in minimal channels (no level) is doubled: 0.80, 0.89 | 5% as stated (0.40, 0.44); the 99% realisation interval 0.31; sampling only |
| CPQS Re_tau (C3000a, C6000a/b) | codes A, B, C of the paper impose the same pressure gradient, which fixes Re_tau by the force balance: not independent evidence; floor | count them: bands of 0 to 0.08% |
| annulus alpha 0.5 | Wang case 2 (R_b 4900) is 2.2% from the row's R_b 5010: excluded | at the nominal R_b 5000 it is 2.0% and would count |

## Choices made in applying part b
- The parameter is the row's input: Re_tau for channel, Re_b for pipe and open channel, Re_c for Couette, R_b and
  alpha for the annulus. "Within 2%" is applied to it.
- The trend used for the correction is the slope between the two rows of the same flow that bracket the row (for the
  annulus, Wang's own two Reynolds numbers at eta 0.1). Every correction is printed.
- Integer Re_tau in Yao's open-channel table (0.27% at 182) and in Wang's table (0.6% in C_f) limit those values.

## Findings from the papers that the parent should see
1. **Modesti & Pirozzoli 2016 use Pr = 0.72** (section 2 of the authors' preprint), not the 0.71 assumed before.
   Corrected on main by the parent (2668aff).
2. **C_f in the channel file headers is not defined in that paper** (it gives no C_f formula or table). No standard
   definition reproduces the header: 2 tau_w/(rho_b u_b^2) from the profile is 1.28 times the header at Mach 1.5 and
   0.71 times at Mach 3. The centre from the profile stands.
3. **Open channel Re_tau 994:** table 1 of Pirozzoli 2023 gives Re_b = 20000, which agrees with the profile; the
   flowprop file's 20139 does not. (The table's caption writes Re_b = 2 h u_b/nu; the numbers are h u_b/nu.)
4. **couette.Cf.Re509:** the centre was not reduced to the row's input Re_c. Corrected on main by the parent (2668aff);
   the bands here are built on the corrected centre.
5. **Rotating pipe:** the source's own checks at Re_b 44000, N = 4 move lambda by about 3% (30R pipe or doubled radial
   grid, same table as the standard uncertainties). The scored rows are at Re_b 133000, where no such check is given.
   Not used as a band.

## Papers
Read or text-searched for this proposal (open copies; PDFs stay in the gitignored data/sources/): the sources of the
quote table in bands.md. "Text searched" there means the statement of absence rests on a text search plus the
numerics section, not on a full reading.

Not obtained (primary): Kuroda et al. 1993; Corenflos 1993 (both ERCOFTAC case pages are now read and state no
uncertainty). These cover 11 rows. Cheng et al. 2023, Porpora et al. 2026 and Sumitani & Kasagi 1995 (14 rows) were
supplied by the owner on 2026-12-22, after the freeze; next section.

## Three papers read after the freeze (2026-12-22)
No centre or band is changed. None of the three states an uncertainty for the scored friction, so part a stays empty and
the floors stand. `rows.json` and `bands.md` still say "not obtained" for them, because they are frozen.

| Paper | Rows | Centres against the paper | What it says about accuracy |
|---|---|---|---|
| Porpora et al. 2026, table 1 | 10 curved channel | C_f from its Re_tau,i and Re_tau,o agrees within 0.08%; its rounding is 0.04 to 0.07% | domain-size test at Re_b 20000, R 6: wall-pressure rms within 1%. Nothing on friction |
| Sumitani & Kasagi 1995, p. 1221 | 2 injection | prints C_f 6.29e-3 and 1.27e-2; the rows are 6.292e-3 and 1.2693e-2 | no grid test ("extremely heavy computational load") |
| Cheng et al. 2023, table 1 | 2 Couette-Poiseuille | 304 and 433, as in the rows; rounding 0.16% and 0.12% | zero friction held to Re_tau,b/Re_tau,t of order 1e-3; averages over about 20 h/u_tau for DNS |

**Open point on Cheng, 0.5% floor.** Two of its table's cases are laminar and have an exact answer,
Re_tau,t = sqrt(2 Re_c). At Re 300 the table is 0.2% high, which is its rounding. At Re 100 it is 0.9% high (13.9 against
13.774; rounding 0.4%). That is another mesh and another flow state, so it implies no value for the scored rows and part c
does not apply as written. The paper also gives two domain lengths (18 pi h in table 1, 20 pi h in section 2.3).

## Spalart & Allmaras 1992 (AIAA 92-0439), read 2026-12-22
**What S-A was fitted to** (pp. 3 to 7, 15): peak shear stress of a 2-D mixing layer (0.01) and a wake (0.06, from
Townsend 1976); the log law; flat-plate C_f 0.00262 at Re_theta 1e4. No axisymmetric flow ("we did not attempt to match any").
So no wall-bounded row's data set is named as a calibration flow. The paper also shows the model's own sink-flow result at
K = 1.5e-6 (p. 14): C_f 0.00535, H 1.35, Re_theta 760. Clause (b) of `constants/calibration/sa.json` counts data shown in
the defining paper, so the two sink rows at that K would be "cal" under it. The labels in the frozen row files still say
"source not read"; new labels wait for the one common standard (SPEC section 13).

## Sink-flow bands: Jones & Launder 1972 added (2026-12-22, after the freeze; owner's approval)
`bands.md` had no part b for the six sink rows. That was a mistake: Spalart's report (NASA TM-88220, figures 1 and 2) plots
Jones & Launder's (1972) measurements at exactly K = 1.5e-6 and 2.5e-6, and its text says the disagreement at 2.5e-6 "is
difficult to explain". Another group, another facility, the same parameter: SPEC section 5, part b. The data directory's
README already gave the difference.

| Row | Band before | Jones & Launder against the DNS | Band now |
|---|---|---|---|
| Re_theta, K 1.5e-6 | 3% (floor) | -1.5% | 3% (floor) |
| Re_theta, K 2.5e-6 | 3% (floor) | -17.9% | 17.9% (b) |
| H, K 1.5e-6 | 1% (floor) | +0.7% | 1% (floor) |
| H, K 2.5e-6 | 1% (floor) | +1.3% | 1.3% (b) |
| both, K 2.75e-6 | 3%, 1% (floor) | no measurement within 2% of this K | unchanged |

- Read at 600 dpi by `data/sink_flow_spalart1986/digitize_jones_launder.py`, cross against dot in the same figure.
- **A choice, for the judge:** read literally, part b switches the floor off, and the K 1.5e-6 bands would fall to 1.5% and
  0.7%. The floor is kept there, because the experiment is known only from a small printed figure where its symbol overlaps
  the other. The owner approved widening, not narrowing.
- Spalart & Allmaras quote a wider measured range at K = 1.5e-6 without naming a source: Re_theta 700 to 800, H 1.35 to
  1.42. A quoted range with no source is not a reference under part b.
- **Declared:** this was found while reading a paper that prints S-A's result at K = 1.5e-6 (760 and 1.35), which is outside
  both bands there, before and after. No reference model has been scored on these rows.
- **Declared, and missed at first (the judge's finding 1):** the change favours our own rules. In Result 86, Re_theta at K
  2.5e-6 was 369 (principle, -11.1%) and 359 (option set, -13.5%). Both fail at 3% and pass at 17.9%. H there (+10%, +12%)
  and the rows at the other two K fail before and after.
- Judge: FROZEN WITH LIMITS (`../judge/b1d_sink_bands_gate.md`). Its own readings of the four differences are -1.4%, -18.0%,
  +0.69% and +1.33%. The clause that keeps the floor is upheld. Jones & Launder's own paper has not been read.

## Four sink-flow centres were 1 to 2% high (found and corrected 2026-12-22; owner's approval)
The centres that are our own readings of the two figures were read again with references inside the plot: for Re_theta the two
dots whose values are in the text, for H the laminar line 2.07 at the same x. The first reproduces 690 and 415 within 0.1%.
Against the axis ticks alone H comes out about 0.004 higher than against the line.

| Centre | Frozen | Re-read | Frozen is high by | Band |
|---|---|---|---|---|
| Re_theta, K 2.75e-6 | 393 | 385.4 | 2.0% | 3% |
| H, K 1.5e-6 | 1.435 | 1.418 | 1.2% | 1% |
| H, K 2.5e-6 | 1.544 | 1.529 | 1.0% | 1.3% |
| H, K 2.75e-6 | 1.553 | 1.538 | 1.0% | 1% |

The data README had warned of about 2% in Re_theta (its reading gave 700 and 422 for 690 and 415) and 0.01 in H. An H error as
large as the band can decide a row. 
**The judge's reading (2026-12-22) agrees**, and the paper has other routes to H:

| Centre | Frozen | Judge's reading of the dot | Figure 4 edge velocity with Re_theta | Figure 3 profile integrated |
|---|---|---|---|---|
| Re_theta, K 2.75e-6 | 393 | 385 ± 4 | - | - |
| H, K 1.5e-6 | 1.435 | 1.419 ± 0.005 | 1.413 ± 0.008 | about 1.425 ± 0.01 |
| H, K 2.5e-6 | 1.544 | 1.530 ± 0.005 | 1.517 ± 0.008 | about 1.520 ± 0.01 |
| H, K 2.75e-6 | 1.553 | 1.540 ± 0.005 | - | - |

The text's beta = -0.58 at K 1.5e-6 gives H 1.381, anywhere from 1.353 to 1.410 once its rounding is allowed for. Part c would
be 2.7% from the printed digits and 0.7% allowing for the rounding; SPEC did not say which.

**Decision (owner, 2026-12-22):** the judge's readings are the centres, 385, 1.419, 1.530 and 1.540, and the rounding of beta is
allowed for, so the 1% floor stands at K 1.5e-6. They are in `data/sink_flow_spalart1986/targets_b1d.csv`; `targets.csv` keeps the
values Result 86 was run against. Known results on these rows fail before and after: S-A's published H of 1.35 at K 1.5e-6
(-5.9%, now -4.9%) and Result 86.

| Result 86 (principle / option set) | Old error | New error |
|---|---|---|
| H, K 1.5e-6 | +10.1 / +10.8% | +11.3 / +12.1% |
| H, K 2.5e-6 | +9.9 / +11.7% | +10.9 / +12.7% |
| H, K 2.75e-6 | +10.6 / +13.4% | +11.5 / +14.4% |
| Re_theta, K 2.75e-6 | -14.2 / -17.0% | -12.5 / -15.3% |

**Second judge (`../judge/b1d_sink_centres_gate.md`): FROZEN WITH LIMITS, the six sink rows may be scored.** Its blind reading: 385 ± 4,
1.420, 1.531 and 1.540 (± 0.005). Figure 3 gives H 1.425 and 1.537, figure 4 1.408 and 1.514. It also found that the rounding
sentence first written into SPEC section 5 would have changed three Couette-Poiseuille KKH bands (0.9%, 8.4%, 15.4%). The
sentence is now limited to the one sink-flow row the owner approved; the KKH bands stand.

## Independent sources looked for in the second pass

| Rows | Source | Outcome |
|---|---|---|
| channel | Lee & Moser 2015, Re_tau 180, 550, 2000 (authors' Houston page) | used at 547 and 2004; 182 is 2.3% from 186 |
| pipe 1132 | Wu & Moin 2008 | abstract read (Re_D 44000, R+ 1142); used |
| pipe 3027 | Ahn et al. 2015 | not obtained: core.ac.uk and the APS abstract answered 403. A web-search summary gives Re_D 133000, Re_tau 3008; shown only as an alternative (b 0.32%) |
| Superpipe | Furuichi et al. 2015 (conference paper; their fit) | used at 5 rows; sets the band at 18f and 21f (2.75%). 4af is below the fit's stated range |
| supersonic channel | Coleman, Kim & Moser 1995; Huang, Coleman & Bradshaw 1995 | not obtained (paywalled; the Southampton repository answered 403). The CTR brief gives no C_f |
| supersonic pipe | Ghosh 2008-2010 (TUM thesis read in part) | one M 1.5 case at Re_tau 245; no row within 2% (P15A is 229) |
| rotating channel | searched | only Brethouwer's group found at these Re_b and Ro |
| rotating pipe | searched | no other source found at Re_b 133000 |
| curved channel | Brethouwer 2022 (read in part) | Re_b = 40000 on the gap, rows are 87000: does not count. Soldati et al. 2025 is the row source's group |
| annulus | searched | Chung et al. 2002 and other DNS found by search are at other Re (not read); none added |
| sink flow | Jones & Launder 1972; Jones et al. 2001 | not obtained (paywalled; the Melbourne proceedings URL returned a block page) |

"Searched" means web searches, not an exhaustive literature review. Also not obtained: McKeon et al. 2004, JFM 511.
