- **Rows here:** the 13 roughness rows only. The tables below count every other row as "not run", so **their totals are not this version's score.**
- **Score:** 30 + 2 = 32 of 115, final check not run: 19 + 2 = 21 of 63 calibration rows, and 11 of 52 outside them. The 11 are the same passes as version 1's 11 of 65; the 65 became 52 only because the 13 roughness rows are calibration rows of this
  version. The smooth and free-shear rows are version 1's own function on the same inputs, so they were not solved again.
- **Beside it, S-A, k-ω and SST:** 14, 9 and 11 on the same 52 rows; 6, 3 and 3 on the 13 roughness rows (numbers from the gate report).
- **What it may be called:** 2 of 13 roughness rows pass, all calibration rows. Not a prediction, not evidence for or against the wall form alone, no failure of the outer flow, no progress outside the calibration list.
- **A pipe miss:** the combination of B_s = 8.5, the supplied k_s and plane, κ and the unchanged outer flow fails on these pipes; which part is not identified.
- **R/k_s 126:** the row is a declared exception to the selection rule. If its verdict would flip with a centre 0.46% lower, it is reported as undecided and is in no count of passes.
- **R/k_s 30.6 and 60:** limits not confirmed, because the source's own points scatter.
- **Never a full pass:** the form needs the row class `rough_wall`, a validity window. The six transitional rows have no form.
- **Counts:** the second version of our rule to be scored; M = 666 screens at the freeze.
- **Prediction made before the run:** 2 of 7, both channel rows, no pipe ([freeze page](../v1r_freeze.md), section 4). An error outside its stated range is a miss of the prediction, whatever the row's verdict. The pipe part was not blind.

> Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
> 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
> confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
> 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.

First edition of the limits: 27 + 2 = 29 of 117 (the seven rows have the same centres and limits in both editions).

# B1D: principle-c1r, roughness rows

- principle-c1r: version 1 (principle-c1, unchanged) plus the fully rough wall of D90 revision 2, one imported constant, B_s = 8.5.
- **All 13 roughness rows are calibration rows** (SPEC section 9). A pass here is a calibration result: it is no prediction and no evidence for the form.
- The form needs the row class rough_wall: a validity window, so this version is never a full pass. The six transitional rows have no form and read "cannot run", a fail.
- Every other row is version 1's own function on the same input and keeps version 1's published result; it is not in this table.
- Checks of SPEC section 8 and the second code: `validation/turbmom_b1d_v1r_check.log`; largest difference 3.2e-07.

## rough_pipe.lambda.rk15.logRe6.006: turbulent
- Newton correction {'main': 1.7644207548252651e-12}, shift in step-2 limits {'main': 1.7644376034880869e-09}
- finer grids (main), start 1: 200: 0.05502578, 400: 0.05502554, 800: 0.05502549, 1600: 0.05502547, 3200: 0.05502547
- finer grids (main), start 2: 200: 0.05502578, 400: 0.05502554, 800: 0.05502549, 1600: 0.05502547, 3200: 0.05502547

## rough_pipe.lambda.rk30.6.logRe6.000: turbulent
- Newton correction {'main': 6.213151857527043e-15}, shift in step-2 limits {'main': 6.139621518434875e-12}
- finer grids (main), start 1: 200: 0.04181676, 400: 0.04181641, 800: 0.04181632, 1600: 0.0418163, 3200: 0.04181629
- finer grids (main), start 2: 200: 0.04181676, 400: 0.04181641, 800: 0.04181632, 1600: 0.0418163, 3200: 0.04181629

## rough_pipe.lambda.rk60.logRe5.962: turbulent
- Newton correction {'main': 1.7714734038851813e-15}, shift in step-2 limits {'main': 1.6689110426895373e-12}
- finer grids (main), start 1: 200: 0.0332619, 400: 0.03326143, 800: 0.03326131, 1600: 0.03326128, 3200: 0.03326127
- finer grids (main), start 2: 200: 0.0332619, 400: 0.03326143, 800: 0.03326131, 1600: 0.03326128, 3200: 0.03326127

## rough_pipe.lambda.rk126.logRe5.970: turbulent
- Newton correction {'main': 9.78408376810478e-15}, shift in step-2 limits {'main': 9.799252773494103e-12}
- finer grids (main), start 1: 200: 0.02655453, 400: 0.02655407, 800: 0.02655395, 1600: 0.02655392, 3200: 0.02655391
- finer grids (main), start 2: 200: 0.02655453, 400: 0.02655407, 800: 0.02655395, 1600: 0.02655392, 3200: 0.02655391

## rough_pipe.lambda.rk252.logRe5.991: turbulent
- Newton correction {'main': 8.97409501535246e-13}, shift in step-2 limits {'main': 8.97335773650566e-10}
- finer grids (main), start 1: 200: 0.02196552, 400: 0.02196508, 800: 0.02196498, 1600: 0.02196495, 3200: 0.02196494
- finer grids (main), start 2: 200: 0.02196552, 400: 0.02196508, 800: 0.02196498, 1600: 0.02196495, 3200: 0.02196494

## rough_channel.dU.Retau750.kplus75: turbulent
- Newton correction {'rough': 2.412046251745935e-16, 'smooth': 2.2203962994097602e-16}, shift in step-2 limits {'rough': 0.0, 'smooth': 4.448643969480229e-13}
- finer grids (dU), start 1: 200: 7.421895, 400: 7.422535, 800: 7.422695, 1600: 7.422735, 3200: 7.422745
- finer grids (dU), start 2: 200: 7.421895, 400: 7.422535, 800: 7.422695, 1600: 7.422735, 3200: 7.422745
- finer grids (rough), start 1: 200: 10.79895, 400: 10.79906, 800: 10.79909, 1600: 10.7991, 3200: 10.7991
- finer grids (rough), start 2: 200: 10.79895, 400: 10.79906, 800: 10.79909, 1600: 10.7991, 3200: 10.7991
- finer grids (smooth), start 1: 200: 18.22085, 400: 18.2216, 800: 18.22178, 1600: 18.22183, 3200: 18.22184
- finer grids (smooth), start 2: 200: 18.22085, 400: 18.2216, 800: 18.22178, 1600: 18.22183, 3200: 18.22184

## rough_channel.dU.Retau1000.kplus100: turbulent
- Newton correction {'rough': 3.618041047559262e-16, 'smooth': 3.106287642357638e-16}, shift in step-2 limits {'rough': 5.990841215429213e-13, 'smooth': 3.9938941436194755e-13}
- finer grids (dU), start 1: 200: 8.144519, 400: 8.145172, 800: 8.145336, 1600: 8.145377, 3200: 8.145387
- finer grids (dU), start 2: 200: 8.144519, 400: 8.145172, 800: 8.145336, 1600: 8.145377, 3200: 8.145387
- finer grids (rough), start 1: 200: 10.78342, 400: 10.78355, 800: 10.78359, 1600: 10.7836, 3200: 10.7836
- finer grids (rough), start 2: 200: 10.78342, 400: 10.78355, 800: 10.78359, 1600: 10.7836, 3200: 10.7836
- finer grids (smooth), start 1: 200: 18.92794, 400: 18.92873, 800: 18.92892, 1600: 18.92897, 3200: 18.92899
- finer grids (smooth), start 2: 200: 18.92794, 400: 18.92873, 800: 18.92892, 1600: 18.92897, 3200: 18.92899


# B1D scores (wall-bounded 1-D), partial: F1, F2, F3, F4, F6, F7, F8 left out

- Column **principle-c1r**: fitted-row labels none declared; tools/b1d_v1r_rows.py @ 8596740bec3df725af9aaf486748f1ed2a4b7dbb; tools/b1d_v1r_rows.py @ none.

## Headline with F7: not available, partial: F1, F2, F3, F4, F6, F7, F8 left out

F7 does not enter: not all its rows are run for every column.

## Headline without F7: mean of F5 (1 of 8 families), partial: F1, F2, F3, F4, F6, F8 left out (wall-bounded 1-D)

| column | headline | rows passed in these families |
|---|---|---|
| principle-c1r | 14.3% | 2 of 13 |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 9e62eca869a609ca1eba04c217ef6260c26f90dcc3455f33dfe3455d45b8a0b7; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Family scores [rows passed] (wall-bounded 1-D)

| family | principle-c1r |
|---|---|
| F1 pressure-driven | — [0/35] |
| F2 shear-driven | — [0/22] |
| F3 rotation, curvature | — [0/27] |
| F4 transpiration | — [0/2] |
| F5 roughness | 14.3% [2/13] |
| F6 supersonic | — [0/7] |
| F7 free shear [calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known] | — [0/5] |
| F8 accelerating layer | — [0/6] |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, cp_corenflos.Retau_fixed.poiseuille_type 3.9%, cp_corenflos.Retau_moving.poiseuille_type 5.6%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 9e62eca869a609ca1eba04c217ef6260c26f90dcc3455f33dfe3455d45b8a0b7; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Flow scores [rows passed] (wall-bounded 1-D)

| family | flow | principle-c1r |
|---|---|---|
| F1 | channel | — [0 of 5 run] |
| F1 | pipe | — [0 of 12 run] |
| F1 | open_channel | — [0 of 6 run] |
| F1 | annulus_axial | — [0 of 12 run] |
| F2 | couette | — [0 of 6 run] |
| F2 | couette_poiseuille | — [0 of 16 run] |
| F3 | rotating_channel | — [0 of 12 run] |
| F3 | rotating_pipe | — [0 of 5 run] |
| F3 | curved_channel | — [0 of 10 run] |
| F4 | injection_suction | — [0 of 2 run] |
| F5 | rough_wall | 28.6% [2/7] |
| F5 | rough_wall_transitional | 0.0% [0/6] |
| F6 | compressible_channel | — [0 of 4 run] |
| F6 | compressible_pipe | — [0 of 3 run] |
| F7 | plane_jet | — [0 of 1 run] |
| F7 | round_jet | — [0 of 1 run] |
| F7 | plane_wake | — [0 of 1 run] |
| F7 | mixing_layer | — [0 of 2 run] |
| F8 | sink_flow | — [0 of 6 run] |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, cp_corenflos.Retau_fixed.poiseuille_type 3.9%, cp_corenflos.Retau_moving.poiseuille_type 5.6%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 9e62eca869a609ca1eba04c217ef6260c26f90dcc3455f33dfe3455d45b8a0b7; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed at w/2 / w / 2w (wall-bounded 1-D)

| family | principle-c1r |
|---|---|
| F1 | 0 / 0 / 0 of 35 (0 run) |
| F2 | 0 / 0 / 0 of 22 (0 run) |
| F3 | 0 / 0 / 0 of 27 (0 run) |
| F4 | 0 / 0 / 0 of 2 (0 run) |
| F5 | 0 / 2 / 2 of 13 (13 run) |
| F6 | 0 / 0 / 0 of 7 (0 run) |
| F7 | 0 / 0 / 0 of 5 (0 run) |
| F8 | 0 / 0 / 0 of 6 (0 run) |
| all | 0 / 2 / 2 of 117 (13 run) |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, cp_corenflos.Retau_fixed.poiseuille_type 3.9%, cp_corenflos.Retau_moving.poiseuille_type 5.6%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 9e62eca869a609ca1eba04c217ef6260c26f90dcc3455f33dfe3455d45b8a0b7; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed, fitted rows counted apart (wall-bounded 1-D)

| family | rows | principle-c1r |
|---|---|---|
| F1 | no label | 0 of 35 (0 run) |
| F2 | no label | 0 of 22 (0 run) |
| F3 | no label | 0 of 27 (0 run) |
| F4 | no label | 0 of 2 (0 run) |
| F5 | no label | 2 of 13 (13 run) |
| F6 | no label | 0 of 7 (0 run) |
| F7 | no label | 0 of 5 (0 run) |
| F8 | no label | 0 of 6 (0 run) |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, cp_corenflos.Retau_fixed.poiseuille_type 3.9%, cp_corenflos.Retau_moving.poiseuille_type 5.6%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 9e62eca869a609ca1eba04c217ef6260c26f90dcc3455f33dfe3455d45b8a0b7; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Solver checks 1 and 2 of SPEC section 8 (wall-bounded 1-D)

| flow | column | laminar exact solution | manufactured solution |
|---|---|---|---|
| channel | principle-c1r | not done (no log) | not done (no log) |
| pipe | principle-c1r | not done (no log) | not done (no log) |
| open_channel | principle-c1r | not done (no log) | not done (no log) |
| annulus_axial | principle-c1r | not done (no log) | not done (no log) |
| couette | principle-c1r | not done (no log) | not done (no log) |
| couette_poiseuille | principle-c1r | not done (no log) | not done (no log) |
| rotating_channel | principle-c1r | not done (no log) | not done (no log) |
| rotating_pipe | principle-c1r | not done (no log) | not done (no log) |
| curved_channel | principle-c1r | not done (no log) | not done (no log) |
| injection_suction | principle-c1r | not done (no log) | not done (no log) |
| rough_wall | principle-c1r | pass (validation/turbmom_b1d_v1r_check.log) | pass (validation/turbmom_b1d_v1r_check.log) |
| rough_wall_transitional | principle-c1r | not done (no log) | not done (no log) |
| compressible_channel | principle-c1r | not done (no log) | not done (no log) |
| compressible_pipe | principle-c1r | not done (no log) | not done (no log) |
| plane_jet | principle-c1r | not done (no log) | not done (no log) |
| round_jet | principle-c1r | not done (no log) | not done (no log) |
| plane_wake | principle-c1r | not done (no log) | not done (no log) |
| mixing_layer | principle-c1r | not done (no log) | not done (no log) |
| sink_flow | principle-c1r | not done (no log) | not done (no log) |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, cp_corenflos.Retau_fixed.poiseuille_type 3.9%, cp_corenflos.Retau_moving.poiseuille_type 5.6%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 9e62eca869a609ca1eba04c217ef6260c26f90dcc3455f33dfe3455d45b8a0b7; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Scored rows: principle-c1r (wall-bounded 1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| channel.Ub.Re186 | 15.711 | 0.85% | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
| channel.Ub.Re547 | 18.4008 | 0.95% | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
| channel.Ub.Re934 | 19.8271 | 0.94% | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
| channel.Ub.Re2004 | 21.7482 | 1.00% | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
| channel.Ub.Re4179 | 23.5234 | 0.79% | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
| pipe.Ub.Re496 | 17.1509 | 0.74% | not run | — | — / — | — | no answer given | none given |
| pipe.Ub.Re1132 | 19.4312 | 0.95% | not run | — | — / — | — | no answer given | none given |
| pipe.Ub.Re1972 | 20.9178 | 1.60% | not run | — | — / — | — | no answer given | none given |
| pipe.Ub.Re3027 | 21.9668 | 1.87% | not run | — | — / — | — | no answer given | none given |
| pipe.Ub.Re6008 | 23.7188 | 1.98% | not run | — | — / — | — | no answer given | none given |
| pipe.Ub.Re12055 | 25.3845 | 1.92% | not run | — | — / — | — | no answer given | none given |
| superpipe.lambda.4af | 0.019277 | 2.88% | not run | — | — / — | — | no answer given | none given |
| superpipe.lambda.8f | 0.015255 | 3.11% | not run | — | — / — | — | no answer given | none given |
| superpipe.lambda.11f | 0.013223 | 3.96% | not run | — | — / — | — | no answer given | none given |
| superpipe.lambda.14f | 0.011283 | 3.88% | not run | — | — / — | — | no answer given | none given |
| superpipe.lambda.18f | 0.0093998 | 5.49% | not run | — | — / — | — | no answer given | none given |
| superpipe.lambda.21f | 0.0082588 | 5.50% | not run | — | — / — | — | no answer given | none given |
| open_channel.Ub.Re181 | 15.774 | 0.52% | not run | — | — / — | — | no answer given | none given |
| open_channel.Ub.Re541 | 18.4988 | 1.17% | not run | — | — / — | — | no answer given | none given |
| open_channel.Ub.Re994 | 20.1114 | 0.95% | not run | — | — / — | — | no answer given | none given |
| open_channel.Ub.Re1996 | 21.8711 | 0.86% | not run | — | — / — | — | no answer given | none given |
| open_channel.Ub.Re3009 | 22.7986 | 0.30% | not run | — | — / — | — | no answer given | none given |
| open_channel.Ub.Re6010 | 24.6251 | 0.30% | not run | — | — / — | — | no answer given | none given |
| annulus_axial.Cf_i.alpha0.0244 | 0.0205 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| annulus_axial.Cf_i.alpha0.0476 | 0.0152 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| annulus_axial.Cf_i.alpha0.111 | 0.0112 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| annulus_axial.Cf_i.alpha0.2 | 0.00988 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| annulus_axial.Cf_i.alpha0.5 | 0.00875 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| annulus_axial.Cf_i.alpha0.99 | 0.0083 | 1.69% | not run | — | — / — | — | no second route; no answer given | none given |
| annulus_axial.Cf_o.alpha0.0244 | 0.0069 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| annulus_axial.Cf_o.alpha0.0476 | 0.00708 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| annulus_axial.Cf_o.alpha0.111 | 0.00733 | 4.97% | not run | — | — / — | — | no second route; no answer given | none given |
| annulus_axial.Cf_o.alpha0.2 | 0.00755 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| annulus_axial.Cf_o.alpha0.5 | 0.00788 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| annulus_axial.Cf_o.alpha0.99 | 0.00829 | 1.46% | not run | — | — / — | — | no second route; no answer given | none given |
| couette.Cf.Re170 | 0.00645593 | 1.00% | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
| couette.Cf.Re258 | 0.00579705 | 1.00% | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
| couette.Cf.Re509 | 0.0050274 | 1.00% | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
| couette.Cf.Re989 | 0.00430179 | 1.00% | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
| couette.Cf.Re1033 | 0.004228 | 1.00% | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
| couette.Cf.Re1975 | 0.00357246 | 1.00% | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
| cp_kkh.Retau_fixed.CP1 | 148 | 0.50% | not run | — | — / — | — | no answer given | none given |
| cp_kkh.Retau_fixed.CP2 | 152 | 0.91% | not run | — | — / — | — | no answer given | none given |
| cp_kkh.Retau_fixed.CP3 | 154 | 0.50% | not run | — | — / — | — | no answer given | none given |
| cp_kkh.Retau_moving.CP1 | 79 | 0.50% | not run | — | — / — | — | no answer given | none given |
| cp_kkh.Retau_moving.CP2 | 49 | 8.43% | not run | — | — / — | — | no answer given | none given |
| cp_kkh.Retau_moving.CP3 | 17.7 | 15.44% | not run | — | — / — | — | no answer given | none given |
| cp_corenflos.Retau_fixed.poiseuille_type | 143.55 | 3.92% | not run | — | — / — | — | no second route; no answer given | none given |
| cp_corenflos.Retau_fixed.intermediate_type | 139.59 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| cp_corenflos.Retau_moving.poiseuille_type | 82.17 | 5.63% | not run | — | — / — | — | no second route; no answer given | none given |
| cp_cpqs.Retau_fpg.C3000a | 281.38 | 0.50% | not run | — | — / — | — | no answer given | none given |
| cp_cpqs.Retau_fpg.C6000a | 525.698 | 0.50% | not run | — | — / — | — | no answer given | none given |
| cp_cpqs.Retau_fpg.C6000b | 532.099 | 0.50% | not run | — | — / — | — | no answer given | none given |
| cp_cpqs.Retau_fpg.C12000a | 979.326 | 0.50% | not run | — | — / — | — | no answer given | none given |
| cp_cpqs.Retau_fpg.C12000b | 997.605 | 0.50% | not run | — | — / — | — | no answer given | none given |
| cp_cheng.Retau_top.Re4000 | 304 | 0.81% | not run | — | — / — | — | no second route; no answer given | none given |
| cp_cheng.Retau_top.Re6000 | 433 | 0.50% | not run | — | — / — | — | no second route; no answer given | none given |
| rotating_channel.Retau_unstable.Reb31600.Ro0.45 | 1445 | 0.50% | not run | — | — / — | — | no answer given | none given |
| rotating_channel.Retau_unstable.Reb31600.Ro0.9 | 988 | 0.50% | not run | — | — / — | — | no answer given | none given |
| rotating_channel.Retau_unstable.Reb31600.Ro1.2 | 670 | 0.50% | not run | — | — / — | — | no answer given | none given |
| rotating_channel.Retau_unstable.Reb30000.Ro1.5 | 462 | 0.50% | not run | — | — / — | — | no answer given | none given |
| rotating_channel.Retau_unstable.Reb30000.Ro2.1 | 318 | 0.50% | not run | — | — / — | — | no answer given | none given |
| rotating_channel.Retau_unstable.Reb30000.Ro2.7 | 302 | 0.50% | not run | — | — / — | — | no answer given | none given |
| rotating_channel.Retau_stable.Reb31600.Ro0.45 | 925 | 0.50% | not run | — | — / — | — | no answer given | none given |
| rotating_channel.Retau_stable.Reb31600.Ro0.9 | 613 | 0.50% | not run | — | — / — | — | no answer given | none given |
| rotating_channel.Retau_stable.Reb31600.Ro1.2 | 428 | 0.50% | not run | — | — / — | — | no answer given | none given |
| rotating_channel.Retau_stable.Reb30000.Ro1.5 | 363 | 0.50% | not run | — | — / — | — | no answer given | none given |
| rotating_channel.Retau_stable.Reb30000.Ro2.1 | 319 | 0.50% | not run | — | — / — | — | no answer given | none given |
| rotating_channel.Retau_stable.Reb30000.Ro2.7 | 300 | 0.50% | not run | — | — / — | — | no answer given | none given |
| rotating_pipe.lambda.Re0_3020.16.N0.25.case31 | 0.0143904 | 1.00% | not run | — | — / — | — | no answer given | none given |
| rotating_pipe.lambda.Re0_3020.16.N0.5.case32 | 0.0121004 | 1.00% | not run | — | — / — | — | no answer given | none given |
| rotating_pipe.lambda.Re0_3020.16.N1.case33 | 0.0093645 | 1.08% | not run | — | — / — | — | no answer given | none given |
| rotating_pipe.lambda.Re0_3020.16.N2.case34 | 0.0064135 | 1.00% | not run | — | — / — | — | no answer given | none given |
| rotating_pipe.lambda.Re0_3020.16.N4.case35 | 0.0052243 | 1.46% | not run | — | — / — | — | no answer given | none given |
| curved_channel.Cf_convex.R10.Re87000 | 0.00309051 | 1.00% | not run | — | — / — | — | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule; no answer given | none given |
| curved_channel.Cf_convex.R20.Re87000 | 0.00327786 | 1.00% | not run | — | — / — | — | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule; no answer given | none given |
| curved_channel.Cf_convex.R3.Re87000 | 0.00246334 | 1.00% | not run | — | — / — | — | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule; no answer given | none given |
| curved_channel.Cf_convex.R40.5.Re87000 | 0.00347546 | 1.00% | not run | — | — / — | — | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule; no answer given | none given |
| curved_channel.Cf_convex.R6.Re87000 | 0.00291791 | 1.00% | not run | — | — / — | — | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule; no answer given | none given |
| curved_channel.Cf_concave.R10.Re87000 | 0.00540663 | 1.00% | not run | — | — / — | — | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule; no answer given | none given |
| curved_channel.Cf_concave.R20.Re87000 | 0.00523161 | 1.00% | not run | — | — / — | — | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule; no answer given | none given |
| curved_channel.Cf_concave.R3.Re87000 | 0.00532484 | 1.00% | not run | — | — / — | — | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule; no answer given | none given |
| curved_channel.Cf_concave.R40.5.Re87000 | 0.00499308 | 1.00% | not run | — | — / — | — | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule; no answer given | none given |
| curved_channel.Cf_concave.R6.Re87000 | 0.00542209 | 1.00% | not run | — | — / — | — | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule; no answer given | none given |
| injection.Cf_blown | 0.00629196 | 1.00% | not run | — | — / — | — | no answer given | none given |
| injection.Cf_suction | 0.012693 | 1.00% | not run | — | — / — | — | no answer given | none given |
| rough_pipe.lambda.rk15.logRe6.006 | 0.060256 | 2.00% | fail | 0.0550255 | 0.0550255 / 0.0550255 | -8.68% |  | none given |
| rough_pipe.lambda.rk30.6.logRe6.000 | 0.0456037 | 2.00% | fail | 0.0418164 | 0.0418164 / 0.0418164 | -8.30% |  | none given |
| rough_pipe.lambda.rk60.logRe5.962 | 0.0358922 | 2.00% | fail | 0.0332614 | 0.0332614 / 0.0332614 | -7.33% |  | none given |
| rough_pipe.lambda.rk126.logRe5.970 | 0.028119 | 2.00% | fail | 0.0265541 | 0.0265541 / 0.0265541 | -5.57% |  | none given |
| rough_pipe.lambda.rk252.logRe5.991 | 0.0235288 | 2.00% | fail | 0.0219651 | 0.0219651 / 0.0219651 | -6.65% |  | none given |
| rough_channel.dU.Retau750.kplus75 | 7.98606 | 0.799 U+ | pass | 7.42254 | 7.42254 / 7.42254 | -0.564 U+ | second route does not test the scored number | none given |
| rough_channel.dU.Retau1000.kplus100 | 8.89536 | 0.890 U+ | pass | 8.14517 | 8.14517 / 8.14517 | -0.750 U+ | second route does not test the scored number | none given |
| compressible_channel.Cf.CH15A | 0.00778651 | 1.00% | not run | — | — / — | — | no answer given | none given |
| compressible_channel.Cf.CH15B | 0.00640477 | 1.00% | not run | — | — / — | — | no answer given | none given |
| compressible_channel.Cf.CH15C | 0.00534995 | 1.00% | not run | — | — / — | — | no answer given | none given |
| compressible_channel.Cf.CH3 | 0.00700144 | 2.34% | not run | — | — / — | — | no answer given | none given |
| compressible_pipe.Cf.P15A | 0.00873289 | 1.00% | not run | — | — / — | — | no answer given | none given |
| compressible_pipe.Cf.P15B | 0.00737838 | 1.00% | not run | — | — / — | — | no answer given | none given |
| compressible_pipe.Cf.P15C | 0.00621274 | 1.00% | not run | — | — / — | — | no answer given | none given |
| sink_flow.Re_theta.K1.5e-06 | 690 | 3.00% | not run | — | — / — | — | no second route; no answer given | none given |
| sink_flow.Re_theta.K2.5e-06 | 415 | 17.87% | not run | — | — / — | — | no second route; no answer given | none given |
| sink_flow.Re_theta.K2.75e-06 | 385 | 3.00% | not run | — | — / — | — | no second route; no answer given | none given |
| sink_flow.H.K1.5e-06 | 1.419 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| sink_flow.H.K2.5e-06 | 1.53 | 1.32% | not run | — | — / — | — | no second route; no answer given | none given |
| sink_flow.H.K2.75e-06 | 1.54 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| free_shear.S.plane_jet | 0.105 | 22.07% | not run | — | — / — | — | no answer given | none given |
| free_shear.S.round_jet | 0.091 | 12.95% | not run | — | — / — | — | no answer given | none given |
| free_shear.S.plane_wake | 0.0812821 | 30.32% | not run | — | — / — | — | wide band; no answer given | none given |
| free_shear.S.mixing_r0 | 0.0839068 | 20.00% | not run | — | — / — | — | no answer given | none given |
| free_shear.S.mixing_r06 | 0.0838512 | 20.08% | not run | — | — / — | — | no answer given | none given |
| rough_channel.dU_trans.barros_p05.pt06 | 0.955 | 0.150 U+ | cannot run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| rough_channel.dU_trans.barros_p15.pt26 | 1.738 | 0.150 U+ | cannot run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| rough_channel.dU_trans.grit.Retau180.kplus15 | 2.12 | 0.300 U+ | cannot run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| rough_channel.dU_trans.graphite.Retau90.kplus15 | 3.43 | 0.300 U+ | cannot run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; Re_tau 90: the row also tests the model's smooth channel near relaminarisation; k_s/delta = 0.22: outer-layer similarity doubtful; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| rough_channel.dU_trans.grit.Retau240.kplus40 | 5.28 | 0.300 U+ | cannot run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.14: outer-layer similarity doubtful; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| rough_channel.dU_trans.graphite.Retau240.kplus40 | 5.93 | 0.300 U+ | cannot run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.22: outer-layer similarity doubtful; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, cp_corenflos.Retau_fixed.poiseuille_type 3.9%, cp_corenflos.Retau_moving.poiseuille_type 5.6%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 9e62eca869a609ca1eba04c217ef6260c26f90dcc3455f33dfe3455d45b8a0b7; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Reported rows, never counted: principle-c1r (wall-bounded 1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| cp_corenflos.Retau_fixed.couette_type.typcou4 | 114.84 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| cp_corenflos.Retau_moving.couette_type.typcou4 | 114.84 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| free_shear.S.round_wake | 0.473 | 43.55% | not run | — | — / — | — | wide band; no answer given | none given |
| free_shear.S.mixing_r09 | 0.123702 | none | not run | — | — / — | — | no answer given | none given |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.round_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 9e62eca869a609ca1eba04c217ef6260c26f90dcc3455f33dfe3455d45b8a0b7; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d
