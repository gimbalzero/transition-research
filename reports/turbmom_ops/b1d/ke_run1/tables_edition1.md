# B1D scores (wall-bounded 1-D), partial: F4, F7 left out

- Column **Launder-Sharma k-epsilon**: fitted-row labels none declared; tools/b1d_ke_rows.py @ c75d57e371b7b2033e6b0a42253b1a25d4d8a5b4; tools/b1d_ke_answers.py @ none.

## Headline with F7: not available, partial: F4, F7 left out

F7 does not enter: not all its rows are run for every column.

## Headline without F7: mean of F1, F2, F3, F5, F6, F8 (6 of 8 families), partial: F4 left out (wall-bounded 1-D)

| column | headline | rows passed in these families |
|---|---|---|
| Launder-Sharma k-epsilon | 13.8% | 12 of 112 |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- 78 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json 9d725316cdedaccbbbfbe0e6ffb04ebaadf9b17b02d554b69bf805aedb4e5507; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Family scores [rows passed] (wall-bounded 1-D)

| family | Launder-Sharma k-epsilon |
|---|---|
| F1 pressure-driven | 6.2% [3/35] |
| F2 shear-driven | 11.1% [4/24] |
| F3 rotation, curvature | 2.8% [1/27] |
| F4 transpiration | — [0/2] |
| F5 roughness | 0.0% [0/13] |
| F6 supersonic | 45.8% [3/7] |
| F7 free shear [calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known] | — [0/5] |
| F8 accelerating layer | 16.7% [1/6] |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 78 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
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

SHA-256: rows.json 9d725316cdedaccbbbfbe0e6ffb04ebaadf9b17b02d554b69bf805aedb4e5507; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Flow scores [rows passed] (wall-bounded 1-D)

| family | flow | Launder-Sharma k-epsilon |
|---|---|---|
| F1 | channel | 0.0% [0/5] |
| F1 | pipe | 16.7% [2/12] |
| F1 | open_channel | 0.0% [0/6] |
| F1 | annulus_axial | 8.3% [1/12] |
| F2 | couette | 0.0% [0/6] |
| F2 | couette_poiseuille | 22.2% [4/18] |
| F3 | rotating_channel | 8.3% [1/12] |
| F3 | rotating_pipe | 0.0% [0/5] |
| F3 | curved_channel | 0.0% [0/10] |
| F4 | injection_suction | — [0 of 2 run] |
| F5 | rough_wall | 0.0% [0/7] |
| F5 | rough_wall_transitional | 0.0% [0/6] |
| F6 | compressible_channel | 25.0% [1/4] |
| F6 | compressible_pipe | 66.7% [2/3] |
| F7 | plane_jet | — [0 of 1 run] |
| F7 | round_jet | — [0 of 1 run] |
| F7 | plane_wake | — [0 of 1 run] |
| F7 | mixing_layer | — [0 of 2 run] |
| F8 | sink_flow | 16.7% [1/6] |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 78 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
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

SHA-256: rows.json 9d725316cdedaccbbbfbe0e6ffb04ebaadf9b17b02d554b69bf805aedb4e5507; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed at w/2 / w / 2w (wall-bounded 1-D)

| family | Launder-Sharma k-epsilon |
|---|---|
| F1 | 1 / 3 / 9 of 35 (35 run) |
| F2 | 4 / 4 / 4 of 24 (24 run) |
| F3 | 1 / 1 / 1 of 27 (27 run) |
| F4 | 0 / 0 / 0 of 2 (0 run) |
| F5 | 0 / 0 / 0 of 13 (13 run) |
| F6 | 3 / 3 / 4 of 7 (7 run) |
| F7 | 0 / 0 / 0 of 5 (0 run) |
| F8 | 0 / 1 / 1 of 6 (6 run) |
| all | 9 / 12 / 19 of 119 (112 run) |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 78 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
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

SHA-256: rows.json 9d725316cdedaccbbbfbe0e6ffb04ebaadf9b17b02d554b69bf805aedb4e5507; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed, fitted rows counted apart (wall-bounded 1-D)

| family | rows | Launder-Sharma k-epsilon |
|---|---|---|
| F1 | no label | 3 of 35 (35 run) |
| F2 | no label | 4 of 24 (24 run) |
| F3 | no label | 1 of 27 (27 run) |
| F4 | no label | 0 of 2 (0 run) |
| F5 | no label | 0 of 13 (13 run) |
| F6 | no label | 3 of 7 (7 run) |
| F7 | no label | 0 of 5 (0 run) |
| F8 | no label | 1 of 6 (6 run) |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 78 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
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

SHA-256: rows.json 9d725316cdedaccbbbfbe0e6ffb04ebaadf9b17b02d554b69bf805aedb4e5507; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Solver checks 1 and 2 of SPEC section 8 (wall-bounded 1-D)

| flow | column | laminar exact solution | manufactured solution |
|---|---|---|---|
| channel | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| pipe | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| open_channel | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| annulus_axial | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| couette | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| couette_poiseuille | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| rotating_channel | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| rotating_pipe | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| curved_channel | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| injection_suction | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| rough_wall | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| rough_wall_transitional | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| compressible_channel | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| compressible_pipe | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| plane_jet | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| round_jet | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| plane_wake | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| mixing_layer | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |
| sink_flow | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_ke_mms.log) |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 78 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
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

SHA-256: rows.json 9d725316cdedaccbbbfbe0e6ffb04ebaadf9b17b02d554b69bf805aedb4e5507; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Scored rows: Launder-Sharma k-epsilon (wall-bounded 1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| channel.Ub.Re186 | 15.711 | 0.85% | fail | 17.0005 | 17.0005 / 17.0005 | +8.21% | second route does not test the scored number | none given |
| channel.Ub.Re547 | 18.4008 | 0.95% | fail | 19.5718 | 19.5718 / 19.5718 | +6.36% | second route does not test the scored number | none given |
| channel.Ub.Re934 | 19.8271 | 0.50% | fail | 20.8251 | 20.8251 / 20.8251 | +5.03% | second route does not test the scored number | none given |
| channel.Ub.Re2004 | 21.7482 | 1.00% | fail | 22.6038 | 22.6038 / 22.6038 | +3.93% | second route does not test the scored number | none given |
| channel.Ub.Re4179 | 23.5234 | 0.79% | fail | 24.3102 | 24.3102 / 24.3102 | +3.34% | second route does not test the scored number | none given |
| pipe.Ub.Re496 | 17.1509 | 0.50% | fail | 17.9268 | 17.9268 / 17.9268 | +4.52% |  | none given |
| pipe.Ub.Re1132 | 19.4312 | 0.86% | fail | 19.9485 | 19.9485 / 19.9485 | +2.66% |  | none given |
| pipe.Ub.Re1972 | 20.9178 | 0.90% | fail | 21.2797 | 21.2797 / 21.2797 | +1.73% | near | none given |
| pipe.Ub.Re3027 | 21.9668 | 0.50% | fail | 22.291 | 22.291 / 22.291 | +1.48% |  | none given |
| pipe.Ub.Re6008 | 23.7188 | 0.50% | fail | 23.9069 | 23.9069 / 23.9069 | +0.79% | near | none given |
| pipe.Ub.Re12055 | 25.3845 | 0.50% | fail | 25.5311 | 25.5311 / 25.5311 | +0.58% | near | none given |
| superpipe.lambda.4af | 0.019277 | 2.20% | fail | 0.0180333 | 0.0180333 / 0.0180333 | -6.45% |  | none given |
| superpipe.lambda.8f | 0.015255 | 2.20% | fail | 0.0144959 | 0.0144959 / 0.0144959 | -4.98% |  | none given |
| superpipe.lambda.11f | 0.013223 | 3.18% | fail | 0.0125407 | 0.0125407 / 0.0125407 | -5.16% | near | none given |
| superpipe.lambda.14f | 0.011283 | 3.88% | fail | 0.0108 | 0.0108 / 0.0108 | -4.28% | near | none given |
| superpipe.lambda.18f | 0.0093998 | 5.49% | pass | 0.00901909 | 0.00901909 / 0.00901909 | -4.05% |  | none given |
| superpipe.lambda.21f | 0.0082588 | 5.50% | pass | 0.00801927 | 0.00801927 / 0.00801927 | -2.90% |  | none given |
| open_channel.Ub.Re181 | 15.774 | 0.52% | fail | 16.7727 | 16.7727 / 16.7727 | +6.33% |  | none given |
| open_channel.Ub.Re541 | 18.4988 | 1.17% | fail | 19.43 | 19.43 / 19.43 | +5.03% |  | none given |
| open_channel.Ub.Re994 | 20.1114 | 0.95% | fail | 20.8837 | 20.8837 / 20.8837 | +3.84% |  | none given |
| open_channel.Ub.Re1996 | 21.8711 | 0.86% | fail | 22.5255 | 22.5255 / 22.5255 | +2.99% |  | none given |
| open_channel.Ub.Re3009 | 22.7986 | 0.30% | fail | 23.4796 | 23.4796 / 23.4796 | +2.99% |  | none given |
| open_channel.Ub.Re6010 | 24.6251 | 0.30% | fail | 25.1118 | 25.1118 / 25.1118 | +1.98% |  | none given |
| annulus_axial.Cf_i.alpha0.0244 | 0.0205 | 1.00% | fail | 0.0143411 | 0.0143411 / 0.0143411 | -30.04% | no second route | none given |
| annulus_axial.Cf_i.alpha0.0476 | 0.0152 | 1.00% | fail | 0.0115464 | 0.0115464 / 0.0115464 | -24.04% | no second route | none given |
| annulus_axial.Cf_i.alpha0.111 | 0.0112 | 1.00% | fail | 0.00948164 | 0.00948164 / 0.00948164 | -15.34% | no second route | none given |
| annulus_axial.Cf_i.alpha0.2 | 0.00988 | 1.00% | fail | 0.00860096 | 0.00860096 / 0.00860096 | -12.95% | no second route | none given |
| annulus_axial.Cf_i.alpha0.5 | 0.00875 | 1.00% | fail | 0.00774361 | 0.00774361 / 0.00774361 | -11.50% | no second route | none given |
| annulus_axial.Cf_i.alpha0.99 | 0.0083 | 1.69% | fail | 0.00736455 | 0.00736455 / 0.00736455 | -11.27% | no second route | none given |
| annulus_axial.Cf_o.alpha0.0244 | 0.0069 | 1.00% | pass | 0.00692602 | 0.00692602 / 0.00692602 | +0.38% | no second route | none given |
| annulus_axial.Cf_o.alpha0.0476 | 0.00708 | 1.00% | fail | 0.00695537 | 0.00695537 / 0.00695537 | -1.76% | near; no second route | none given |
| annulus_axial.Cf_o.alpha0.111 | 0.00733 | 1.00% | fail | 0.00698215 | 0.00698215 / 0.00698215 | -4.75% | no second route | none given |
| annulus_axial.Cf_o.alpha0.2 | 0.00755 | 1.00% | fail | 0.00701201 | 0.00701201 / 0.00701201 | -7.13% | no second route | none given |
| annulus_axial.Cf_o.alpha0.5 | 0.00788 | 1.00% | fail | 0.00714085 | 0.00714085 / 0.00714085 | -9.38% | no second route | none given |
| annulus_axial.Cf_o.alpha0.99 | 0.00829 | 1.46% | fail | 0.00735605 | 0.00735605 / 0.00735605 | -11.27% | no second route | none given |
| couette.Cf.Re170 | 0.00645593 | 1.00% | fail | 0.00573261 | 0.00573261 / 0.00573261 | -11.20% | second route does not test the scored number | none given |
| couette.Cf.Re258 | 0.00579705 | 1.00% | fail | 0.00516241 | 0.00516241 / 0.00516241 | -10.95% | second route does not test the scored number | none given |
| couette.Cf.Re509 | 0.0050274 | 1.00% | fail | 0.0044327 | 0.0044327 / 0.0044327 | -11.83% | second route does not test the scored number | none given |
| couette.Cf.Re989 | 0.00430179 | 1.00% | fail | 0.00383206 | 0.00383206 / 0.00383206 | -10.92% | second route does not test the scored number | none given |
| couette.Cf.Re1033 | 0.004228 | 1.00% | fail | 0.00379546 | 0.00379546 / 0.00379546 | -10.23% | second route does not test the scored number | none given |
| couette.Cf.Re1975 | 0.00357246 | 1.00% | fail | 0.00332925 | 0.00332925 / 0.00332925 | -6.81% | second route does not test the scored number | none given |
| cp_kkh.Retau_fixed.CP1 | 148 | 0.50% | pass | 147.889 | 147.889 / 147.889 | -0.08% |  | none given |
| cp_kkh.Retau_fixed.CP2 | 152 | 0.91% | fail | 149.103 | 149.103 / 149.103 | -1.91% |  | none given |
| cp_kkh.Retau_fixed.CP3 | 154 | 0.50% | fail | 148.698 | 148.698 / 148.698 | -3.44% |  | none given |
| cp_kkh.Retau_moving.CP1 | 79 | 0.50% | pass | 79.0967 | 79.0967 / 79.0967 | +0.12% |  | none given |
| cp_kkh.Retau_moving.CP2 | 49 | 8.43% | fail | 60.834 | 60.834 / 60.834 | +24.15% |  | none given |
| cp_kkh.Retau_moving.CP3 | 17.7 | 15.44% | fail | 42.9008 | 42.9008 / 42.9008 | +142.38% |  | none given |
| cp_corenflos.Retau_fixed.poiseuille_type | 143.55 | 1.00% | pass | 143.046 | 143.046 / 143.046 | -0.35% | no second route | none given |
| cp_corenflos.Retau_fixed.intermediate_type | 139.59 | 1.00% | pass | 139.08 | 139.08 / 139.08 | -0.37% | no second route | none given |
| cp_corenflos.Retau_fixed.couette_type.typcou4 | 114.84 | 1.00% | fail | 131.933 | 131.933 / 131.933 | +14.88% | no second route | none given |
| cp_corenflos.Retau_moving.poiseuille_type | 82.17 | 1.00% | fail | 72.0601 | 72.0601 / 72.0601 | -12.30% | no second route | none given |
| cp_corenflos.Retau_moving.couette_type.typcou4 | 114.84 | 1.00% | fail | 139.144 | 139.144 / 139.144 | +21.16% | no second route | none given |
| cp_cpqs.Retau_fpg.C3000a | 281.38 | 0.50% | fail | 274.467 | 274.467 / 274.467 | -2.46% |  | none given |
| cp_cpqs.Retau_fpg.C6000a | 525.698 | 0.50% | fail | 514.352 | 514.352 / 514.352 | -2.16% |  | none given |
| cp_cpqs.Retau_fpg.C6000b | 532.099 | 0.50% | fail | 519.605 | 519.605 / 519.605 | -2.35% |  | none given |
| cp_cpqs.Retau_fpg.C12000a | 979.326 | 0.50% | fail | 961.499 | 961.499 / 961.499 | -1.82% |  | none given |
| cp_cpqs.Retau_fpg.C12000b | 997.605 | 0.50% | fail | 976.158 | 976.158 / 976.158 | -2.15% |  | none given |
| cp_cheng.Retau_top.Re4000 | 304 | 0.50% | fail | 283.686 | 283.686 / 283.686 | -6.68% | no second route | none given |
| cp_cheng.Retau_top.Re6000 | 433 | 0.50% | fail | 408.357 | 408.357 / 408.357 | -5.69% | no second route | none given |
| rotating_channel.Retau_unstable.Reb31600.Ro0.45 | 1445 | 0.50% | pass | 1446.6 | 1446.6 / 1446.6 | +0.11% |  | none given |
| rotating_channel.Retau_unstable.Reb31600.Ro0.9 | 988 | 0.50% | fail | 1446.75 | 1446.75 / 1446.75 | +46.43% |  | none given |
| rotating_channel.Retau_unstable.Reb31600.Ro1.2 | 670 | 0.50% | fail | 1446.48 | 1446.48 / 1446.48 | +115.89% |  | none given |
| rotating_channel.Retau_unstable.Reb30000.Ro1.5 | 462 | 0.50% | fail | 1380.23 | 1380.23 / 1380.23 | +198.75% |  | none given |
| rotating_channel.Retau_unstable.Reb30000.Ro2.1 | 318 | 0.50% | fail | 1380.37 | 1380.37 / 1380.37 | +334.08% |  | none given |
| rotating_channel.Retau_unstable.Reb30000.Ro2.7 | 302 | 0.50% | fail | 1380.41 | 1380.41 / 1380.41 | +357.09% |  | none given |
| rotating_channel.Retau_stable.Reb31600.Ro0.45 | 925 | 0.50% | fail | 1446.6 | 1446.6 / 1446.6 | +56.39% |  | none given |
| rotating_channel.Retau_stable.Reb31600.Ro0.9 | 613 | 0.50% | fail | 1446.75 | 1446.75 / 1446.75 | +136.01% |  | none given |
| rotating_channel.Retau_stable.Reb31600.Ro1.2 | 428 | 0.50% | fail | 1446.48 | 1446.48 / 1446.48 | +237.96% |  | none given |
| rotating_channel.Retau_stable.Reb30000.Ro1.5 | 363 | 0.50% | fail | 1380.23 | 1380.23 / 1380.23 | +280.23% |  | none given |
| rotating_channel.Retau_stable.Reb30000.Ro2.1 | 319 | 0.50% | fail | 1380.37 | 1380.37 / 1380.37 | +332.72% |  | none given |
| rotating_channel.Retau_stable.Reb30000.Ro2.7 | 300 | 0.50% | fail | 1380.41 | 1380.41 / 1380.41 | +360.14% |  | none given |
| rotating_pipe.lambda.Re0_3020.16.N0.25.case31 | 0.0143904 | 1.00% | fail | 0.0160953 | 0.0160953 / 0.0160953 | +11.85% |  | none given |
| rotating_pipe.lambda.Re0_3020.16.N0.5.case32 | 0.0121004 | 1.00% | fail | 0.0160955 | 0.0160955 / 0.0160955 | +33.02% |  | none given |
| rotating_pipe.lambda.Re0_3020.16.N1.case33 | 0.0093645 | 1.08% | fail | 0.0160957 | 0.0160957 / 0.0160957 | +71.88% |  | none given |
| rotating_pipe.lambda.Re0_3020.16.N2.case34 | 0.0064135 | 1.00% | fail | 0.0160961 | 0.0160961 / 0.0160961 | +150.97% |  | none given |
| rotating_pipe.lambda.Re0_3020.16.N4.case35 | 0.0052243 | 1.46% | fail | 0.0160964 | 0.0160964 / 0.0160964 | +208.11% |  | none given |
| curved_channel.Cf_convex.R10.Re87000 | 0.00309051 | 1.00% | fail | 0.00373669 | 0.00373669 / 0.00373669 | +20.91% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R20.Re87000 | 0.00327786 | 1.00% | fail | 0.00383853 | 0.00383853 / 0.00383853 | +17.10% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R3.Re87000 | 0.00246334 | 1.00% | fail | 0.00330151 | 0.00330151 / 0.00330151 | +34.03% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R40.5.Re87000 | 0.00347546 | 1.00% | fail | 0.00389137 | 0.00389137 / 0.00389137 | +11.97% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R6.Re87000 | 0.00291791 | 1.00% | fail | 0.00360595 | 0.00360595 / 0.00360595 | +23.58% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R10.Re87000 | 0.00540663 | 1.00% | fail | 0.00416498 | 0.00416498 / 0.00416498 | -22.97% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R20.Re87000 | 0.00523161 | 1.00% | fail | 0.00405259 | 0.00405259 / 0.00405259 | -22.54% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R3.Re87000 | 0.00532484 | 1.00% | fail | 0.00473535 | 0.00473535 / 0.00473535 | -11.07% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R40.5.Re87000 | 0.00499308 | 1.00% | fail | 0.00399707 | 0.00399707 / 0.00399707 | -19.95% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R6.Re87000 | 0.00542209 | 1.00% | fail | 0.00432041 | 0.00432041 / 0.00432041 | -20.32% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| injection.Cf_blown | 0.00629196 | 1.00% | not run | — | — / — | — | no answer given | none given |
| injection.Cf_suction | 0.012693 | 1.00% | not run | — | — / — | — | no answer given | none given |
| rough_pipe.lambda.rk15.logRe6.006 | 0.060256 | 2.00% | cannot run | — | — / — | — | main start 1: no defined form; main start 2: no defined form | none given |
| rough_pipe.lambda.rk30.6.logRe6.000 | 0.0456037 | 2.00% | cannot run | — | — / — | — | main start 1: no defined form; main start 2: no defined form | none given |
| rough_pipe.lambda.rk60.logRe5.962 | 0.0358922 | 2.00% | cannot run | — | — / — | — | main start 1: no defined form; main start 2: no defined form | none given |
| rough_pipe.lambda.rk126.logRe5.970 | 0.028119 | 2.00% | cannot run | — | — / — | — | main start 1: no defined form; main start 2: no defined form | none given |
| rough_pipe.lambda.rk252.logRe5.991 | 0.0235288 | 2.00% | cannot run | — | — / — | — | main start 1: no defined form; main start 2: no defined form | none given |
| rough_channel.dU.Retau750.kplus75 | 7.98606 | 0.799 U+ | cannot run | — | — / — | — | second route does not test the scored number; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| rough_channel.dU.Retau1000.kplus100 | 8.89536 | 0.890 U+ | cannot run | — | — / — | — | second route does not test the scored number; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| compressible_channel.Cf.CH15A | 0.00778651 | 1.00% | fail | 0.00798797 | 0.00798797 / 0.00798797 | +2.59% |  | none given |
| compressible_channel.Cf.CH15B | 0.00640477 | 1.00% | pass | 0.00641369 | 0.00641369 / 0.00641369 | +0.14% |  | none given |
| compressible_channel.Cf.CH15C | 0.00534995 | 1.00% | fail | 0.00542072 | 0.00542072 / 0.00542072 | +1.32% | near | none given |
| compressible_channel.Cf.CH3 | 0.00700144 | 2.34% | fail | 0.00880923 | 0.00880923 / 0.00880923 | +25.82% |  | none given |
| compressible_pipe.Cf.P15A | 0.00873289 | 1.00% | fail | 0.00942698 | 0.00942698 / 0.00942698 | +7.95% |  | none given |
| compressible_pipe.Cf.P15B | 0.00737838 | 1.00% | pass | 0.00740567 | 0.00740567 / 0.00740567 | +0.37% |  | none given |
| compressible_pipe.Cf.P15C | 0.00621274 | 1.00% | pass | 0.00618896 | 0.00618896 / 0.00618896 | -0.38% |  | none given |
| sink_flow.Re_theta.K1.5e-06 | 690 | 3.00% | fail | 583.369 | 583.369 / 583.369 | -15.45% | no second route | none given |
| sink_flow.Re_theta.K2.5e-06 | 415 | 17.87% | pass | 350.481 | 350.481 / 350.481 | -15.55% | no second route | none given |
| sink_flow.Re_theta.K2.75e-06 | 385 | 3.00% | fail | 314.734 | 314.734 / 314.734 | -18.25% | no second route | none given |
| sink_flow.H.K1.5e-06 | 1.419 | 1.00% | fail | 1.4816 | 1.4816 / 1.4816 | +4.41% | no second route | none given |
| sink_flow.H.K2.5e-06 | 1.53 | 1.32% | fail | 1.64463 | 1.64463 / 1.64463 | +7.49% | no second route | none given |
| sink_flow.H.K2.75e-06 | 1.54 | 1.00% | fail | 1.69611 | 1.69611 / 1.69611 | +10.14% | no second route | none given |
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
- 78 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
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

SHA-256: rows.json 9d725316cdedaccbbbfbe0e6ffb04ebaadf9b17b02d554b69bf805aedb4e5507; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Reported rows, never counted: Launder-Sharma k-epsilon (wall-bounded 1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| free_shear.S.round_wake | 0.473 | 43.55% | not run | — | — / — | — | wide band; no answer given | none given |
| free_shear.S.mixing_r09 | 0.123702 | none | not run | — | — / — | — | no answer given | none given |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.round_wake.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json 9d725316cdedaccbbbfbe0e6ffb04ebaadf9b17b02d554b69bf805aedb4e5507; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d
