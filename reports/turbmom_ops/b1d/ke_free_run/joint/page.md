# B1D free shear: the reference columns and Launder-Sharma k-epsilon

- A new document made from published answers; none of them is edited or solved again.
- Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown. Any of these rows may be a calibration flow of the 1974 model.
- Not blind and not a prediction: reports/turbmom_ops/b1d/baseline_ke.md section 8 states the expected outcome for jets and wake.
- A pass means inside the scatter of measured spreading rates, not accuracy.
- Plane jet, round jet, plane wake and mixing layer r = 0.6: a second code, with a different discretisation and written from the same model page, gives the same spreading rate within 0.1 % on the row itself (largest difference 7.8e-05). This checks the numerical solution, not the model or its page.
- r = 0 was not compared: the second code does not settle there.
- The comparison was made on the rows themselves, sealed: SPEC section 8 speaks of parameters that are not rows, and for the jets and the wake no such parameters exist with the published model.
- compare.json sha256 f336b21e849da2a7d4f44596ab180b96914a24cc0b8216b8e0aacab50c07173b

- input answers.json: sha256 cb7f0c0394cb664f929d755d0f9030b9dbcdee7e0b92c2d39cf2335feb07c223
- input ke.json: sha256 53469d6d00cc9b2f5ef1d16dcd88a1ac84683916750085f35b141449a69d13e0
- input compare.json: sha256 f336b21e849da2a7d4f44596ab180b96914a24cc0b8216b8e0aacab50c07173b

## Fixed text (SPEC section 13) and calibration labels

- **Free shear.** A pass means "inside the scatter of measured spreading rates", not accuracy and not prediction: these are
  calibration flows. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the
  jet averaging window were not set blind.
- Calibration: the five free-shear rows are calibration flows for k-omega 2006 and (unverified) for S-A; not known for SST; unknown for Launder-Sharma k-epsilon. Not blind.

# B1D scores (wall-bounded 1-D), partial: F1, F2, F3, F4, F5, F6, F8 left out

- Column **S-A**: fitted-row labels S-A; tools/b1d_run_rows.py record sha256:d996ddc3f09f1ed85e8491a0731f491c59a71befcdbbba7637394d215c35dc20; tools/b1d_adapter.py sha256:47d185ed1f43ce378c405be8d18ae359afde6165ca5e2aee268b78c36ee420a3; tools/b1d_publish.py sha256:90592110cda18bd10313cb827a5afe1f547cb19d055a944c10905cb9a4b969b3 @ 0ab6ea42d8f7ebd01e066bf7a30e380644b2c346; tools/b1d_run_rows.py record sha256:c1e56212037132521b06d0a5dc046fd1cfa3559917cd45dcc5b6523222857193 @ 0ab6ea42d8f7ebd01e066bf7a30e380644b2c346; tools/b1d_run_rows.py record sha256:45e9b5c2dfd16ca8d986950e9006270db38330d248967e3427d122f8a4d43ebd @ 0ab6ea42d8f7ebd01e066bf7a30e380644b2c346; tools/b1d_run_rows.py record sha256:9bae611b48e57d1e6a3eb6c14ae0e5e94391afde654f26c94681de7df230ffb4 @ 0ab6ea42d8f7ebd01e066bf7a30e380644b2c346; tools/b1d_run_rows.py record sha256:9a8f33b5182535c2aeb3f6411b1827f9f7448f28fe27d0bdd41721120a8b8de4 @ 0ab6ea42d8f7ebd01e066bf7a30e380644b2c346.
- Column **k-omega 2006**: fitted-row labels k-omega-2006; tools/b1d_run_rows.py record sha256:da6d45d1576a1c46240738d96aecfb80963988537d75feeebb7accca9869bc1b; tools/b1d_adapter.py sha256:47d185ed1f43ce378c405be8d18ae359afde6165ca5e2aee268b78c36ee420a3; tools/b1d_publish.py sha256:90592110cda18bd10313cb827a5afe1f547cb19d055a944c10905cb9a4b969b3 @ 6b64fb3e770bf09d8167e5b5443172ec14bfa2e6; tools/b1d_run_rows.py record sha256:f2a35ad5f25dc902ef688031d0bc0cfa6a7bcf0c05d54730e320d5d66909fe90 @ 6b64fb3e770bf09d8167e5b5443172ec14bfa2e6; tools/b1d_run_rows.py record sha256:019b3185d3294e56078e2f5cf9b5df1ed8c5196fd154ec1cafba9d66736cb6c2 @ 6b64fb3e770bf09d8167e5b5443172ec14bfa2e6; tools/b1d_run_rows.py record sha256:cb4b2ca36fbeafc719c5d77531a2710ef67099156cd9facd22369f25e1feddbd @ 6b64fb3e770bf09d8167e5b5443172ec14bfa2e6; tools/b1d_run_rows.py record sha256:4a9fd763c077543a8ef770155bf58b788382fbb42a745f151463f571d8d77a97 @ 6b64fb3e770bf09d8167e5b5443172ec14bfa2e6.
- Column **SST**: fitted-row labels SST; tools/b1d_run_rows.py record sha256:4c979306e7db9a60eb67322717da9dc9776f41daf94b0cb5ff655b6b4df152f7; tools/b1d_adapter.py sha256:47d185ed1f43ce378c405be8d18ae359afde6165ca5e2aee268b78c36ee420a3; tools/b1d_publish.py sha256:90592110cda18bd10313cb827a5afe1f547cb19d055a944c10905cb9a4b969b3 @ 0ab6ea42d8f7ebd01e066bf7a30e380644b2c346; tools/b1d_run_rows.py record sha256:076bea450981d9a2b9362f10a93cc12b9c33ee1314f0259c484e9b5847876cd5 @ 0ab6ea42d8f7ebd01e066bf7a30e380644b2c346; tools/b1d_run_rows.py record sha256:fc977aedcaf196cbcb265b028a0db91c138ae5b960470d365764e3ddb90227f8 @ 0ab6ea42d8f7ebd01e066bf7a30e380644b2c346; tools/b1d_run_rows.py record sha256:85e4a9d9545d1972ed56ebb464c81c5a819cda716a5245f6161b0ddb0cf66439 @ 0ab6ea42d8f7ebd01e066bf7a30e380644b2c346; tools/b1d_run_rows.py record sha256:290a111dee693bec78126c9583939cb4d3cb92f8628c081d73cb2e4d9f745420 @ 0ab6ea42d8f7ebd01e066bf7a30e380644b2c346.
- Column **Launder-Sharma k-epsilon**: fitted-row labels none declared; tools/b1d_ke_rows.py @ 7d320420014d4be8f536f5f1d2db55acd34e5635.

## Headline with F7: mean of F7 (1 of 8 families), partial: F1, F2, F3, F4, F5, F6, F8 left out (wall-bounded 1-D)

| column | headline | rows passed in these families |
|---|---|---|
| S-A | 12.5% | 1 of 5 |
| k-omega 2006 | 75.0% | 4 of 5 |
| SST | 75.0% | 4 of 5 |
| Launder-Sharma k-epsilon | 75.0% | 4 of 5 |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: none.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 0a42de40c7754c9298e732332b81f3ea04d4599b03df9e6ea44865ed10f7870f; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Headline without F7: not available, partial: F1, F2, F3, F4, F5, F6, F8 left out

no family has all its rows run for every column.

## Family scores [rows passed] (wall-bounded 1-D)

| family | S-A | k-omega 2006 | SST | Launder-Sharma k-epsilon |
|---|---|---|---|---|
| F1 pressure-driven | — [0/35] | — [0/35] | — [0/35] | — [0/35] |
| F2 shear-driven | — [0/22] | — [0/22] | — [0/22] | — [0/22] |
| F3 rotation, curvature | — [0/27] | — [0/27] | — [0/27] | — [0/27] |
| F4 transpiration | — [0/2] | — [0/2] | — [0/2] | — [0/2] |
| F5 roughness | — [0/13] | — [0/13] | — [0/13] | — [0/13] |
| F6 supersonic | — [0/7] | — [0/7] | — [0/7] | — [0/7] |
| F7 free shear [calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known] | 12.5% [1/5] | 75.0% [4/5] | 75.0% [4/5] | 75.0% [4/5] |
| F8 accelerating layer | — [0/6] | — [0/6] | — [0/6] | — [0/6] |

*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*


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
*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: none.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 0a42de40c7754c9298e732332b81f3ea04d4599b03df9e6ea44865ed10f7870f; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Flow scores [rows passed] (wall-bounded 1-D)

| family | flow | S-A | k-omega 2006 | SST | Launder-Sharma k-epsilon |
|---|---|---|---|---|---|
| F1 | channel | — [0 of 5 run] | — [0 of 5 run] | — [0 of 5 run] | — [0 of 5 run] |
| F1 | pipe | — [0 of 12 run] | — [0 of 12 run] | — [0 of 12 run] | — [0 of 12 run] |
| F1 | open_channel | — [0 of 6 run] | — [0 of 6 run] | — [0 of 6 run] | — [0 of 6 run] |
| F1 | annulus_axial | — [0 of 12 run] | — [0 of 12 run] | — [0 of 12 run] | — [0 of 12 run] |
| F2 | couette | — [0 of 6 run] | — [0 of 6 run] | — [0 of 6 run] | — [0 of 6 run] |
| F2 | couette_poiseuille | — [0 of 16 run] | — [0 of 16 run] | — [0 of 16 run] | — [0 of 16 run] |
| F3 | rotating_channel | — [0 of 12 run] | — [0 of 12 run] | — [0 of 12 run] | — [0 of 12 run] |
| F3 | rotating_pipe | — [0 of 5 run] | — [0 of 5 run] | — [0 of 5 run] | — [0 of 5 run] |
| F3 | curved_channel | — [0 of 10 run] | — [0 of 10 run] | — [0 of 10 run] | — [0 of 10 run] |
| F4 | injection_suction | — [0 of 2 run] | — [0 of 2 run] | — [0 of 2 run] | — [0 of 2 run] |
| F5 | rough_wall | — [0 of 7 run] | — [0 of 7 run] | — [0 of 7 run] | — [0 of 7 run] |
| F5 | rough_wall_transitional | — [0 of 6 run] | — [0 of 6 run] | — [0 of 6 run] | — [0 of 6 run] |
| F6 | compressible_channel | — [0 of 4 run] | — [0 of 4 run] | — [0 of 4 run] | — [0 of 4 run] |
| F6 | compressible_pipe | — [0 of 3 run] | — [0 of 3 run] | — [0 of 3 run] | — [0 of 3 run] |
| F7 | plane_jet | 0.0% [0/1] | 100.0% [1/1] | 100.0% [1/1] | 100.0% [1/1] |
| F7 | round_jet | 0.0% [0/1] | 100.0% [1/1] | 0.0% [0/1] | 0.0% [0/1] |
| F7 | plane_wake | 0.0% [0/1] | 0.0% [0/1] | 100.0% [1/1] | 100.0% [1/1] |
| F7 | mixing_layer | 50.0% [1/2] | 100.0% [2/2] | 100.0% [2/2] | 100.0% [2/2] |
| F8 | sink_flow | — [0 of 6 run] | — [0 of 6 run] | — [0 of 6 run] | — [0 of 6 run] |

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
*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: none.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 0a42de40c7754c9298e732332b81f3ea04d4599b03df9e6ea44865ed10f7870f; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed at w/2 / w / 2w (wall-bounded 1-D)

| family | S-A | k-omega 2006 | SST | Launder-Sharma k-epsilon |
|---|---|---|---|---|
| F1 | 0 / 0 / 0 of 35 (0 run) | 0 / 0 / 0 of 35 (0 run) | 0 / 0 / 0 of 35 (0 run) | 0 / 0 / 0 of 35 (0 run) |
| F2 | 0 / 0 / 0 of 22 (0 run) | 0 / 0 / 0 of 22 (0 run) | 0 / 0 / 0 of 22 (0 run) | 0 / 0 / 0 of 22 (0 run) |
| F3 | 0 / 0 / 0 of 27 (0 run) | 0 / 0 / 0 of 27 (0 run) | 0 / 0 / 0 of 27 (0 run) | 0 / 0 / 0 of 27 (0 run) |
| F4 | 0 / 0 / 0 of 2 (0 run) | 0 / 0 / 0 of 2 (0 run) | 0 / 0 / 0 of 2 (0 run) | 0 / 0 / 0 of 2 (0 run) |
| F5 | 0 / 0 / 0 of 13 (0 run) | 0 / 0 / 0 of 13 (0 run) | 0 / 0 / 0 of 13 (0 run) | 0 / 0 / 0 of 13 (0 run) |
| F6 | 0 / 0 / 0 of 7 (0 run) | 0 / 0 / 0 of 7 (0 run) | 0 / 0 / 0 of 7 (0 run) | 0 / 0 / 0 of 7 (0 run) |
| F7 | 1 / 1 / 4 of 5 (5 run) | 3 / 4 / 5 of 5 (5 run) | 1 / 4 / 4 of 5 (5 run) | 2 / 4 / 4 of 5 (5 run) |
| F8 | 0 / 0 / 0 of 6 (0 run) | 0 / 0 / 0 of 6 (0 run) | 0 / 0 / 0 of 6 (0 run) | 0 / 0 / 0 of 6 (0 run) |
| all | 1 / 1 / 4 of 117 (5 run) | 3 / 4 / 5 of 117 (5 run) | 1 / 4 / 4 of 117 (5 run) | 2 / 4 / 4 of 117 (5 run) |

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
*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: none.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 0a42de40c7754c9298e732332b81f3ea04d4599b03df9e6ea44865ed10f7870f; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed, fitted rows counted apart (wall-bounded 1-D)

| family | rows | S-A | k-omega 2006 | SST | Launder-Sharma k-epsilon |
|---|---|---|---|---|---|
| F1 | not known | 0 of 35 (0 run) | 0 of 35 (0 run) | 0 of 35 (0 run) | — |
| F1 | no label | — | — | — | 0 of 35 (0 run) |
| F2 | not known | 0 of 22 (0 run) | 0 of 22 (0 run) | 0 of 22 (0 run) | — |
| F2 | no label | — | — | — | 0 of 22 (0 run) |
| F3 | not known | 0 of 27 (0 run) | 0 of 27 (0 run) | 0 of 27 (0 run) | — |
| F3 | no label | — | — | — | 0 of 27 (0 run) |
| F4 | not known | 0 of 2 (0 run) | 0 of 2 (0 run) | 0 of 2 (0 run) | — |
| F4 | no label | — | — | — | 0 of 2 (0 run) |
| F5 | fitted | — | 0 of 13 (0 run) | 0 of 13 (0 run) | — |
| F5 | not known | 0 of 13 (0 run) | — | — | — |
| F5 | no label | — | — | — | 0 of 13 (0 run) |
| F6 | not known | 0 of 7 (0 run) | 0 of 7 (0 run) | 0 of 7 (0 run) | — |
| F6 | no label | — | — | — | 0 of 7 (0 run) |
| F7 | fitted | 1 of 5 (5 run) | 4 of 5 (5 run) | — | — |
| F7 | not known | — | — | 4 of 5 (5 run) | — |
| F7 | no label | — | — | — | 4 of 5 (5 run) |
| F8 | not known | 0 of 6 (0 run) | 0 of 6 (0 run) | 0 of 6 (0 run) | — |
| F8 | no label | — | — | — | 0 of 6 (0 run) |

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
*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: none.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 0a42de40c7754c9298e732332b81f3ea04d4599b03df9e6ea44865ed10f7870f; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Solver checks 1 and 2 of SPEC section 8 (wall-bounded 1-D)

| flow | column | laminar exact solution | manufactured solution |
|---|---|---|---|
| channel | S-A | not done (no log) | not done (no log) |
| channel | k-omega 2006 | not done (no log) | not done (no log) |
| channel | SST | not done (no log) | not done (no log) |
| channel | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| pipe | S-A | not done (no log) | not done (no log) |
| pipe | k-omega 2006 | not done (no log) | not done (no log) |
| pipe | SST | not done (no log) | not done (no log) |
| pipe | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| open_channel | S-A | not done (no log) | not done (no log) |
| open_channel | k-omega 2006 | not done (no log) | not done (no log) |
| open_channel | SST | not done (no log) | not done (no log) |
| open_channel | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| annulus_axial | S-A | not done (no log) | not done (no log) |
| annulus_axial | k-omega 2006 | not done (no log) | not done (no log) |
| annulus_axial | SST | not done (no log) | not done (no log) |
| annulus_axial | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| couette | S-A | not done (no log) | not done (no log) |
| couette | k-omega 2006 | not done (no log) | not done (no log) |
| couette | SST | not done (no log) | not done (no log) |
| couette | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| couette_poiseuille | S-A | not done (no log) | not done (no log) |
| couette_poiseuille | k-omega 2006 | not done (no log) | not done (no log) |
| couette_poiseuille | SST | not done (no log) | not done (no log) |
| couette_poiseuille | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| rotating_channel | S-A | not done (no log) | not done (no log) |
| rotating_channel | k-omega 2006 | not done (no log) | not done (no log) |
| rotating_channel | SST | not done (no log) | not done (no log) |
| rotating_channel | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| rotating_pipe | S-A | not done (no log) | not done (no log) |
| rotating_pipe | k-omega 2006 | not done (no log) | not done (no log) |
| rotating_pipe | SST | not done (no log) | not done (no log) |
| rotating_pipe | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| curved_channel | S-A | not done (no log) | not done (no log) |
| curved_channel | k-omega 2006 | not done (no log) | not done (no log) |
| curved_channel | SST | not done (no log) | not done (no log) |
| curved_channel | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| injection_suction | S-A | not done (no log) | not done (no log) |
| injection_suction | k-omega 2006 | not done (no log) | not done (no log) |
| injection_suction | SST | not done (no log) | not done (no log) |
| injection_suction | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| rough_wall | S-A | not done (no log) | not done (no log) |
| rough_wall | k-omega 2006 | not done (no log) | not done (no log) |
| rough_wall | SST | not done (no log) | not done (no log) |
| rough_wall | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| rough_wall_transitional | S-A | not done (no log) | not done (no log) |
| rough_wall_transitional | k-omega 2006 | not done (no log) | not done (no log) |
| rough_wall_transitional | SST | not done (no log) | not done (no log) |
| rough_wall_transitional | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| compressible_channel | S-A | not done (no log) | not done (no log) |
| compressible_channel | k-omega 2006 | not done (no log) | not done (no log) |
| compressible_channel | SST | not done (no log) | not done (no log) |
| compressible_channel | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| compressible_pipe | S-A | not done (no log) | not done (no log) |
| compressible_pipe | k-omega 2006 | not done (no log) | not done (no log) |
| compressible_pipe | SST | not done (no log) | not done (no log) |
| compressible_pipe | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |
| plane_jet | S-A | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_solver_free_mms.log, validation/turbmom_b1d_solver_free_mms_limiters.log, validation/turbmom_b1d_solver_free_mms3.log; reports/turbmom_ops/judge/b1d_solver_free_diffcheck.md) |
| plane_jet | k-omega 2006 | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_solver_free_mms.log, validation/turbmom_b1d_solver_free_mms_limiters.log, validation/turbmom_b1d_solver_free_mms3.log; reports/turbmom_ops/judge/b1d_solver_free_diffcheck.md) |
| plane_jet | SST | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_solver_free_mms.log, validation/turbmom_b1d_solver_free_mms_limiters.log, validation/turbmom_b1d_solver_free_mms3.log; reports/turbmom_ops/judge/b1d_solver_free_diffcheck.md) |
| plane_jet | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_ke_free_mms.log) |
| round_jet | S-A | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_solver_free_mms.log, validation/turbmom_b1d_solver_free_mms_limiters.log, validation/turbmom_b1d_solver_free_mms3.log; reports/turbmom_ops/judge/b1d_solver_free_diffcheck.md) |
| round_jet | k-omega 2006 | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_solver_free_mms.log, validation/turbmom_b1d_solver_free_mms_limiters.log, validation/turbmom_b1d_solver_free_mms3.log; reports/turbmom_ops/judge/b1d_solver_free_diffcheck.md) |
| round_jet | SST | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_solver_free_mms.log, validation/turbmom_b1d_solver_free_mms_limiters.log, validation/turbmom_b1d_solver_free_mms3.log; reports/turbmom_ops/judge/b1d_solver_free_diffcheck.md) |
| round_jet | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_ke_free_mms.log) |
| plane_wake | S-A | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_solver_free_mms.log, validation/turbmom_b1d_solver_free_mms_limiters.log, validation/turbmom_b1d_solver_free_mms3.log; reports/turbmom_ops/judge/b1d_solver_free_diffcheck.md) |
| plane_wake | k-omega 2006 | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_solver_free_mms.log, validation/turbmom_b1d_solver_free_mms_limiters.log, validation/turbmom_b1d_solver_free_mms3.log; reports/turbmom_ops/judge/b1d_solver_free_diffcheck.md) |
| plane_wake | SST | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_solver_free_mms.log, validation/turbmom_b1d_solver_free_mms_limiters.log, validation/turbmom_b1d_solver_free_mms3.log; reports/turbmom_ops/judge/b1d_solver_free_diffcheck.md) |
| plane_wake | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_ke_free_mms.log) |
| mixing_layer | S-A | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_solver_free_mms.log, validation/turbmom_b1d_solver_free_mms_limiters.log, validation/turbmom_b1d_solver_free_mms3.log; reports/turbmom_ops/judge/b1d_solver_free_diffcheck.md) |
| mixing_layer | k-omega 2006 | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_solver_free_mms.log, validation/turbmom_b1d_solver_free_mms_limiters.log, validation/turbmom_b1d_solver_free_mms3.log; reports/turbmom_ops/judge/b1d_solver_free_diffcheck.md) |
| mixing_layer | SST | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_solver_free_mms.log, validation/turbmom_b1d_solver_free_mms_limiters.log, validation/turbmom_b1d_solver_free_mms3.log; reports/turbmom_ops/judge/b1d_solver_free_diffcheck.md) |
| mixing_layer | Launder-Sharma k-epsilon | pass (validation/turbmom_b1d_solver_free_exact.log) | pass (validation/turbmom_b1d_ke_free_mms.log) |
| sink_flow | S-A | not done (no log) | not done (no log) |
| sink_flow | k-omega 2006 | not done (no log) | not done (no log) |
| sink_flow | SST | not done (no log) | not done (no log) |
| sink_flow | Launder-Sharma k-epsilon | not done (no log) | not done (no log) |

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
*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: none.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 0a42de40c7754c9298e732332b81f3ea04d4599b03df9e6ea44865ed10f7870f; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Scored rows: S-A (wall-bounded 1-D)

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
| rough_pipe.lambda.rk15.logRe6.006 | 0.060256 | 2.00% | not run | — | — / — | — | no answer given | none given |
| rough_pipe.lambda.rk30.6.logRe6.000 | 0.0456037 | 2.00% | not run | — | — / — | — | no answer given | none given |
| rough_pipe.lambda.rk60.logRe5.962 | 0.0358922 | 2.00% | not run | — | — / — | — | no answer given | none given |
| rough_pipe.lambda.rk126.logRe5.970 | 0.028119 | 2.00% | not run | — | — / — | — | no answer given | none given |
| rough_pipe.lambda.rk252.logRe5.991 | 0.0235288 | 2.00% | not run | — | — / — | — | no answer given | none given |
| rough_channel.dU.Retau750.kplus75 | 7.98606 | 0.799 U+ | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
| rough_channel.dU.Retau1000.kplus100 | 8.89536 | 0.890 U+ | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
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
| free_shear.S.plane_jet | 0.105 | 22.07% | fail | 0.143555 | 0.143555 / 0.143555 | +36.72% | near; fitted | none given |
| free_shear.S.round_jet | 0.091 | 12.95% | fail | 0.256528 | 0.256528 / 0.256528 | +181.90% | fitted | none given |
| free_shear.S.plane_wake | 0.0812821 | 30.32% | fail | 0.116332 | 0.116332 / 0.116332 | +43.12% | near; fitted; wide band | none given |
| free_shear.S.mixing_r0 | 0.0839068 | 20.00% | pass | 0.0829547 | 0.0829547 / 0.0829547 | -1.13% | fitted | none given |
| free_shear.S.mixing_r06 | 0.0838512 | 20.08% | fail | 0.0654398 | 0.0654398 / 0.0654398 | -21.96% | near; fitted | none given |
| rough_channel.dU_trans.barros_p05.pt06 | 0.955 | 0.150 U+ | not run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper; no answer given | none given |
| rough_channel.dU_trans.barros_p15.pt26 | 1.738 | 0.150 U+ | not run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper; no answer given | none given |
| rough_channel.dU_trans.grit.Retau180.kplus15 | 2.12 | 0.300 U+ | not run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; no answer given | none given |
| rough_channel.dU_trans.graphite.Retau90.kplus15 | 3.43 | 0.300 U+ | not run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; Re_tau 90: the row also tests the model's smooth channel near relaminarisation; k_s/delta = 0.22: outer-layer similarity doubtful; no answer given | none given |
| rough_channel.dU_trans.grit.Retau240.kplus40 | 5.28 | 0.300 U+ | not run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.14: outer-layer similarity doubtful; no answer given | none given |
| rough_channel.dU_trans.graphite.Retau240.kplus40 | 5.93 | 0.300 U+ | not run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.22: outer-layer similarity doubtful; no answer given | none given |

*free_shear.S.mixing_r0: r = 0 was not compared: the second code does not settle there.*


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
*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: none.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 0a42de40c7754c9298e732332b81f3ea04d4599b03df9e6ea44865ed10f7870f; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Reported rows, never counted: S-A (wall-bounded 1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| cp_corenflos.Retau_fixed.couette_type.typcou4 | 114.84 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| cp_corenflos.Retau_moving.couette_type.typcou4 | 114.84 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| free_shear.S.round_wake | 0.473 | 43.55% | not run | — | — / — | — | wide band; no answer given | none given |
| free_shear.S.mixing_r09 | 0.123702 | none | not run | — | — / — | — | fitted; no answer given | none given |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.round_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: none.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 0a42de40c7754c9298e732332b81f3ea04d4599b03df9e6ea44865ed10f7870f; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Scored rows: k-omega 2006 (wall-bounded 1-D)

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
| rough_pipe.lambda.rk15.logRe6.006 | 0.060256 | 2.00% | not run | — | — / — | — | fitted; extrapolation of the roughness condition; no answer given | none given |
| rough_pipe.lambda.rk30.6.logRe6.000 | 0.0456037 | 2.00% | not run | — | — / — | — | fitted; extrapolation of the roughness condition; no answer given | none given |
| rough_pipe.lambda.rk60.logRe5.962 | 0.0358922 | 2.00% | not run | — | — / — | — | fitted; extrapolation of the roughness condition; no answer given | none given |
| rough_pipe.lambda.rk126.logRe5.970 | 0.028119 | 2.00% | not run | — | — / — | — | fitted; no answer given | none given |
| rough_pipe.lambda.rk252.logRe5.991 | 0.0235288 | 2.00% | not run | — | — / — | — | fitted; no answer given | none given |
| rough_channel.dU.Retau750.kplus75 | 7.98606 | 0.799 U+ | not run | — | — / — | — | fitted; second route does not test the scored number; no answer given | none given |
| rough_channel.dU.Retau1000.kplus100 | 8.89536 | 0.890 U+ | not run | — | — / — | — | fitted; second route does not test the scored number; no answer given | none given |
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
| free_shear.S.plane_jet | 0.105 | 22.07% | pass | 0.107214 | 0.107214 / 0.107214 | +2.11% | fitted | none given |
| free_shear.S.round_jet | 0.091 | 12.95% | pass | 0.0945276 | 0.0945276 / 0.0945276 | +3.88% | fitted | none given |
| free_shear.S.plane_wake | 0.0812821 | 30.32% | fail | 0.110488 | 0.110488 / 0.110488 | +35.93% | near; fitted; wide band | none given |
| free_shear.S.mixing_r0 | 0.0839068 | 20.00% | pass | 0.0825144 | 0.0825144 / 0.0825144 | -1.66% | fitted | none given |
| free_shear.S.mixing_r06 | 0.0838512 | 20.08% | pass | 0.068494 | 0.068494 / 0.068494 | -18.31% | fitted | none given |
| rough_channel.dU_trans.barros_p05.pt06 | 0.955 | 0.150 U+ | not run | — | — / — | — | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper; no answer given | none given |
| rough_channel.dU_trans.barros_p15.pt26 | 1.738 | 0.150 U+ | not run | — | — / — | — | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper; no answer given | none given |
| rough_channel.dU_trans.grit.Retau180.kplus15 | 2.12 | 0.300 U+ | not run | — | — / — | — | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; no answer given | none given |
| rough_channel.dU_trans.graphite.Retau90.kplus15 | 3.43 | 0.300 U+ | not run | — | — / — | — | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; Re_tau 90: the row also tests the model's smooth channel near relaminarisation; k_s/delta = 0.22: outer-layer similarity doubtful; no answer given | none given |
| rough_channel.dU_trans.grit.Retau240.kplus40 | 5.28 | 0.300 U+ | not run | — | — / — | — | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.14: outer-layer similarity doubtful; no answer given | none given |
| rough_channel.dU_trans.graphite.Retau240.kplus40 | 5.93 | 0.300 U+ | not run | — | — / — | — | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.22: outer-layer similarity doubtful; no answer given | none given |

*free_shear.S.mixing_r0: r = 0 was not compared: the second code does not settle there.*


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
*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: none.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 0a42de40c7754c9298e732332b81f3ea04d4599b03df9e6ea44865ed10f7870f; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Reported rows, never counted: k-omega 2006 (wall-bounded 1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| cp_corenflos.Retau_fixed.couette_type.typcou4 | 114.84 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| cp_corenflos.Retau_moving.couette_type.typcou4 | 114.84 | 1.00% | not run | — | — / — | — | no second route; no answer given | none given |
| free_shear.S.round_wake | 0.473 | 43.55% | not run | — | — / — | — | wide band; no answer given | none given |
| free_shear.S.mixing_r09 | 0.123702 | none | not run | — | — / — | — | fitted; no answer given | none given |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.round_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: none.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 0a42de40c7754c9298e732332b81f3ea04d4599b03df9e6ea44865ed10f7870f; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Scored rows: SST (wall-bounded 1-D)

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
| rough_pipe.lambda.rk15.logRe6.006 | 0.060256 | 2.00% | not run | — | — / — | — | fitted; extrapolation of the roughness condition; no answer given | none given |
| rough_pipe.lambda.rk30.6.logRe6.000 | 0.0456037 | 2.00% | not run | — | — / — | — | fitted; extrapolation of the roughness condition; no answer given | none given |
| rough_pipe.lambda.rk60.logRe5.962 | 0.0358922 | 2.00% | not run | — | — / — | — | fitted; extrapolation of the roughness condition; no answer given | none given |
| rough_pipe.lambda.rk126.logRe5.970 | 0.028119 | 2.00% | not run | — | — / — | — | fitted; no answer given | none given |
| rough_pipe.lambda.rk252.logRe5.991 | 0.0235288 | 2.00% | not run | — | — / — | — | fitted; no answer given | none given |
| rough_channel.dU.Retau750.kplus75 | 7.98606 | 0.799 U+ | not run | — | — / — | — | fitted; second route does not test the scored number; no answer given | none given |
| rough_channel.dU.Retau1000.kplus100 | 8.89536 | 0.890 U+ | not run | — | — / — | — | fitted; second route does not test the scored number; no answer given | none given |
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
| free_shear.S.plane_jet | 0.105 | 22.07% | pass | 0.110351 | 0.110351 / 0.110351 | +5.10% |  | none given |
| free_shear.S.round_jet | 0.091 | 12.95% | fail | 0.126219 | 0.126219 / 0.126219 | +38.70% |  | none given |
| free_shear.S.plane_wake | 0.0812821 | 30.32% | pass | 0.0622273 | 0.0622273 / 0.0622273 | -23.44% | wide band | none given |
| free_shear.S.mixing_r0 | 0.0839068 | 20.00% | pass | 0.0745192 | 0.0745192 / 0.0745192 | -11.19% |  | none given |
| free_shear.S.mixing_r06 | 0.0838512 | 20.08% | pass | 0.0694855 | 0.0694855 / 0.0694855 | -17.13% |  | none given |
| rough_channel.dU_trans.barros_p05.pt06 | 0.955 | 0.150 U+ | not run | — | — / — | — | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper; no answer given | none given |
| rough_channel.dU_trans.barros_p15.pt26 | 1.738 | 0.150 U+ | not run | — | — / — | — | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper; no answer given | none given |
| rough_channel.dU_trans.grit.Retau180.kplus15 | 2.12 | 0.300 U+ | not run | — | — / — | — | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; no answer given | none given |
| rough_channel.dU_trans.graphite.Retau90.kplus15 | 3.43 | 0.300 U+ | not run | — | — / — | — | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; Re_tau 90: the row also tests the model's smooth channel near relaminarisation; k_s/delta = 0.22: outer-layer similarity doubtful; no answer given | none given |
| rough_channel.dU_trans.grit.Retau240.kplus40 | 5.28 | 0.300 U+ | not run | — | — / — | — | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.14: outer-layer similarity doubtful; no answer given | none given |
| rough_channel.dU_trans.graphite.Retau240.kplus40 | 5.93 | 0.300 U+ | not run | — | — / — | — | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.22: outer-layer similarity doubtful; no answer given | none given |

*free_shear.S.mixing_r0: r = 0 was not compared: the second code does not settle there.*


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
*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: none.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 0a42de40c7754c9298e732332b81f3ea04d4599b03df9e6ea44865ed10f7870f; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Reported rows, never counted: SST (wall-bounded 1-D)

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
*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: none.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 0a42de40c7754c9298e732332b81f3ea04d4599b03df9e6ea44865ed10f7870f; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Scored rows: Launder-Sharma k-epsilon (wall-bounded 1-D)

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
| rough_pipe.lambda.rk15.logRe6.006 | 0.060256 | 2.00% | not run | — | — / — | — | no answer given | none given |
| rough_pipe.lambda.rk30.6.logRe6.000 | 0.0456037 | 2.00% | not run | — | — / — | — | no answer given | none given |
| rough_pipe.lambda.rk60.logRe5.962 | 0.0358922 | 2.00% | not run | — | — / — | — | no answer given | none given |
| rough_pipe.lambda.rk126.logRe5.970 | 0.028119 | 2.00% | not run | — | — / — | — | no answer given | none given |
| rough_pipe.lambda.rk252.logRe5.991 | 0.0235288 | 2.00% | not run | — | — / — | — | no answer given | none given |
| rough_channel.dU.Retau750.kplus75 | 7.98606 | 0.799 U+ | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
| rough_channel.dU.Retau1000.kplus100 | 8.89536 | 0.890 U+ | not run | — | — / — | — | second route does not test the scored number; no answer given | none given |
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
| free_shear.S.plane_jet | 0.105 | 22.07% | pass | 0.107998 | 0.107998 / 0.107998 | +2.86% |  | none given |
| free_shear.S.round_jet | 0.091 | 12.95% | fail | 0.119869 | 0.119869 / 0.119869 | +31.72% |  | none given |
| free_shear.S.plane_wake | 0.0812821 | 30.32% | pass | 0.0634577 | 0.0634577 / 0.0634577 | -21.93% | wide band | none given |
| free_shear.S.mixing_r0 | 0.0839068 | 20.00% | pass | 0.075647 | 0.075647 / 0.075647 | -9.84% |  | none given |
| free_shear.S.mixing_r06 | 0.0838512 | 20.08% | pass | 0.0695162 | 0.0695162 / 0.0695162 | -17.10% |  | none given |
| rough_channel.dU_trans.barros_p05.pt06 | 0.955 | 0.150 U+ | not run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper; no answer given | none given |
| rough_channel.dU_trans.barros_p15.pt26 | 1.738 | 0.150 U+ | not run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper; no answer given | none given |
| rough_channel.dU_trans.grit.Retau180.kplus15 | 2.12 | 0.300 U+ | not run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; no answer given | none given |
| rough_channel.dU_trans.graphite.Retau90.kplus15 | 3.43 | 0.300 U+ | not run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; Re_tau 90: the row also tests the model's smooth channel near relaminarisation; k_s/delta = 0.22: outer-layer similarity doubtful; no answer given | none given |
| rough_channel.dU_trans.grit.Retau240.kplus40 | 5.28 | 0.300 U+ | not run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.14: outer-layer similarity doubtful; no answer given | none given |
| rough_channel.dU_trans.graphite.Retau240.kplus40 | 5.93 | 0.300 U+ | not run | — | — / — | — | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.22: outer-layer similarity doubtful; no answer given | none given |

*free_shear.S.mixing_r0: r = 0 was not compared: the second code does not settle there.*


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
*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: none.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 0a42de40c7754c9298e732332b81f3ea04d4599b03df9e6ea44865ed10f7870f; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Reported rows, never counted: Launder-Sharma k-epsilon (wall-bounded 1-D)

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
*Added beside the F7 heading: for the column Launder-Sharma k-epsilon the calibration of F7 is unknown.*
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: none.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 0a42de40c7754c9298e732332b81f3ea04d4599b03df9e6ea44865ed10f7870f; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

