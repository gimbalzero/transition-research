# B1D: Launder-Sharma k-epsilon

- Column: Launder-Sharma k-epsilon, a further yardstick. It is not one of SPEC section 7's reference models. Page: reports/turbmom_ops/b1d/baseline_ke.md. Published constants, no correction, nothing tuned.
- Rows and limits are those of the second edition of SPEC (section 12): the Corenflos Couette-type case is set aside (reported, not scored).
- Rough-wall rows read "cannot run", a fail: the model as published has no roughness condition.
- Injection/suction reads "not run": not verified, held back from this run (baseline_ke.md section 12).
- Free shear reads "not run": not part of this run. Without it the table is wall-bounded 1-D.
- The second code is this column's own, written from the model page by another session: validation/turbmom_b1d_ke_compare.log.
- The E term of rows solved in r is read with the normal derivative (scored). The value with the tensor form of E is printed beside such rows and never scored; it lowers an annulus's inner C_f by up to 5.5 % (off-row).
- Strain alone enters this model, so the rotating flows do not depend on the frame: no inertial-frame value differs.
- No rotation term: the model's equations hold none, so a rotating channel's two walls come out equal.
- Calibration: unverified on every row. What the model's authors fitted it on was not read, and the 1974 paper itself was not obtained; F8 and the low-Reynolds-number rows of F1 may not be unseen tests of this column.
- Why F4 is held: the first code once called a state converged that was not a solution (baseline_ke.md section 13).
- The second code's free mixing layer uses floors on k and eps that the model page does not state (235 quadrature points); free shear is not part of this run.

## Faults, failures and repeats
- none listed

## channel.Ub.Re186: turbulent
- start 1 (main), grids [400, 800]: 16.99468, 17.00047
- start 2 (main), grids [400, 800]: 16.99468, 17.00047
- finer grids (main), start 1: 200: 16.97171, 400: 16.99468, 800: 17.00047, 1600: 17.00192, 3200: 17.00228
- finer grids (main), start 2: 200: 16.97171, 400: 16.99468, 800: 17.00047, 1600: 17.00192, 3200: 17.00228
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.8e-09, 400: 2.6e-10, 800: 6.9e-10, 1600: 8.5e-11, 3200: 1.7e-10
- held-row correction: {'main': 4.068160122210557e-09}
- second code, largest difference on this flow: 1.4e-05

## channel.Ub.Re547: turbulent
- start 1 (main), grids [400, 800]: 19.56218, 19.57183
- start 2 (main), grids [400, 800]: 19.56218, 19.57183
- finer grids (main), start 1: 200: 19.52401, 400: 19.56218, 800: 19.57183, 1600: 19.57425, 3200: 19.57486
- finer grids (main), start 2: 200: 19.52401, 400: 19.56218, 800: 19.57183, 1600: 19.57425, 3200: 19.57486
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 7.7e-10, 400: 3.8e-12, 800: 1.9e-11, 1600: 3.3e-10, 3200: 6.6e-10
- held-row correction: {'main': 6.24144003894325e-09}
- second code, largest difference on this flow: 1.4e-05

## channel.Ub.Re934: turbulent
- start 1 (main), grids [400, 800]: 20.81372, 20.82513
- start 2 (main), grids [400, 800]: 20.81372, 20.82513
- finer grids (main), start 1: 200: 20.76867, 400: 20.81372, 800: 20.82513, 1600: 20.82799, 3200: 20.82871
- finer grids (main), start 2: 200: 20.76867, 400: 20.81372, 800: 20.82513, 1600: 20.82799, 3200: 20.82871
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 8.2e-10, 400: 6.2e-12, 800: 1.7e-11, 1600: 3.6e-10, 3200: 2.4e-10
- held-row correction: {'main': 1.3281486063425332e-08}
- second code, largest difference on this flow: 1.4e-05

## channel.Ub.Re2004: turbulent
- start 1 (main), grids [400, 800]: 22.59, 22.60384
- start 2 (main), grids [400, 800]: 22.59, 22.60384
- finer grids (main), start 1: 200: 22.53549, 400: 22.59, 800: 22.60384, 1600: 22.60732, 3200: 22.60819
- finer grids (main), start 2: 200: 22.53549, 400: 22.59, 800: 22.60384, 1600: 22.60732, 3200: 22.60819
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 4.9e-10, 400: 3.6e-12, 800: 1.1e-11, 1600: 1.2e-10, 3200: 1.9e-10
- held-row correction: {'main': 2.6267229871751014e-09}
- second code, largest difference on this flow: 1.4e-05

## channel.Ub.Re4179: turbulent
- start 1 (main), grids [400, 800]: 24.294, 24.31018
- start 2 (main), grids [400, 800]: 24.294, 24.31018
- finer grids (main), start 1: 200: 24.23045, 400: 24.294, 800: 24.31018, 1600: 24.31424, 3200: 24.31526
- finer grids (main), start 2: 200: 24.23045, 400: 24.294, 800: 24.31018, 1600: 24.31424, 3200: 24.31526
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 3.9e-10, 400: 2.1e-12, 800: 2.6e-10, 1600: 4.2e-10, 3200: 7.6e-11
- held-row correction: {'main': 1.1646280672346587e-09}
- second code, largest difference on this flow: 1.4e-05

## pipe.Ub.Re496: turbulent
- start 1 (main), grids [400, 800]: 17.9191, 17.92685
- start 2 (main), grids [400, 800]: 17.9191, 17.92685
- finer grids (main), start 1: 200: 17.88837, 400: 17.9191, 800: 17.92685, 1600: 17.92879, 3200: 17.92928
- finer grids (main), start 2: 200: 17.88837, 400: 17.9191, 800: 17.92685, 1600: 17.92879, 3200: 17.92928
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 17.93492, 17.93492
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 6.5e-13, 400: 4.3e-12, 800: 1.8e-11, 1600: 1.1e-10, 3200: 1.9e-10
- held-row correction: {'main': 1.3227418228089665e-10}
- second code, largest difference on this flow: 3.6e-05

## pipe.Ub.Re1132: turbulent
- start 1 (main), grids [400, 800]: 19.93807, 19.9485
- start 2 (main), grids [400, 800]: 19.93807, 19.9485
- finer grids (main), start 1: 200: 19.89684, 400: 19.93807, 800: 19.9485, 1600: 19.95111, 3200: 19.95177
- finer grids (main), start 2: 200: 19.89684, 400: 19.93807, 800: 19.9485, 1600: 19.95111, 3200: 19.95177
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 19.95161, 19.95161
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 5.3e-13, 400: 5.3e-12, 800: 3.5e-10, 1600: 6.5e-11, 3200: 3.5e-10
- held-row correction: {'main': 2.9134204083845055e-09}
- second code, largest difference on this flow: 3.6e-05

## pipe.Ub.Re1972: turbulent
- start 1 (main), grids [400, 800]: 21.26754, 21.27972
- start 2 (main), grids [400, 800]: 21.26754, 21.27972
- finer grids (main), start 1: 200: 21.21944, 400: 21.26754, 800: 21.27972, 1600: 21.28278, 3200: 21.28354
- finer grids (main), start 2: 200: 21.21944, 400: 21.26754, 800: 21.27972, 1600: 21.28278, 3200: 21.28354
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 21.28143, 21.28143
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.1e-12, 400: 2.2e-12, 800: 9.2e-11, 1600: 3.2e-11, 3200: 1.6e-10
- held-row correction: {'main': 2.4708852943882823e-09}
- second code, largest difference on this flow: 3.6e-05

## pipe.Ub.Re3027: turbulent
- start 1 (main), grids [400, 800]: 22.27754, 22.29103
- start 2 (main), grids [400, 800]: 22.27754, 22.29103
- finer grids (main), start 1: 200: 22.22433, 400: 22.27754, 800: 22.29103, 1600: 22.29442, 3200: 22.29527
- finer grids (main), start 2: 200: 22.22433, 400: 22.27754, 800: 22.29103, 1600: 22.29442, 3200: 22.29527
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 22.29213, 22.29213
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 6.8e-13, 400: 1.0e-10, 800: 6.1e-11, 1600: 1.0e-10, 3200: 5.1e-11
- held-row correction: {'main': 2.682897668931891e-09}
- second code, largest difference on this flow: 3.6e-05

## pipe.Ub.Re6008: turbulent
- start 1 (main), grids [400, 800]: 23.89126, 23.90693
- start 2 (main), grids [400, 800]: 23.89126, 23.90693
- finer grids (main), start 1: 200: 23.82959, 400: 23.89126, 800: 23.90693, 1600: 23.91086, 3200: 23.91185
- finer grids (main), start 2: 200: 23.82959, 400: 23.89126, 800: 23.90693, 1600: 23.91086, 3200: 23.91185
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 23.90747, 23.90747
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.1e-12, 400: 4.2e-12, 800: 2.0e-11, 1600: 2.1e-10, 3200: 3.2e-10
- held-row correction: {'main': 5.821391242756593e-09}
- second code, largest difference on this flow: 3.6e-05

## pipe.Ub.Re12055: turbulent
- start 1 (main), grids [400, 800]: 25.51322, 25.53111
- start 2 (main), grids [400, 800]: 25.51322, 25.53111
- finer grids (main), start 1: 200: 25.44293, 400: 25.51322, 800: 25.53111, 1600: 25.53561, 3200: 25.53673
- finer grids (main), start 2: 200: 25.44293, 400: 25.51322, 800: 25.53111, 1600: 25.53561, 3200: 25.53673
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 25.53138, 25.53138
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.7e-13, 400: 3.2e-12, 800: 2.3e-10, 1600: 5.7e-11, 3200: 8.4e-10
- held-row correction: {'main': 7.228904108933001e-09}
- second code, largest difference on this flow: 3.6e-05

## superpipe.lambda.4af: turbulent
- start 1 (main), grids [800, 1600]: 0.01803839, 0.01803335
- start 2 (main), grids [800, 1600]: 0.01803839, 0.01803335
- finer grids (main), start 1: 200: 0.01813846, 400: 0.01805854, 800: 0.01803839, 1600: 0.01803335, 3200: 0.01803208
- finer grids (main), start 2: 200: 0.01813846, 400: 0.01805854, 800: 0.01803839, 1600: 0.01803335, 3200: 0.01803208
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.01803011, 0.01803011
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 9.1e-14, 400: 7.8e-12, 800: 2.1e-11, 1600: 5.0e-10, 3200: 1.3e-10
- held-row correction: {'main': 9.408415942768514e-09}
- second code, largest difference on this flow: 3.6e-05

## superpipe.lambda.8f: turbulent
- start 1 (main), grids [800, 1600]: 0.01450055, 0.01449592
- start 2 (main), grids [800, 1600]: 0.01450055, 0.01449592
- finer grids (main), start 1: 200: 0.01459197, 400: 0.01451899, 800: 0.01450055, 1600: 0.01449592, 3200: 0.01449476
- finer grids (main), start 2: 200: 0.01459197, 400: 0.01451899, 800: 0.01450055, 1600: 0.01449592, 3200: 0.01449476
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.01449512, 0.01449512
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.4e-12, 400: 2.3e-12, 800: 6.4e-12, 1600: 3.5e-10, 3200: 2.4e-10
- held-row correction: {'main': 3.2770362489170015e-09}
- second code, largest difference on this flow: 3.6e-05

## superpipe.lambda.11f: turbulent
- start 1 (main), grids [800, 1600]: 0.01254505, 0.01254074
- start 2 (main), grids [800, 1600]: 0.01254505, 0.01254074
- finer grids (main), start 1: 200: 0.01263004, 400: 0.01256221, 800: 0.01254505, 1600: 0.01254074, 3200: 0.01253966
- finer grids (main), start 2: 200: 0.01263004, 400: 0.01256221, 800: 0.01254505, 1600: 0.01254074, 3200: 0.01253966
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.01254044, 0.01254044
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 4.1e-13, 400: 4.0e-12, 800: 8.9e-12, 1600: 6.6e-10, 3200: 2.0e-10
- held-row correction: {'main': 1.3732432565634317e-08}
- second code, largest difference on this flow: 3.6e-05

## superpipe.lambda.14f: turbulent
- start 1 (main), grids [800, 1600]: 0.010804, 0.0108
- start 2 (main), grids [800, 1600]: 0.010804, 0.0108
- finer grids (main), start 1: 200: 0.01088288, 400: 0.01081996, 800: 0.010804, 1600: 0.0108, 3200: 0.01079899
- finer grids (main), start 2: 200: 0.01088288, 400: 0.01081996, 800: 0.010804, 1600: 0.0108, 3200: 0.01079899
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.01079989, 0.01079989
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 3.6e-13, 400: 3.0e-12, 800: 2.4e-11, 1600: 3.9e-10, 3200: 1.9e-10
- held-row correction: {'main': 7.039161844042396e-09}
- second code, largest difference on this flow: 3.6e-05

## superpipe.lambda.18f: turbulent
- start 1 (main), grids [800, 1600]: 0.009022742, 0.009019087
- start 2 (main), grids [800, 1600]: 0.009022742, 0.009019087
- finer grids (main), start 1: 200: 0.009094518, 400: 0.009037292, 800: 0.009022742, 1600: 0.009019087, 3200: 0.009018171
- finer grids (main), start 2: 200: 0.009094518, 400: 0.009037292, 800: 0.009022742, 1600: 0.009019087, 3200: 0.009018171
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.00901906, 0.00901906
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 9.1e-13, 400: 2.7e-12, 800: 1.7e-12, 1600: 5.1e-10, 3200: 8.1e-11
- held-row correction: {'main': 4.3683710922510736e-09}
- second code, largest difference on this flow: 3.6e-05

## superpipe.lambda.21f: turbulent
- start 1 (main), grids [800, 1600]: 0.008022729, 0.008019275
- start 2 (main), grids [800, 1600]: 0.008022729, 0.008019275
- finer grids (main), start 1: 200: 0.008090413, 400: 0.00803647, 800: 0.008022729, 1600: 0.008019275, 3200: 0.00801841
- finer grids (main), start 2: 200: 0.008090413, 400: 0.00803647, 800: 0.008022729, 1600: 0.008019275, 3200: 0.00801841
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.008019265, 0.008019265
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 5.2e-13, 400: 2.6e-12, 800: 2.3e-12, 1600: 9.0e-10, 3200: 2.6e-10
- held-row correction: {'main': 1.8201734785636033e-08}
- second code, largest difference on this flow: 3.6e-05

## open_channel.Ub.Re181: turbulent
- start 1 (main), grids [400, 800]: 16.76825, 16.77272
- start 2 (main), grids [400, 800]: 16.76825, 16.77272
- finer grids (main), start 1: 200: 16.75046, 400: 16.76825, 800: 16.77272, 1600: 16.77384, 3200: 16.77412
- finer grids (main), start 2: 200: 16.75046, 400: 16.76825, 800: 16.77272, 1600: 16.77384, 3200: 16.77412
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 3.4e-12, 400: 5.9e-12, 800: 2.7e-10, 1600: 2.1e-10, 3200: 9.7e-10
- held-row correction: {'main': 2.133451043850697e-09}
- second code, largest difference on this flow: 1.4e-05

## open_channel.Ub.Re541: turbulent
- start 1 (main), grids [400, 800]: 19.42188, 19.42995
- start 2 (main), grids [400, 800]: 19.42188, 19.42995
- finer grids (main), start 1: 200: 19.38986, 400: 19.42188, 800: 19.42995, 1600: 19.43198, 3200: 19.43248
- finer grids (main), start 2: 200: 19.38986, 400: 19.42188, 800: 19.42995, 1600: 19.43198, 3200: 19.43248
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.2e-12, 400: 1.4e-11, 800: 9.5e-12, 1600: 1.8e-10, 3200: 2.0e-10
- held-row correction: {'main': 1.7247797886576854e-09}
- second code, largest difference on this flow: 1.4e-05

## open_channel.Ub.Re994: turbulent
- start 1 (main), grids [400, 800]: 20.87372, 20.88374
- start 2 (main), grids [400, 800]: 20.87372, 20.88374
- finer grids (main), start 1: 200: 20.83406, 400: 20.87372, 800: 20.88374, 1600: 20.88625, 3200: 20.88688
- finer grids (main), start 2: 200: 20.83406, 400: 20.87372, 800: 20.88374, 1600: 20.88625, 3200: 20.88688
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.9e-12, 400: 6.8e-12, 800: 2.8e-11, 1600: 5.3e-11, 3200: 5.5e-10
- held-row correction: {'main': 7.909414770820299e-09}
- second code, largest difference on this flow: 1.4e-05

## open_channel.Ub.Re1996: turbulent
- start 1 (main), grids [400, 800]: 22.51332, 22.52549
- start 2 (main), grids [400, 800]: 22.51332, 22.52549
- finer grids (main), start 1: 200: 22.46526, 400: 22.51332, 800: 22.52549, 1600: 22.52854, 3200: 22.52931
- finer grids (main), start 2: 200: 22.46526, 400: 22.51332, 800: 22.52549, 1600: 22.52854, 3200: 22.52931
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 8.0e-13, 400: 4.6e-10, 800: 8.0e-11, 1600: 7.9e-11, 3200: 5.7e-10
- held-row correction: {'main': 5.668038874676003e-09}
- second code, largest difference on this flow: 1.4e-05

## open_channel.Ub.Re3009: turbulent
- start 1 (main), grids [400, 800]: 23.46626, 23.47965
- start 2 (main), grids [400, 800]: 23.46626, 23.47965
- finer grids (main), start 1: 200: 23.41347, 400: 23.46626, 800: 23.47965, 1600: 23.48301, 3200: 23.48385
- finer grids (main), start 2: 200: 23.41347, 400: 23.46626, 800: 23.47965, 1600: 23.48301, 3200: 23.48385
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.1e-12, 400: 5.6e-12, 800: 1.8e-11, 1600: 8.4e-11, 3200: 6.9e-10
- held-row correction: {'main': 6.80361146715131e-09}
- second code, largest difference on this flow: 1.4e-05

## open_channel.Ub.Re6010: turbulent
- start 1 (main), grids [800, 1600]: 25.10791, 25.11184
- start 2 (main), grids [800, 1600]: 25.10791, 25.11184
- finer grids (main), start 1: 200: 25.03085, 400: 25.09231, 800: 25.10791, 1600: 25.11184, 3200: 25.11282
- finer grids (main), start 2: 200: 25.03085, 400: 25.09231, 800: 25.10791, 1600: 25.11184, 3200: 25.11282
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.3e-12, 400: 3.4e-12, 800: 2.2e-12, 1600: 3.2e-10, 3200: 9.2e-11
- held-row correction: {'main': 2.094181547254857e-09}
- second code, largest difference on this flow: 1.4e-05

## annulus_axial.Cf_i.alpha0.0244: turbulent
- start 1 (main), grids [400, 800]: 0.01434811, 0.01434111
- start 2 (main), grids [400, 800]: 0.01434811, 0.01434111
- finer grids (main), start 1: 200: 0.01437599, 400: 0.01434811, 800: 0.01434111, 1600: 0.01433936, 3200: 0.01433892
- finer grids (main), start 2: 200: 0.01437599, 400: 0.01434811, 800: 0.01434111, 1600: 0.01433936, 3200: 0.01433892
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.0132531, 0.0132531
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 7.0e-13, 400: 2.6e-10, 800: 3.6e-10, 1600: 6.2e-10, 3200: 7.7e-10
- held-row correction: {'main': 1.2921839120997472e-08}
- second code, largest difference on this flow: 3.4e-05

## annulus_axial.Cf_i.alpha0.0476: turbulent
- start 1 (main), grids [400, 800]: 0.01155337, 0.01154637
- start 2 (main), grids [400, 800]: 0.01155337, 0.01154637
- finer grids (main), start 1: 200: 0.01158125, 400: 0.01155337, 800: 0.01154637, 1600: 0.01154461, 3200: 0.01154417
- finer grids (main), start 2: 200: 0.01158125, 400: 0.01155337, 800: 0.01154637, 1600: 0.01154461, 3200: 0.01154417
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.01097345, 0.01097345
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 3.4e-13, 400: 8.5e-13, 800: 2.5e-10, 1600: 8.2e-11, 3200: 3.3e-09
- held-row correction: {'main': 3.754141819491851e-08}
- second code, largest difference on this flow: 3.4e-05

## annulus_axial.Cf_i.alpha0.111: turbulent
- start 1 (main), grids [400, 800]: 0.00948983, 0.009481639
- start 2 (main), grids [400, 800]: 0.00948983, 0.009481639
- finer grids (main), start 1: 200: 0.009522417, 400: 0.00948983, 800: 0.009481639, 1600: 0.009479587, 3200: 0.009479073
- finer grids (main), start 2: 200: 0.009522417, 400: 0.00948983, 800: 0.009481639, 1600: 0.009479587, 3200: 0.009479073
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.009310077, 0.009310077
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.9e-13, 400: 1.7e-12, 800: 8.8e-12, 1600: 6.3e-10, 3200: 5.2e-10
- held-row correction: {'main': 6.550608421874908e-10}
- second code, largest difference on this flow: 3.4e-05

## annulus_axial.Cf_i.alpha0.2: turbulent
- start 1 (main), grids [800, 1600]: 0.008603189, 0.008600962
- start 2 (main), grids [800, 1600]: 0.008603189, 0.008600962
- finer grids (main), start 1: 200: 0.008647395, 400: 0.008612076, 800: 0.008603189, 1600: 0.008600962, 3200: 0.008600405
- finer grids (main), start 2: 200: 0.008647395, 400: 0.008612076, 800: 0.008603189, 1600: 0.008600962, 3200: 0.008600405
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.008542387, 0.008542387
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 6.9e-13, 400: 1.9e-12, 800: 1.9e-10, 1600: 5.5e-10, 3200: 9.9e-11
- held-row correction: {'main': 2.357122360130669e-09}
- second code, largest difference on this flow: 3.4e-05

## annulus_axial.Cf_i.alpha0.5: turbulent
- start 1 (main), grids [800, 1600]: 0.007745933, 0.007743609
- start 2 (main), grids [800, 1600]: 0.007745933, 0.007743609
- finer grids (main), start 1: 200: 0.007792003, 400: 0.007755205, 800: 0.007745933, 1600: 0.007743609, 3200: 0.007743027
- finer grids (main), start 2: 200: 0.007792003, 400: 0.007755205, 800: 0.007745933, 1600: 0.007743609, 3200: 0.007743027
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.007738286, 0.007738286
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 3.9e-13, 400: 1.6e-12, 800: 1.1e-10, 1600: 3.0e-11, 3200: 5.9e-11
- held-row correction: {'main': 8.817113374613792e-10}
- second code, largest difference on this flow: 3.4e-05

## annulus_axial.Cf_i.alpha0.99: turbulent
- start 1 (main), grids [800, 1600]: 0.007366868, 0.007364547
- start 2 (main), grids [800, 1600]: 0.007366868, 0.007364547
- finer grids (main), start 1: 200: 0.007412852, 400: 0.007376128, 800: 0.007366868, 1600: 0.007364547, 3200: 0.007363966
- finer grids (main), start 2: 200: 0.007412852, 400: 0.007376128, 800: 0.007366868, 1600: 0.007364547, 3200: 0.007363966
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.007364546, 0.007364546
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.0e-13, 400: 4.9e-10, 800: 5.6e-11, 1600: 3.0e-11, 3200: 1.3e-10
- held-row correction: {'main': 4.71068100798379e-10}
- second code, largest difference on this flow: 3.4e-05

## annulus_axial.Cf_o.alpha0.0244: turbulent
- start 1 (main), grids [800, 1600]: 0.006928125, 0.006926019
- start 2 (main), grids [800, 1600]: 0.006928125, 0.006926019
- finer grids (main), start 1: 200: 0.006969814, 400: 0.006936526, 800: 0.006928125, 1600: 0.006926019, 3200: 0.006925492
- finer grids (main), start 2: 200: 0.006969814, 400: 0.006936526, 800: 0.006928125, 1600: 0.006926019, 3200: 0.006925492
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.00692, 0.00692
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 7.0e-13, 400: 2.6e-10, 800: 3.6e-10, 1600: 6.2e-10, 3200: 7.7e-10
- held-row correction: {'main': 2.9524279556067304e-09}
- second code, largest difference on this flow: 3.4e-05

## annulus_axial.Cf_o.alpha0.0476: turbulent
- start 1 (main), grids [800, 1600]: 0.006957525, 0.006955374
- start 2 (main), grids [800, 1600]: 0.006957525, 0.006955374
- finer grids (main), start 1: 200: 0.007000111, 400: 0.006966108, 800: 0.006957525, 1600: 0.006955374, 3200: 0.006954835
- finer grids (main), start 2: 200: 0.007000111, 400: 0.006966108, 800: 0.006957525, 1600: 0.006955374, 3200: 0.006954835
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.006948996, 0.006948996
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 3.4e-13, 400: 8.5e-13, 800: 2.5e-10, 1600: 8.2e-11, 3200: 3.3e-09
- held-row correction: {'main': 3.754141819491851e-08}
- second code, largest difference on this flow: 3.4e-05

## annulus_axial.Cf_o.alpha0.111: turbulent
- start 1 (main), grids [800, 1600]: 0.006984366, 0.006982153
- start 2 (main), grids [800, 1600]: 0.006984366, 0.006982153
- finer grids (main), start 1: 200: 0.007028174, 400: 0.006993194, 800: 0.006984366, 1600: 0.006982153, 3200: 0.006981599
- finer grids (main), start 2: 200: 0.007028174, 400: 0.006993194, 800: 0.006984366, 1600: 0.006982153, 3200: 0.006981599
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.006975623, 0.006975623
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.9e-13, 400: 1.7e-12, 800: 8.8e-12, 1600: 6.3e-10, 3200: 5.2e-10
- held-row correction: {'main': 2.7309356916356638e-09}
- second code, largest difference on this flow: 3.4e-05

## annulus_axial.Cf_o.alpha0.2: turbulent
- start 1 (main), grids [800, 1600]: 0.007014245, 0.007012006
- start 2 (main), grids [800, 1600]: 0.007014245, 0.007012006
- finer grids (main), start 1: 200: 0.007058553, 400: 0.007023173, 800: 0.007014245, 1600: 0.007012006, 3200: 0.007011446
- finer grids (main), start 2: 200: 0.007058553, 400: 0.007023173, 800: 0.007014245, 1600: 0.007012006, 3200: 0.007011446
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.007006587, 0.007006587
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 6.9e-13, 400: 1.9e-12, 800: 1.9e-10, 1600: 5.5e-10, 3200: 9.9e-11
- held-row correction: {'main': 2.357122360130669e-09}
- second code, largest difference on this flow: 3.4e-05

## annulus_axial.Cf_o.alpha0.5: turbulent
- start 1 (main), grids [800, 1600]: 0.007143124, 0.007140848
- start 2 (main), grids [800, 1600]: 0.007143124, 0.007140848
- finer grids (main), start 1: 200: 0.007188197, 400: 0.007152204, 800: 0.007143124, 1600: 0.007140848, 3200: 0.007140278
- finer grids (main), start 2: 200: 0.007188197, 400: 0.007152204, 800: 0.007143124, 1600: 0.007140848, 3200: 0.007140278
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.007138919, 0.007138919
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 3.9e-13, 400: 1.6e-12, 800: 1.1e-10, 1600: 3.0e-11, 3200: 5.9e-11
- held-row correction: {'main': 8.817113374613792e-10}
- second code, largest difference on this flow: 3.4e-05

## annulus_axial.Cf_o.alpha0.99: turbulent
- start 1 (main), grids [800, 1600]: 0.007358373, 0.007356052
- start 2 (main), grids [800, 1600]: 0.007358373, 0.007356052
- finer grids (main), start 1: 200: 0.007404338, 400: 0.007367629, 800: 0.007358373, 1600: 0.007356052, 3200: 0.007355471
- finer grids (main), start 2: 200: 0.007404338, 400: 0.007367629, 800: 0.007358373, 1600: 0.007356052, 3200: 0.007355471
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.007356051, 0.007356051
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.0e-13, 400: 4.9e-10, 800: 5.6e-11, 1600: 3.0e-11, 3200: 1.3e-10
- held-row correction: {'main': 4.71068100798379e-10}
- second code, largest difference on this flow: 3.4e-05

## couette.Cf.Re170: turbulent
- start 1 (main), grids [400, 800]: 0.005736033, 0.005732607
- start 2 (main), grids [400, 800]: 0.005736033, 0.005732607
- finer grids (main), start 1: 200: 0.005749701, 400: 0.005736033, 800: 0.005732607, 1600: 0.00573175, 3200: 0.005731535
- finer grids (main), start 2: 200: 0.005749701, 400: 0.005736033, 800: 0.005732607, 1600: 0.00573175, 3200: 0.005731535
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 4.6e-13, 400: 1.9e-12, 800: 2.6e-11, 1600: 3.8e-11, 3200: 3.2e-10
- held-row correction: {'main': 1.367028727845172e-09}
- second code, largest difference on this flow: 1.9e-05

## couette.Cf.Re258: turbulent
- start 1 (main), grids [400, 800]: 0.005165933, 0.005162411
- start 2 (main), grids [400, 800]: 0.005165933, 0.005162411
- finer grids (main), start 1: 200: 0.005179963, 400: 0.005165933, 800: 0.005162411, 1600: 0.00516153, 3200: 0.005161309
- finer grids (main), start 2: 200: 0.005179963, 400: 0.005165933, 800: 0.005162411, 1600: 0.00516153, 3200: 0.005161309
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 4.2e-13, 400: 3.5e-12, 800: 1.8e-11, 1600: 3.1e-10, 3200: 2.6e-10
- held-row correction: {'main': 2.598765417562112e-09}
- second code, largest difference on this flow: 1.9e-05

## couette.Cf.Re509: turbulent
- start 1 (main), grids [400, 800]: 0.004436205, 0.004432698
- start 2 (main), grids [400, 800]: 0.004436205, 0.004432698
- finer grids (main), start 1: 200: 0.004450152, 400: 0.004436205, 800: 0.004432698, 1600: 0.00443182, 3200: 0.0044316
- finer grids (main), start 2: 200: 0.004450152, 400: 0.004436205, 800: 0.004432698, 1600: 0.00443182, 3200: 0.0044316
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.9e-13, 400: 5.3e-12, 800: 6.1e-12, 1600: 4.3e-10, 3200: 1.3e-10
- held-row correction: {'main': 3.114652422785735e-09}
- second code, largest difference on this flow: 1.9e-05

## couette.Cf.Re989: turbulent
- start 1 (main), grids [400, 800]: 0.003835487, 0.003832056
- start 2 (main), grids [400, 800]: 0.003835487, 0.003832056
- finer grids (main), start 1: 200: 0.003849114, 400: 0.003835487, 800: 0.003832056, 1600: 0.003831195, 3200: 0.00383098
- finer grids (main), start 2: 200: 0.003849114, 400: 0.003835487, 800: 0.003832056, 1600: 0.003831195, 3200: 0.00383098
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.7e-13, 400: 6.7e-12, 800: 3.6e-12, 1600: 1.1e-10, 3200: 7.9e-11
- held-row correction: {'main': 5.174916342476279e-10}
- second code, largest difference on this flow: 1.9e-05

## couette.Cf.Re1033: turbulent
- start 1 (main), grids [400, 800]: 0.003798893, 0.003795458
- start 2 (main), grids [400, 800]: 0.003798893, 0.003795458
- finer grids (main), start 1: 200: 0.003812529, 400: 0.003798893, 800: 0.003795458, 1600: 0.003794597, 3200: 0.003794382
- finer grids (main), start 2: 200: 0.003812529, 400: 0.003798893, 800: 0.003795458, 1600: 0.003794597, 3200: 0.003794382
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.6e-13, 400: 1.5e-10, 800: 1.1e-10, 1600: 1.4e-10, 3200: 8.5e-11
- held-row correction: {'main': 2.6848329502059608e-09}
- second code, largest difference on this flow: 1.9e-05

## couette.Cf.Re1975: turbulent
- start 1 (main), grids [800, 1600]: 0.003330089, 0.003329247
- start 2 (main), grids [800, 1600]: 0.003330089, 0.003329247
- finer grids (main), start 1: 200: 0.003346756, 400: 0.003333447, 800: 0.003330089, 1600: 0.003329247, 3200: 0.003329036
- finer grids (main), start 2: 200: 0.003346756, 400: 0.003333447, 800: 0.003330089, 1600: 0.003329247, 3200: 0.003329036
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.8e-13, 400: 1.0e-10, 800: 8.8e-11, 1600: 9.6e-12, 3200: 5.6e-10
- held-row correction: {'main': 4.351736036265978e-09}
- second code, largest difference on this flow: 1.9e-05

## cp_kkh.Retau_fixed.CP1: turbulent
- start 1 (main), grids [200, 400]: 147.9438, 147.8887
- start 2 (main), grids [200, 400]: 147.9438, 147.8887
- finer grids (main), start 1: 200: 147.9438, 400: 147.8887, 800: 147.8746, 1600: 147.8711, 3200: 147.8702
- finer grids (main), start 2: 200: 147.9438, 400: 147.8887, 800: 147.8746, 1600: 147.8711, 3200: 147.8702
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.1e-11, 400: 2.8e-10, 800: 1.4e-09, 1600: 1.3e-10, 3200: 1.8e-10
- held-row correction: {'main': 5.763969778119487e-09}
- second code, largest difference on this flow: 2.5e-05

## cp_kkh.Retau_fixed.CP2: turbulent
- start 1 (main), grids [200, 400]: 149.1744, 149.1025
- start 2 (main), grids [200, 400]: 149.1744, 149.1025
- finer grids (main), start 1: 200: 149.1744, 400: 149.1025, 800: 149.0843, 1600: 149.0797, 3200: 149.0786
- finer grids (main), start 2: 200: 149.1744, 400: 149.1025, 800: 149.0843, 1600: 149.0797, 3200: 149.0786
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 5.0e-11, 400: 8.6e-10, 800: 3.6e-10, 1600: 5.3e-11, 3200: 3.2e-10
- held-row correction: {'main': 1.3794052812574081e-08}
- second code, largest difference on this flow: 2.5e-05

## cp_kkh.Retau_fixed.CP3: turbulent
- start 1 (main), grids [200, 400]: 148.8232, 148.6983
- start 2 (main), grids [200, 400]: 148.8232, 148.6983
- finer grids (main), start 1: 200: 148.8232, 400: 148.6983, 800: 148.6669, 1600: 148.6591, 3200: 148.6571
- finer grids (main), start 2: 200: 148.8232, 400: 148.6983, 800: 148.6669, 1600: 148.6591, 3200: 148.6571
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 6.5e-12, 400: 2.2e-11, 800: 2.7e-10, 1600: 3.1e-10, 3200: 6.1e-09
- held-row correction: {'main': 3.717519087304661e-09}
- second code, largest difference on this flow: 2.5e-05

## cp_kkh.Retau_moving.CP1: turbulent
- start 1 (main), grids [400, 800]: 79.07038, 79.09673
- start 2 (main), grids [400, 800]: 79.07038, 79.09673
- finer grids (main), start 1: 200: 78.96737, 400: 79.07038, 800: 79.09673, 1600: 79.10336, 3200: 79.10502
- finer grids (main), start 2: 200: 78.96737, 400: 79.07038, 800: 79.09673, 1600: 79.10336, 3200: 79.10502
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.1e-11, 400: 2.8e-10, 800: 1.4e-09, 1600: 1.3e-10, 3200: 1.8e-10
- held-row correction: {'main': 5.763969778119487e-09}
- second code, largest difference on this flow: 2.5e-05

## cp_kkh.Retau_moving.CP2: turbulent
- start 1 (main), grids [400, 800]: 60.78938, 60.83403
- start 2 (main), grids [400, 800]: 60.78938, 60.83403
- finer grids (main), start 1: 200: 60.61269, 400: 60.78938, 800: 60.83403, 1600: 60.84524, 3200: 60.84804
- finer grids (main), start 2: 200: 60.61269, 400: 60.78938, 800: 60.83403, 1600: 60.84524, 3200: 60.84804
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 5.0e-11, 400: 8.6e-10, 800: 3.6e-10, 1600: 5.3e-11, 3200: 3.2e-10
- held-row correction: {'main': 1.3794052812574081e-08}
- second code, largest difference on this flow: 2.5e-05

## cp_kkh.Retau_moving.CP3: turbulent
- start 1 (main), grids [800, 1600]: 42.87352, 42.90079
- start 2 (main), grids [800, 1600]: 42.87352, 42.90079
- finer grids (main), start 1: 200: 42.32798, 400: 42.7645, 800: 42.87352, 1600: 42.90079, 3200: 42.90761
- finer grids (main), start 2: 200: 42.32798, 400: 42.7645, 800: 42.87352, 1600: 42.90079, 3200: 42.90761
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 6.5e-12, 400: 2.2e-11, 800: 2.7e-10, 1600: 3.1e-10, 3200: 6.1e-09
- held-row correction: {'main': 3.717519087304661e-09}
- second code, largest difference on this flow: 2.5e-05

## cp_corenflos.Retau_fixed.poiseuille_type: turbulent
- start 1 (main), grids [400, 800]: 143.1753, 143.046
- start 2 (main), grids [400, 800]: 143.1753, 143.046
- finer grids (main), start 1: 200: 143.6882, 400: 143.1753, 800: 143.046, 1600: 143.0135, 3200: 143.0054
- finer grids (main), start 2: 200: 143.6882, 400: 143.1753, 800: 143.046, 1600: 143.0135, 3200: 143.0054
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.5e-12, 400: 3.0e-12, 800: 1.7e-11, 1600: 5.8e-11, 3200: 1.3e-09
- held-row correction: {'main': 2.71500477970701e-09}
- second code, largest difference on this flow: 2.5e-05

## cp_corenflos.Retau_fixed.intermediate_type: turbulent
- start 1 (main), grids [800, 1600]: 139.1635, 139.0805
- start 2 (main), grids [800, 1600]: 139.1635, 139.0805
- finer grids (main), start 1: 200: 140.8803, 400: 139.4969, 800: 139.1635, 1600: 139.0805, 3200: 139.0597
- finer grids (main), start 2: 200: 140.8803, 400: 139.4969, 800: 139.1635, 1600: 139.0805, 3200: 139.0597
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.3e-13, 400: 1.7e-11, 800: 1.1e-10, 1600: 1.8e-11, 3200: 1.7e-10
- held-row correction: {'main': 2.0538807645239505e-09}
- second code, largest difference on this flow: 2.5e-05

## cp_corenflos.Retau_fixed.couette_type.typcou4: turbulent
- start 1 (main), grids [400, 800]: 132.0315, 131.9327
- start 2 (main), grids [400, 800]: 132.0315, 131.9327
- finer grids (main), start 1: 200: 132.4228, 400: 132.0315, 800: 131.9327, 1600: 131.9079, 3200: 131.9017
- finer grids (main), start 2: 200: 132.4228, 400: 132.0315, 800: 131.9327, 1600: 131.9079, 3200: 131.9017
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 6.3e-14, 400: 3.8e-13, 800: 7.6e-13, 1600: 3.4e-10, 3200: 2.5e-11
- held-row correction: {'main': 3.6062766520761496e-10}
- second code, largest difference on this flow: 2.5e-05

## cp_corenflos.Retau_moving.poiseuille_type: turbulent
- start 1 (main), grids [400, 800]: 72.0995, 72.06006
- start 2 (main), grids [400, 800]: 72.0995, 72.06006
- finer grids (main), start 1: 200: 72.25624, 400: 72.0995, 800: 72.06006, 1600: 72.05018, 3200: 72.0477
- finer grids (main), start 2: 200: 72.25624, 400: 72.0995, 800: 72.06006, 1600: 72.05018, 3200: 72.0477
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.5e-12, 400: 3.0e-12, 800: 1.7e-11, 1600: 5.8e-11, 3200: 1.3e-09
- held-row correction: {'main': 2.71500477970701e-09}
- second code, largest difference on this flow: 2.5e-05

## cp_corenflos.Retau_moving.couette_type.typcou4: turbulent
- start 1 (main), grids [400, 800]: 139.2523, 139.1444
- start 2 (main), grids [400, 800]: 139.2523, 139.1444
- finer grids (main), start 1: 200: 139.6796, 400: 139.2523, 800: 139.1444, 1600: 139.1173, 3200: 139.1105
- finer grids (main), start 2: 200: 139.6796, 400: 139.2523, 800: 139.1444, 1600: 139.1173, 3200: 139.1105
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 6.3e-14, 400: 3.8e-13, 800: 7.6e-13, 1600: 3.4e-10, 3200: 2.5e-11
- held-row correction: {'main': 3.6062766520761496e-10}
- second code, largest difference on this flow: 2.5e-05

## cp_cpqs.Retau_fpg.C3000a: turbulent
- start 1 (main), grids [400, 800]: 274.55, 274.467
- start 2 (main), grids [400, 800]: 274.55, 274.467
- finer grids (main), start 1: 200: 274.8824, 400: 274.55, 800: 274.467, 1600: 274.4463, 3200: 274.4411
- finer grids (main), start 2: 200: 274.8824, 400: 274.55, 800: 274.467, 1600: 274.4463, 3200: 274.4411
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.3e-10, 400: 1.2e-11, 800: 7.6e-11, 1600: 1.9e-10, 3200: 7.7e-10
- held-row correction: {'main': 1.9762500366660364e-09}
- second code, largest difference on this flow: 2.5e-05

## cp_cpqs.Retau_fpg.C6000a: turbulent
- start 1 (main), grids [400, 800]: 514.5376, 514.3518
- start 2 (main), grids [400, 800]: 514.5376, 514.3518
- finer grids (main), start 1: 200: 515.2887, 400: 514.5376, 800: 514.3518, 1600: 514.3055, 3200: 514.2939
- finer grids (main), start 2: 200: 515.2887, 400: 514.5376, 800: 514.3518, 1600: 514.3055, 3200: 514.2939
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 4.1e-11, 400: 1.8e-11, 800: 4.8e-10, 1600: 1.9e-10, 3200: 2.2e-09
- held-row correction: {'main': 1.1455943360203759e-08}
- second code, largest difference on this flow: 2.5e-05

## cp_cpqs.Retau_fpg.C6000b: turbulent
- start 1 (main), grids [400, 800]: 519.7582, 519.6054
- start 2 (main), grids [400, 800]: 519.7582, 519.6054
- finer grids (main), start 1: 200: 520.3724, 400: 519.7582, 800: 519.6054, 1600: 519.5672, 3200: 519.5577
- finer grids (main), start 2: 200: 520.3724, 400: 519.7582, 800: 519.6054, 1600: 519.5672, 3200: 519.5577
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 5.9e-11, 400: 1.0e-11, 800: 2.1e-10, 1600: 2.2e-10, 3200: 1.1e-09
- held-row correction: {'main': 6.241441129432621e-09}
- second code, largest difference on this flow: 2.5e-05

## cp_cpqs.Retau_fpg.C12000a: turbulent
- start 1 (main), grids [400, 800]: 961.9901, 961.4985
- start 2 (main), grids [400, 800]: 961.9901, 961.4985
- finer grids (main), start 1: 200: 964.0201, 400: 961.9901, 800: 961.4985, 1600: 961.3765, 3200: 961.346
- finer grids (main), start 2: 200: 964.0201, 400: 961.9901, 800: 961.4985, 1600: 961.3765, 3200: 961.346
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.1e-11, 400: 2.2e-10, 800: 2.8e-10, 1600: 5.9e-10, 3200: 1.3e-09
- held-row correction: {'main': 5.565364742014088e-09}
- second code, largest difference on this flow: 2.5e-05

## cp_cpqs.Retau_fpg.C12000b: turbulent
- start 1 (main), grids [400, 800]: 976.476, 976.1579
- start 2 (main), grids [400, 800]: 976.476, 976.1579
- finer grids (main), start 1: 200: 977.7672, 400: 976.476, 800: 976.1579, 1600: 976.0786, 3200: 976.0588
- finer grids (main), start 2: 200: 977.7672, 400: 976.476, 800: 976.1579, 1600: 976.0786, 3200: 976.0588
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 4.8e-11, 400: 3.3e-11, 800: 4.8e-11, 1600: 4.1e-10, 3200: 1.0e-09
- held-row correction: {'main': 3.5822825604601477e-09}
- second code, largest difference on this flow: 2.5e-05

## cp_cheng.Retau_top.Re4000: turbulent
- start 1 (main), grids [400, 800]: 283.9196, 283.6858
- start 2 (main), grids [400, 800]: 283.9196, 283.6858
- finer grids (main), start 1: 200: 284.8411, 400: 283.9196, 800: 283.6858, 1600: 283.6271, 3200: 283.6124
- finer grids (main), start 2: 200: 284.8411, 400: 283.9196, 800: 283.6858, 1600: 283.6271, 3200: 283.6124
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.3e-11, 400: 2.3e-11, 800: 1.8e-10, 1600: 1.1e-09, 3200: 3.4e-09
- held-row correction: {'main': 2.8450340019974178e-08}
- second code, largest difference on this flow: 2.5e-05

## cp_cheng.Retau_top.Re6000: turbulent
- start 1 (main), grids [400, 800]: 408.7369, 408.357
- start 2 (main), grids [400, 800]: 408.7369, 408.357
- finer grids (main), start 1: 200: 410.2314, 400: 408.7369, 800: 408.357, 1600: 408.2616, 3200: 408.2377
- finer grids (main), start 2: 200: 410.2314, 400: 408.7369, 800: 408.357, 1600: 408.2616, 3200: 408.2377
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.8e-11, 400: 1.8e-11, 800: 1.2e-10, 1600: 6.4e-10, 3200: 4.0e-09
- held-row correction: {'main': 1.6747595813946682e-10}
- second code, largest difference on this flow: 2.5e-05

## rotating_channel.Retau_unstable.Reb31600.Ro0.45: turbulent
- start 1 (main), grids [400, 800]: 1447.493, 1446.595
- start 2 (main), grids [400, 800]: 1447.493, 1446.595
- finer grids (main), start 1: 200: 1451.047, 400: 1447.493, 800: 1446.595, 1600: 1446.37, 3200: 1446.314
- finer grids (main), start 2: 200: 1451.047, 400: 1447.493, 800: 1446.595, 1600: 1446.37, 3200: 1446.314
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.5e-12, 400: 3.6e-12, 800: 2.7e-11, 1600: 2.5e-10, 3200: 8.7e-11
- held-row correction: {'main': 3.68484806744942e-09}
- second code, largest difference on this flow: 1.2e-05

## rotating_channel.Retau_unstable.Reb31600.Ro0.9: turbulent
- start 1 (main), grids [400, 800]: 1448.113, 1446.751
- start 2 (main), grids [400, 800]: 1448.113, 1446.751
- finer grids (main), start 1: 200: 1453.5, 400: 1448.113, 800: 1446.751, 1600: 1446.409, 3200: 1446.323
- finer grids (main), start 2: 200: 1453.5, 400: 1448.113, 800: 1446.751, 1600: 1446.409, 3200: 1446.323
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.3e-12, 400: 1.0e-11, 800: 1.4e-11, 1600: 7.0e-10, 3200: 2.6e-10
- held-row correction: {'main': 3.775605383565412e-09}
- second code, largest difference on this flow: 1.2e-05

## rotating_channel.Retau_unstable.Reb31600.Ro1.2: turbulent
- start 1 (main), grids [800, 1600]: 1447.044, 1446.482
- start 2 (main), grids [800, 1600]: 1447.044, 1446.482
- finer grids (main), start 1: 200: 1458.122, 400: 1449.282, 800: 1447.044, 1600: 1446.482, 3200: 1446.342
- finer grids (main), start 2: 200: 1458.122, 400: 1449.282, 800: 1447.044, 1600: 1446.482, 3200: 1446.342
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 3.6e-12, 400: 4.4e-12, 800: 2.0e-10, 1600: 3.9e-10, 3200: 2.7e-10
- held-row correction: {'main': 1.9633010255406096e-09}
- second code, largest difference on this flow: 1.2e-05

## rotating_channel.Retau_unstable.Reb30000.Ro1.5: turbulent
- start 1 (main), grids [800, 1600]: 1381.011, 1380.232
- start 2 (main), grids [800, 1600]: 1381.011, 1380.232
- finer grids (main), start 1: 200: 1396.363, 400: 1384.116, 800: 1381.011, 1600: 1380.232, 3200: 1380.037
- finer grids (main), start 2: 200: 1396.363, 400: 1384.116, 800: 1381.011, 1600: 1380.232, 3200: 1380.037
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 8.4e-13, 400: 1.3e-11, 800: 1.1e-11, 1600: 3.2e-10, 3200: 1.7e-10
- held-row correction: {'main': 2.7367813501298183e-09}
- second code, largest difference on this flow: 1.2e-05

## rotating_channel.Retau_unstable.Reb30000.Ro2.1: turbulent
- start 1 (main), grids [800, 1600]: 1381.559, 1380.369
- start 2 (main), grids [800, 1600]: 1381.559, 1380.369
- finer grids (main), start 1: 200: 1404.662, 400: 1386.307, 800: 1381.559, 1600: 1380.369, 3200: 1380.071
- finer grids (main), start 2: 200: 1404.662, 400: 1386.307, 800: 1381.559, 1600: 1380.369, 3200: 1380.071
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.1e-12, 400: 7.6e-12, 800: 5.0e-11, 1600: 2.6e-10, 3200: 2.5e-10
- held-row correction: {'main': 3.3704348959910425e-09}
- second code, largest difference on this flow: 1.2e-05

## rotating_channel.Retau_unstable.Reb30000.Ro2.7: turbulent
- start 1 (main), grids [800, 1600]: 1381.715, 1380.408
- start 2 (main), grids [800, 1600]: 1381.715, 1380.408
- finer grids (main), start 1: 200: 1407.251, 400: 1386.942, 800: 1381.715, 1600: 1380.408, 3200: 1380.081
- finer grids (main), start 2: 200: 1407.251, 400: 1386.942, 800: 1381.715, 1600: 1380.408, 3200: 1380.081
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.4e-12, 400: 1.3e-11, 800: 3.0e-10, 1600: 8.4e-11, 3200: 8.4e-10
- held-row correction: {'main': 1.4304049669809539e-09}
- second code, largest difference on this flow: 1.2e-05

## rotating_channel.Retau_stable.Reb31600.Ro0.45: turbulent
- start 1 (main), grids [400, 800]: 1447.493, 1446.595
- start 2 (main), grids [400, 800]: 1447.493, 1446.595
- finer grids (main), start 1: 200: 1451.047, 400: 1447.493, 800: 1446.595, 1600: 1446.37, 3200: 1446.314
- finer grids (main), start 2: 200: 1451.047, 400: 1447.493, 800: 1446.595, 1600: 1446.37, 3200: 1446.314
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.5e-12, 400: 3.6e-12, 800: 2.7e-11, 1600: 2.5e-10, 3200: 8.7e-11
- held-row correction: {'main': 3.68484806744942e-09}
- second code, largest difference on this flow: 1.2e-05

## rotating_channel.Retau_stable.Reb31600.Ro0.9: turbulent
- start 1 (main), grids [400, 800]: 1448.113, 1446.751
- start 2 (main), grids [400, 800]: 1448.113, 1446.751
- finer grids (main), start 1: 200: 1453.5, 400: 1448.113, 800: 1446.751, 1600: 1446.409, 3200: 1446.323
- finer grids (main), start 2: 200: 1453.5, 400: 1448.113, 800: 1446.751, 1600: 1446.409, 3200: 1446.323
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.3e-12, 400: 1.0e-11, 800: 1.4e-11, 1600: 7.0e-10, 3200: 2.6e-10
- held-row correction: {'main': 3.775605383565412e-09}
- second code, largest difference on this flow: 1.2e-05

## rotating_channel.Retau_stable.Reb31600.Ro1.2: turbulent
- start 1 (main), grids [800, 1600]: 1447.044, 1446.482
- start 2 (main), grids [800, 1600]: 1447.044, 1446.482
- finer grids (main), start 1: 200: 1458.122, 400: 1449.282, 800: 1447.044, 1600: 1446.482, 3200: 1446.342
- finer grids (main), start 2: 200: 1458.122, 400: 1449.282, 800: 1447.044, 1600: 1446.482, 3200: 1446.342
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 3.6e-12, 400: 4.4e-12, 800: 2.0e-10, 1600: 3.9e-10, 3200: 2.7e-10
- held-row correction: {'main': 1.9633010255406096e-09}
- second code, largest difference on this flow: 1.2e-05

## rotating_channel.Retau_stable.Reb30000.Ro1.5: turbulent
- start 1 (main), grids [800, 1600]: 1381.011, 1380.232
- start 2 (main), grids [800, 1600]: 1381.011, 1380.232
- finer grids (main), start 1: 200: 1396.363, 400: 1384.116, 800: 1381.011, 1600: 1380.232, 3200: 1380.037
- finer grids (main), start 2: 200: 1396.363, 400: 1384.116, 800: 1381.011, 1600: 1380.232, 3200: 1380.037
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 8.4e-13, 400: 1.3e-11, 800: 1.1e-11, 1600: 3.2e-10, 3200: 1.7e-10
- held-row correction: {'main': 2.7367813501298183e-09}
- second code, largest difference on this flow: 1.2e-05

## rotating_channel.Retau_stable.Reb30000.Ro2.1: turbulent
- start 1 (main), grids [800, 1600]: 1381.559, 1380.369
- start 2 (main), grids [800, 1600]: 1381.559, 1380.369
- finer grids (main), start 1: 200: 1404.662, 400: 1386.307, 800: 1381.559, 1600: 1380.369, 3200: 1380.071
- finer grids (main), start 2: 200: 1404.662, 400: 1386.307, 800: 1381.559, 1600: 1380.369, 3200: 1380.071
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.1e-12, 400: 7.6e-12, 800: 5.0e-11, 1600: 2.6e-10, 3200: 2.5e-10
- held-row correction: {'main': 3.3704348959910425e-09}
- second code, largest difference on this flow: 1.2e-05

## rotating_channel.Retau_stable.Reb30000.Ro2.7: turbulent
- start 1 (main), grids [800, 1600]: 1381.715, 1380.408
- start 2 (main), grids [800, 1600]: 1381.715, 1380.408
- finer grids (main), start 1: 200: 1407.251, 400: 1386.942, 800: 1381.715, 1600: 1380.408, 3200: 1380.081
- finer grids (main), start 2: 200: 1407.251, 400: 1386.942, 800: 1381.715, 1600: 1380.408, 3200: 1380.081
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.4e-12, 400: 1.3e-11, 800: 3.0e-10, 1600: 8.4e-11, 3200: 8.4e-10
- held-row correction: {'main': 1.4304049669809539e-09}
- second code, largest difference on this flow: 1.2e-05

## rotating_pipe.lambda.Re0_3020.16.N0.25.case31: turbulent
- start 1 (main), grids [800, 1600]: 0.0161005, 0.01609533
- start 2 (main), grids [800, 1600]: 0.0161005, 0.01609533
- finer grids (main), start 1: 200: 0.01620287, 400: 0.01612114, 800: 0.0161005, 1600: 0.01609533, 3200: 0.01609403
- finer grids (main), start 2: 200: 0.01620287, 400: 0.01612114, 800: 0.0161005, 1600: 0.01609533, 3200: 0.01609403
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.01609375, 0.01609375
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 7.5e-13, 400: 3.8e-12, 800: 1.3e-11, 1600: 1.4e-10, 3200: 6.6e-10
- held-row correction: {'main': 7.625408764235061e-09}
- second code, largest difference on this flow: 2.5e-05

## rotating_pipe.lambda.Re0_3020.16.N0.5.case32: turbulent
- start 1 (main), grids [800, 1600]: 0.01610103, 0.01609546
- start 2 (main), grids [800, 1600]: 0.01610103, 0.01609546
- finer grids (main), start 1: 200: 0.01621114, 400: 0.01612323, 800: 0.01610103, 1600: 0.01609546, 3200: 0.01609407
- finer grids (main), start 2: 200: 0.01621114, 400: 0.01612323, 800: 0.01610103, 1600: 0.01609546, 3200: 0.01609407
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.01609388, 0.01609388
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.5e-12, 400: 3.5e-12, 800: 1.4e-10, 1600: 5.0e-10, 3200: 1.8e-10
- held-row correction: {'main': 1.2721905746965404e-08}
- second code, largest difference on this flow: 2.5e-05

## rotating_pipe.lambda.Re0_3020.16.N1.case33: turbulent
- start 1 (main), grids [800, 1600]: 0.01610196, 0.0160957
- start 2 (main), grids [800, 1600]: 0.01610196, 0.0160957
- finer grids (main), start 1: 200: 0.0162257, 400: 0.01612692, 800: 0.01610196, 1600: 0.0160957, 3200: 0.01609413
- finer grids (main), start 2: 200: 0.0162257, 400: 0.01612692, 800: 0.01610196, 1600: 0.0160957, 3200: 0.01609413
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.01609411, 0.01609411
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 4.7e-13, 400: 2.7e-10, 800: 8.1e-11, 1600: 1.4e-10, 3200: 5.8e-10
- held-row correction: {'main': 3.4399605635082605e-09}
- second code, largest difference on this flow: 2.5e-05

## rotating_pipe.lambda.Re0_3020.16.N2.case34: turbulent
- start 1 (main), grids [800, 1600]: 0.01610373, 0.01609614
- start 2 (main), grids [800, 1600]: 0.01610373, 0.01609614
- finer grids (main), start 1: 200: 0.01625362, 400: 0.01613397, 800: 0.01610373, 1600: 0.01609614, 3200: 0.01609424
- finer grids (main), start 2: 200: 0.01625362, 400: 0.01613397, 800: 0.01610373, 1600: 0.01609614, 3200: 0.01609424
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.01609455, 0.01609455
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.1e-12, 400: 3.3e-10, 800: 2.8e-11, 1600: 2.8e-10, 3200: 2.6e-10
- held-row correction: {'main': 6.8084391877290145e-09}
- second code, largest difference on this flow: 2.5e-05

## rotating_pipe.lambda.Re0_3020.16.N4.case35: turbulent
- start 1 (main), grids [800, 1600]: 0.01610494, 0.01609644
- start 2 (main), grids [800, 1600]: 0.01610494, 0.01609644
- finer grids (main), start 1: 200: 0.01627278, 400: 0.01613881, 800: 0.01610494, 1600: 0.01609644, 3200: 0.01609431
- finer grids (main), start 2: 200: 0.01627278, 400: 0.01613881, 800: 0.01610494, 1600: 0.01609644, 3200: 0.01609431
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.01609486, 0.01609486
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 5.3e-13, 400: 1.1e-11, 800: 1.2e-10, 1600: 2.3e-10, 3200: 2.1e-10
- held-row correction: {'main': 2.3505174263043574e-09}
- second code, largest difference on this flow: 2.5e-05

## curved_channel.Cf_convex.R10.Re87000: turbulent
- start 1 (main), grids [800, 1600]: 0.003739577, 0.003736688
- start 2 (main), grids [800, 1600]: 0.003739577, 0.003736688
- finer grids (main), start 1: 200: 0.003795971, 400: 0.003751057, 800: 0.003739577, 1600: 0.003736688, 3200: 0.003735965
- finer grids (main), start 2: 200: 0.003795971, 400: 0.003751057, 800: 0.003739577, 1600: 0.003736688, 3200: 0.003735965
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.003736685, 0.003736685
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 3.0e-13, 400: 1.1e-12, 800: 5.6e-10, 1600: 7.9e-10, 3200: 3.9e-10
- plain gap mean, printed beside and never scored: 0.003738691
- held-row correction: {'main': 6.884635272625957e-09}
- second code, largest difference on this flow: 5.7e-05

## curved_channel.Cf_convex.R20.Re87000: turbulent
- start 1 (main), grids [800, 1600]: 0.003841451, 0.003838529
- start 2 (main), grids [800, 1600]: 0.003841451, 0.003838529
- finer grids (main), start 1: 200: 0.003898502, 400: 0.003853066, 800: 0.003841451, 1600: 0.003838529, 3200: 0.003837797
- finer grids (main), start 2: 200: 0.003898502, 400: 0.003853066, 800: 0.003841451, 1600: 0.003838529, 3200: 0.003837797
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.003838528, 0.003838528
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.6e-13, 400: 2.5e-11, 800: 4.0e-10, 1600: 1.6e-10, 3200: 1.0e-09
- plain gap mean, printed beside and never scored: 0.00383904
- held-row correction: {'main': 1.6767770714226474e-08}
- second code, largest difference on this flow: 5.7e-05

## curved_channel.Cf_convex.R3.Re87000: turbulent
- start 1 (main), grids [800, 1600]: 0.003304264, 0.003301513
- start 2 (main), grids [800, 1600]: 0.003304264, 0.003301513
- finer grids (main), start 1: 200: 0.003357989, 400: 0.003315198, 800: 0.003304264, 1600: 0.003301513, 3200: 0.003300824
- finer grids (main), start 2: 200: 0.003357989, 400: 0.003315198, 800: 0.003304264, 1600: 0.003301513, 3200: 0.003300824
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.003301485, 0.003301485
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.9e-13, 400: 1.6e-12, 800: 4.6e-10, 1600: 4.0e-10, 3200: 5.0e-11
- plain gap mean, printed beside and never scored: 0.003322818
- held-row correction: {'main': 3.866980486741851e-09}
- second code, largest difference on this flow: 5.7e-05

## curved_channel.Cf_convex.R40.5.Re87000: turbulent
- start 1 (main), grids [800, 1600]: 0.003894289, 0.003891366
- start 2 (main), grids [800, 1600]: 0.003894289, 0.003891366
- finer grids (main), start 1: 200: 0.003951359, 400: 0.003905907, 800: 0.003894289, 1600: 0.003891366, 3200: 0.003890634
- finer grids (main), start 2: 200: 0.003951359, 400: 0.003905907, 800: 0.003894289, 1600: 0.003891366, 3200: 0.003890634
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.003891366, 0.003891366
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.8e-13, 400: 5.7e-11, 800: 4.7e-11, 1600: 4.4e-10, 3200: 9.7e-11
- plain gap mean, printed beside and never scored: 0.003891492
- held-row correction: {'main': 3.6325923434818772e-09}
- second code, largest difference on this flow: 5.7e-05

## curved_channel.Cf_convex.R6.Re87000: turbulent
- start 1 (main), grids [800, 1600]: 0.003608786, 0.003605949
- start 2 (main), grids [800, 1600]: 0.003608786, 0.003605949
- finer grids (main), start 1: 200: 0.003664163, 400: 0.003620058, 800: 0.003608786, 1600: 0.003605949, 3200: 0.003605239
- finer grids (main), start 2: 200: 0.003664163, 400: 0.003620058, 800: 0.003608786, 1600: 0.003605949, 3200: 0.003605239
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.003605941, 0.003605941
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.6e-13, 400: 2.5e-12, 800: 3.9e-12, 1600: 3.3e-10, 3200: 7.0e-10
- plain gap mean, printed beside and never scored: 0.003611399
- held-row correction: {'main': 5.4989169171318925e-09}
- second code, largest difference on this flow: 5.7e-05

## curved_channel.Cf_concave.R10.Re87000: turbulent
- start 1 (main), grids [800, 1600]: 0.004168199, 0.004164984
- start 2 (main), grids [800, 1600]: 0.004168199, 0.004164984
- finer grids (main), start 1: 200: 0.004230874, 400: 0.004180969, 800: 0.004168199, 1600: 0.004164984, 3200: 0.004164179
- finer grids (main), start 2: 200: 0.004230874, 400: 0.004180969, 800: 0.004168199, 1600: 0.004164984, 3200: 0.004164179
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.00416498, 0.00416498
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 3.0e-13, 400: 1.1e-12, 800: 5.6e-10, 1600: 7.9e-10, 3200: 3.9e-10
- plain gap mean, printed beside and never scored: 0.004167223
- held-row correction: {'main': 6.884635272625957e-09}
- second code, largest difference on this flow: 5.7e-05

## curved_channel.Cf_concave.R20.Re87000: turbulent
- start 1 (main), grids [800, 1600]: 0.004055674, 0.004052592
- start 2 (main), grids [800, 1600]: 0.004055674, 0.004052592
- finer grids (main), start 1: 200: 0.004115799, 400: 0.00406792, 800: 0.004055674, 1600: 0.004052592, 3200: 0.00405182
- finer grids (main), start 2: 200: 0.004115799, 400: 0.00406792, 800: 0.004055674, 1600: 0.004052592, 3200: 0.00405182
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.004052592, 0.004052592
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.6e-13, 400: 2.5e-11, 800: 4.0e-10, 1600: 1.6e-10, 3200: 1.0e-09
- plain gap mean, printed beside and never scored: 0.004053133
- held-row correction: {'main': 1.6767770714226474e-08}
- second code, largest difference on this flow: 5.7e-05

## curved_channel.Cf_concave.R3.Re87000: turbulent
- start 1 (main), grids [800, 1600]: 0.004739307, 0.004735347
- start 2 (main), grids [800, 1600]: 0.004739307, 0.004735347
- finer grids (main), start 1: 200: 0.004816292, 400: 0.004755026, 800: 0.004739307, 1600: 0.004735347, 3200: 0.004734355
- finer grids (main), start 2: 200: 0.004816292, 400: 0.004755026, 800: 0.004739307, 1600: 0.004735347, 3200: 0.004734355
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.004735299, 0.004735299
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.9e-13, 400: 1.6e-12, 800: 4.6e-10, 1600: 4.0e-10, 3200: 5.0e-11
- plain gap mean, printed beside and never scored: 0.004766212
- held-row correction: {'main': 3.866980486741851e-09}
- second code, largest difference on this flow: 5.7e-05

## curved_channel.Cf_concave.R40.5.Re87000: turbulent
- start 1 (main), grids [800, 1600]: 0.004000066, 0.003997066
- start 2 (main), grids [800, 1600]: 0.004000066, 0.003997066
- finer grids (main), start 1: 200: 0.004058621, 400: 0.004011989, 800: 0.004000066, 1600: 0.003997066, 3200: 0.003996314
- finer grids (main), start 2: 200: 0.004058621, 400: 0.004011989, 800: 0.004000066, 1600: 0.003997066, 3200: 0.003996314
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.003997065, 0.003997065
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.8e-13, 400: 5.7e-11, 800: 4.7e-11, 1600: 4.4e-10, 3200: 9.7e-11
- plain gap mean, printed beside and never scored: 0.003997195
- held-row correction: {'main': 3.6325923434818772e-09}
- second code, largest difference on this flow: 5.7e-05

## curved_channel.Cf_concave.R6.Re87000: turbulent
- start 1 (main), grids [800, 1600]: 0.004323802, 0.004320409
- start 2 (main), grids [800, 1600]: 0.004323802, 0.004320409
- finer grids (main), start 1: 200: 0.004389893, 400: 0.004337278, 800: 0.004323802, 1600: 0.004320409, 3200: 0.004319558
- finer grids (main), start 2: 200: 0.004389893, 400: 0.004337278, 800: 0.004323802, 1600: 0.004320409, 3200: 0.004319558
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.004320398, 0.004320398
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 2.6e-13, 400: 2.5e-12, 800: 3.9e-12, 1600: 3.3e-10, 3200: 7.0e-10
- plain gap mean, printed beside and never scored: 0.004326971
- held-row correction: {'main': 5.4989169171318925e-09}
- second code, largest difference on this flow: 5.7e-05

## compressible_channel.Cf.CH15A: turbulent
- start 1 (main), grids [400, 800]: 0.007991655, 0.007987972
- start 2 (main), grids [400, 800]: 0.007991655, 0.007987972
- finer grids (main), start 1: 200: 0.008006307, 400: 0.007991655, 800: 0.007987972, 1600: 0.00798705, 3200: 0.007986819
- finer grids (main), start 2: 200: 0.008006307, 400: 0.007991655, 800: 0.007987972, 1600: 0.00798705, 3200: 0.007986819
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.6e-05, 400: 8.7e-08, 800: 9.5e-08, 1600: 7.0e-08, 3200: 1.6e-07
- held-row correction: {'main': 1.7111857568993607e-09}
- second code, largest difference on this flow: 1.1e-05

## compressible_channel.Cf.CH15B: turbulent
- start 1 (main), grids [400, 800]: 0.006417953, 0.006413691
- start 2 (main), grids [400, 800]: 0.006417953, 0.006413691
- finer grids (main), start 1: 200: 0.006434885, 400: 0.006417953, 800: 0.006413691, 1600: 0.006412623, 3200: 0.006412355
- finer grids (main), start 2: 200: 0.006434885, 400: 0.006417953, 800: 0.006413691, 1600: 0.006412623, 3200: 0.006412355
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.6e-06, 400: 3.2e-09, 800: 8.5e-09, 1600: 2.3e-08, 3200: 9.0e-08
- held-row correction: {'main': 4.726919496550987e-09}
- second code, largest difference on this flow: 1.1e-05

## compressible_channel.Cf.CH15C: turbulent
- start 1 (main), grids [400, 800]: 0.005425113, 0.005420719
- start 2 (main), grids [400, 800]: 0.005425113, 0.005420719
- finer grids (main), start 1: 200: 0.005442547, 400: 0.005425113, 800: 0.005420719, 1600: 0.005419617, 3200: 0.005419341
- finer grids (main), start 2: 200: 0.005442547, 400: 0.005425113, 800: 0.005420719, 1600: 0.005419617, 3200: 0.005419341
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 6.2e-07, 400: 2.0e-09, 800: 3.1e-09, 1600: 1.2e-08, 3200: 1.3e-08
- held-row correction: {'main': 3.4756733374485104e-09}
- second code, largest difference on this flow: 1.1e-05

## compressible_channel.Cf.CH3: turbulent
- start 1 (main), grids [400, 800]: 0.0088125, 0.008809231
- start 2 (main), grids [400, 800]: 0.0088125, 0.008809231
- finer grids (main), start 1: 200: 0.008825438, 400: 0.0088125, 800: 0.008809231, 1600: 0.008808411, 3200: 0.008808205
- finer grids (main), start 2: 200: 0.008825438, 400: 0.0088125, 800: 0.008809231, 1600: 0.008808411, 3200: 0.008808205
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.6e-06, 400: 6.3e-08, 800: 5.5e-09, 1600: 1.4e-08, 3200: 6.7e-08
- held-row correction: {'main': 4.455513096409388e-09}
- second code, largest difference on this flow: 1.1e-05

## compressible_pipe.Cf.P15A: turbulent
- start 1 (main), grids [400, 800]: 0.009431722, 0.009426984
- start 2 (main), grids [400, 800]: 0.009431722, 0.009426984
- finer grids (main), start 1: 200: 0.009450574, 400: 0.009431722, 800: 0.009426984, 1600: 0.009425797, 3200: 0.0094255
- finer grids (main), start 2: 200: 0.009450574, 400: 0.009431722, 800: 0.009426984, 1600: 0.009425797, 3200: 0.0094255
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.009389114, 0.009389114
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 7.7e-07, 400: 1.1e-07, 800: 4.9e-08, 1600: 2.7e-07, 3200: 1.7e-07
- held-row correction: {'main': 1.5448823356510535e-09}
- second code, largest difference on this flow: 1.0e-05

## compressible_pipe.Cf.P15B: turbulent
- start 1 (main), grids [400, 800]: 0.007410809, 0.007405673
- start 2 (main), grids [400, 800]: 0.007410809, 0.007405673
- finer grids (main), start 1: 200: 0.00743121, 400: 0.007410809, 800: 0.007405673, 1600: 0.007404386, 3200: 0.007404064
- finer grids (main), start 2: 200: 0.00743121, 400: 0.007410809, 800: 0.007405673, 1600: 0.007404386, 3200: 0.007404064
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.007396591, 0.007396591
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 8.5e-08, 400: 4.9e-08, 800: 4.9e-08, 1600: 4.2e-08, 3200: 5.4e-08
- held-row correction: {'main': 2.056376757505177e-09}
- second code, largest difference on this flow: 1.0e-05

## compressible_pipe.Cf.P15C: turbulent
- start 1 (main), grids [400, 800]: 0.006194121, 0.006188965
- start 2 (main), grids [400, 800]: 0.006194121, 0.006188965
- finer grids (main), start 1: 200: 0.006214578, 400: 0.006194121, 800: 0.006188965, 1600: 0.006187672, 3200: 0.006187348
- finer grids (main), start 2: 200: 0.006214578, 400: 0.006194121, 800: 0.006188965, 1600: 0.006187672, 3200: 0.006187348
- E from all second derivatives (tensor form): never scored; starts 1 and 2: 0.006185815, 0.006185815
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 1.3e-07, 400: 3.7e-08, 800: 2.7e-08, 1600: 9.7e-09, 3200: 2.9e-08
- held-row correction: {'main': 3.289987662618087e-09}
- second code, largest difference on this flow: 1.0e-05

## sink_flow.Re_theta.K1.5e-06: turbulent
- start 1 (main), grids [800, 1600]: 583.6377, 583.3691
- start 2 (main), grids [800, 1600]: 583.6377, 583.3691
- finer grids (main), start 1: 200: 588.9414, 400: 584.7083, 800: 583.6377, 1600: 583.3691, 3200: 583.3019
- finer grids (main), start 2: 200: 588.9414, 400: 584.7083, 800: 583.6377, 1600: 583.3691, 3200: 583.3019
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 4.7e-09, 400: 7.8e-09, 800: 2.1e-08, 1600: 3.3e-08, 3200: 7.1e-08
- accepted ambient level (start 1, start 2): [1, 1]
- held-row correction: {'main': 3.723623622144075e-07}
- second code, largest difference on this flow: 3.8e-05

## sink_flow.Re_theta.K2.5e-06: turbulent
- start 1 (main), grids [800, 1600]: 350.6236, 350.4808
- start 2 (main), grids [800, 1600]: 350.6236, 350.4808
- finer grids (main), start 1: 200: 353.4623, 400: 351.1939, 800: 350.6236, 1600: 350.4808, 3200: 350.445
- finer grids (main), start 2: 200: 353.4622, 400: 351.1939, 800: 350.6236, 1600: 350.4808, 3200: 350.445
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 3.9e-09, 400: 7.8e-09, 800: 2.2e-08, 1600: 4.2e-08, 3200: 8.3e-08
- accepted ambient level (start 1, start 2): [1, 1]
- held-row correction: {'main': 5.3943129139102815e-08}
- second code, largest difference on this flow: 3.8e-05

## sink_flow.Re_theta.K2.75e-06: turbulent
- start 1 (main), grids [800, 1600]: 314.8661, 314.7343
- start 2 (main), grids [800, 1600]: 314.8661, 314.7343
- finer grids (main), start 1: 200: 317.476, 400: 315.3918, 800: 314.8661, 1600: 314.7343, 3200: 314.7013
- finer grids (main), start 2: 200: 317.476, 400: 315.3918, 800: 314.8661, 1600: 314.7343, 3200: 314.7013
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 5.5e-09, 400: 6.5e-09, 800: 1.8e-08, 1600: 3.4e-08, 3200: 9.8e-08
- accepted ambient level (start 1, start 2): [1, 1]
- held-row correction: {'main': 1.7062375372992157e-09}
- second code, largest difference on this flow: 3.8e-05

## sink_flow.H.K1.5e-06: turbulent
- start 1 (main), grids [400, 800]: 1.480939, 1.481598
- start 2 (main), grids [400, 800]: 1.480939, 1.481598
- finer grids (main), start 1: 200: 1.478382, 400: 1.480939, 800: 1.481598, 1600: 1.481764, 3200: 1.481806
- finer grids (main), start 2: 200: 1.478382, 400: 1.480939, 800: 1.481598, 1600: 1.481764, 3200: 1.481806
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 4.7e-09, 400: 7.8e-09, 800: 2.1e-08, 1600: 3.3e-08, 3200: 7.1e-08
- accepted ambient level (start 1, start 2): [1, 1]
- held-row correction: {'main': 3.8934248181511454e-08}
- second code, largest difference on this flow: 3.8e-05

## sink_flow.H.K2.5e-06: turbulent
- start 1 (main), grids [400, 800]: 1.643506, 1.644627
- start 2 (main), grids [400, 800]: 1.643506, 1.644627
- finer grids (main), start 1: 200: 1.639112, 400: 1.643506, 800: 1.644627, 1600: 1.644909, 3200: 1.644979
- finer grids (main), start 2: 200: 1.639112, 400: 1.643506, 800: 1.644627, 1600: 1.644909, 3200: 1.644979
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 3.9e-09, 400: 7.8e-09, 800: 2.2e-08, 1600: 4.2e-08, 3200: 8.3e-08
- accepted ambient level (start 1, start 2): [1, 1]
- held-row correction: {'main': 7.051180700326041e-09}
- second code, largest difference on this flow: 3.8e-05

## sink_flow.H.K2.75e-06: turbulent
- start 1 (main), grids [400, 800]: 1.69476, 1.696109
- start 2 (main), grids [400, 800]: 1.69476, 1.696109
- finer grids (main), start 1: 200: 1.689497, 400: 1.69476, 800: 1.696109, 1600: 1.696449, 3200: 1.696534
- finer grids (main), start 2: 200: 1.689497, 400: 1.69476, 800: 1.696109, 1600: 1.696449, 3200: 1.696534
- largest scaled residual by grid (limit 0.0001; 0 solves refused): 200: 5.5e-09, 400: 6.5e-09, 800: 1.8e-08, 1600: 3.4e-08, 3200: 9.8e-08
- accepted ambient level (start 1, start 2): [1, 1]
- held-row correction: {'main': 2.2622382997647966e-10}
- second code, largest difference on this flow: 3.8e-05


# B1D scores (wall-bounded 1-D), partial: F4, F7 left out

- Column **Launder-Sharma k-epsilon**: fitted-row labels none declared; tools/b1d_ke_rows.py @ c75d57e371b7b2033e6b0a42253b1a25d4d8a5b4; tools/b1d_ke_answers.py @ none.

## Headline with F7: not available, partial: F4, F7 left out

F7 does not enter: not all its rows are run for every column.

## Headline without F7: mean of F1, F2, F3, F5, F6, F8 (6 of 8 families), partial: F4 left out (wall-bounded 1-D)

| column | headline | rows passed in these families |
|---|---|---|
| Launder-Sharma k-epsilon | 15.4% | 16 of 110 |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, cp_corenflos.Retau_fixed.poiseuille_type 3.9%, cp_corenflos.Retau_moving.poiseuille_type 5.6%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Family scores [rows passed] (wall-bounded 1-D)

| family | Launder-Sharma k-epsilon |
|---|---|
| F1 pressure-driven | 14.6% [7/35] |
| F2 shear-driven | 12.5% [4/22] |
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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Flow scores [rows passed] (wall-bounded 1-D)

| family | flow | Launder-Sharma k-epsilon |
|---|---|---|
| F1 | channel | 0.0% [0/5] |
| F1 | pipe | 41.7% [5/12] |
| F1 | open_channel | 0.0% [0/6] |
| F1 | annulus_axial | 16.7% [2/12] |
| F2 | couette | 0.0% [0/6] |
| F2 | couette_poiseuille | 25.0% [4/16] |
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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed at w/2 / w / 2w (wall-bounded 1-D)

| family | Launder-Sharma k-epsilon |
|---|---|
| F1 | 3 / 7 / 12 of 35 (35 run) |
| F2 | 4 / 4 / 4 of 22 (22 run) |
| F3 | 1 / 1 / 1 of 27 (27 run) |
| F4 | 0 / 0 / 0 of 2 (0 run) |
| F5 | 0 / 0 / 0 of 13 (13 run) |
| F6 | 3 / 3 / 4 of 7 (7 run) |
| F7 | 0 / 0 / 0 of 5 (0 run) |
| F8 | 0 / 1 / 1 of 6 (6 run) |
| all | 11 / 16 / 22 of 117 (110 run) |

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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed, fitted rows counted apart (wall-bounded 1-D)

| family | rows | Launder-Sharma k-epsilon |
|---|---|---|
| F1 | no label | 7 of 35 (35 run) |
| F2 | no label | 4 of 22 (22 run) |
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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Scored rows: Launder-Sharma k-epsilon (wall-bounded 1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| channel.Ub.Re186 | 15.711 | 0.85% | fail | 17.0005 | 17.0005 / 17.0005 | +8.21% | second route does not test the scored number | none given |
| channel.Ub.Re547 | 18.4008 | 0.95% | fail | 19.5718 | 19.5718 / 19.5718 | +6.36% | second route does not test the scored number | none given |
| channel.Ub.Re934 | 19.8271 | 0.94% | fail | 20.8251 | 20.8251 / 20.8251 | +5.03% | second route does not test the scored number | none given |
| channel.Ub.Re2004 | 21.7482 | 1.00% | fail | 22.6038 | 22.6038 / 22.6038 | +3.93% | second route does not test the scored number | none given |
| channel.Ub.Re4179 | 23.5234 | 0.79% | fail | 24.3102 | 24.3102 / 24.3102 | +3.34% | second route does not test the scored number | none given |
| pipe.Ub.Re496 | 17.1509 | 0.74% | fail | 17.9268 | 17.9268 / 17.9268 | +4.52% |  | none given |
| pipe.Ub.Re1132 | 19.4312 | 0.95% | fail | 19.9485 | 19.9485 / 19.9485 | +2.66% |  | none given |
| pipe.Ub.Re1972 | 20.9178 | 1.60% | fail | 21.2797 | 21.2797 / 21.2797 | +1.73% | near | none given |
| pipe.Ub.Re3027 | 21.9668 | 1.87% | pass | 22.291 | 22.291 / 22.291 | +1.48% |  | none given |
| pipe.Ub.Re6008 | 23.7188 | 1.98% | pass | 23.9069 | 23.9069 / 23.9069 | +0.79% |  | none given |
| pipe.Ub.Re12055 | 25.3845 | 1.92% | pass | 25.5311 | 25.5311 / 25.5311 | +0.58% |  | none given |
| superpipe.lambda.4af | 0.019277 | 2.88% | fail | 0.0180333 | 0.0180333 / 0.0180333 | -6.45% |  | none given |
| superpipe.lambda.8f | 0.015255 | 3.11% | fail | 0.0144959 | 0.0144959 / 0.0144959 | -4.98% | near | none given |
| superpipe.lambda.11f | 0.013223 | 3.96% | fail | 0.0125407 | 0.0125407 / 0.0125407 | -5.16% | near | none given |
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
| annulus_axial.Cf_o.alpha0.111 | 0.00733 | 4.97% | pass | 0.00698215 | 0.00698215 / 0.00698215 | -4.75% | no second route | none given |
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
| cp_corenflos.Retau_fixed.poiseuille_type | 143.55 | 3.92% | pass | 143.046 | 143.046 / 143.046 | -0.35% | no second route | none given |
| cp_corenflos.Retau_fixed.intermediate_type | 139.59 | 1.00% | pass | 139.08 | 139.08 / 139.08 | -0.37% | no second route | none given |
| cp_corenflos.Retau_moving.poiseuille_type | 82.17 | 5.63% | fail | 72.0601 | 72.0601 / 72.0601 | -12.30% | no second route | none given |
| cp_cpqs.Retau_fpg.C3000a | 281.38 | 0.50% | fail | 274.467 | 274.467 / 274.467 | -2.46% |  | none given |
| cp_cpqs.Retau_fpg.C6000a | 525.698 | 0.50% | fail | 514.352 | 514.352 / 514.352 | -2.16% |  | none given |
| cp_cpqs.Retau_fpg.C6000b | 532.099 | 0.50% | fail | 519.605 | 519.605 / 519.605 | -2.35% |  | none given |
| cp_cpqs.Retau_fpg.C12000a | 979.326 | 0.50% | fail | 961.499 | 961.499 / 961.499 | -1.82% |  | none given |
| cp_cpqs.Retau_fpg.C12000b | 997.605 | 0.50% | fail | 976.158 | 976.158 / 976.158 | -2.15% |  | none given |
| cp_cheng.Retau_top.Re4000 | 304 | 0.81% | fail | 283.686 | 283.686 / 283.686 | -6.68% | no second route | none given |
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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Reported rows, never counted: Launder-Sharma k-epsilon (wall-bounded 1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| cp_corenflos.Retau_fixed.couette_type.typcou4 | 114.84 | 1.00% | reported | 131.933 | 131.933 / 131.933 | +14.88% | no second route | none given |
| cp_corenflos.Retau_moving.couette_type.typcou4 | 114.84 | 1.00% | reported | 139.144 | 139.144 / 139.144 | +21.16% | no second route | none given |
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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers b60a52143b59adaf9bb0b1880c697aa948cd28069dfa0cb32e02ead116fcce07; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d
