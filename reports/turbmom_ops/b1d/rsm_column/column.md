# B1D: the SSG/LRR-omega column

Second edition: 15 of 112 rows passed (wall rows, with the 13 sink and supersonic rows), 13 of them rough rows it cannot run.

First edition: 11 of 114 rows passed (wall rows, with the 13 sink and supersonic rows), 13 of them rough rows it cannot run.

Column: SSG/LRR-omega (SSGLRR-RSM-w2012, NASA TMR), a further yardstick with transport equations for the stresses. Page: reports/turbmom_ops/b1d/baseline_rsm.md.

Rows of two-wall cases are started from each wall's own friction velocity (SPEC section 4) and only those results are scored. The earlier runs of the same cases from one rms value for both walls are printed beside, never scored.

Laminar test for this column: the largest k/(omega nu) below 1. Algebraic stress models are not covered by that sentence of SPEC section 4.

Rough-wall rows read "cannot run", a fail: no roughness condition is published for this model.

Free shear is absent: it is not solved for this column (unfinished). Its rows read "not run".

Second code: this model's own, written from the TMR text; no other model's comparison is used. Logs: validation/turbmom_b1d_ssglrr_compare.log, _extremes.log, _rotation.log, _more_compare.log.

Sign: omega^(-1/2) and every normal stress (so k) are positive at every node of every accepted and check solve by the solvers' starts, grid transfers and step limiter (baseline_rsm.md section 20; validation/turbmom_b1d_ssglrr_positivity.log, off the rows).

Acceptance of a solve: one full, unlimited Newton step changes no unknown by more than the tolerance (relative; 1e-7, the tighter check 1e-8) at a pseudo-time step above 1e4 flow times, the driving value and its constraint included. No node-by-node residual is tested in acceptance, neither on limited nor on unlimited unknowns; the residual enters through SPEC section 4's held-row correction J^-1 R (central differences, no pseudo-time, held above 1e-5).

Held rows (SPEC section 4) appear in the tables as "not run: no answer given".

Six verdicts have no second-code comparison at their rotation rate: rotating channel Ro 2.1 and 2.7 (both walls), rotating pipe N 2 and 4. Off the rows, at Ro 2.5 and at N 3, neither code converged.

Couette-Poiseuille near zero stress: the per-wall runner reaches its answer by carrying up the 100-cell field. Started directly on 200 cells both starts fail there, and on 400 the tenfold one (judge, off the rows), so agreement of the two starts is weak evidence of a unique solution there.

The partial headline and the "of 117" in the tables below are not to be quoted. The count to quote is the one stated here; other models are compared on the same 112 rows only.

The five CPQS rows and Corenflos intermediate are started from each wall's own reference value (the wall without a row from the source's value), on a grid graded at each wall by that wall's value; those results count and the earlier ones are printed beside. "unconverged" on these six means this iteration on this grid; off the rows the same start reached the common solution on another grid.

Sink flow and supersonic channel and pipe: second code turbmom_b1d_ssglrr_layers_compare.log; checks of SPEC section 8 from turbmom_b1d_ssglrr_laminar_layers.log and the flow's own lines of turbmom_b1d_ssglrr_layers_mms.log. That second code covers one condition per flow; the judge's own solver adds the sink at K 2e-6 and the channel at Mach 2 and 3.3, within 2e-5.

Check for false coarse-grid states, in scored rows (112): 92 stand, 7 have SPEC's own status and are possibly a coarse-grid state, 13 have no record (cannot run or not answered). The record that counts: the per-wall run for the two-wall cases, the added run where it solved the row again, else run 1, run 2 or the sink and supersonic run.

Possibly a coarse-grid state: cp_cpqs.Retau_fpg.C6000a, rotating_channel.Retau_stable.Reb30000.Ro2.1, rotating_channel.Retau_stable.Reb30000.Ro2.7, rotating_channel.Retau_unstable.Reb30000.Ro2.1, rotating_channel.Retau_unstable.Reb30000.Ro2.7, rotating_pipe.lambda.Re0_3020.16.N2.case34, rotating_pipe.lambda.Re0_3020.16.N4.case35.

Node-by-node replay pending: rotating_channel.Retau_stable.Reb30000.Ro2.1, rotating_channel.Retau_stable.Reb30000.Ro2.7, rotating_channel.Retau_unstable.Reb30000.Ro2.1, rotating_channel.Retau_unstable.Reb30000.Ro2.7, rotating_pipe.lambda.Re0_3020.16.N2.case34, rotating_pipe.lambda.Re0_3020.16.N4.case35.

An accepted pair already ending at 3200 cells or finer, which no finer grid tests: cp_cpqs.Retau_fpg.C3000a.

Failed node-residual readings, all listed, none solved again (baseline_rsm.md sections 22 and 23). By the reading as ruled: run 1 part 029 (rotating pipe, a check solve), per-wall part 008 (Couette-Poiseuille CP3, a solve in the accepted grids), sink part 007 (K 1.5e-6) and part 008 (K 2.5e-6), each a solve in the accepted grids. Their rows stand by the check for false coarse-grid states: both starts have an accepted pair and agree, neither carries a finer-grid label, no failure is on the finest grid and |R| is at most 1e-9 of the column.

Above the line by the first reading only (run 1 part 013, per-wall parts 001 and 004): they pass the reading as ruled after the numbers had been seen (symmetry-zero components, section 22).

The check cannot exclude a false state shared by both starts on every grid to 3200.

## Runs: faults and repeats

- six: 39 records written, 1 failed parts
  - six part 32: machine fault: machine fault: the container restarted during the solve; no record was written
  - six part 32: attempt 2
- other: 26 records written, 0 failed parts
- walls: 24 records written, 0 failed parts
- layers: 10 records written, 0 failed parts
- add: 6 records written, 0 failed parts

## Notes by row

### channel.Ub.Re186
- largest |shear stress|/(nu |strain|) 104
- finer grids, start 1: 100: 15.03, 200: 15.0343, 400: 15.0353, 800: 15.0356, 1600: 15.0357, 3200: 15.0357
- finer grids, start 2: 100: 15.03, 200: 15.0343, 400: 15.0353, 800: 15.0356, 1600: 15.0357, 3200: 15.0357

### channel.Ub.Re547
- largest |shear stress|/(nu |strain|) 532
- finer grids, start 1: 100: 17.9859, 200: 17.9941, 400: 17.9962, 800: 17.9967, 1600: 17.9968, 3200: 17.9968
- finer grids, start 2: 100: 17.9859, 200: 17.9941, 400: 17.9962, 800: 17.9967, 1600: 17.9968, 3200: 17.9968

### channel.Ub.Re934
- largest |shear stress|/(nu |strain|) 758
- finer grids, start 1: 100: 19.3672, 200: 19.3778, 400: 19.3805, 800: 19.3812, 1600: 19.3813, 3200: 19.3814
- finer grids, start 2: 100: 19.3672, 200: 19.3778, 400: 19.3805, 800: 19.3812, 1600: 19.3813, 3200: 19.3814

### channel.Ub.Re2004
- largest |shear stress|/(nu |strain|) 674
- finer grids, start 1: 100: 21.2781, 200: 21.2928, 400: 21.2964, 800: 21.2974, 1600: 21.2976, 3200: 21.2976
- finer grids, start 2: 100: 21.2781, 200: 21.2928, 400: 21.2964, 800: 21.2974, 1600: 21.2976, 3200: 21.2976

### channel.Ub.Re4179
- largest |shear stress|/(nu |strain|) 1.04e+03
- finer grids, start 1: 100: 23.0757, 200: 23.0951, 400: 23.1, 800: 23.1012, 1600: 23.1015, 3200: 23.1016
- finer grids, start 2: 100: 23.0757, 200: 23.0951, 400: 23.1, 800: 23.1012, 1600: 23.1015, 3200: 23.1016

### pipe.Ub.Re496
- largest |shear stress|/(nu |strain|) 49.4
- finer grids, start 1: 100: 16.6911, 200: 16.6975, 400: 16.6991, 800: 16.6995, 1600: 16.6996, 3200: 16.6997
- finer grids, start 2: 100: 16.6911, 200: 16.6975, 400: 16.6991, 800: 16.6995, 1600: 16.6996, 3200: 16.6997

### pipe.Ub.Re1132
- largest |shear stress|/(nu |strain|) 117
- finer grids, start 1: 100: 18.8884, 200: 18.8983, 400: 18.9008, 800: 18.9015, 1600: 18.9016, 3200: 18.9017
- finer grids, start 2: 100: 18.8884, 200: 18.8983, 400: 18.9008, 800: 18.9015, 1600: 18.9016, 3200: 18.9017

### pipe.Ub.Re1972
- largest |shear stress|/(nu |strain|) 207
- finer grids, start 1: 100: 20.304, 200: 20.3168, 400: 20.32, 800: 20.3208, 1600: 20.321, 3200: 20.321
- finer grids, start 2: 100: 20.304, 200: 20.3168, 400: 20.32, 800: 20.3208, 1600: 20.321, 3200: 20.321

### pipe.Ub.Re3027
- largest |shear stress|/(nu |strain|) 320
- finer grids, start 1: 100: 21.367, 200: 21.3822, 400: 21.386, 800: 21.387, 1600: 21.3872, 3200: 21.3873
- finer grids, start 2: 100: 21.367, 200: 21.3822, 400: 21.386, 800: 21.387, 1600: 21.3872, 3200: 21.3873

### pipe.Ub.Re6008
- largest |shear stress|/(nu |strain|) 639
- finer grids, start 1: 100: 23.0499, 200: 23.0695, 400: 23.0744, 800: 23.0756, 1600: 23.0759, 3200: 23.076
- finer grids, start 2: 100: 23.0499, 200: 23.0695, 400: 23.0744, 800: 23.0756, 1600: 23.0759, 3200: 23.076

### pipe.Ub.Re12055
- largest |shear stress|/(nu |strain|) 1.29e+03
- finer grids, start 1: 100: 24.7284, 200: 24.7532, 400: 24.7594, 800: 24.761, 1600: 24.7614, 3200: 24.7615
- finer grids, start 2: 100: 24.7284, 200: 24.7532, 400: 24.7594, 800: 24.761, 1600: 24.7614, 3200: 24.7615

### superpipe.lambda.4af
- largest |shear stress|/(nu |strain|) 189
- finer grids, start 1: 100: 0.0198585, 200: 0.0198343, 400: 0.0198283, 800: 0.0198268, 1600: 0.0198264, 3200: 0.0198263
- finer grids, start 2: 100: 0.0198585, 200: 0.0198343, 400: 0.0198283, 800: 0.0198268, 1600: 0.0198264, 3200: 0.0198263

### superpipe.lambda.8f
- largest |shear stress|/(nu |strain|) 535
- finer grids, start 1: 100: 0.0156416, 200: 0.0156162, 400: 0.0156099, 800: 0.0156083, 1600: 0.0156079, 3200: 0.0156078
- finer grids, start 2: 100: 0.0156416, 200: 0.0156162, 400: 0.0156099, 800: 0.0156083, 1600: 0.0156079, 3200: 0.0156078

### superpipe.lambda.11f
- largest |shear stress|/(nu |strain|) 1.14e+03
- finer grids, start 1: 100: 0.0133919, 200: 0.0133657, 400: 0.0133592, 800: 0.0133576, 1600: 0.0133572, 3200: 0.0133571
- finer grids, start 2: 100: 0.0113335, 200: 0.0133657, 400: 0.0133592, 800: 0.0133576, 1600: 0.0133572, 3200: 0.0133571

### superpipe.lambda.14f
- largest |shear stress|/(nu |strain|) 2.65e+03
- finer grids, start 1: 100: 0.0114294, 200: 0.0114025, 400: 0.0113958, 800: 0.0113941, 1600: 0.0113937, 3200: 0.0113936
- finer grids, start 2: 100: 0.0114294, 200: 0.0114025, 400: 0.0113958, 800: 0.0113941, 1600: 0.0113937, 3200: 0.0113936

### superpipe.lambda.18f
- largest |shear stress|/(nu |strain|) 6.49e+03
- finer grids, start 1: 100: 0.00945672, 200: 0.00942891, 400: 0.00942195, 800: 0.00942021, 1600: 0.00941978, 3200: 0.00941967
- finer grids, start 2: 100: 0.00945672, 200: 0.00942891, 400: 0.00942195, 800: 0.00942021, 1600: 0.00941978, 3200: 0.00941967

### superpipe.lambda.21f
- largest |shear stress|/(nu |strain|) 8.33e+03
- finer grids, start 1: 100: 0.00836383, 200: 0.00833544, 400: 0.00832834, 800: 0.00832656, 1600: 0.00832612, 3200: 0.00832601
- finer grids, start 2: 100: 0.00836383, 200: 0.00833544, 400: 0.00832834, 800: 0.00832656, 1600: 0.00832612, 3200: 0.00832601

### open_channel.Ub.Re181
- largest |shear stress|/(nu |strain|) 111
- finer grids, start 1: 100: 15.0725, 200: 15.0762, 400: 15.0771, 800: 15.0773, 1600: 15.0774, 3200: 15.0774
- finer grids, start 2: 100: 15.0725, 200: 15.0762, 400: 15.0771, 800: 15.0773, 1600: 15.0774, 3200: 15.0774

### open_channel.Ub.Re541
- largest |shear stress|/(nu |strain|) 521
- finer grids, start 1: 100: 18.0243, 200: 18.0315, 400: 18.0333, 800: 18.0338, 1600: 18.0339, 3200: 18.0339
- finer grids, start 2: 100: 18.0243, 200: 18.0315, 400: 18.0333, 800: 18.0338, 1600: 18.0339, 3200: 18.0339

### open_channel.Ub.Re994
- largest |shear stress|/(nu |strain|) 687
- finer grids, start 1: 100: 19.5926, 200: 19.6024, 400: 19.6049, 800: 19.6055, 1600: 19.6057, 3200: 19.6057
- finer grids, start 2: 100: 19.5926, 200: 19.6024, 400: 19.6049, 800: 19.6055, 1600: 19.6057, 3200: 19.6057

### open_channel.Ub.Re1996
- largest |shear stress|/(nu |strain|) 695
- finer grids, start 1: 100: 21.3294, 200: 21.3427, 400: 21.3461, 800: 21.3469, 1600: 21.3471, 3200: 21.3471
- finer grids, start 2: 100: 21.3294, 200: 21.3427, 400: 21.3461, 800: 21.3469, 1600: 21.3471, 3200: 21.3471

### open_channel.Ub.Re3009
- largest |shear stress|/(nu |strain|) 1.52e+03
- finer grids, start 1: 100: 22.3269, 200: 22.3425, 400: 22.3464, 800: 22.3474, 1600: 22.3477, 3200: 22.3477
- finer grids, start 2: 100: 22.3269, 200: 22.3425, 400: 22.3464, 800: 22.3474, 1600: 22.3477, 3200: 22.3477

### open_channel.Ub.Re6010
- largest |shear stress|/(nu |strain|) 1.14e+03
- finer grids, start 1: 100: 24.0158, 200: 24.036, 400: 24.0411, 800: 24.0423, 1600: 24.0426, 3200: 24.0427
- finer grids, start 2: 100: 24.0158, 200: 24.036, 400: 24.0411, 800: 24.0423, 1600: 24.0426, 3200: 24.0427

### annulus_axial.Cf_i.alpha0.0244
- largest |shear stress|/(nu |strain|) 184
- finer grids, start 1: 100: 0.0194681, 200: 0.0193939, 400: 0.019371, 800: 0.019365, 1600: 0.0193635, 3200: 0.0193631
- finer grids, start 2: 100: 0.0183933, 200: 0.0193939, 400: 0.019371, 800: 0.019365, 1600: 0.0193635, 3200: 0.0193631
- rms start, printed beside and never scored: turbulent; start 1: 0.019371 0.019365; start 2: 0.019371 0.019365
- rms start run: largest |shear stress|/(nu |strain|) 184
- rms start run: finer grids, start 1: 100: 0.0194681, 200: 0.0193939, 400: 0.019371, 800: 0.019365, 1600: 0.0193635, 3200: 0.0193631
- rms start run: finer grids, start 2: 100: 0.0194681, 200: 0.0193939, 400: 0.019371, 800: 0.019365, 1600: 0.0193635, 3200: 0.0193631

### annulus_axial.Cf_i.alpha0.0476
- largest |shear stress|/(nu |strain|) 205
- finer grids, start 1: 100: 0.0157804, 200: 0.0157218, 400: 0.0157035, 800: 0.0156987, 1600: 0.0156975, 3200: 0.0156972
- finer grids, start 2: 100: 0.0148661, 200: 0.0157218, 400: 0.0157035, 800: 0.0156987, 1600: 0.0156975, 3200: 0.0156972
- rms start, printed beside and never scored: turbulent; start 1: 0.0157035 0.0156987; start 2: 0.0157035 0.0156987
- rms start run: largest |shear stress|/(nu |strain|) 205
- rms start run: finer grids, start 1: 100: 0.0157804, 200: 0.0157218, 400: 0.0157035, 800: 0.0156987, 1600: 0.0156975, 3200: 0.0156972
- rms start run: finer grids, start 2: 100: 0.0157804, 200: 0.0157218, 400: 0.0157035, 800: 0.0156987, 1600: 0.0156975, 3200: 0.0156972

### annulus_axial.Cf_i.alpha0.111
- largest |shear stress|/(nu |strain|) 160
- finer grids, start 1: 100: 0.0127653, 200: 0.012723, 400: 0.0127092, 800: 0.0127057, 1600: 0.0127048, 3200: 0.0127046
- finer grids, start 2: 100: 0.0130552, 200: 0.012723, 400: 0.0127092, 800: 0.0127057, 1600: 0.0127048, 3200: 0.0127046
- rms start, printed beside and never scored: turbulent; start 1: 0.0127092 0.0127057; start 2: 0.0127092 0.0127057
- rms start run: largest |shear stress|/(nu |strain|) 160
- rms start run: finer grids, start 1: 100: 0.0127653, 200: 0.012723, 400: 0.0127092, 800: 0.0127057, 1600: 0.0127048, 3200: 0.0127046
- rms start run: finer grids, start 2: 100: 0.00761592, 200: 0.012723, 400: 0.0127092, 800: 0.0127057, 1600: 0.0127048, 3200: 0.0127046

### annulus_axial.Cf_i.alpha0.2
- largest |shear stress|/(nu |strain|) 115
- finer grids, start 1: 100: 0.00745979, 200: 0.0113153, 400: 0.0113041, 800: 0.0113012, 1600: 0.0113004, 3200: 0.0113002
- finer grids, start 2: 100: 0.00798711, 200: 0.0084, 400: 0.0113041, 800: 0.0113012, 1600: 0.0113004, 3200: 0.0113002
- rms start, printed beside and never scored: turbulent; start 1: 0.0113153 0.0113041; start 2: 0.0113153 0.0113041
- rms start run: largest |shear stress|/(nu |strain|) 115
- rms start run: finer grids, start 1: 100: 0.0113498, 200: 0.0113153, 400: 0.0113041, 800: 0.0113012, 1600: 0.0113004, 3200: 0.0113002
- rms start run: finer grids, start 2: 100: 0.0113498, 200: 0.0113153, 400: 0.0113041, 800: 0.0113012, 1600: 0.0113004, 3200: 0.0113002

### annulus_axial.Cf_i.alpha0.5
- largest |shear stress|/(nu |strain|) 243
- finer grids, start 1: 100: 0.00989372, 200: 0.00986689, 400: 0.0098582, 800: 0.00985595, 1600: 0.00985538, 3200: 0.00985524
- finer grids, start 2: 100: 0.00465301, 200: 0.00986689, 400: 0.0098582, 800: 0.00985595, 1600: 0.00985538, 3200: 0.00985524
- rms start, printed beside and never scored: turbulent; start 1: 0.00986689 0.0098582; start 2: 0.00986689 0.0098582
- rms start run: largest |shear stress|/(nu |strain|) 243
- rms start run: finer grids, start 1: 100: 0.00989372, 200: 0.00986689, 400: 0.0098582, 800: 0.00985595, 1600: 0.00985538, 3200: 0.00985524
- rms start run: finer grids, start 2: 100: 0.00989372, 200: 0.00986689, 400: 0.0098582, 800: 0.00985595, 1600: 0.00985538, 3200: 0.00985524

### annulus_axial.Cf_i.alpha0.99
- largest |shear stress|/(nu |strain|) 68.5
- finer grids, start 1: 100: 0.00923114, 200: 0.00920769, 400: 0.00920016, 800: 0.00919822, 1600: 0.00919773, 3200: 0.00919761
- finer grids, start 2: 100: 0.00923114, 200: 0.00920769, 400: 0.00920016, 800: 0.00919822, 1600: 0.00919773, 3200: 0.00919761
- rms start, printed beside and never scored: turbulent; start 1: 0.00920769 0.00920016; start 2: 0.00920769 0.00920016
- rms start run: largest |shear stress|/(nu |strain|) 68.5
- rms start run: finer grids, start 1: 100: 0.00923114, 200: 0.00920769, 400: 0.00920016, 800: 0.00919822, 1600: 0.00919773, 3200: 0.00919761
- rms start run: finer grids, start 2: 100: 0.00923114, 200: 0.00920769, 400: 0.00920016, 800: 0.00919822, 1600: 0.00919773, 3200: 0.00919761

### annulus_axial.Cf_o.alpha0.0244
- largest |shear stress|/(nu |strain|) 242
- finer grids, start 1: 100: 0.0082562, 200: 0.00823866, 400: 0.00823392, 800: 0.00823272, 1600: 0.00823242, 3200: 0.00823235
- finer grids, start 2: 100: 0.00418882, 200: 0.00823866, 400: 0.00823392, 800: 0.00823272, 1600: 0.00823242, 3200: 0.00823235
- rms start, printed beside and never scored: turbulent; start 1: 0.00823866 0.00823392; start 2: 0.00823866 0.00823392
- rms start run: largest |shear stress|/(nu |strain|) 242
- rms start run: finer grids, start 1: 100: 0.0082562, 200: 0.00823866, 400: 0.00823392, 800: 0.00823272, 1600: 0.00823242, 3200: 0.00823235
- rms start run: finer grids, start 2: 100: 0.0082562, 200: 0.00823866, 400: 0.00823392, 800: 0.00823272, 1600: 0.00823242, 3200: 0.00823235

### annulus_axial.Cf_o.alpha0.0476
- largest |shear stress|/(nu |strain|) 299
- finer grids, start 1: 100: 0.00833061, 200: 0.00831194, 400: 0.00830667, 800: 0.00830532, 1600: 0.00830499, 3200: 0.0083049
- finer grids, start 2: 100: 0.00391912, 200: 0.00831194, 400: 0.00830667, 800: 0.00830532, 1600: 0.00830499, 3200: 0.0083049
- rms start, printed beside and never scored: turbulent; start 1: 0.00831194 0.00830667; start 2: 0.00831194 0.00830667
- rms start run: largest |shear stress|/(nu |strain|) 299
- rms start run: finer grids, start 1: 100: 0.00833061, 200: 0.00831194, 400: 0.00830667, 800: 0.00830532, 1600: 0.00830499, 3200: 0.0083049
- rms start run: finer grids, start 2: 100: 0.00833061, 200: 0.00831194, 400: 0.00830667, 800: 0.00830532, 1600: 0.00830499, 3200: 0.0083049

### annulus_axial.Cf_o.alpha0.111
- largest |shear stress|/(nu |strain|) 196
- finer grids, start 1: 100: 0.00842869, 200: 0.00840903, 400: 0.00840312, 800: 0.00840161, 1600: 0.00840123, 3200: 0.00840113
- finer grids, start 2: 100: 0.00330043, 200: 0.00840903, 400: 0.00840312, 800: 0.00840161, 1600: 0.00840123, 3200: 0.00840113
- rms start, printed beside and never scored: turbulent; start 1: 0.00840903 0.00840312; start 2: 0.00840903 0.00840312
- rms start run: largest |shear stress|/(nu |strain|) 196
- rms start run: finer grids, start 1: 100: 0.00842869, 200: 0.00840903, 400: 0.00840312, 800: 0.00840161, 1600: 0.00840123, 3200: 0.00840113
- rms start run: finer grids, start 2: 100: 0.00836853, 200: 0.00840903, 400: 0.00840312, 800: 0.00840161, 1600: 0.00840123, 3200: 0.00840113

### annulus_axial.Cf_o.alpha0.2
- largest |shear stress|/(nu |strain|) 115
- finer grids, start 1: 100: 0.00842028, 200: 0.00850475, 400: 0.00849851, 800: 0.00849691, 1600: 0.0084965, 3200: 0.0084964
- finer grids, start 2: 100: 0.00842811, 200: 0.00841739, 400: 0.00849851, 800: 0.00849691, 1600: 0.0084965, 3200: 0.0084964
- rms start, printed beside and never scored: turbulent; start 1: 0.00850475 0.00849851; start 2: 0.00850475 0.00849851
- rms start run: largest |shear stress|/(nu |strain|) 115
- rms start run: finer grids, start 1: 100: 0.00852499, 200: 0.00850475, 400: 0.00849851, 800: 0.00849691, 1600: 0.0084965, 3200: 0.0084964
- rms start run: finer grids, start 2: 100: 0.00852499, 200: 0.00850475, 400: 0.00849851, 800: 0.00849691, 1600: 0.0084965, 3200: 0.0084964

### annulus_axial.Cf_o.alpha0.5
- largest |shear stress|/(nu |strain|) 243
- finer grids, start 1: 100: 0.00881407, 200: 0.00879252, 400: 0.00878568, 800: 0.00878391, 1600: 0.00878347, 3200: 0.00878335
- finer grids, start 2: 100: 0.00881955, 200: 0.00879252, 400: 0.00878568, 800: 0.00878391, 1600: 0.00878347, 3200: 0.00878335
- rms start, printed beside and never scored: turbulent; start 1: 0.00879252 0.00878568; start 2: 0.00879252 0.00878568
- rms start run: largest |shear stress|/(nu |strain|) 243
- rms start run: finer grids, start 1: 100: 0.00881407, 200: 0.00879252, 400: 0.00878568, 800: 0.00878391, 1600: 0.00878347, 3200: 0.00878335
- rms start run: finer grids, start 2: 100: 0.00881407, 200: 0.00879252, 400: 0.00878568, 800: 0.00878391, 1600: 0.00878347, 3200: 0.00878335

### annulus_axial.Cf_o.alpha0.99
- largest |shear stress|/(nu |strain|) 68.5
- finer grids, start 1: 100: 0.00921592, 200: 0.00919258, 400: 0.00918507, 800: 0.00918313, 1600: 0.00918264, 3200: 0.00918252
- finer grids, start 2: 100: 0.00921592, 200: 0.00919258, 400: 0.00918507, 800: 0.00918313, 1600: 0.00918264, 3200: 0.00918252
- rms start, printed beside and never scored: turbulent; start 1: 0.00919258 0.00918507; start 2: 0.00919258 0.00918507
- rms start run: largest |shear stress|/(nu |strain|) 68.5
- rms start run: finer grids, start 1: 100: 0.00921592, 200: 0.00919258, 400: 0.00918507, 800: 0.00918313, 1600: 0.00918264, 3200: 0.00918252
- rms start run: finer grids, start 2: 100: 0.00921592, 200: 0.00919258, 400: 0.00918507, 800: 0.00918313, 1600: 0.00918264, 3200: 0.00918252

### couette.Cf.Re170
- largest |shear stress|/(nu |strain|) 39.8
- finer grids, start 1: 100: 0.00608062, 200: 0.00607818, 400: 0.00607757, 800: 0.00607742, 1600: 0.00607738, 3200: 0.00607737
- finer grids, start 2: 100: 0.00608062, 200: 0.00607818, 400: 0.00607757, 800: 0.00607742, 1600: 0.00607738, 3200: 0.00607737

### couette.Cf.Re258
- largest |shear stress|/(nu |strain|) 62.3
- finer grids, start 1: 100: 0.00543773, 200: 0.00543502, 400: 0.00543434, 800: 0.00543417, 1600: 0.00543413, 3200: 0.00543412
- finer grids, start 2: 100: 0.00543773, 200: 0.00543502, 400: 0.00543434, 800: 0.00543417, 1600: 0.00543413, 3200: 0.00543412

### couette.Cf.Re509
- largest |shear stress|/(nu |strain|) 123
- finer grids, start 1: 100: 0.00462745, 200: 0.00462436, 400: 0.00462358, 800: 0.00462339, 1600: 0.00462334, 3200: 0.00462333
- finer grids, start 2: 100: 0.00462745, 200: 0.00462436, 400: 0.00462358, 800: 0.00462339, 1600: 0.00462334, 3200: 0.00462333

### couette.Cf.Re989
- largest |shear stress|/(nu |strain|) 248
- finer grids, start 1: 100: 0.00397074, 200: 0.00396728, 400: 0.00396641, 800: 0.00396619, 1600: 0.00396614, 3200: 0.00396613
- finer grids, start 2: 100: 0.00397074, 200: 0.00396728, 400: 0.00396641, 800: 0.00396619, 1600: 0.00396614, 3200: 0.00396613

### couette.Cf.Re1033
- largest |shear stress|/(nu |strain|) 261
- finer grids, start 1: 100: 0.00393101, 200: 0.00392753, 400: 0.00392665, 800: 0.00392644, 1600: 0.00392638, 3200: 0.00392637
- finer grids, start 2: 100: 0.00393101, 200: 0.00392753, 400: 0.00392665, 800: 0.00392644, 1600: 0.00392638, 3200: 0.00392637

### couette.Cf.Re1975
- largest |shear stress|/(nu |strain|) 511
- finer grids, start 1: 100: 0.00342872, 200: 0.00342493, 400: 0.00342398, 800: 0.00342374, 1600: 0.00342368, 3200: 0.00342367
- finer grids, start 2: 100: 0.00342872, 200: 0.00342493, 400: 0.00342398, 800: 0.00342374, 1600: 0.00342368, 3200: 0.00342367

### cp_kkh.Retau_fixed.CP1
- largest |shear stress|/(nu |strain|) 210
- finer grids, start 1: 100: 149.471, 200: 149.44, 400: 149.425, 800: 149.421, 1600: 149.42, 3200: 149.42
- finer grids, start 2: 100: 149.471, 200: 149.44, 400: 149.425, 800: 149.421, 1600: 149.42, 3200: 149.42
- rms start, printed beside and never scored: turbulent; start 1: 149.471 149.44; start 2: 149.471 149.44
- rms start run: largest |shear stress|/(nu |strain|) 210
- rms start run: finer grids, start 1: 100: 149.471, 200: 149.44, 400: 149.425, 800: 149.421, 1600: 149.42, 3200: 149.42
- rms start run: finer grids, start 2: 100: 149.471, 200: 149.44, 400: 149.425, 800: 149.421, 1600: 149.42, 3200: 149.42

### cp_kkh.Retau_fixed.CP2
- largest |shear stress|/(nu |strain|) 168
- finer grids, start 1: 100: 153.548, 200: 153.517, 400: 153.5, 800: 153.495, 1600: 153.494, 3200: 153.494
- finer grids, start 2: 100: 135.82, 200: 137.577, 400: 153.5, 800: 153.495, 1600: 153.494, 3200: 153.494
- rms start, printed beside and never scored: turbulent; start 1: 153.548 153.517; start 2: 153.548 153.517
- rms start run: largest |shear stress|/(nu |strain|) 168
- rms start run: finer grids, start 1: 100: 153.548, 200: 153.517, 400: 153.5, 800: 153.495, 1600: 153.494, 3200: 153.494
- rms start run: finer grids, start 2: 100: 153.548, 200: 153.517, 400: 153.5, 800: 153.495, 1600: 153.494, 3200: 153.494

### cp_kkh.Retau_fixed.CP3
- largest |shear stress|/(nu |strain|) 26.4
- finer grids, start 1: 100: 128.147, 200: 134.905, 400: 152.96, 800: 152.955, 1600: 152.954, 3200: 152.953
- finer grids, start 2: 100: 153.014, 200: 152.979, 400: 152.96, 800: 152.955, 1600: 152.954, 3200: 152.953
- rms start, printed beside and never scored: turbulent; start 1: 153.014 152.979; start 2: 153.014 152.979
- rms start run: largest |shear stress|/(nu |strain|) 26.4
- rms start run: finer grids, start 1: 100: 153.014, 200: 152.979, 400: 152.96, 800: 152.955, 1600: 152.954, 3200: 152.953
- rms start run: finer grids, start 2: 100: 153.014, 200: 152.979, 400: 152.96, 800: 152.955, 1600: 152.954, 3200: 152.953

### cp_kkh.Retau_moving.CP1
- largest |shear stress|/(nu |strain|) 210
- finer grids, start 1: 100: 76.0377, 200: 76.0974, 400: 76.1265, 800: 76.1344, 1600: 76.1364, 3200: 76.1369
- finer grids, start 2: 100: 76.0377, 200: 76.0974, 400: 76.1265, 800: 76.1344, 1600: 76.1364, 3200: 76.1369
- rms start, printed beside and never scored: turbulent; start 1: 76.0377 76.0974; start 2: 76.0377 76.0974
- rms start run: largest |shear stress|/(nu |strain|) 210
- rms start run: finer grids, start 1: 100: 76.0377, 200: 76.0974, 400: 76.1265, 800: 76.1344, 1600: 76.1364, 3200: 76.1369
- rms start run: finer grids, start 2: 100: 76.0377, 200: 76.0974, 400: 76.1265, 800: 76.1344, 1600: 76.1364, 3200: 76.1369

### cp_kkh.Retau_moving.CP2
- largest |shear stress|/(nu |strain|) 200
- finer grids, start 1: 100: 48.4745, 200: 48.5745, 400: 48.6277, 800: 48.6423, 1600: 48.646, 3200: 48.6469
- finer grids, start 2: 100: 86.4855, 200: 83.663, 400: 48.6277, 800: 48.6423, 1600: 48.646, 3200: 48.6469
- rms start, printed beside and never scored: turbulent; start 1: 48.6277 48.6423; start 2: 48.6277 48.6423
- rms start run: largest |shear stress|/(nu |strain|) 200
- rms start run: finer grids, start 1: 100: 48.4745, 200: 48.5745, 400: 48.6277, 800: 48.6423, 1600: 48.646, 3200: 48.6469
- rms start run: finer grids, start 2: 100: 48.4745, 200: 48.5745, 400: 48.6277, 800: 48.6423, 1600: 48.646, 3200: 48.6469

### cp_kkh.Retau_moving.CP3
- largest |shear stress|/(nu |strain|) 26.4
- finer grids, start 1: 100: 86.7086, 200: 75.7663, 400: 23.3064, 800: 23.3403, 1600: 23.3489, 3200: 23.3511
- finer grids, start 2: 100: 22.9521, 200: 23.1824, 400: 23.3064, 800: 23.3403, 1600: 23.3489, 3200: 23.3511
- rms start, printed beside and never scored: turbulent; start 1: 23.3403 23.3489; start 2: 23.3403 23.3489
- rms start run: largest |shear stress|/(nu |strain|) 26.4
- rms start run: finer grids, start 1: 100: 22.9521, 200: 23.1824, 400: 23.3064, 800: 23.3403, 1600: 23.3489, 3200: 23.3511
- rms start run: finer grids, start 2: 100: 22.9521, 200: 23.1824, 400: 23.3064, 800: 23.3403, 1600: 23.3489, 3200: 23.3511

### cp_corenflos.Retau_fixed.poiseuille_type
- largest |shear stress|/(nu |strain|) 240
- finer grids, start 1: 100: 158.262, 200: 158.097, 400: 158.017, 800: 157.996, 1600: 157.99, 3200: 157.989
- finer grids, start 2: 100: 123.425, 200: 158.097, 400: 158.017, 800: 157.996, 1600: 157.99, 3200: 157.989
- rms start, printed beside and never scored: turbulent; start 1: 158.097 158.017; start 2: 158.097 158.017
- rms start run: largest |shear stress|/(nu |strain|) 240
- rms start run: finer grids, start 1: 100: 158.262, 200: 158.097, 400: 158.017, 800: 157.996, 1600: 157.99, 3200: 157.989
- rms start run: finer grids, start 2: 100: 158.262, 200: 158.097, 400: 158.017, 800: 157.996, 1600: 157.99, 3200: 157.989

### cp_corenflos.Retau_fixed.intermediate_type
- largest |shear stress|/(nu |strain|) 26.1
- finer grids, start 1: 100: 151.708, 200: 151.552, 400: 151.498, 800: 151.484, 1600: 151.48, 3200: 151.479
- finer grids, start 2: 100: 151.708, 200: 151.552, 400: 151.498, 800: 151.484, 1600: 151.48, 3200: 151.479
- earlier start, printed beside and never scored: turbulent; start 1: 151.559 151.499; start 2: 151.559 151.499
- earlier run: largest |shear stress|/(nu |strain|) 26.1
- earlier run: finer grids, start 1: 100: 151.734, 200: 151.559, 400: 151.499, 800: 151.484, 1600: 151.48, 3200: 151.479
- earlier run: finer grids, start 2: 100: 151.734, 200: 151.559, 400: 151.499, 800: 151.484, 1600: 151.48, 3200: 151.479
- earlier run: rms start, printed beside and never scored: turbulent; start 1: 151.559 151.499; start 2: 151.559 151.499
- earlier run: rms start run: largest |shear stress|/(nu |strain|) 26.1
- earlier run: rms start run: finer grids, start 1: 100: 151.734, 200: 151.559, 400: 151.499, 800: 151.484, 1600: 151.48, 3200: 151.479
- earlier run: rms start run: finer grids, start 2: 100: 151.734, 200: 151.559, 400: 151.499, 800: 151.484, 1600: 151.48, 3200: 151.479

### cp_corenflos.Retau_fixed.couette_type.typcou4
- largest |shear stress|/(nu |strain|) 33.1
- finer grids, start 1: 100: 135.594, 200: 135.455, 400: 135.4, 800: 135.385, 1600: 135.381, 3200: 135.38
- finer grids, start 2: 100: 135.594, 200: 135.455, 400: 135.4, 800: 135.385, 1600: 135.381, 3200: 135.38
- rms start, printed beside and never scored: turbulent; start 1: 135.455 135.4; start 2: 135.455 135.4
- rms start run: largest |shear stress|/(nu |strain|) 33.1
- rms start run: finer grids, start 1: 100: 135.594, 200: 135.455, 400: 135.4, 800: 135.385, 1600: 135.381, 3200: 135.38
- rms start run: finer grids, start 2: 100: 135.594, 200: 135.455, 400: 135.4, 800: 135.385, 1600: 135.381, 3200: 135.38

### cp_corenflos.Retau_moving.poiseuille_type
- largest |shear stress|/(nu |strain|) 289
- finer grids, start 1: 100: 77.8123, 200: 77.7418, 400: 77.7163, 800: 77.7095, 1600: 77.7078, 3200: 77.7074
- finer grids, start 2: 100: 78.0819, 200: 77.7418, 400: 77.7163, 800: 77.7095, 1600: 77.7078, 3200: 77.7074
- rms start, printed beside and never scored: turbulent; start 1: 77.8123 77.7418; start 2: 77.8123 77.7418
- rms start run: largest |shear stress|/(nu |strain|) 289
- rms start run: finer grids, start 1: 100: 77.8123, 200: 77.7418, 400: 77.7163, 800: 77.7095, 1600: 77.7078, 3200: 77.7074
- rms start run: finer grids, start 2: 100: 77.8123, 200: 77.7418, 400: 77.7163, 800: 77.7095, 1600: 77.7078, 3200: 77.7074

### cp_corenflos.Retau_moving.couette_type.typcou4
- largest |shear stress|/(nu |strain|) 33.1
- finer grids, start 1: 100: 144.341, 200: 144.189, 400: 144.124, 800: 144.106, 1600: 144.102, 3200: 144.101
- finer grids, start 2: 100: 144.341, 200: 144.189, 400: 144.124, 800: 144.106, 1600: 144.102, 3200: 144.101
- rms start, printed beside and never scored: turbulent; start 1: 144.189 144.124; start 2: 144.189 144.124
- rms start run: largest |shear stress|/(nu |strain|) 33.1
- rms start run: finer grids, start 1: 100: 144.341, 200: 144.189, 400: 144.124, 800: 144.106, 1600: 144.102, 3200: 144.101
- rms start run: finer grids, start 2: 100: 144.341, 200: 144.189, 400: 144.124, 800: 144.106, 1600: 144.102, 3200: 144.101

### cp_cpqs.Retau_fpg.C3000a
- largest |shear stress|/(nu |strain|) 52.2
- finer grids, start 1: 100: failed, 200: failed, 400: failed, 800: failed, 1600: failed, 3200: 280.695, 6400: 280.695
- finer grids, start 2: 100: failed, 200: failed, 400: 280.703, 800: 280.697, 1600: 280.695, 3200: 280.695
- failed solve: start 1, 100 intervals (grid): largest k 0.017956681837840823, k/(omega nu) 25.250523041753567, shear ratio 25.60120974109973, from laminar {'Retau_fpg': 0.1978961871580358}, last residual 163248149.4414119
- failed solve: start 1, 200 intervals (grid): largest k 0.016368476221586326, k/(omega nu) 21.13621642270103, shear ratio 21.428321178867602, from laminar {'Retau_fpg': 0.14952296340573068}, last residual 1613272.187243864
- failed solve: start 1, 400 intervals (grid): largest k 0.018757071694054845, k/(omega nu) 24.294393752013992, shear ratio 33.64653213880263, from laminar {'Retau_fpg': 0.2802413292355288}, last residual 3973544.1289174794
- failed solve: start 1, 800 intervals (grid): largest k 0.05742138919744787, k/(omega nu) 20.224709956963853, shear ratio 25.592367443003127, from laminar {'Retau_fpg': 0.2415761994772807}, last residual 3259.706672672853
- failed solve: start 1, 1600 intervals (grid): largest k 0.028948791926199285, k/(omega nu) 20.59262149361468, shear ratio 168.26729391882898, from laminar {'Retau_fpg': 0.16566123391391474}, last residual 9994.86874363698
- failed solve: start 2, 100 intervals (grid): largest k 0.01611580915836233, k/(omega nu) 20.662115638198642, shear ratio 20.855105475366283, from laminar {'Retau_fpg': 0.14265337724859606}, last residual 225585.36541021668
- failed solve: start 2, 200 intervals (grid): largest k 0.015010552659775567, k/(omega nu) 16.85257072595329, shear ratio 16.918231681266537, from laminar {'Retau_fpg': 0.10919026415132471}, last residual 974413.8724869386
- earlier start, printed beside and never scored: turbulent; start 1: 280.811 280.728; start 2: 280.811 280.728
- earlier run: largest |shear stress|/(nu |strain|) 52.2
- earlier run: finer grids, start 1: 100: 280.811, 200: 280.728, 400: 280.703, 800: 280.697, 1600: 280.695, 3200: 280.695
- earlier run: finer grids, start 2: 100: 280.811, 200: 280.728, 400: 280.703, 800: 280.697, 1600: 280.695, 3200: 280.695

### cp_cpqs.Retau_fpg.C6000a
- possibly a coarse-grid state (SPEC's own status applies)
- largest |shear stress|/(nu |strain|) 102
- failed solve: start 2, 100 intervals (grid): largest k 0.018049026697175882, k/(omega nu) 53.18866775002243, shear ratio 65.89483242742668, from laminar {'Retau_fpg': 0.256697287868102}, last residual 392.87746530788496
- failed solve: start 2, 200 intervals (grid): largest k 0.025210116361675687, k/(omega nu) 35.79766224147155, shear ratio 278.95569611970603, from laminar {'Retau_fpg': 0.16396995883117804}, last residual 28.163522871245707
- failed solve: start 2, 400 intervals (grid): largest k 30.45729181912744, k/(omega nu) 905.8062015518104, shear ratio 60.08535124954457, from laminar {'Retau_fpg': 0.29611111937318046}, last residual 161697.9726541595
- failed solve: start 2, 800 intervals (grid): largest k 0.10282655431285, k/(omega nu) 316.45791439771915, shear ratio 150.8972312821326, from laminar {'Retau_fpg': 0.3083827344222614}, last residual 193062.83417258915
- failed solve: start 2, 1600 intervals (grid): largest k 0.014942451882894307, k/(omega nu) 42.94667360538232, shear ratio 121.03041827426956, from laminar {'Retau_fpg': 0.15579314447687675}, last residual 1471388976.3283477
- failed solve: start 2, 3200 intervals (grid): largest k 0.049298939702392894, k/(omega nu) 479.05878363831874, shear ratio 8323.011306691093, from laminar {'Retau_fpg': 0.5758965097238664}, last residual 143340478985.19293
- failed solve: start 2, 6400 intervals (grid): largest k 0.022834923147868606, k/(omega nu) 43.543823005271626, shear ratio 1285.7639639028653, from laminar {'Retau_fpg': 0.3920731093773284}, last residual 12721.856088957422
- failed solve: start 2, 12800 intervals (grid): largest k 0.0377275899829599, k/(omega nu) 37.92477715928912, shear ratio 331.9480332554565, from laminar {'Retau_fpg': 0.3287010752252095}, last residual 1385.8139688450215
- failed solve: start 2, 25600 intervals (grid): largest k 2128.135150060471, k/(omega nu) 1048.4166807806512, shear ratio 3078.10405284321, from laminar {'Retau_fpg': 0.16749370704791477}, last residual 694982.023900696
- earlier start, printed beside and never scored: turbulent; start 1: 525.077 524.91; start 2: 525.077 524.91
- earlier run: largest |shear stress|/(nu |strain|) 102
- earlier run: finer grids, start 1: 100: 525.077, 200: 524.91, 400: 524.861, 800: 524.849, 1600: 524.845, 3200: 524.845
- earlier run: finer grids, start 2: 100: 525.077, 200: 524.91, 400: 524.861, 800: 524.849, 1600: 524.845, 3200: 524.845

### cp_cpqs.Retau_fpg.C6000b
- largest |shear stress|/(nu |strain|) 103
- finer grids, start 1: 100: 531.579, 200: 531.43, 400: 531.387, 800: 531.376, 1600: 531.373, 3200: 531.372
- finer grids, start 2: 100: 531.579, 200: 531.43, 400: 531.387, 800: 531.376, 1600: 531.373, 3200: 531.372
- earlier start, printed beside and never scored: turbulent; start 1: 531.606 531.438; start 2: 531.606 531.438
- earlier run: largest |shear stress|/(nu |strain|) 103
- earlier run: finer grids, start 1: 100: 531.606, 200: 531.438, 400: 531.389, 800: 531.376, 1600: 531.373, 3200: 531.372
- earlier run: finer grids, start 2: 100: 531.606, 200: 531.438, 400: 531.389, 800: 531.376, 1600: 531.373, 3200: 531.372

### cp_cpqs.Retau_fpg.C12000a
- largest |shear stress|/(nu |strain|) 195
- finer grids, start 1: 100: failed, 200: 977.22, 400: 977.119, 800: 977.093, 1600: 977.087, 3200: 977.085
- finer grids, start 2: 100: 977.548, 200: 977.22, 400: 977.119, 800: 977.093, 1600: 977.087, 3200: 977.085
- failed solve: start 1, 100 intervals (grid): largest k 0.05189984290069459, k/(omega nu) 72.63927508088193, shear ratio 80.18128670418507, from laminar {'Retau_fpg': -0.44701097710036064}, last residual 3192.0813561394425
- earlier start, printed beside and never scored: turbulent; start 1: 977.542 977.211; start 2: 977.542 977.211
- earlier run: largest |shear stress|/(nu |strain|) 195
- earlier run: finer grids, start 1: 100: 977.542, 200: 977.211, 400: 977.117, 800: 977.093, 1600: 977.087, 3200: 977.085
- earlier run: finer grids, start 2: 100: 977.542, 200: 977.211, 400: 977.117, 800: 977.093, 1600: 977.087, 3200: 977.085

### cp_cpqs.Retau_fpg.C12000b
- largest |shear stress|/(nu |strain|) 199
- finer grids, start 1: 100: failed, 200: 996.679, 400: 996.588, 800: 996.564, 1600: 996.558, 3200: 996.557
- finer grids, start 2: 100: 997.025, 200: 996.679, 400: 996.588, 800: 996.564, 1600: 996.558, 3200: 996.557
- failed solve: start 1, 100 intervals (grid): largest k 0.30222982896835715, k/(omega nu) 1166.9687841096936, shear ratio 57738.69118151589, from laminar {'Retau_fpg': -0.1810638744560934}, last residual 2665.545723942107
- earlier start, printed beside and never scored: turbulent; start 1: 997.021 996.685; start 2: 997.021 996.685
- earlier run: largest |shear stress|/(nu |strain|) 199
- earlier run: finer grids, start 1: 100: 997.021, 200: 996.685, 400: 996.589, 800: 996.565, 1600: 996.559, 3200: 996.557
- earlier run: finer grids, start 2: 100: 997.021, 200: 996.685, 400: 996.589, 800: 996.565, 1600: 996.559, 3200: 996.557

### cp_cheng.Retau_top.Re4000
- largest |shear stress|/(nu |strain|) 56.7
- finer grids, start 1: 100: 302.893, 200: 302.523, 400: 302.409, 800: 302.38, 1600: 302.373, 3200: 302.371
- finer grids, start 2: 100: 302.893, 200: 302.523, 400: 302.409, 800: 302.38, 1600: 302.373, 3200: 302.371

### cp_cheng.Retau_top.Re6000
- largest |shear stress|/(nu |strain|) 83.4
- finer grids, start 1: 100: 434.44, 200: 433.869, 400: 433.688, 800: 433.641, 1600: 433.629, 3200: 433.626
- finer grids, start 2: 100: 434.44, 200: 433.869, 400: 433.688, 800: 433.641, 1600: 433.629, 3200: 433.626

### rotating_channel.Retau_unstable.Reb31600.Ro0.45
- largest |shear stress|/(nu |strain|) 279
- finer grids, start 1: 100: 1319.96, 200: 1316.39, 400: 1315.35, 800: 1315.09, 1600: 1315.02, 3200: 1315
- finer grids, start 2: 100: 1250.23, 200: 1290.6, 400: 1315.35, 800: 1315.09, 1600: 1315.02, 3200: 1315
- rms start, printed beside and never scored: turbulent; start 1: 1316.39 1315.35; start 2: 1316.39 1315.35
- rms start run: largest |shear stress|/(nu |strain|) 279
- rms start run: finer grids, start 1: 100: 1070.08, 200: 1316.39, 400: 1315.35, 800: 1315.09, 1600: 1315.02, 3200: 1315
- rms start run: finer grids, start 2: 100: 1319.96, 200: 1316.39, 400: 1315.35, 800: 1315.09, 1600: 1315.02, 3200: 1315

### rotating_channel.Retau_unstable.Reb31600.Ro0.9
- largest |shear stress|/(nu |strain|) 22.5
- finer grids, start 1: 100: 617.042, 200: 616.174, 400: 615.948, 800: 615.891, 1600: 615.876, 3200: 615.873
- finer grids, start 2: 100: 617.042, 200: 616.174, 400: 615.948, 800: 615.891, 1600: 615.876, 3200: 615.873
- rms start, printed beside and never scored: turbulent; start 1: 616.174 615.948; start 2: 616.174 615.948
- rms start run: largest |shear stress|/(nu |strain|) 22.5
- rms start run: finer grids, start 1: 100: 617.042, 200: 616.174, 400: 615.948, 800: 615.891, 1600: 615.876, 3200: 615.873
- rms start run: finer grids, start 2: 100: 617.042, 200: 616.174, 400: 615.948, 800: 615.891, 1600: 615.876, 3200: 615.873

### rotating_channel.Retau_unstable.Reb31600.Ro1.2
- largest |shear stress|/(nu |strain|) 6.29
- finer grids, start 1: 100: 418.668, 200: 418.403, 400: 418.335, 800: 418.317, 1600: 418.313, 3200: 418.312
- finer grids, start 2: 100: 418.632, 200: 418.403, 400: 418.335, 800: 418.317, 1600: 418.313, 3200: 418.312
- rms start, printed beside and never scored: turbulent; start 1: 418.668 418.403; start 2: 418.668 418.403
- rms start run: largest |shear stress|/(nu |strain|) 6.29
- rms start run: finer grids, start 1: 100: 418.668, 200: 418.403, 400: 418.335, 800: 418.317, 1600: 418.313, 3200: 418.312
- rms start run: finer grids, start 2: 100: 418.668, 200: 418.403, 400: 418.335, 800: 418.317, 1600: 418.313, 3200: 418.312

### rotating_channel.Retau_unstable.Reb30000.Ro1.5
- largest |shear stress|/(nu |strain|) 15.2
- finer grids, start 1: 100: 336.83, 200: 336.768, 400: 336.752, 800: 336.748, 1600: 336.747, 3200: 336.746
- finer grids, start 2: 100: 336.83, 200: 336.768, 400: 336.752, 800: 336.748, 1600: 336.747, 3200: 336.746
- rms start, printed beside and never scored: turbulent; start 1: 336.83 336.768; start 2: 336.83 336.768
- rms start run: largest |shear stress|/(nu |strain|) 15.2
- rms start run: finer grids, start 1: 100: 336.83, 200: 336.768, 400: 336.752, 800: 336.748, 1600: 336.747, 3200: 336.746
- rms start run: finer grids, start 2: 100: 336.83, 200: 336.768, 400: 336.752, 800: 336.748, 1600: 336.747, 3200: 336.746

### rotating_channel.Retau_unstable.Reb30000.Ro2.1
- possibly a coarse-grid state (SPEC's own status applies)
- node-by-node replay pending
- no two-code comparison at this rotation
- failed solve: start 1, 100 intervals (grid): largest k 0.00015344736081149176, k/(omega nu) 2.6791260645728086, shear ratio 0.5932928837674669, from laminar {'Retau_stable': -0.00035599138728159563, 'Retau_unstable': 0.014768648296040077}, last residual 2093586.4249267662
- failed solve: start 1, 200 intervals (grid): largest k 8.640264722182913e-05, k/(omega nu) 14.86443735746554, shear ratio 0.1833190105074662, from laminar {'Retau_stable': 0.005272926833781444, 'Retau_unstable': 0.0032431612798140552}, last residual 15.856452676941974
- failed solve: start 1, 400 intervals (grid): largest k 0.0002377193725571634, k/(omega nu) 3.974844064017992, shear ratio 0.3869439400783731, from laminar {'Retau_stable': 0.0023306925294461767, 'Retau_unstable': 0.10524208723391237}, last residual 363446.14043261885
- failed solve: start 1, 800 intervals (grid): largest k 0.00019829059918744234, k/(omega nu) 9.8226344135732, shear ratio 0.2827899751753283, from laminar {'Retau_stable': 0.0006151989062497254, 'Retau_unstable': -0.010669145162990112}, last residual 40907.996242791094
- failed solve: start 1, 1600 intervals (grid): largest k 0.009028279318496238, k/(omega nu) 2709.9003995030967, shear ratio 64.48116061447037, from laminar {'Retau_stable': 0.0037966314118886846, 'Retau_unstable': 0.07419128847482237}, last residual 236899.23964989668
- failed solve: start 1, 3200 intervals (grid): largest k 3.1794738653893904e-05, k/(omega nu) 2.1015772030231394, shear ratio 0.02945014094690145, from laminar {'Retau_stable': 0.0008589294989005403, 'Retau_unstable': 0.0018233241263454492}, last residual 0.003253225130816346
- failed solve: start 1, 6400 intervals (grid): largest k 4.821654322802158e-05, k/(omega nu) 13.084266707813047, shear ratio 0.03878718209233737, from laminar {'Retau_stable': -0.005160411999869496, 'Retau_unstable': 0.0025705318630457885}, last residual 6775627794.865591
- failed solve: start 1, 12800 intervals (grid): largest k 0.001285891830733728, k/(omega nu) 28.999306611810262, shear ratio 0.766306221793355, from laminar {'Retau_stable': 0.06357613814071206, 'Retau_unstable': 0.27271336141587277}, last residual 2224.8330684902817
- failed solve: start 1, 25600 intervals (grid): largest k 3.16912511198346e-05, k/(omega nu) 2.135995574838883, shear ratio 0.029387580493057265, from laminar {'Retau_stable': 0.0008519561094846306, 'Retau_unstable': 0.0018234010024842373}, last residual 0.6458425901644201
- failed solve: start 2, 100 intervals (grid): largest k 0.000571838929909852, k/(omega nu) 3.81614567642655, shear ratio 2.461125086118696, from laminar {'Retau_stable': 0.0019152947181773072, 'Retau_unstable': 0.05300940946317412}, last residual 197632.67875532486
- failed solve: start 2, 200 intervals (grid): largest k 8.286573983044962e-05, k/(omega nu) 0.967852433898672, shear ratio 0.19569345226206145, from laminar {'Retau_stable': 0.005572449339399155, 'Retau_unstable': 0.011461604100486023}, last residual 17.582466790998406
- failed solve: start 2, 800 intervals (grid): largest k 0.0009931724900573112, k/(omega nu) 11.081798047401458, shear ratio 115.45029879381819, from laminar {'Retau_stable': 0.004360654545624731, 'Retau_unstable': -0.03488783145610874}, last residual 654016.2745916892
- failed solve: start 2, 1600 intervals (grid): largest k 0.00712777105221375, k/(omega nu) 59.58700152436608, shear ratio 14.825019982775514, from laminar {'Retau_stable': 0.003170576640379119, 'Retau_unstable': 0.06719598784117431}, last residual 1636.8191841288397
- failed solve: start 2, 3200 intervals (grid): largest k 0.0003528095083941314, k/(omega nu) 2.9510170342631397, shear ratio 1.5809988285136385, from laminar {'Retau_stable': 0.0044332740026229445, 'Retau_unstable': 0.015196756637803066}, last residual 92.67938705165216
- failed solve: start 2, 6400 intervals (grid): largest k 0.005396845905743845, k/(omega nu) 164.83530306448685, shear ratio 76.76591729299425, from laminar {'Retau_stable': 0.03754639851365438, 'Retau_unstable': 0.09359499045503572}, last residual 32883.88227359833
- failed solve: start 2, 12800 intervals (grid): largest k 6.818645929300469e-06, k/(omega nu) 4.17457214567394, shear ratio 0.009514934854659174, from laminar {'Retau_stable': 0.004640879236883277, 'Retau_unstable': -0.007632108372261692}, last residual 6225.070253457825
- failed solve: start 2, 25600 intervals (grid): largest k 0.00038697949754784946, k/(omega nu) 9.890988875070173, shear ratio 0.5254835964403343, from laminar {'Retau_stable': 0.00264408165820762, 'Retau_unstable': 0.040605875610216335}, last residual 21.200482726831154
- rms start, printed beside and never scored: unconverged; start 1: no value; start 2: no value
- rms start run: no two-code comparison at this rotation
- rms start run: failed solve: start 1, 100 intervals (grid): largest k 2.8453405056622738e-05, k/(omega nu) 15.10994667776911, shear ratio 0.026133150223175354, from laminar {'Retau_stable': 0.0011780573439212905, 'Retau_unstable': -0.0003262482801367206}, last residual 19.66016791773854
- rms start run: failed solve: start 1, 400 intervals (grid): largest k 0.00048102206371168003, k/(omega nu) 6.5855599745826945, shear ratio 1.3760353158166228, from laminar {'Retau_stable': 0.009580162014961813, 'Retau_unstable': 0.08663867115566126}, last residual 1.7642321296289796
- rms start run: failed solve: start 1, 800 intervals (grid): largest k 0.0006407733469028222, k/(omega nu) 6.294087977940245, shear ratio 1.5950789973808075, from laminar {'Retau_stable': 0.022123340216855913, 'Retau_unstable': 0.1934248416792026}, last residual 456.0519277031097
- rms start run: failed solve: start 1, 1600 intervals (grid): largest k 0.028466905542543997, k/(omega nu) 64.79021404695287, shear ratio 573.0502632064615, from laminar {'Retau_stable': -0.001076646288375449, 'Retau_unstable': -0.39352565658503014}, last residual 12060886.333194934
- rms start run: failed solve: start 1, 3200 intervals (grid): largest k 6.5255549184432345e-06, k/(omega nu) 4.09030984218255, shear ratio 0.006215385911985617, from laminar {'Retau_stable': 0.004513099621519245, 'Retau_unstable': -0.008042364396218415}, last residual 0.07742745804772425
- rms start run: failed solve: start 1, 6400 intervals (grid): largest k 3.136518757687376e-05, k/(omega nu) 149.80227287250884, shear ratio 0.06623573172188409, from laminar {'Retau_stable': 0.0026449298894453133, 'Retau_unstable': -0.0035947987597223507}, last residual 11943.49529517183
- rms start run: failed solve: start 1, 12800 intervals (grid): largest k 0.00025115598508979953, k/(omega nu) 13.04130670413982, shear ratio 0.21800206674288816, from laminar {'Retau_stable': 0.007296253149035703, 'Retau_unstable': 0.11337489671457335}, last residual 3.14643439399453
- rms start run: failed solve: start 1, 25600 intervals (grid): largest k 0.0008594166229344559, k/(omega nu) 2.9617912484133644, shear ratio 0.1957834781742027, from laminar {'Retau_stable': 0.11516036474604774, 'Retau_unstable': -0.004861123246321597}, last residual 8153120.4120483985
- rms start run: failed solve: start 2, 100 intervals (grid): largest k 1.2472251959136652e-05, k/(omega nu) 0.13319190915817392, shear ratio 0.053796163323938016, from laminar {'Retau_stable': -0.0001344411007391244, 'Retau_unstable': 0.000750977475523884}, last residual 7.98560145344259
- rms start run: failed solve: start 2, 200 intervals (grid): largest k 2.459354213383572e-05, k/(omega nu) 12.483549474366423, shear ratio 0.022952234494651398, from laminar {'Retau_stable': 0.0016398825098955516, 'Retau_unstable': -0.0010854621370387507}, last residual 3.9822275225512844
- rms start run: failed solve: start 2, 400 intervals (grid): largest k 4.0045413658305906e-05, k/(omega nu) 3.268002497082309, shear ratio 0.034928462488859335, from laminar {'Retau_stable': 0.0017572908356153771, 'Retau_unstable': 0.0008514348642902902}, last residual 79.65625044726954
- rms start run: failed solve: start 2, 800 intervals (grid): largest k 0.00024178287385758271, k/(omega nu) 2.3234835619362886, shear ratio 1.4711649833169043, from laminar {'Retau_stable': 0.0007618065706029853, 'Retau_unstable': 0.06276144459395816}, last residual 251.1796279939231
- rms start run: failed solve: start 2, 1600 intervals (grid): largest k 0.00022943151290130568, k/(omega nu) 15.659101624168558, shear ratio 0.18922457587471758, from laminar {'Retau_stable': 0.0864727820132627, 'Retau_unstable': 0.07329462775240447}, last residual 2929950.309134143
- rms start run: failed solve: start 2, 3200 intervals (grid): largest k 6.756945162977953e-05, k/(omega nu) 6.639221731665458, shear ratio 5.748908318233981, from laminar {'Retau_stable': 0.0997738150062244, 'Retau_unstable': 0.018611312774723165}, last residual 48148666.76083401
- rms start run: failed solve: start 2, 6400 intervals (grid): largest k 0.00040034256596664284, k/(omega nu) 7.903137999807994, shear ratio 0.475112155187498, from laminar {'Retau_stable': 0.0019287430048591236, 'Retau_unstable': 0.0886222772067693}, last residual 230.3000005582464
- rms start run: failed solve: start 2, 12800 intervals (grid): largest k 0.0527944072297077, k/(omega nu) 570.0807172299621, shear ratio 38.2963302442762, from laminar {'Retau_stable': 0.004010553017261165, 'Retau_unstable': 0.36126456583812083}, last residual 3168566.245537664
- rms start run: failed solve: start 2, 25600 intervals (grid): largest k 3.8063149219150265e-05, k/(omega nu) 2.115328173177066, shear ratio 0.035470768501101604, from laminar {'Retau_stable': 0.03289352291378278, 'Retau_unstable': 0.005438924294822733}, last residual 0.02535626829191689

### rotating_channel.Retau_unstable.Reb30000.Ro2.7
- possibly a coarse-grid state (SPEC's own status applies)
- node-by-node replay pending
- no two-code comparison at this rotation
- failed solve: start 1, 100 intervals (grid): largest k 1.8728570280373002e-12, k/(omega nu) 1.1653452031594607e-07, shear ratio 3.9456132417942486e-09, from laminar {'Retau_stable': 2.6021163002099e-10, 'Retau_unstable': -6.75531408589336e-10}, last residual 5.442608644659544
- failed solve: start 1, 200 intervals (grid): largest k 8.842241227764667e-14, k/(omega nu) 4.886603959881238e-07, shear ratio 1.3179130306366473e-10, from laminar {'Retau_stable': 6.237232952344129e-13, 'Retau_unstable': -3.708144902248023e-13}, last residual 2.743107186372275
- failed solve: start 1, 400 intervals (grid): largest k 6.339829014781428e-08, k/(omega nu) 5.5309987609856385e-05, shear ratio 0.0003894005357180049, from laminar {'Retau_stable': -2.5581592399959163e-10, 'Retau_unstable': -4.786372920229098e-08}, last residual 7.278075368072924
- failed solve: start 1, 800 intervals (grid): largest k 6.18960810157178e-07, k/(omega nu) 4.3653970210202315, shear ratio 0.0006548522306606837, from laminar {'Retau_stable': -2.610253284851538e-05, 'Retau_unstable': 0.00021532189972450766}, last residual 1000287.5617733292
- failed solve: start 1, 1600 intervals (grid): largest k 3.044903601870785e-10, k/(omega nu) 3.953812391246698e-06, shear ratio 1.6341702433199757e-06, from laminar {'Retau_stable': -5.083530799643299e-07, 'Retau_unstable': 3.9198115322491844e-06}, last residual 12033.818995839287
- failed solve: start 1, 3200 intervals (grid): largest k 3.1506154251332915e-06, k/(omega nu) 0.013308596669465081, shear ratio 0.0011234035501112517, from laminar {'Retau_stable': -1.8398441740119509e-06, 'Retau_unstable': -3.1722086751062584e-05}, last residual 2113739474.1078942
- failed solve: start 1, 6400 intervals (grid): largest k 0.12469673722871838, k/(omega nu) 24.34021755223846, shear ratio 309.6240937375329, from laminar {'Retau_stable': 0.019102380389752538, 'Retau_unstable': 0.5812106479781718}, last residual 4640614.099208329
- failed solve: start 1, 12800 intervals (grid): largest k 0.38336445349612397, k/(omega nu) 8.907941299673885, shear ratio 144.49322073265876, from laminar {'Retau_stable': -0.14489030085707344, 'Retau_unstable': -0.33709292246788936}, last residual 1008970.1852058542
- failed solve: start 1, 25600 intervals (grid): largest k 2.1433091200703494e-06, k/(omega nu) 0.12126479564404154, shear ratio 0.002856313734832823, from laminar {'Retau_stable': -0.009693455866086387, 'Retau_unstable': -2.401931460027651e-05}, last residual 1145718549.8348167
- failed solve: start 2, 100 intervals (grid): largest k 1.527620871361325e-12, k/(omega nu) 5.351717363068566e-08, shear ratio 1.7493031424572458e-09, from laminar {'Retau_stable': 2.5222046673434306e-12, 'Retau_unstable': 7.981459937411728e-11}, last residual 1.3216200673246234
- failed solve: start 2, 200 intervals (grid): largest k 7.401704608131541e-07, k/(omega nu) 0.010475096658683038, shear ratio 0.0011181274898896694, from laminar {'Retau_stable': 0.000979167104354861, 'Retau_unstable': -0.0017061367193996757}, last residual 702244.9816223047
- failed solve: start 2, 400 intervals (grid): largest k 1.1035241893912559e-10, k/(omega nu) 3.1109429228008055e-06, shear ratio 2.4102821375936e-07, from laminar {'Retau_stable': 3.416687532897811e-08, 'Retau_unstable': -9.868565076232017e-09}, last residual 380.4660030667061
- failed solve: start 2, 800 intervals (grid): largest k 1.0128914936059516e-11, k/(omega nu) 1.2004271864367127e-06, shear ratio 4.1340275257797485e-08, from laminar {'Retau_stable': 2.7886137843324832e-11, 'Retau_unstable': 1.0019363116953173e-09}, last residual 1.5603191058279609
- failed solve: start 2, 1600 intervals (grid): largest k 5.224211175473159e-06, k/(omega nu) 37.71282256782439, shear ratio 0.0023972143282048946, from laminar {'Retau_stable': -1.0357463828825075e-06, 'Retau_unstable': -3.262998211983614e-05}, last residual 2979.445589938699
- failed solve: start 2, 3200 intervals (grid): largest k 8.65003291270799e-06, k/(omega nu) 3.132381933893317, shear ratio 0.003289996203077512, from laminar {'Retau_stable': 0.0034985404488756533, 'Retau_unstable': -0.006500942011851474}, last residual 57092201.71800944
- failed solve: start 2, 6400 intervals (grid): largest k 2.859253973125719e-07, k/(omega nu) 0.008236312549040324, shear ratio 0.00039262357044205084, from laminar {'Retau_stable': 3.937666572806364e-07, 'Retau_unstable': 1.6724214993324438e-05}, last residual 18683343.55779635
- failed solve: start 2, 12800 intervals (grid): largest k 0.0004866678431470471, k/(omega nu) 0.17006712916774902, shear ratio 51.133170062435475, from laminar {'Retau_stable': 0.0013717262603147873, 'Retau_unstable': 1.7084879965633601}, last residual 42131778.09077323
- failed solve: start 2, 25600 intervals (grid): largest k 0.0011674985591361734, k/(omega nu) 12.225248351813772, shear ratio 176.81662156429527, from laminar {'Retau_stable': 0.13659902461769335, 'Retau_unstable': 0.059158198190879085}, last residual 26915.798552699045
- rms start, printed beside and never scored: unconverged; start 1: no value; start 2: no value
- rms start run: no two-code comparison at this rotation
- rms start run: failed solve: start 1, 100 intervals (grid): largest k 1.621613950116694e-05, k/(omega nu) 0.21279466223487603, shear ratio 0.01690088393505256, from laminar {'Retau_stable': 0.0010718816219852378, 'Retau_unstable': 0.007108640247141418}, last residual 64.48135222436602
- rms start run: failed solve: start 1, 200 intervals (grid): largest k 8.618353825301844e-13, k/(omega nu) 5.606519975064978e-07, shear ratio 5.914659804099361e-09, from laminar {'Retau_stable': 3.1530333899354446e-14, 'Retau_unstable': -3.3006930522105904e-12}, last residual 15592135.14668365
- rms start run: failed solve: start 1, 400 intervals (grid): largest k 3.3467594052801393e-10, k/(omega nu) 3.3892731916641943e-06, shear ratio 3.8632243249608747e-07, from laminar {'Retau_stable': -3.1566294023122055e-10, 'Retau_unstable': -2.89502034567235e-08}, last residual 8971.160007755805
- rms start run: failed solve: start 1, 800 intervals (grid): largest k 5.036616677724719e-10, k/(omega nu) 2.852222860579836e-06, shear ratio 1.0979017251264393e-06, from laminar {'Retau_stable': -6.381644768183037e-09, 'Retau_unstable': 2.161142078627165e-07}, last residual 60039.37318039294
- rms start run: failed solve: start 1, 1600 intervals (grid): largest k 2.943696044436431e-06, k/(omega nu) 42.4957449401635, shear ratio 0.008052263593186634, from laminar {'Retau_stable': -3.29997400326798e-05, 'Retau_unstable': -0.00010884808254929546}, last residual 29184.49223264032
- rms start run: failed solve: start 1, 3200 intervals (grid): largest k 0.0017797926650437333, k/(omega nu) 0.2570731347831152, shear ratio 11.09504038077949, from laminar {'Retau_stable': 0.07280932477690949, 'Retau_unstable': 0.7582924051800917}, last residual 243035.6551125221
- rms start run: failed solve: start 1, 6400 intervals (grid): largest k 2.5811275026952142e-08, k/(omega nu) 0.01134663300419659, shear ratio 0.00010887684211128693, from laminar {'Retau_stable': -1.0105918701097671e-05, 'Retau_unstable': -1.4171331574885926e-07}, last residual 954061.2290409355
- rms start run: failed solve: start 1, 12800 intervals (grid): largest k 1.5666043781465115, k/(omega nu) 303.87937691814045, shear ratio 16.983388603269667, from laminar {'Retau_stable': 2.289526847873404, 'Retau_unstable': 0.05579924075388587}, last residual 63720435.73955405
- rms start run: failed solve: start 1, 25600 intervals (grid): largest k 0.019121855479240068, k/(omega nu) 3.2828644288144, shear ratio 10.021366805685338, from laminar {'Retau_stable': 0.6963264327616865, 'Retau_unstable': 0.28534742590495354}, last residual 4227854.479364133
- rms start run: failed solve: start 2, 100 intervals (grid): largest k 2.527264161112645e-12, k/(omega nu) 7.712822578923554e-08, shear ratio 4.145067730849585e-09, from laminar {'Retau_stable': -1.1052936343958208e-11, 'Retau_unstable': 5.3006488087703474e-11}, last residual 2.5963878581099924
- rms start run: failed solve: start 2, 200 intervals (grid): largest k 5.231858858230957e-14, k/(omega nu) 3.6543468090718536e-07, shear ratio 4.077461323562092e-11, from laminar {'Retau_stable': 5.1958437552457326e-14, 'Retau_unstable': 1.9730883593638282e-12}, last residual 135.16134553118027
- rms start run: failed solve: start 2, 400 intervals (grid): largest k 2.6460189219950435e-13, k/(omega nu) 1.9461676737889676e-06, shear ratio 5.888604891784196e-11, from laminar {'Retau_stable': 9.668488232250638e-12, 'Retau_unstable': -8.248890459583436e-11}, last residual 1.781337458635926
- rms start run: failed solve: start 2, 800 intervals (grid): largest k 9.075071092177954e-13, k/(omega nu) 1.3256527682815068e-06, shear ratio 2.4275735521996122e-09, from laminar {'Retau_stable': -6.732392421326949e-13, 'Retau_unstable': 3.984856888905597e-11}, last residual 0.4446816583429111
- rms start run: failed solve: start 2, 1600 intervals (grid): largest k 8.939314351176883e-07, k/(omega nu) 0.0016195938965585296, shear ratio 0.0031842407626690977, from laminar {'Retau_stable': 0.001289265480955759, 'Retau_unstable': -0.0017156037292755943}, last residual 4691.537160909764
- rms start run: failed solve: start 2, 3200 intervals (grid): largest k 8.393240599907791e-11, k/(omega nu) 0.0006117324799085792, shear ratio 7.558264830952596e-07, from laminar {'Retau_stable': -3.2696134688592338e-09, 'Retau_unstable': 2.8514302030657745e-11}, last residual 6296426.274286683
- rms start run: failed solve: start 2, 6400 intervals (grid): largest k 6.027744431315993e-10, k/(omega nu) 0.004527328889995635, shear ratio 6.999661119934472e-08, from laminar {'Retau_stable': -1.5928092178540965e-10, 'Retau_unstable': 3.045671492785118e-09}, last residual 0.051612178788939075
- rms start run: failed solve: start 2, 12800 intervals (grid): largest k 7.172815473148543e-11, k/(omega nu) 0.00019343773991037334, shear ratio 7.917797983747897e-08, from laminar {'Retau_stable': 8.732813805423234e-09, 'Retau_unstable': -8.13002787314332e-09}, last residual 8440.765864448791
- rms start run: failed solve: start 2, 25600 intervals (grid): largest k 0.0002779044071777451, k/(omega nu) 13.805694979549425, shear ratio 0.16330369025441163, from laminar {'Retau_stable': 0.19177029371846022, 'Retau_unstable': 0.2145530691537212}, last residual 6.591478957879991

### rotating_channel.Retau_stable.Reb31600.Ro0.45
- largest |shear stress|/(nu |strain|) 279
- finer grids, start 1: 100: 870.256, 200: 868.003, 400: 867.361, 800: 867.199, 1600: 867.158, 3200: 867.147
- finer grids, start 2: 100: 770.64, 200: 831.587, 400: 867.361, 800: 867.199, 1600: 867.158, 3200: 867.147
- rms start, printed beside and never scored: turbulent; start 1: 868.003 867.361; start 2: 868.003 867.361
- rms start run: largest |shear stress|/(nu |strain|) 279
- rms start run: finer grids, start 1: 100: 737.272, 200: 868.003, 400: 867.361, 800: 867.199, 1600: 867.158, 3200: 867.147
- rms start run: finer grids, start 2: 100: 870.256, 200: 868.003, 400: 867.361, 800: 867.199, 1600: 867.158, 3200: 867.147

### rotating_channel.Retau_stable.Reb31600.Ro0.9
- largest |shear stress|/(nu |strain|) 8.43
- finer grids, start 1: 100: 431.066, 200: 430.759, 400: 430.678, 800: 430.657, 1600: 430.652, 3200: 430.651
- finer grids, start 2: 100: 431.066, 200: 430.759, 400: 430.678, 800: 430.657, 1600: 430.652, 3200: 430.651
- rms start, printed beside and never scored: turbulent; start 1: 431.066 430.759; start 2: 431.066 430.759
- rms start run: largest |shear stress|/(nu |strain|) 8.43
- rms start run: finer grids, start 1: 100: 431.066, 200: 430.759, 400: 430.678, 800: 430.657, 1600: 430.652, 3200: 430.651
- rms start run: finer grids, start 2: 100: 431.066, 200: 430.759, 400: 430.678, 800: 430.657, 1600: 430.652, 3200: 430.651

### rotating_channel.Retau_stable.Reb31600.Ro1.2
- largest |shear stress|/(nu |strain|) 6.29
- finer grids, start 1: 100: 353.626, 200: 353.542, 400: 353.52, 800: 353.515, 1600: 353.514, 3200: 353.513
- finer grids, start 2: 100: 353.603, 200: 353.542, 400: 353.52, 800: 353.515, 1600: 353.514, 3200: 353.513
- rms start, printed beside and never scored: turbulent; start 1: 353.626 353.542; start 2: 353.626 353.542
- rms start run: largest |shear stress|/(nu |strain|) 6.29
- rms start run: finer grids, start 1: 100: 353.626, 200: 353.542, 400: 353.52, 800: 353.515, 1600: 353.514, 3200: 353.513
- rms start run: finer grids, start 2: 100: 353.626, 200: 353.542, 400: 353.52, 800: 353.515, 1600: 353.514, 3200: 353.513

### rotating_channel.Retau_stable.Reb30000.Ro1.5
- largest |shear stress|/(nu |strain|) 15.2
- finer grids, start 1: 100: 315.955, 200: 315.937, 400: 315.933, 800: 315.931, 1600: 315.931, 3200: 315.931
- finer grids, start 2: 100: 315.955, 200: 315.937, 400: 315.933, 800: 315.931, 1600: 315.931, 3200: 315.931
- rms start, printed beside and never scored: turbulent; start 1: 315.955 315.937; start 2: 315.955 315.937
- rms start run: largest |shear stress|/(nu |strain|) 15.2
- rms start run: finer grids, start 1: 100: 315.955, 200: 315.937, 400: 315.933, 800: 315.931, 1600: 315.931, 3200: 315.931
- rms start run: finer grids, start 2: 100: 315.955, 200: 315.937, 400: 315.933, 800: 315.931, 1600: 315.931, 3200: 315.931

### rotating_channel.Retau_stable.Reb30000.Ro2.1
- possibly a coarse-grid state (SPEC's own status applies)
- node-by-node replay pending
- no two-code comparison at this rotation
- failed solve: start 1, 100 intervals (grid): largest k 0.00015344736081149176, k/(omega nu) 2.6791260645728086, shear ratio 0.5932928837674669, from laminar {'Retau_stable': -0.00035599138728159563, 'Retau_unstable': 0.014768648296040077}, last residual 2093586.4249267662
- failed solve: start 1, 200 intervals (grid): largest k 8.640264722182913e-05, k/(omega nu) 14.86443735746554, shear ratio 0.1833190105074662, from laminar {'Retau_stable': 0.005272926833781444, 'Retau_unstable': 0.0032431612798140552}, last residual 15.856452676941974
- failed solve: start 1, 400 intervals (grid): largest k 0.0002377193725571634, k/(omega nu) 3.974844064017992, shear ratio 0.3869439400783731, from laminar {'Retau_stable': 0.0023306925294461767, 'Retau_unstable': 0.10524208723391237}, last residual 363446.14043261885
- failed solve: start 1, 800 intervals (grid): largest k 0.00019829059918744234, k/(omega nu) 9.8226344135732, shear ratio 0.2827899751753283, from laminar {'Retau_stable': 0.0006151989062497254, 'Retau_unstable': -0.010669145162990112}, last residual 40907.996242791094
- failed solve: start 1, 1600 intervals (grid): largest k 0.009028279318496238, k/(omega nu) 2709.9003995030967, shear ratio 64.48116061447037, from laminar {'Retau_stable': 0.0037966314118886846, 'Retau_unstable': 0.07419128847482237}, last residual 236899.23964989668
- failed solve: start 1, 3200 intervals (grid): largest k 3.1794738653893904e-05, k/(omega nu) 2.1015772030231394, shear ratio 0.02945014094690145, from laminar {'Retau_stable': 0.0008589294989005403, 'Retau_unstable': 0.0018233241263454492}, last residual 0.003253225130816346
- failed solve: start 1, 6400 intervals (grid): largest k 4.821654322802158e-05, k/(omega nu) 13.084266707813047, shear ratio 0.03878718209233737, from laminar {'Retau_stable': -0.005160411999869496, 'Retau_unstable': 0.0025705318630457885}, last residual 6775627794.865591
- failed solve: start 1, 12800 intervals (grid): largest k 0.001285891830733728, k/(omega nu) 28.999306611810262, shear ratio 0.766306221793355, from laminar {'Retau_stable': 0.06357613814071206, 'Retau_unstable': 0.27271336141587277}, last residual 2224.8330684902817
- failed solve: start 1, 25600 intervals (grid): largest k 3.16912511198346e-05, k/(omega nu) 2.135995574838883, shear ratio 0.029387580493057265, from laminar {'Retau_stable': 0.0008519561094846306, 'Retau_unstable': 0.0018234010024842373}, last residual 0.6458425901644201
- failed solve: start 2, 100 intervals (grid): largest k 0.000571838929909852, k/(omega nu) 3.81614567642655, shear ratio 2.461125086118696, from laminar {'Retau_stable': 0.0019152947181773072, 'Retau_unstable': 0.05300940946317412}, last residual 197632.67875532486
- failed solve: start 2, 200 intervals (grid): largest k 8.286573983044962e-05, k/(omega nu) 0.967852433898672, shear ratio 0.19569345226206145, from laminar {'Retau_stable': 0.005572449339399155, 'Retau_unstable': 0.011461604100486023}, last residual 17.582466790998406
- failed solve: start 2, 800 intervals (grid): largest k 0.0009931724900573112, k/(omega nu) 11.081798047401458, shear ratio 115.45029879381819, from laminar {'Retau_stable': 0.004360654545624731, 'Retau_unstable': -0.03488783145610874}, last residual 654016.2745916892
- failed solve: start 2, 1600 intervals (grid): largest k 0.00712777105221375, k/(omega nu) 59.58700152436608, shear ratio 14.825019982775514, from laminar {'Retau_stable': 0.003170576640379119, 'Retau_unstable': 0.06719598784117431}, last residual 1636.8191841288397
- failed solve: start 2, 3200 intervals (grid): largest k 0.0003528095083941314, k/(omega nu) 2.9510170342631397, shear ratio 1.5809988285136385, from laminar {'Retau_stable': 0.0044332740026229445, 'Retau_unstable': 0.015196756637803066}, last residual 92.67938705165216
- failed solve: start 2, 6400 intervals (grid): largest k 0.005396845905743845, k/(omega nu) 164.83530306448685, shear ratio 76.76591729299425, from laminar {'Retau_stable': 0.03754639851365438, 'Retau_unstable': 0.09359499045503572}, last residual 32883.88227359833
- failed solve: start 2, 12800 intervals (grid): largest k 6.818645929300469e-06, k/(omega nu) 4.17457214567394, shear ratio 0.009514934854659174, from laminar {'Retau_stable': 0.004640879236883277, 'Retau_unstable': -0.007632108372261692}, last residual 6225.070253457825
- failed solve: start 2, 25600 intervals (grid): largest k 0.00038697949754784946, k/(omega nu) 9.890988875070173, shear ratio 0.5254835964403343, from laminar {'Retau_stable': 0.00264408165820762, 'Retau_unstable': 0.040605875610216335}, last residual 21.200482726831154
- rms start, printed beside and never scored: unconverged; start 1: no value; start 2: no value
- rms start run: no two-code comparison at this rotation
- rms start run: failed solve: start 1, 100 intervals (grid): largest k 2.8453405056622738e-05, k/(omega nu) 15.10994667776911, shear ratio 0.026133150223175354, from laminar {'Retau_stable': 0.0011780573439212905, 'Retau_unstable': -0.0003262482801367206}, last residual 19.66016791773854
- rms start run: failed solve: start 1, 400 intervals (grid): largest k 0.00048102206371168003, k/(omega nu) 6.5855599745826945, shear ratio 1.3760353158166228, from laminar {'Retau_stable': 0.009580162014961813, 'Retau_unstable': 0.08663867115566126}, last residual 1.7642321296289796
- rms start run: failed solve: start 1, 800 intervals (grid): largest k 0.0006407733469028222, k/(omega nu) 6.294087977940245, shear ratio 1.5950789973808075, from laminar {'Retau_stable': 0.022123340216855913, 'Retau_unstable': 0.1934248416792026}, last residual 456.0519277031097
- rms start run: failed solve: start 1, 1600 intervals (grid): largest k 0.028466905542543997, k/(omega nu) 64.79021404695287, shear ratio 573.0502632064615, from laminar {'Retau_stable': -0.001076646288375449, 'Retau_unstable': -0.39352565658503014}, last residual 12060886.333194934
- rms start run: failed solve: start 1, 3200 intervals (grid): largest k 6.5255549184432345e-06, k/(omega nu) 4.09030984218255, shear ratio 0.006215385911985617, from laminar {'Retau_stable': 0.004513099621519245, 'Retau_unstable': -0.008042364396218415}, last residual 0.07742745804772425
- rms start run: failed solve: start 1, 6400 intervals (grid): largest k 3.136518757687376e-05, k/(omega nu) 149.80227287250884, shear ratio 0.06623573172188409, from laminar {'Retau_stable': 0.0026449298894453133, 'Retau_unstable': -0.0035947987597223507}, last residual 11943.49529517183
- rms start run: failed solve: start 1, 12800 intervals (grid): largest k 0.00025115598508979953, k/(omega nu) 13.04130670413982, shear ratio 0.21800206674288816, from laminar {'Retau_stable': 0.007296253149035703, 'Retau_unstable': 0.11337489671457335}, last residual 3.14643439399453
- rms start run: failed solve: start 1, 25600 intervals (grid): largest k 0.0008594166229344559, k/(omega nu) 2.9617912484133644, shear ratio 0.1957834781742027, from laminar {'Retau_stable': 0.11516036474604774, 'Retau_unstable': -0.004861123246321597}, last residual 8153120.4120483985
- rms start run: failed solve: start 2, 100 intervals (grid): largest k 1.2472251959136652e-05, k/(omega nu) 0.13319190915817392, shear ratio 0.053796163323938016, from laminar {'Retau_stable': -0.0001344411007391244, 'Retau_unstable': 0.000750977475523884}, last residual 7.98560145344259
- rms start run: failed solve: start 2, 200 intervals (grid): largest k 2.459354213383572e-05, k/(omega nu) 12.483549474366423, shear ratio 0.022952234494651398, from laminar {'Retau_stable': 0.0016398825098955516, 'Retau_unstable': -0.0010854621370387507}, last residual 3.9822275225512844
- rms start run: failed solve: start 2, 400 intervals (grid): largest k 4.0045413658305906e-05, k/(omega nu) 3.268002497082309, shear ratio 0.034928462488859335, from laminar {'Retau_stable': 0.0017572908356153771, 'Retau_unstable': 0.0008514348642902902}, last residual 79.65625044726954
- rms start run: failed solve: start 2, 800 intervals (grid): largest k 0.00024178287385758271, k/(omega nu) 2.3234835619362886, shear ratio 1.4711649833169043, from laminar {'Retau_stable': 0.0007618065706029853, 'Retau_unstable': 0.06276144459395816}, last residual 251.1796279939231
- rms start run: failed solve: start 2, 1600 intervals (grid): largest k 0.00022943151290130568, k/(omega nu) 15.659101624168558, shear ratio 0.18922457587471758, from laminar {'Retau_stable': 0.0864727820132627, 'Retau_unstable': 0.07329462775240447}, last residual 2929950.309134143
- rms start run: failed solve: start 2, 3200 intervals (grid): largest k 6.756945162977953e-05, k/(omega nu) 6.639221731665458, shear ratio 5.748908318233981, from laminar {'Retau_stable': 0.0997738150062244, 'Retau_unstable': 0.018611312774723165}, last residual 48148666.76083401
- rms start run: failed solve: start 2, 6400 intervals (grid): largest k 0.00040034256596664284, k/(omega nu) 7.903137999807994, shear ratio 0.475112155187498, from laminar {'Retau_stable': 0.0019287430048591236, 'Retau_unstable': 0.0886222772067693}, last residual 230.3000005582464
- rms start run: failed solve: start 2, 12800 intervals (grid): largest k 0.0527944072297077, k/(omega nu) 570.0807172299621, shear ratio 38.2963302442762, from laminar {'Retau_stable': 0.004010553017261165, 'Retau_unstable': 0.36126456583812083}, last residual 3168566.245537664
- rms start run: failed solve: start 2, 25600 intervals (grid): largest k 3.8063149219150265e-05, k/(omega nu) 2.115328173177066, shear ratio 0.035470768501101604, from laminar {'Retau_stable': 0.03289352291378278, 'Retau_unstable': 0.005438924294822733}, last residual 0.02535626829191689

### rotating_channel.Retau_stable.Reb30000.Ro2.7
- possibly a coarse-grid state (SPEC's own status applies)
- node-by-node replay pending
- no two-code comparison at this rotation
- failed solve: start 1, 100 intervals (grid): largest k 1.8728570280373002e-12, k/(omega nu) 1.1653452031594607e-07, shear ratio 3.9456132417942486e-09, from laminar {'Retau_stable': 2.6021163002099e-10, 'Retau_unstable': -6.75531408589336e-10}, last residual 5.442608644659544
- failed solve: start 1, 200 intervals (grid): largest k 8.842241227764667e-14, k/(omega nu) 4.886603959881238e-07, shear ratio 1.3179130306366473e-10, from laminar {'Retau_stable': 6.237232952344129e-13, 'Retau_unstable': -3.708144902248023e-13}, last residual 2.743107186372275
- failed solve: start 1, 400 intervals (grid): largest k 6.339829014781428e-08, k/(omega nu) 5.5309987609856385e-05, shear ratio 0.0003894005357180049, from laminar {'Retau_stable': -2.5581592399959163e-10, 'Retau_unstable': -4.786372920229098e-08}, last residual 7.278075368072924
- failed solve: start 1, 800 intervals (grid): largest k 6.18960810157178e-07, k/(omega nu) 4.3653970210202315, shear ratio 0.0006548522306606837, from laminar {'Retau_stable': -2.610253284851538e-05, 'Retau_unstable': 0.00021532189972450766}, last residual 1000287.5617733292
- failed solve: start 1, 1600 intervals (grid): largest k 3.044903601870785e-10, k/(omega nu) 3.953812391246698e-06, shear ratio 1.6341702433199757e-06, from laminar {'Retau_stable': -5.083530799643299e-07, 'Retau_unstable': 3.9198115322491844e-06}, last residual 12033.818995839287
- failed solve: start 1, 3200 intervals (grid): largest k 3.1506154251332915e-06, k/(omega nu) 0.013308596669465081, shear ratio 0.0011234035501112517, from laminar {'Retau_stable': -1.8398441740119509e-06, 'Retau_unstable': -3.1722086751062584e-05}, last residual 2113739474.1078942
- failed solve: start 1, 6400 intervals (grid): largest k 0.12469673722871838, k/(omega nu) 24.34021755223846, shear ratio 309.6240937375329, from laminar {'Retau_stable': 0.019102380389752538, 'Retau_unstable': 0.5812106479781718}, last residual 4640614.099208329
- failed solve: start 1, 12800 intervals (grid): largest k 0.38336445349612397, k/(omega nu) 8.907941299673885, shear ratio 144.49322073265876, from laminar {'Retau_stable': -0.14489030085707344, 'Retau_unstable': -0.33709292246788936}, last residual 1008970.1852058542
- failed solve: start 1, 25600 intervals (grid): largest k 2.1433091200703494e-06, k/(omega nu) 0.12126479564404154, shear ratio 0.002856313734832823, from laminar {'Retau_stable': -0.009693455866086387, 'Retau_unstable': -2.401931460027651e-05}, last residual 1145718549.8348167
- failed solve: start 2, 100 intervals (grid): largest k 1.527620871361325e-12, k/(omega nu) 5.351717363068566e-08, shear ratio 1.7493031424572458e-09, from laminar {'Retau_stable': 2.5222046673434306e-12, 'Retau_unstable': 7.981459937411728e-11}, last residual 1.3216200673246234
- failed solve: start 2, 200 intervals (grid): largest k 7.401704608131541e-07, k/(omega nu) 0.010475096658683038, shear ratio 0.0011181274898896694, from laminar {'Retau_stable': 0.000979167104354861, 'Retau_unstable': -0.0017061367193996757}, last residual 702244.9816223047
- failed solve: start 2, 400 intervals (grid): largest k 1.1035241893912559e-10, k/(omega nu) 3.1109429228008055e-06, shear ratio 2.4102821375936e-07, from laminar {'Retau_stable': 3.416687532897811e-08, 'Retau_unstable': -9.868565076232017e-09}, last residual 380.4660030667061
- failed solve: start 2, 800 intervals (grid): largest k 1.0128914936059516e-11, k/(omega nu) 1.2004271864367127e-06, shear ratio 4.1340275257797485e-08, from laminar {'Retau_stable': 2.7886137843324832e-11, 'Retau_unstable': 1.0019363116953173e-09}, last residual 1.5603191058279609
- failed solve: start 2, 1600 intervals (grid): largest k 5.224211175473159e-06, k/(omega nu) 37.71282256782439, shear ratio 0.0023972143282048946, from laminar {'Retau_stable': -1.0357463828825075e-06, 'Retau_unstable': -3.262998211983614e-05}, last residual 2979.445589938699
- failed solve: start 2, 3200 intervals (grid): largest k 8.65003291270799e-06, k/(omega nu) 3.132381933893317, shear ratio 0.003289996203077512, from laminar {'Retau_stable': 0.0034985404488756533, 'Retau_unstable': -0.006500942011851474}, last residual 57092201.71800944
- failed solve: start 2, 6400 intervals (grid): largest k 2.859253973125719e-07, k/(omega nu) 0.008236312549040324, shear ratio 0.00039262357044205084, from laminar {'Retau_stable': 3.937666572806364e-07, 'Retau_unstable': 1.6724214993324438e-05}, last residual 18683343.55779635
- failed solve: start 2, 12800 intervals (grid): largest k 0.0004866678431470471, k/(omega nu) 0.17006712916774902, shear ratio 51.133170062435475, from laminar {'Retau_stable': 0.0013717262603147873, 'Retau_unstable': 1.7084879965633601}, last residual 42131778.09077323
- failed solve: start 2, 25600 intervals (grid): largest k 0.0011674985591361734, k/(omega nu) 12.225248351813772, shear ratio 176.81662156429527, from laminar {'Retau_stable': 0.13659902461769335, 'Retau_unstable': 0.059158198190879085}, last residual 26915.798552699045
- rms start, printed beside and never scored: unconverged; start 1: no value; start 2: no value
- rms start run: no two-code comparison at this rotation
- rms start run: failed solve: start 1, 100 intervals (grid): largest k 1.621613950116694e-05, k/(omega nu) 0.21279466223487603, shear ratio 0.01690088393505256, from laminar {'Retau_stable': 0.0010718816219852378, 'Retau_unstable': 0.007108640247141418}, last residual 64.48135222436602
- rms start run: failed solve: start 1, 200 intervals (grid): largest k 8.618353825301844e-13, k/(omega nu) 5.606519975064978e-07, shear ratio 5.914659804099361e-09, from laminar {'Retau_stable': 3.1530333899354446e-14, 'Retau_unstable': -3.3006930522105904e-12}, last residual 15592135.14668365
- rms start run: failed solve: start 1, 400 intervals (grid): largest k 3.3467594052801393e-10, k/(omega nu) 3.3892731916641943e-06, shear ratio 3.8632243249608747e-07, from laminar {'Retau_stable': -3.1566294023122055e-10, 'Retau_unstable': -2.89502034567235e-08}, last residual 8971.160007755805
- rms start run: failed solve: start 1, 800 intervals (grid): largest k 5.036616677724719e-10, k/(omega nu) 2.852222860579836e-06, shear ratio 1.0979017251264393e-06, from laminar {'Retau_stable': -6.381644768183037e-09, 'Retau_unstable': 2.161142078627165e-07}, last residual 60039.37318039294
- rms start run: failed solve: start 1, 1600 intervals (grid): largest k 2.943696044436431e-06, k/(omega nu) 42.4957449401635, shear ratio 0.008052263593186634, from laminar {'Retau_stable': -3.29997400326798e-05, 'Retau_unstable': -0.00010884808254929546}, last residual 29184.49223264032
- rms start run: failed solve: start 1, 3200 intervals (grid): largest k 0.0017797926650437333, k/(omega nu) 0.2570731347831152, shear ratio 11.09504038077949, from laminar {'Retau_stable': 0.07280932477690949, 'Retau_unstable': 0.7582924051800917}, last residual 243035.6551125221
- rms start run: failed solve: start 1, 6400 intervals (grid): largest k 2.5811275026952142e-08, k/(omega nu) 0.01134663300419659, shear ratio 0.00010887684211128693, from laminar {'Retau_stable': -1.0105918701097671e-05, 'Retau_unstable': -1.4171331574885926e-07}, last residual 954061.2290409355
- rms start run: failed solve: start 1, 12800 intervals (grid): largest k 1.5666043781465115, k/(omega nu) 303.87937691814045, shear ratio 16.983388603269667, from laminar {'Retau_stable': 2.289526847873404, 'Retau_unstable': 0.05579924075388587}, last residual 63720435.73955405
- rms start run: failed solve: start 1, 25600 intervals (grid): largest k 0.019121855479240068, k/(omega nu) 3.2828644288144, shear ratio 10.021366805685338, from laminar {'Retau_stable': 0.6963264327616865, 'Retau_unstable': 0.28534742590495354}, last residual 4227854.479364133
- rms start run: failed solve: start 2, 100 intervals (grid): largest k 2.527264161112645e-12, k/(omega nu) 7.712822578923554e-08, shear ratio 4.145067730849585e-09, from laminar {'Retau_stable': -1.1052936343958208e-11, 'Retau_unstable': 5.3006488087703474e-11}, last residual 2.5963878581099924
- rms start run: failed solve: start 2, 200 intervals (grid): largest k 5.231858858230957e-14, k/(omega nu) 3.6543468090718536e-07, shear ratio 4.077461323562092e-11, from laminar {'Retau_stable': 5.1958437552457326e-14, 'Retau_unstable': 1.9730883593638282e-12}, last residual 135.16134553118027
- rms start run: failed solve: start 2, 400 intervals (grid): largest k 2.6460189219950435e-13, k/(omega nu) 1.9461676737889676e-06, shear ratio 5.888604891784196e-11, from laminar {'Retau_stable': 9.668488232250638e-12, 'Retau_unstable': -8.248890459583436e-11}, last residual 1.781337458635926
- rms start run: failed solve: start 2, 800 intervals (grid): largest k 9.075071092177954e-13, k/(omega nu) 1.3256527682815068e-06, shear ratio 2.4275735521996122e-09, from laminar {'Retau_stable': -6.732392421326949e-13, 'Retau_unstable': 3.984856888905597e-11}, last residual 0.4446816583429111
- rms start run: failed solve: start 2, 1600 intervals (grid): largest k 8.939314351176883e-07, k/(omega nu) 0.0016195938965585296, shear ratio 0.0031842407626690977, from laminar {'Retau_stable': 0.001289265480955759, 'Retau_unstable': -0.0017156037292755943}, last residual 4691.537160909764
- rms start run: failed solve: start 2, 3200 intervals (grid): largest k 8.393240599907791e-11, k/(omega nu) 0.0006117324799085792, shear ratio 7.558264830952596e-07, from laminar {'Retau_stable': -3.2696134688592338e-09, 'Retau_unstable': 2.8514302030657745e-11}, last residual 6296426.274286683
- rms start run: failed solve: start 2, 6400 intervals (grid): largest k 6.027744431315993e-10, k/(omega nu) 0.004527328889995635, shear ratio 6.999661119934472e-08, from laminar {'Retau_stable': -1.5928092178540965e-10, 'Retau_unstable': 3.045671492785118e-09}, last residual 0.051612178788939075
- rms start run: failed solve: start 2, 12800 intervals (grid): largest k 7.172815473148543e-11, k/(omega nu) 0.00019343773991037334, shear ratio 7.917797983747897e-08, from laminar {'Retau_stable': 8.732813805423234e-09, 'Retau_unstable': -8.13002787314332e-09}, last residual 8440.765864448791
- rms start run: failed solve: start 2, 25600 intervals (grid): largest k 0.0002779044071777451, k/(omega nu) 13.805694979549425, shear ratio 0.16330369025441163, from laminar {'Retau_stable': 0.19177029371846022, 'Retau_unstable': 0.2145530691537212}, last residual 6.591478957879991

### rotating_pipe.lambda.Re0_3020.16.N0.25.case31
- largest |shear stress|/(nu |strain|) 298
- finer grids, start 1: 100: 0.0161013, 200: 0.0160782, 400: 0.0160725, 800: 0.0160711, 1600: 0.0160707, 3200: 0.0160706
- finer grids, start 2: 100: 0.00792986, 200: 0.0160782, 400: 0.0160725, 800: 0.0160711, 1600: 0.0160707, 3200: 0.0160706

### rotating_pipe.lambda.Re0_3020.16.N0.5.case32
- largest |shear stress|/(nu |strain|) 211
- finer grids, start 1: 100: 0.013016, 200: 0.0129974, 400: 0.0129928, 800: 0.0129916, 1600: 0.0129913, 3200: 0.0129912
- finer grids, start 2: 100: 0.013016, 200: 0.0129974, 400: 0.0129928, 800: 0.0129916, 1600: 0.0129913, 3200: 0.0129912

### rotating_pipe.lambda.Re0_3020.16.N1.case33
- largest |shear stress|/(nu |strain|) 62.3
- finer grids, start 1: 100: 0.00570053, 200: 0.00569273, 400: 0.00569078, 800: 0.00569029, 1600: 0.00569017, 3200: 0.00569014
- finer grids, start 2: 100: 0.00570053, 200: 0.00569273, 400: 0.00569078, 800: 0.00569029, 1600: 0.00569017, 3200: 0.00569014

### rotating_pipe.lambda.Re0_3020.16.N2.case34
- possibly a coarse-grid state (SPEC's own status applies)
- node-by-node replay pending
- no two-code comparison at this rotation
- failed solve: start 1, 100 intervals (grid): largest k 4.910670152072712e-14, k/(omega nu) 1.9972749669811264e-07, shear ratio 1.697863165567277e-11, from laminar {'lambda': 9.96343381132192e-08}, last residual 4.09618603230126
- failed solve: start 1, 200 intervals (grid): largest k 9.187828977615195e-12, k/(omega nu) 0.00021528480293658416, shear ratio 2.5998070401851956e-08, from laminar {'lambda': 2.5223396187490366e-05}, last residual 116314.81222416129
- failed solve: start 1, 400 intervals (grid): largest k 2.523910029140218e-09, k/(omega nu) 0.056342565863245694, shear ratio 3.6114892443055163e-09, from laminar {'lambda': 0.002439435763993636}, last residual 0.006933866071005807
- failed solve: start 1, 800 intervals (grid): largest k 1.5071313675881844e-08, k/(omega nu) 0.3121265755268386, shear ratio 1.778586084103918e-08, from laminar {'lambda': 0.0102144394359025}, last residual 0.06342334112124262
- failed solve: start 1, 1600 intervals (grid): largest k 5.9267136827035016e-08, k/(omega nu) 1.0220848529701914, shear ratio 6.707801041532323e-08, from laminar {'lambda': 0.029412550185099695}, last residual 0.028741803667731165
- failed solve: start 1, 3200 intervals (grid): largest k 3.541241556234757e-07, k/(omega nu) 3.6017231623561288, shear ratio 4.144565986303712e-06, from laminar {'lambda': 0.09538751262910572}, last residual 0.2075064880230072
- failed solve: start 1, 6400 intervals (grid): largest k 7.454028340343211e-07, k/(omega nu) 5.419911974230087, shear ratio 7.364691098528185e-06, from laminar {'lambda': 0.14083818672320736}, last residual 1.8066552276739944
- failed solve: start 1, 12800 intervals (grid): largest k 1.5230903162288877e-06, k/(omega nu) 7.549404810200504, shear ratio 0.00013684985904374787, from laminar {'lambda': 0.1907027876209817}, last residual 144.84288216788082
- failed solve: start 1, 25600 intervals (grid): largest k 0.015033344080177034, k/(omega nu) 117.44642324995144, shear ratio 40.597007923983675, from laminar {'lambda': 2.939984525316591}, last residual 28850726.76804513
- failed solve: start 2, 100 intervals (grid): largest k 1.2970617122121524e-06, k/(omega nu) 8.222249998983518, shear ratio 0.0004146209190172825, from laminar {'lambda': 0.09510770595889895}, last residual 0.10318122314918989
- failed solve: start 2, 200 intervals (grid): largest k 0.10459452276675453, k/(omega nu) 19.303459927327605, shear ratio 3.6486552126767737, from laminar {'lambda': 0.19121495664300459}, last residual 48357658.159565836
- failed solve: start 2, 400 intervals (grid): largest k 8.407238117704458e-05, k/(omega nu) 11.319925541249495, shear ratio 0.4087740515344631, from laminar {'lambda': 0.07493604155912914}, last residual 574688079.3751894
- failed solve: start 2, 800 intervals (grid): largest k 0.11987952840932312, k/(omega nu) 62.46161384983536, shear ratio 117.40370014334647, from laminar {'lambda': 0.015139128142003688}, last residual 12138824.014195833
- failed solve: start 2, 1600 intervals (grid): largest k 4.455406007636244e-08, k/(omega nu) 0.8703595592907608, shear ratio 4.574813848711942e-08, from laminar {'lambda': 0.0001956763221213631}, last residual 0.03973290701999792
- failed solve: start 2, 3200 intervals (grid): largest k 4.050746794812074e-07, k/(omega nu) 4.217751805280108, shear ratio 4.947600038703487e-06, from laminar {'lambda': 0.04579000041947956}, last residual 0.14018675725607588
- failed solve: start 2, 6400 intervals (grid): largest k 1.3333837893115927e-06, k/(omega nu) 7.954373463804404, shear ratio 1.6151971574680634e-05, from laminar {'lambda': 0.12354734358553099}, last residual 108.70917644709881
- failed solve: start 2, 12800 intervals (grid): largest k 8.741160493568512e-05, k/(omega nu) 2.6651090544266753, shear ratio 0.8329014476100538, from laminar {'lambda': 0.056502570970494714}, last residual 632.8197201847232
- failed solve: start 2, 25600 intervals (grid): largest k 2.335013490681059e-06, k/(omega nu) 6.372541908169122, shear ratio 0.0008597196510931328, from laminar {'lambda': 0.21017869015324564}, last residual 57.92004263241391

### rotating_pipe.lambda.Re0_3020.16.N4.case35
- possibly a coarse-grid state (SPEC's own status applies)
- node-by-node replay pending
- no two-code comparison at this rotation
- failed solve: start 1, 100 intervals (grid): largest k 0.0003005991398214653, k/(omega nu) 24.76523943572008, shear ratio 0.012993691376987339, from laminar {'lambda': 7.132948743149292e-05}, last residual 295650.59432090056
- failed solve: start 1, 200 intervals (grid): largest k 6.840781749736922e-12, k/(omega nu) 1.0065368051816146e-05, shear ratio 6.87499532343207e-08, from laminar {'lambda': -6.03079142180718e-09}, last residual 28.841163468286208
- failed solve: start 1, 400 intervals (grid): largest k 4.9764924697363324e-05, k/(omega nu) 4.0369327307372735, shear ratio 0.026860285913111515, from laminar {'lambda': 2.056081770263544}, last residual 15320196190.115877
- failed solve: start 1, 800 intervals (grid): largest k 9.399161668964166e-15, k/(omega nu) 2.3931545383487164e-07, shear ratio 3.7782195873242084e-15, from laminar {'lambda': 1.2897016787860593e-11}, last residual 0.03188800034856881
- failed solve: start 1, 1600 intervals (grid): largest k 2.2282805892168039e-10, k/(omega nu) 0.005558521908703107, shear ratio 5.921935318772869e-11, from laminar {'lambda': 2.3727597664446876e-10}, last residual 0.01320566439304404
- failed solve: start 1, 3200 intervals (grid): largest k 6.707006846323029e-08, k/(omega nu) 1.2879296574774992, shear ratio 1.905867933816872e-08, from laminar {'lambda': 0.008289048014523681}, last residual 0.000951228917590917
- failed solve: start 1, 6400 intervals (grid): largest k 3.882286323081969e-07, k/(omega nu) 4.5612781983138895, shear ratio 4.1507244926258054e-07, from laminar {'lambda': 0.006019339981920391}, last residual 18.595930243187688
- failed solve: start 1, 12800 intervals (grid): largest k 7.1424783415149544e-06, k/(omega nu) 22.123371686406742, shear ratio 1.2491111797414773e-05, from laminar {'lambda': 0.5575502773794683}, last residual 254.77561660644727
- failed solve: start 1, 25600 intervals (grid): largest k 6.004796046595197e-06, k/(omega nu) 13.583689416295844, shear ratio 0.01232703724680738, from laminar {'lambda': 0.596802450537133}, last residual 62815432.15119536
- failed solve: start 2, 100 intervals (grid): largest k 6.052603041370509e-09, k/(omega nu) 0.13985095583114446, shear ratio 2.3542790696844513e-09, from laminar {'lambda': 0.00016192166736206381}, last residual 1.6573510265432925
- failed solve: start 2, 200 intervals (grid): largest k 2.489038718776019e-18, k/(omega nu) 6.539476131431561e-11, shear ratio 5.1995141015092895e-17, from laminar {'lambda': 1.5765166949677223e-14}, last residual 0.13366852860958817
- failed solve: start 2, 400 intervals (grid): largest k 3.2954179052509177e-06, k/(omega nu) 18.93650791492911, shear ratio 0.0023910598540704733, from laminar {'lambda': 0.22326474412234032}, last residual 11732911.96916045
- failed solve: start 2, 800 intervals (grid): largest k 3.497463885715282e-13, k/(omega nu) 6.509531630181884e-06, shear ratio 2.3344250224328346e-11, from laminar {'lambda': 2.6607097103337196e-07}, last residual 0.00835925744550955
- failed solve: start 2, 1600 intervals (grid): largest k 2.790866419048549e-06, k/(omega nu) 13.353296363789736, shear ratio 3.074269241562285e-06, from laminar {'lambda': 0.07747867677907139}, last residual 0.08725525588468111
- failed solve: start 2, 3200 intervals (grid): largest k 7.086342648369767e-05, k/(omega nu) 82.08265527922254, shear ratio 0.02612668598451152, from laminar {'lambda': 1.0954314696218987}, last residual 195943461.70399138
- failed solve: start 2, 6400 intervals (grid): largest k 4.330717405490062e-06, k/(omega nu) 19.78033054624656, shear ratio 8.171352927935881e-06, from laminar {'lambda': 0.28125622748611856}, last residual 0.5822727525104259
- failed solve: start 2, 12800 intervals (grid): largest k 4.717065355958735e-06, k/(omega nu) 16.90282250096851, shear ratio 5.2507879554176315e-06, from laminar {'lambda': 0.20283592694018293}, last residual 26.251495562535972
- failed solve: start 2, 25600 intervals (grid): largest k 3.3937952402383975e-06, k/(omega nu) 7.714736068740957, shear ratio 5.070641957584421e-05, from laminar {'lambda': 0.02334560295201049}, last residual 217.56149181305207

### curved_channel.Cf_convex.R10.Re87000
- largest |shear stress|/(nu |strain|) 471
- plain gap mean, printed beside and never scored: 0.00327174
- finer grids, start 1: 100: 0.00328931, 200: 0.00327125, 400: 0.00326638, 800: 0.00326515, 1600: 0.00326484, 3200: 0.00326476
- finer grids, start 2: 100: 0.00202456, 200: 0.00252999, 400: 0.00326638, 800: 0.00326515, 1600: 0.00326484, 3200: 0.00326476
- rms start, printed beside and never scored: turbulent; start 1: 0.00326638 0.00326515; start 2: 0.00326638 0.00326515
- rms start run: largest |shear stress|/(nu |strain|) 471
- rms start run: plain gap mean, printed beside and never scored: 0.00327174
- rms start run: finer grids, start 1: 100: 0.00328931, 200: 0.00327125, 400: 0.00326638, 800: 0.00326515, 1600: 0.00326484, 3200: 0.00326476
- rms start run: finer grids, start 2: 100: 0.00146523, 200: 0.00286672, 400: 0.00326638, 800: 0.00326515, 1600: 0.00326484, 3200: 0.00326476

### curved_channel.Cf_convex.R20.Re87000
- largest |shear stress|/(nu |strain|) 947
- plain gap mean, printed beside and never scored: 0.00368827
- finer grids, start 1: 100: 0.00213143, 200: 0.00369185, 400: 0.00368633, 800: 0.00368494, 1600: 0.00368459, 3200: 0.0036845
- finer grids, start 2: 100: 0.00371214, 200: 0.00369185, 400: 0.00368633, 800: 0.00368494, 1600: 0.00368459, 3200: 0.0036845
- rms start, printed beside and never scored: turbulent; start 1: 0.00368633 0.00368494; start 2: 0.00368633 0.00368494
- rms start run: largest |shear stress|/(nu |strain|) 947
- rms start run: plain gap mean, printed beside and never scored: 0.00368827
- rms start run: finer grids, start 1: 100: 0.00371214, 200: 0.00369185, 400: 0.00368633, 800: 0.00368494, 1600: 0.00368459, 3200: 0.0036845
- rms start run: finer grids, start 2: 100: 0.00371214, 200: 0.00369185, 400: 0.00368633, 800: 0.00368494, 1600: 0.00368459, 3200: 0.0036845

### curved_channel.Cf_convex.R3.Re87000
- largest |shear stress|/(nu |strain|) 340
- plain gap mean, printed beside and never scored: 0.00249057
- finer grids, start 1: 100: 0.00171094, 200: 0.00250695, 400: 0.00250309, 800: 0.00250212, 1600: 0.00250187, 3200: 0.00250181
- finer grids, start 2: 100: 0.00252088, 200: 0.00250695, 400: 0.00250309, 800: 0.00250212, 1600: 0.00250187, 3200: 0.00250181
- rms start, printed beside and never scored: turbulent; start 1: 0.00250309 0.00250212; start 2: 0.00250309 0.00250212
- rms start run: largest |shear stress|/(nu |strain|) 340
- rms start run: plain gap mean, printed beside and never scored: 0.00249057
- rms start run: finer grids, start 1: 100: 0.00167156, 200: 0.00250695, 400: 0.00250309, 800: 0.00250212, 1600: 0.00250187, 3200: 0.00250181
- rms start run: finer grids, start 2: 100: 0.00252088, 200: 0.00250695, 400: 0.00250309, 800: 0.00250212, 1600: 0.00250187, 3200: 0.00250181

### curved_channel.Cf_convex.R40.5.Re87000
- largest |shear stress|/(nu |strain|) 1.73e+03
- plain gap mean, printed beside and never scored: 0.00400773
- finer grids, start 1: 100: 0.00382444, 200: 0.00401426, 400: 0.00400814, 800: 0.0040066, 1600: 0.00400621, 3200: 0.00400612
- finer grids, start 2: 100: 0.00403655, 200: 0.00401426, 400: 0.00400814, 800: 0.0040066, 1600: 0.00400621, 3200: 0.00400612
- rms start, printed beside and never scored: turbulent; start 1: 0.00400814 0.0040066; start 2: 0.00400814 0.0040066
- rms start run: largest |shear stress|/(nu |strain|) 1.73e+03
- rms start run: plain gap mean, printed beside and never scored: 0.00400773
- rms start run: finer grids, start 1: 100: 0.00403655, 200: 0.00401426, 400: 0.00400814, 800: 0.0040066, 1600: 0.00400621, 3200: 0.00400612
- rms start run: finer grids, start 2: 100: 0.00403655, 200: 0.00401426, 400: 0.00400814, 800: 0.0040066, 1600: 0.00400621, 3200: 0.00400612

### curved_channel.Cf_convex.R6.Re87000
- largest |shear stress|/(nu |strain|) 286
- plain gap mean, printed beside and never scored: 0.0029364
- finer grids, start 1: 100: 0.00219594, 200: 0.00293523, 400: 0.00293076, 800: 0.00292963, 1600: 0.00292935, 3200: 0.00292928
- finer grids, start 2: 100: 0.00295167, 200: 0.00293523, 400: 0.00293076, 800: 0.00292963, 1600: 0.00292935, 3200: 0.00292928
- rms start, printed beside and never scored: turbulent; start 1: 0.00293076 0.00292963; start 2: 0.00293076 0.00292963
- rms start run: largest |shear stress|/(nu |strain|) 286
- rms start run: plain gap mean, printed beside and never scored: 0.0029364
- rms start run: finer grids, start 1: 100: 0.0012142, 200: 0.00293523, 400: 0.00293076, 800: 0.00292963, 1600: 0.00292935, 3200: 0.00292928
- rms start run: finer grids, start 2: 100: 0.00295167, 200: 0.00293523, 400: 0.00293076, 800: 0.00292963, 1600: 0.00292935, 3200: 0.00292928

### curved_channel.Cf_concave.R10.Re87000
- largest |shear stress|/(nu |strain|) 471
- plain gap mean, printed beside and never scored: 0.00513152
- finer grids, start 1: 100: 0.00516097, 200: 0.00513164, 400: 0.00512324, 800: 0.00512111, 1600: 0.00512057, 3200: 0.00512044
- finer grids, start 2: 100: 0.00481016, 200: 0.00492282, 400: 0.00512324, 800: 0.00512111, 1600: 0.00512057, 3200: 0.00512044
- rms start, printed beside and never scored: turbulent; start 1: 0.00512324 0.00512111; start 2: 0.00512324 0.00512111
- rms start run: largest |shear stress|/(nu |strain|) 471
- rms start run: plain gap mean, printed beside and never scored: 0.00513152
- rms start run: finer grids, start 1: 100: 0.00516097, 200: 0.00513164, 400: 0.00512324, 800: 0.00512111, 1600: 0.00512057, 3200: 0.00512044
- rms start run: finer grids, start 2: 100: 0.00244261, 200: 0.00344377, 400: 0.00512324, 800: 0.00512111, 1600: 0.00512057, 3200: 0.00512044

### curved_channel.Cf_concave.R20.Re87000
- largest |shear stress|/(nu |strain|) 947
- plain gap mean, printed beside and never scored: 0.0049646
- finer grids, start 1: 100: 0.0046768, 200: 0.00497015, 400: 0.00496213, 800: 0.0049601, 1600: 0.00495959, 3200: 0.00495946
- finer grids, start 2: 100: 0.00499839, 200: 0.00497015, 400: 0.00496213, 800: 0.0049601, 1600: 0.00495959, 3200: 0.00495946
- rms start, printed beside and never scored: turbulent; start 1: 0.00496213 0.0049601; start 2: 0.00496213 0.0049601
- rms start run: largest |shear stress|/(nu |strain|) 947
- rms start run: plain gap mean, printed beside and never scored: 0.0049646
- rms start run: finer grids, start 1: 100: 0.00499839, 200: 0.00497015, 400: 0.00496213, 800: 0.0049601, 1600: 0.00495959, 3200: 0.00495946
- rms start run: finer grids, start 2: 100: 0.00499839, 200: 0.00497015, 400: 0.00496213, 800: 0.0049601, 1600: 0.00495959, 3200: 0.00495946

### curved_channel.Cf_concave.R3.Re87000
- largest |shear stress|/(nu |strain|) 340
- plain gap mean, printed beside and never scored: 0.00466108
- finer grids, start 1: 100: 0.0044099, 200: 0.00469286, 400: 0.004685, 800: 0.00468301, 1600: 0.00468251, 3200: 0.00468238
- finer grids, start 2: 100: 0.00472023, 200: 0.00469286, 400: 0.004685, 800: 0.00468301, 1600: 0.00468251, 3200: 0.00468238
- rms start, printed beside and never scored: turbulent; start 1: 0.004685 0.00468301; start 2: 0.004685 0.00468301
- rms start run: largest |shear stress|/(nu |strain|) 340
- rms start run: plain gap mean, printed beside and never scored: 0.00466108
- rms start run: finer grids, start 1: 100: 0.00235176, 200: 0.00469286, 400: 0.004685, 800: 0.00468301, 1600: 0.00468251, 3200: 0.00468238
- rms start run: finer grids, start 2: 100: 0.00472023, 200: 0.00469286, 400: 0.004685, 800: 0.00468301, 1600: 0.00468251, 3200: 0.00468238

### curved_channel.Cf_concave.R40.5.Re87000
- largest |shear stress|/(nu |strain|) 1.73e+03
- plain gap mean, printed beside and never scored: 0.00474219
- finer grids, start 1: 100: 0.00330456, 200: 0.0047503, 400: 0.00474276, 800: 0.00474085, 1600: 0.00474037, 3200: 0.00474025
- finer grids, start 2: 100: 0.00477707, 200: 0.0047503, 400: 0.00474276, 800: 0.00474085, 1600: 0.00474037, 3200: 0.00474025
- rms start, printed beside and never scored: turbulent; start 1: 0.00474276 0.00474085; start 2: 0.00474276 0.00474085
- rms start run: largest |shear stress|/(nu |strain|) 1.73e+03
- rms start run: plain gap mean, printed beside and never scored: 0.00474219
- rms start run: finer grids, start 1: 100: 0.00477707, 200: 0.0047503, 400: 0.00474276, 800: 0.00474085, 1600: 0.00474037, 3200: 0.00474025
- rms start run: finer grids, start 2: 100: 0.00477707, 200: 0.0047503, 400: 0.00474276, 800: 0.00474085, 1600: 0.00474037, 3200: 0.00474025

### curved_channel.Cf_concave.R6.Re87000
- largest |shear stress|/(nu |strain|) 286
- plain gap mean, printed beside and never scored: 0.0051085
- finer grids, start 1: 100: 0.00488144, 200: 0.00510719, 400: 0.00509875, 800: 0.0050966, 1600: 0.00509606, 3200: 0.00509593
- finer grids, start 2: 100: 0.00513654, 200: 0.00510719, 400: 0.00509875, 800: 0.0050966, 1600: 0.00509606, 3200: 0.00509593
- rms start, printed beside and never scored: turbulent; start 1: 0.00509875 0.0050966; start 2: 0.00509875 0.0050966
- rms start run: largest |shear stress|/(nu |strain|) 286
- rms start run: plain gap mean, printed beside and never scored: 0.0051085
- rms start run: finer grids, start 1: 100: 0.00217195, 200: 0.00510719, 400: 0.00509875, 800: 0.0050966, 1600: 0.00509606, 3200: 0.00509593
- rms start run: finer grids, start 2: 100: 0.00513654, 200: 0.00510719, 400: 0.00509875, 800: 0.0050966, 1600: 0.00509606, 3200: 0.00509593

### injection.Cf_blown
- largest |shear stress|/(nu |strain|) 459
- finer grids, start 1: 100: 0.00606401, 200: 0.00604723, 400: 0.00604227, 800: 0.00604099, 1600: 0.00604067, 3200: 0.00604059
- finer grids, start 2: 100: 0.00606401, 200: 0.00604723, 400: 0.00604227, 800: 0.00604099, 1600: 0.00604067, 3200: 0.00604059
- rms start, printed beside and never scored: turbulent; start 1: 0.00604723 0.00604227; start 2: 0.00604723 0.00604227
- rms start run: largest |shear stress|/(nu |strain|) 459
- rms start run: finer grids, start 1: 100: 0.00606401, 200: 0.00604723, 400: 0.00604227, 800: 0.00604099, 1600: 0.00604067, 3200: 0.00604059
- rms start run: finer grids, start 2: 100: 0.00606401, 200: 0.00604723, 400: 0.00604227, 800: 0.00604099, 1600: 0.00604067, 3200: 0.00604059

### injection.Cf_suction
- largest |shear stress|/(nu |strain|) 459
- finer grids, start 1: 100: 0.0148377, 200: 0.0147987, 400: 0.0147864, 800: 0.0147832, 1600: 0.0147824, 3200: 0.0147822
- finer grids, start 2: 100: 0.0148377, 200: 0.0147987, 400: 0.0147864, 800: 0.0147832, 1600: 0.0147824, 3200: 0.0147822
- rms start, printed beside and never scored: turbulent; start 1: 0.0147987 0.0147864; start 2: 0.0147987 0.0147864
- rms start run: largest |shear stress|/(nu |strain|) 459
- rms start run: finer grids, start 1: 100: 0.0148377, 200: 0.0147987, 400: 0.0147864, 800: 0.0147832, 1600: 0.0147824, 3200: 0.0147822
- rms start run: finer grids, start 2: 100: 0.0148377, 200: 0.0147987, 400: 0.0147864, 800: 0.0147832, 1600: 0.0147824, 3200: 0.0147822

### compressible_channel.Cf.CH15A
- largest |shear stress|/(nu |strain|) 52.8
- p + rho R_nn uniform instead of p, printed beside and never scored: 0.00964589
- finer grids, start 1: 100: 0.00964075, 200: 0.00963807, 400: 0.0096374, 800: 0.00963723, 1600: 0.00963718, 3200: 0.00963717
- finer grids, start 2: 100: 0.00964075, 200: 0.00963807, 400: 0.0096374, 800: 0.00963723, 1600: 0.00963718, 3200: 0.00963717

### compressible_channel.Cf.CH15B
- largest |shear stress|/(nu |strain|) 722
- p + rho R_nn uniform instead of p, printed beside and never scored: 0.00731349
- finer grids, start 1: 100: 0.00731553, 200: 0.00731156, 400: 0.00731056, 800: 0.00731031, 1600: 0.00731025, 3200: 0.00731024
- finer grids, start 2: 100: 0.00731553, 200: 0.00731156, 400: 0.00731056, 800: 0.00731031, 1600: 0.00731025, 3200: 0.00731024

### compressible_channel.Cf.CH15C
- largest |shear stress|/(nu |strain|) 5.65e+03
- p + rho R_nn uniform instead of p, printed beside and never scored: 0.0059834
- finer grids, start 1: 100: 0.00598854, 200: 0.00598381, 400: 0.00598262, 800: 0.00598232, 1600: 0.00598225, 3200: 0.00598223
- finer grids, start 2: 100: 0.00598854, 200: 0.00598381, 400: 0.00598262, 800: 0.00598232, 1600: 0.00598225, 3200: 0.00598223

### compressible_channel.Cf.CH3
- largest |shear stress|/(nu |strain|) 62.3
- p + rho R_nn uniform instead of p, printed beside and never scored: 0.0100283
- finer grids, start 1: 100: 0.0100073, 200: 0.0100116, 400: 0.0100127, 800: 0.010013, 1600: 0.010013, 3200: 0.0100131
- finer grids, start 2: 100: 0.0100073, 200: 0.0100116, 400: 0.0100127, 800: 0.010013, 1600: 0.010013, 3200: 0.0100131

### compressible_pipe.Cf.P15A
- largest |shear stress|/(nu |strain|) 14.5
- p + rho R_nn uniform instead of p, printed beside and never scored: 0.0113222
- finer grids, start 1: 100: 0.011269, 200: 0.0112662, 400: 0.0112654, 800: 0.0112653, 1600: 0.0112652, 3200: 0.0112652
- finer grids, start 2: 100: 0.011269, 200: 0.0112662, 400: 0.0112654, 800: 0.0112653, 1600: 0.0112652, 3200: 0.0112652

### compressible_pipe.Cf.P15B
- largest |shear stress|/(nu |strain|) 34.6
- p + rho R_nn uniform instead of p, printed beside and never scored: 0.00837349
- finer grids, start 1: 100: 0.00834729, 200: 0.00834286, 400: 0.00834175, 800: 0.00834147, 1600: 0.0083414, 3200: 0.00834138
- finer grids, start 2: 100: 0.00834729, 200: 0.00834286, 400: 0.00834175, 800: 0.00834147, 1600: 0.0083414, 3200: 0.00834138

### compressible_pipe.Cf.P15C
- largest |shear stress|/(nu |strain|) 70.4
- p + rho R_nn uniform instead of p, printed beside and never scored: 0.00676094
- finer grids, start 1: 100: 0.0067473, 200: 0.00674203, 400: 0.00674071, 800: 0.00674038, 1600: 0.0067403, 3200: 0.00674028
- finer grids, start 2: 100: 0.0067473, 200: 0.00674203, 400: 0.00674071, 800: 0.00674038, 1600: 0.0067403, 3200: 0.00674028

### sink_flow.Re_theta.K1.5e-06
- largest |shear stress|/(nu |strain|) 152
- shear-only production, printed beside and never scored: 749.471
- finer grids, start 1: 100: 754.185, 200: 753.114, 400: 752.847, 800: 752.781, 1600: 752.764, 3200: 752.76
- finer grids, start 2: 100: 754.2, 200: 753.114, 400: 752.847, 800: 752.781, 1600: 752.764, 3200: 752.76

### sink_flow.Re_theta.K2.5e-06
- largest |shear stress|/(nu |strain|) 141
- shear-only production, printed beside and never scored: 491.949
- finer grids, start 1: 100: 494.881, 200: 494.262, 400: 494.107, 800: 494.069, 1600: 494.059, 3200: 494.056
- finer grids, start 2: 100: 494.88, 200: 494.262, 400: 494.107, 800: 494.069, 1600: 494.059, 3200: 494.057

### sink_flow.Re_theta.K2.75e-06
- largest |shear stress|/(nu |strain|) 189
- shear-only production, printed beside and never scored: 454.959
- finer grids, start 1: 100: 457.64, 200: 457.079, 400: 456.939, 800: 456.905, 1600: 456.896, 3200: 456.894
- finer grids, start 2: 100: 457.637, 200: 457.079, 400: 456.939, 800: 456.904, 1600: 456.896, 3200: 456.894
- failed solve: start 2, 200 intervals (doubled domain): largest k 0.005553311223700037, k/(omega nu) 27.21295041905214, shear ratio 21.74788622770872, last residual 5.25387767180515

### sink_flow.H.K1.5e-06
- largest |shear stress|/(nu |strain|) 180
- shear-only production, printed beside and never scored: 1.39964
- finer grids, start 1: 100: 1.39461, 200: 1.39484, 400: 1.39489, 800: 1.39491, 1600: 1.39491, 3200: 1.39491
- finer grids, start 2: 100: 1.3946, 200: 1.39484, 400: 1.39489, 800: 1.39491, 1600: 1.39491, 3200: 1.39491

### sink_flow.H.K2.5e-06
- largest |shear stress|/(nu |strain|) 165
- shear-only production, printed beside and never scored: 1.46236
- finer grids, start 1: 100: 1.45697, 200: 1.45722, 400: 1.45729, 800: 1.4573, 1600: 1.45731, 3200: 1.45731
- finer grids, start 2: 100: 1.45697, 200: 1.45722, 400: 1.45729, 800: 1.4573, 1600: 1.45731, 3200: 1.45731

### sink_flow.H.K2.75e-06
- largest |shear stress|/(nu |strain|) 92.9
- shear-only production, printed beside and never scored: 1.47578
- finer grids, start 1: 100: 1.47033, 200: 1.47059, 400: 1.47066, 800: 1.47067, 1600: 1.47068, 3200: 1.47068
- finer grids, start 2: 100: 1.47033, 200: 1.47059, 400: 1.47066, 800: 1.47067, 1600: 1.47068, 3200: 1.47068
- failed solve: start 2, 200 intervals (doubled domain): largest k 0.005553311223700037, k/(omega nu) 27.21295041905214, shear ratio 21.74788622770872, last residual 5.25387767180515


---

# B1D scores (wall-bounded 1-D), partial: F7 left out

- Column **SSG/LRR-omega (SSGLRR-RSM-w2012)**: fitted-row labels none declared; tools/b1d_rsm_rows.py @ 52dfa9cfeab90deceb9327d565814b244daf5662; tools/b1d_rsm_other.py @ 7989db2b9e71d3050c091c6928225016eca96212; tools/b1d_rsm_walls.py @ c4559a0f63ff3fdd525944a39072df1fa686ff04; tools/b1d_rsm_walls_add.py @ 3aac98e374b88bf8aee453a0ce70cb48693b2cd7; tools/b1d_rsm_layers.py @ 84acbddce8d0730c4856e5007c93fd706dd4d878; tools/b1d_rsm_join.py @ 52dfa9cfeab90deceb9327d565814b244daf5662.

## Headline with F7: not available, partial: F7 left out

F7 does not enter: not all its rows are run for every column.

## Headline without F7: mean of F1, F2, F3, F4, F5, F6, F8 (7 of 8 families) (wall-bounded 1-D)

> Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
> 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
> confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
> 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.

| column | headline | rows passed in these families |
|---|---|---|
| SSG/LRR-omega (SSGLRR-RSM-w2012) | 5.8% | 15 of 112 |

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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers f1a4d8423bf7949581256818bbc5b96b72fc388bcd515602f8f1a89e0902d0bd; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Family scores [rows passed] (wall-bounded 1-D)

> Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
> 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
> confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
> 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.

| family | SSG/LRR-omega (SSGLRR-RSM-w2012) |
|---|---|
| F1 pressure-driven | 12.5% [6/35] |
| F2 shear-driven | 25.0% [8/22] |
| F3 rotation, curvature | 3.3% [1/27] |
| F4 transpiration | 0.0% [0/2] |
| F5 roughness | 0.0% [0/13] |
| F6 supersonic | 0.0% [0/7] |
| F7 free shear [calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known] | — [0/5] |
| F8 accelerating layer | 0.0% [0/6] |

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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers f1a4d8423bf7949581256818bbc5b96b72fc388bcd515602f8f1a89e0902d0bd; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Flow scores [rows passed] (wall-bounded 1-D)

> Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
> 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
> confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
> 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.

| family | flow | SSG/LRR-omega (SSGLRR-RSM-w2012) |
|---|---|---|
| F1 | channel | 0.0% [0/5] |
| F1 | pipe | 50.0% [6/12] |
| F1 | open_channel | 0.0% [0/6] |
| F1 | annulus_axial | 0.0% [0/12] |
| F2 | couette | 0.0% [0/6] |
| F2 | couette_poiseuille | 50.0% [8/16] |
| F3 | rotating_channel | 0.0% [0/12] |
| F3 | rotating_pipe | 0.0% [0/5] |
| F3 | curved_channel | 10.0% [1/10] |
| F4 | injection_suction | 0.0% [0/2] |
| F5 | rough_wall | 0.0% [0/7] |
| F5 | rough_wall_transitional | 0.0% [0/6] |
| F6 | compressible_channel | 0.0% [0/4] |
| F6 | compressible_pipe | 0.0% [0/3] |
| F7 | plane_jet | — [0 of 1 run] |
| F7 | round_jet | — [0 of 1 run] |
| F7 | plane_wake | — [0 of 1 run] |
| F7 | mixing_layer | — [0 of 2 run] |
| F8 | sink_flow | 0.0% [0/6] |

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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers f1a4d8423bf7949581256818bbc5b96b72fc388bcd515602f8f1a89e0902d0bd; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed at w/2 / w / 2w (wall-bounded 1-D)

> Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
> 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
> confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
> 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.

| family | SSG/LRR-omega (SSGLRR-RSM-w2012) |
|---|---|
| F1 | 4 / 6 / 10 of 35 (35 run) |
| F2 | 6 / 8 / 11 of 22 (22 run) |
| F3 | 1 / 1 / 2 of 27 (27 run) |
| F4 | 0 / 0 / 0 of 2 (2 run) |
| F5 | 0 / 0 / 0 of 13 (13 run) |
| F6 | 0 / 0 / 0 of 7 (7 run) |
| F7 | 0 / 0 / 0 of 5 (0 run) |
| F8 | 0 / 0 / 2 of 6 (6 run) |
| all | 11 / 15 / 25 of 117 (112 run) |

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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers f1a4d8423bf7949581256818bbc5b96b72fc388bcd515602f8f1a89e0902d0bd; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed, fitted rows counted apart (wall-bounded 1-D)

> Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
> 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
> confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
> 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.

| family | rows | SSG/LRR-omega (SSGLRR-RSM-w2012) |
|---|---|---|
| F1 | no label | 6 of 35 (35 run) |
| F2 | no label | 8 of 22 (22 run) |
| F3 | no label | 1 of 27 (27 run) |
| F4 | no label | 0 of 2 (2 run) |
| F5 | no label | 0 of 13 (13 run) |
| F6 | no label | 0 of 7 (7 run) |
| F7 | no label | 0 of 5 (0 run) |
| F8 | no label | 0 of 6 (6 run) |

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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers f1a4d8423bf7949581256818bbc5b96b72fc388bcd515602f8f1a89e0902d0bd; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Solver checks 1 and 2 of SPEC section 8 (wall-bounded 1-D)

> Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
> 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
> confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
> 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.

| flow | column | laminar exact solution | manufactured solution |
|---|---|---|---|
| channel | SSG/LRR-omega (SSGLRR-RSM-w2012) | pass (validation/turbmom_b1d_ssglrr_laminar.log) | pass (validation/turbmom_b1d_ssglrr_mms.log) |
| pipe | SSG/LRR-omega (SSGLRR-RSM-w2012) | pass (validation/turbmom_b1d_ssglrr_laminar.log) | pass (validation/turbmom_b1d_ssglrr_mms.log) |
| open_channel | SSG/LRR-omega (SSGLRR-RSM-w2012) | pass (validation/turbmom_b1d_ssglrr_laminar_other.log) | pass (validation/turbmom_b1d_ssglrr_mms.log) |
| annulus_axial | SSG/LRR-omega (SSGLRR-RSM-w2012) | pass (validation/turbmom_b1d_ssglrr_laminar_other.log) | pass (validation/turbmom_b1d_ssglrr_mms.log) |
| couette | SSG/LRR-omega (SSGLRR-RSM-w2012) | pass (validation/turbmom_b1d_ssglrr_laminar.log) | pass (validation/turbmom_b1d_ssglrr_mms.log) |
| couette_poiseuille | SSG/LRR-omega (SSGLRR-RSM-w2012) | pass (validation/turbmom_b1d_ssglrr_laminar_other.log) | pass (validation/turbmom_b1d_ssglrr_mms.log) |
| rotating_channel | SSG/LRR-omega (SSGLRR-RSM-w2012) | pass (validation/turbmom_b1d_ssglrr_laminar.log) | pass (validation/turbmom_b1d_ssglrr_mms.log) |
| rotating_pipe | SSG/LRR-omega (SSGLRR-RSM-w2012) | pass (validation/turbmom_b1d_ssglrr_laminar.log) | pass (validation/turbmom_b1d_ssglrr_mms.log) |
| curved_channel | SSG/LRR-omega (SSGLRR-RSM-w2012) | pass (validation/turbmom_b1d_ssglrr_laminar.log) | pass (validation/turbmom_b1d_ssglrr_mms.log) |
| injection_suction | SSG/LRR-omega (SSGLRR-RSM-w2012) | pass (validation/turbmom_b1d_ssglrr_laminar_other.log) | pass (validation/turbmom_b1d_ssglrr_mms.log) |
| rough_wall | SSG/LRR-omega (SSGLRR-RSM-w2012) | not done (no log) | not done (no log) |
| rough_wall_transitional | SSG/LRR-omega (SSGLRR-RSM-w2012) | not done (no log) | not done (no log) |
| compressible_channel | SSG/LRR-omega (SSGLRR-RSM-w2012) | pass (validation/turbmom_b1d_ssglrr_laminar_layers.log) | pass (validation/turbmom_b1d_ssglrr_layers_mms.log) |
| compressible_pipe | SSG/LRR-omega (SSGLRR-RSM-w2012) | pass (validation/turbmom_b1d_ssglrr_laminar_layers.log) | pass (validation/turbmom_b1d_ssglrr_layers_mms.log) |
| plane_jet | SSG/LRR-omega (SSGLRR-RSM-w2012) | not done (no log) | not done (no log) |
| round_jet | SSG/LRR-omega (SSGLRR-RSM-w2012) | not done (no log) | not done (no log) |
| plane_wake | SSG/LRR-omega (SSGLRR-RSM-w2012) | not done (no log) | not done (no log) |
| mixing_layer | SSG/LRR-omega (SSGLRR-RSM-w2012) | not done (no log) | not done (no log) |
| sink_flow | SSG/LRR-omega (SSGLRR-RSM-w2012) | pass (validation/turbmom_b1d_ssglrr_laminar_layers.log) | pass (validation/turbmom_b1d_ssglrr_layers_mms.log) |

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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers f1a4d8423bf7949581256818bbc5b96b72fc388bcd515602f8f1a89e0902d0bd; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Scored rows: SSG/LRR-omega (SSGLRR-RSM-w2012) (wall-bounded 1-D)

> Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
> 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
> confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
> 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| channel.Ub.Re186 | 15.711 | 0.85% | fail | 15.0343 | 15.0343 / 15.0343 | -4.31% | second route does not test the scored number | none given |
| channel.Ub.Re547 | 18.4008 | 0.95% | fail | 17.9941 | 17.9941 / 17.9941 | -2.21% | second route does not test the scored number | none given |
| channel.Ub.Re934 | 19.8271 | 0.94% | fail | 19.3778 | 19.3778 / 19.3778 | -2.27% | second route does not test the scored number | none given |
| channel.Ub.Re2004 | 21.7482 | 1.00% | fail | 21.2928 | 21.2928 / 21.2928 | -2.09% | second route does not test the scored number | none given |
| channel.Ub.Re4179 | 23.5234 | 0.79% | fail | 23.0951 | 23.0951 / 23.0951 | -1.82% | second route does not test the scored number | none given |
| pipe.Ub.Re496 | 17.1509 | 0.74% | fail | 16.6975 | 16.6975 / 16.6975 | -2.64% |  | none given |
| pipe.Ub.Re1132 | 19.4312 | 0.95% | fail | 18.8983 | 18.8983 / 18.8983 | -2.74% |  | none given |
| pipe.Ub.Re1972 | 20.9178 | 1.60% | fail | 20.3168 | 20.3168 / 20.3168 | -2.87% | near | none given |
| pipe.Ub.Re3027 | 21.9668 | 1.87% | fail | 21.3822 | 21.3822 / 21.3822 | -2.66% | near | none given |
| pipe.Ub.Re6008 | 23.7188 | 1.98% | fail | 23.0695 | 23.0695 / 23.0695 | -2.74% | near | none given |
| pipe.Ub.Re12055 | 25.3845 | 1.92% | fail | 24.7594 | 24.7594 / 24.7594 | -2.46% | near | none given |
| superpipe.lambda.4af | 0.019277 | 2.88% | pass | 0.0198283 | 0.0198283 / 0.0198283 | +2.86% |  | none given |
| superpipe.lambda.8f | 0.015255 | 3.11% | pass | 0.0156099 | 0.0156099 / 0.0156099 | +2.33% |  | none given |
| superpipe.lambda.11f | 0.013223 | 3.96% | pass | 0.0133592 | 0.0133592 / 0.0133592 | +1.03% |  | none given |
| superpipe.lambda.14f | 0.011283 | 3.88% | pass | 0.0113958 | 0.0113958 / 0.0113958 | +1.00% |  | none given |
| superpipe.lambda.18f | 0.0093998 | 5.49% | pass | 0.00942195 | 0.00942195 / 0.00942195 | +0.24% |  | none given |
| superpipe.lambda.21f | 0.0082588 | 5.50% | pass | 0.00832834 | 0.00832834 / 0.00832834 | +0.84% |  | none given |
| open_channel.Ub.Re181 | 15.774 | 0.52% | fail | 15.0762 | 15.0762 / 15.0762 | -4.42% |  | none given |
| open_channel.Ub.Re541 | 18.4988 | 1.17% | fail | 18.0315 | 18.0315 / 18.0315 | -2.53% |  | none given |
| open_channel.Ub.Re994 | 20.1114 | 0.95% | fail | 19.6024 | 19.6024 / 19.6024 | -2.53% |  | none given |
| open_channel.Ub.Re1996 | 21.8711 | 0.86% | fail | 21.3427 | 21.3427 / 21.3427 | -2.42% |  | none given |
| open_channel.Ub.Re3009 | 22.7986 | 0.30% | fail | 22.3464 | 22.3464 / 22.3464 | -1.98% |  | none given |
| open_channel.Ub.Re6010 | 24.6251 | 0.30% | fail | 24.0411 | 24.0411 / 24.0411 | -2.37% |  | none given |
| annulus_axial.Cf_i.alpha0.0244 | 0.0205 | 1.00% | fail | 0.019365 | 0.019365 / 0.019365 | -5.54% | no second route | none given |
| annulus_axial.Cf_i.alpha0.0476 | 0.0152 | 1.00% | fail | 0.0156987 | 0.0156987 / 0.0156987 | +3.28% | no second route | none given |
| annulus_axial.Cf_i.alpha0.111 | 0.0112 | 1.00% | fail | 0.0127057 | 0.0127057 / 0.0127057 | +13.44% | no second route | none given |
| annulus_axial.Cf_i.alpha0.2 | 0.00988 | 1.00% | fail | 0.0113041 | 0.0113041 / 0.0113012 | +14.41% | no second route | none given |
| annulus_axial.Cf_i.alpha0.5 | 0.00875 | 1.00% | fail | 0.0098582 | 0.0098582 / 0.0098582 | +12.67% | no second route | none given |
| annulus_axial.Cf_i.alpha0.99 | 0.0083 | 1.69% | fail | 0.00920016 | 0.00920016 / 0.00920016 | +10.85% | no second route | none given |
| annulus_axial.Cf_o.alpha0.0244 | 0.0069 | 1.00% | fail | 0.00823392 | 0.00823392 / 0.00823392 | +19.33% | no second route | none given |
| annulus_axial.Cf_o.alpha0.0476 | 0.00708 | 1.00% | fail | 0.00830667 | 0.00830667 / 0.00830667 | +17.33% | no second route | none given |
| annulus_axial.Cf_o.alpha0.111 | 0.00733 | 4.97% | fail | 0.00840312 | 0.00840312 / 0.00840312 | +14.64% | no second route | none given |
| annulus_axial.Cf_o.alpha0.2 | 0.00755 | 1.00% | fail | 0.00849851 | 0.00849851 / 0.00849691 | +12.56% | no second route | none given |
| annulus_axial.Cf_o.alpha0.5 | 0.00788 | 1.00% | fail | 0.00878568 | 0.00878568 / 0.00878568 | +11.49% | no second route | none given |
| annulus_axial.Cf_o.alpha0.99 | 0.00829 | 1.46% | fail | 0.00918507 | 0.00918507 / 0.00918507 | +10.80% | no second route | none given |
| couette.Cf.Re170 | 0.00645593 | 1.00% | fail | 0.00607818 | 0.00607818 / 0.00607818 | -5.85% | second route does not test the scored number | none given |
| couette.Cf.Re258 | 0.00579705 | 1.00% | fail | 0.00543502 | 0.00543502 / 0.00543502 | -6.24% | second route does not test the scored number | none given |
| couette.Cf.Re509 | 0.0050274 | 1.00% | fail | 0.00462436 | 0.00462436 / 0.00462436 | -8.02% | second route does not test the scored number | none given |
| couette.Cf.Re989 | 0.00430179 | 1.00% | fail | 0.00396728 | 0.00396728 / 0.00396728 | -7.78% | second route does not test the scored number | none given |
| couette.Cf.Re1033 | 0.004228 | 1.00% | fail | 0.00392753 | 0.00392753 / 0.00392753 | -7.11% | second route does not test the scored number | none given |
| couette.Cf.Re1975 | 0.00357246 | 1.00% | fail | 0.00342398 | 0.00342398 / 0.00342398 | -4.16% | second route does not test the scored number | none given |
| cp_kkh.Retau_fixed.CP1 | 148 | 0.50% | fail | 149.44 | 149.44 / 149.44 | +0.97% | near | none given |
| cp_kkh.Retau_fixed.CP2 | 152 | 0.91% | fail | 153.517 | 153.517 / 153.495 | +1.00% | near | none given |
| cp_kkh.Retau_fixed.CP3 | 154 | 0.50% | fail | 152.955 | 152.955 / 152.979 | -0.68% | near | none given |
| cp_kkh.Retau_moving.CP1 | 79 | 0.50% | fail | 76.0974 | 76.0974 / 76.0974 | -3.67% |  | none given |
| cp_kkh.Retau_moving.CP2 | 49 | 8.43% | pass | 48.6423 | 48.6423 / 48.6423 | -0.73% |  | none given |
| cp_kkh.Retau_moving.CP3 | 17.7 | 15.44% | fail | 23.3489 | 23.3489 / 23.3489 | +31.91% |  | none given |
| cp_corenflos.Retau_fixed.poiseuille_type | 143.55 | 3.92% | fail | 158.017 | 158.017 / 158.017 | +10.08% | no second route | none given |
| cp_corenflos.Retau_fixed.intermediate_type | 139.59 | 1.00% | fail | 151.498 | 151.498 / 151.498 | +8.53% | no second route | none given |
| cp_corenflos.Retau_moving.poiseuille_type | 82.17 | 5.63% | pass | 77.7418 | 77.7418 / 77.7163 | -5.39% | no second route | none given |
| cp_cpqs.Retau_fpg.C3000a | 281.38 | 0.50% | pass | 280.695 | 280.695 / 280.697 | -0.24% |  | none given |
| cp_cpqs.Retau_fpg.C6000a | 525.698 | 0.50% | unconverged | — | 524.905 / — | — | main start 2: the iteration did not converge on 25600 intervals; tried: 100 intervals: iteration did not converge, 200 intervals: iteration did not converge, 400 intervals: iteration did not converge, 800 intervals: iteration did not converge, 1600 intervals: iteration did not converge, 3200 intervals: iteration did not converge, 6400 intervals: iteration did not converge, 12800 intervals: iteration did not converge, 25600 intervals: iteration did not converge | none given |
| cp_cpqs.Retau_fpg.C6000b | 532.099 | 0.50% | pass | 531.43 | 531.43 / 531.43 | -0.13% |  | none given |
| cp_cpqs.Retau_fpg.C12000a | 979.326 | 0.50% | pass | 977.119 | 977.119 / 977.22 | -0.23% |  | none given |
| cp_cpqs.Retau_fpg.C12000b | 997.605 | 0.50% | pass | 996.588 | 996.588 / 996.679 | -0.10% |  | none given |
| cp_cheng.Retau_top.Re4000 | 304 | 0.81% | pass | 302.409 | 302.409 / 302.409 | -0.52% | no second route | none given |
| cp_cheng.Retau_top.Re6000 | 433 | 0.50% | pass | 433.688 | 433.688 / 433.688 | +0.16% | no second route | none given |
| rotating_channel.Retau_unstable.Reb31600.Ro0.45 | 1445 | 0.50% | fail | 1315.35 | 1315.35 / 1315.09 | -8.97% |  | none given |
| rotating_channel.Retau_unstable.Reb31600.Ro0.9 | 988 | 0.50% | fail | 615.948 | 615.948 / 615.948 | -37.66% |  | none given |
| rotating_channel.Retau_unstable.Reb31600.Ro1.2 | 670 | 0.50% | fail | 418.403 | 418.403 / 418.403 | -37.55% |  | none given |
| rotating_channel.Retau_unstable.Reb30000.Ro1.5 | 462 | 0.50% | fail | 336.768 | 336.768 / 336.768 | -27.11% |  | none given |
| rotating_channel.Retau_unstable.Reb30000.Ro2.1 | 318 | 0.50% | unconverged | — | — / — | — | main start 1: the iteration did not converge on 25600 intervals; tried: 100 intervals: iteration did not converge, 200 intervals: iteration did not converge, 400 intervals: iteration did not converge, 800 intervals: iteration did not converge, 1600 intervals: iteration did not converge, 3200 intervals: iteration did not converge, 6400 intervals: iteration did not converge, 12800 intervals: iteration did not converge, 25600 intervals: iteration did not converge; main start 2: the iteration did not converge on 25600 intervals; tried: 100 intervals: iteration did not converge, 200 intervals: iteration did not converge, 800 intervals: iteration did not converge, 1600 intervals: iteration did not converge, 3200 intervals: iteration did not converge, 6400 intervals: iteration did not converge, 12800 intervals: iteration did not converge, 25600 intervals: iteration did not converge | none given |
| rotating_channel.Retau_unstable.Reb30000.Ro2.7 | 302 | 0.50% | unconverged | — | — / — | — | main start 1: the iteration did not converge on 25600 intervals; tried: 100 intervals: iteration did not converge, 200 intervals: iteration did not converge, 400 intervals: iteration did not converge, 800 intervals: iteration did not converge, 1600 intervals: iteration did not converge, 3200 intervals: iteration did not converge, 6400 intervals: iteration did not converge, 12800 intervals: iteration did not converge, 25600 intervals: iteration did not converge; main start 2: the iteration did not converge on 25600 intervals; tried: 100 intervals: iteration did not converge, 200 intervals: iteration did not converge, 400 intervals: iteration did not converge, 800 intervals: iteration did not converge, 1600 intervals: iteration did not converge, 3200 intervals: iteration did not converge, 6400 intervals: iteration did not converge, 12800 intervals: iteration did not converge, 25600 intervals: iteration did not converge | none given |
| rotating_channel.Retau_stable.Reb31600.Ro0.45 | 925 | 0.50% | fail | 867.361 | 867.361 / 867.199 | -6.23% |  | none given |
| rotating_channel.Retau_stable.Reb31600.Ro0.9 | 613 | 0.50% | fail | 430.759 | 430.759 / 430.759 | -29.73% |  | none given |
| rotating_channel.Retau_stable.Reb31600.Ro1.2 | 428 | 0.50% | fail | 353.542 | 353.542 / 353.542 | -17.40% |  | none given |
| rotating_channel.Retau_stable.Reb30000.Ro1.5 | 363 | 0.50% | fail | 315.937 | 315.937 / 315.937 | -12.96% |  | none given |
| rotating_channel.Retau_stable.Reb30000.Ro2.1 | 319 | 0.50% | unconverged | — | — / — | — | main start 1: the iteration did not converge on 25600 intervals; tried: 100 intervals: iteration did not converge, 200 intervals: iteration did not converge, 400 intervals: iteration did not converge, 800 intervals: iteration did not converge, 1600 intervals: iteration did not converge, 3200 intervals: iteration did not converge, 6400 intervals: iteration did not converge, 12800 intervals: iteration did not converge, 25600 intervals: iteration did not converge; main start 2: the iteration did not converge on 25600 intervals; tried: 100 intervals: iteration did not converge, 200 intervals: iteration did not converge, 800 intervals: iteration did not converge, 1600 intervals: iteration did not converge, 3200 intervals: iteration did not converge, 6400 intervals: iteration did not converge, 12800 intervals: iteration did not converge, 25600 intervals: iteration did not converge | none given |
| rotating_channel.Retau_stable.Reb30000.Ro2.7 | 300 | 0.50% | unconverged | — | — / — | — | main start 1: the iteration did not converge on 25600 intervals; tried: 100 intervals: iteration did not converge, 200 intervals: iteration did not converge, 400 intervals: iteration did not converge, 800 intervals: iteration did not converge, 1600 intervals: iteration did not converge, 3200 intervals: iteration did not converge, 6400 intervals: iteration did not converge, 12800 intervals: iteration did not converge, 25600 intervals: iteration did not converge; main start 2: the iteration did not converge on 25600 intervals; tried: 100 intervals: iteration did not converge, 200 intervals: iteration did not converge, 400 intervals: iteration did not converge, 800 intervals: iteration did not converge, 1600 intervals: iteration did not converge, 3200 intervals: iteration did not converge, 6400 intervals: iteration did not converge, 12800 intervals: iteration did not converge, 25600 intervals: iteration did not converge | none given |
| rotating_pipe.lambda.Re0_3020.16.N0.25.case31 | 0.0143904 | 1.00% | fail | 0.0160725 | 0.0160725 / 0.0160725 | +11.69% |  | none given |
| rotating_pipe.lambda.Re0_3020.16.N0.5.case32 | 0.0121004 | 1.00% | fail | 0.0129928 | 0.0129928 / 0.0129928 | +7.37% |  | none given |
| rotating_pipe.lambda.Re0_3020.16.N1.case33 | 0.0093645 | 1.08% | fail | 0.00569078 | 0.00569078 / 0.00569078 | -39.23% |  | none given |
| rotating_pipe.lambda.Re0_3020.16.N2.case34 | 0.0064135 | 1.00% | unconverged | — | — / — | — | main start 1: the iteration did not converge on 25600 intervals; tried: 100 intervals: iteration did not converge, 200 intervals: iteration did not converge, 400 intervals: iteration did not converge, 800 intervals: iteration did not converge, 1600 intervals: iteration did not converge, 3200 intervals: iteration did not converge, 6400 intervals: iteration did not converge, 12800 intervals: iteration did not converge, 25600 intervals: iteration did not converge; main start 2: the iteration did not converge on 25600 intervals; tried: 100 intervals: iteration did not converge, 200 intervals: iteration did not converge, 400 intervals: iteration did not converge, 800 intervals: iteration did not converge, 1600 intervals: iteration did not converge, 3200 intervals: iteration did not converge, 6400 intervals: iteration did not converge, 12800 intervals: iteration did not converge, 25600 intervals: iteration did not converge | none given |
| rotating_pipe.lambda.Re0_3020.16.N4.case35 | 0.0052243 | 1.46% | unconverged | — | — / — | — | main start 1: the iteration did not converge on 25600 intervals; tried: 100 intervals: iteration did not converge, 200 intervals: iteration did not converge, 400 intervals: iteration did not converge, 800 intervals: iteration did not converge, 1600 intervals: iteration did not converge, 3200 intervals: iteration did not converge, 6400 intervals: iteration did not converge, 12800 intervals: iteration did not converge, 25600 intervals: iteration did not converge; main start 2: the iteration did not converge on 25600 intervals; tried: 100 intervals: iteration did not converge, 200 intervals: iteration did not converge, 400 intervals: iteration did not converge, 800 intervals: iteration did not converge, 1600 intervals: iteration did not converge, 3200 intervals: iteration did not converge, 6400 intervals: iteration did not converge, 12800 intervals: iteration did not converge, 25600 intervals: iteration did not converge | none given |
| curved_channel.Cf_convex.R10.Re87000 | 0.00309051 | 1.00% | fail | 0.00326515 | 0.00326515 / 0.00326515 | +5.65% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R20.Re87000 | 0.00327786 | 1.00% | fail | 0.00368494 | 0.00368494 / 0.00368494 | +12.42% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R3.Re87000 | 0.00246334 | 1.00% | fail | 0.00250212 | 0.00250212 / 0.00250212 | +1.57% | near; no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R40.5.Re87000 | 0.00347546 | 1.00% | fail | 0.0040066 | 0.0040066 / 0.0040066 | +15.28% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R6.Re87000 | 0.00291791 | 1.00% | pass | 0.00292963 | 0.00292963 / 0.00292963 | +0.40% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R10.Re87000 | 0.00540663 | 1.00% | fail | 0.00512111 | 0.00512111 / 0.00512111 | -5.28% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R20.Re87000 | 0.00523161 | 1.00% | fail | 0.0049601 | 0.0049601 / 0.0049601 | -5.19% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R3.Re87000 | 0.00532484 | 1.00% | fail | 0.00468301 | 0.00468301 / 0.00468301 | -12.05% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R40.5.Re87000 | 0.00499308 | 1.00% | fail | 0.00474085 | 0.00474085 / 0.00474085 | -5.05% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R6.Re87000 | 0.00542209 | 1.00% | fail | 0.0050966 | 0.0050966 / 0.0050966 | -6.00% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| injection.Cf_blown | 0.00629196 | 1.00% | fail | 0.00604227 | 0.00604227 / 0.00604227 | -3.97% |  | none given |
| injection.Cf_suction | 0.012693 | 1.00% | fail | 0.0147864 | 0.0147864 / 0.0147864 | +16.49% |  | none given |
| rough_pipe.lambda.rk15.logRe6.006 | 0.060256 | 2.00% | cannot run | — | — / — | — | main start 1: no defined form; main start 2: no defined form | none given |
| rough_pipe.lambda.rk30.6.logRe6.000 | 0.0456037 | 2.00% | cannot run | — | — / — | — | main start 1: no defined form; main start 2: no defined form | none given |
| rough_pipe.lambda.rk60.logRe5.962 | 0.0358922 | 2.00% | cannot run | — | — / — | — | main start 1: no defined form; main start 2: no defined form | none given |
| rough_pipe.lambda.rk126.logRe5.970 | 0.028119 | 2.00% | cannot run | — | — / — | — | main start 1: no defined form; main start 2: no defined form | none given |
| rough_pipe.lambda.rk252.logRe5.991 | 0.0235288 | 2.00% | cannot run | — | — / — | — | main start 1: no defined form; main start 2: no defined form | none given |
| rough_channel.dU.Retau750.kplus75 | 7.98606 | 0.799 U+ | cannot run | — | — / — | — | second route does not test the scored number; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| rough_channel.dU.Retau1000.kplus100 | 8.89536 | 0.890 U+ | cannot run | — | — / — | — | second route does not test the scored number; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| compressible_channel.Cf.CH15A | 0.00778651 | 1.00% | fail | 0.00963807 | 0.00963807 / 0.00963807 | +23.78% |  | none given |
| compressible_channel.Cf.CH15B | 0.00640477 | 1.00% | fail | 0.00731156 | 0.00731156 / 0.00731156 | +14.16% |  | none given |
| compressible_channel.Cf.CH15C | 0.00534995 | 1.00% | fail | 0.00598381 | 0.00598381 / 0.00598381 | +11.85% |  | none given |
| compressible_channel.Cf.CH3 | 0.00700144 | 2.34% | fail | 0.0100116 | 0.0100116 / 0.0100116 | +42.99% |  | none given |
| compressible_pipe.Cf.P15A | 0.00873289 | 1.00% | fail | 0.0112662 | 0.0112662 / 0.0112662 | +29.01% |  | none given |
| compressible_pipe.Cf.P15B | 0.00737838 | 1.00% | fail | 0.00834286 | 0.00834286 / 0.00834286 | +13.07% |  | none given |
| compressible_pipe.Cf.P15C | 0.00621274 | 1.00% | fail | 0.00674203 | 0.00674203 / 0.00674203 | +8.52% |  | none given |
| sink_flow.Re_theta.K1.5e-06 | 690 | 3.00% | fail | 752.847 | 752.847 / 752.847 | +9.11% | no second route | none given |
| sink_flow.Re_theta.K2.5e-06 | 415 | 17.87% | fail | 494.107 | 494.107 / 494.107 | +19.06% | near; no second route | none given |
| sink_flow.Re_theta.K2.75e-06 | 385 | 3.00% | fail | 456.939 | 456.939 / 456.904 | +18.69% | no second route | none given |
| sink_flow.H.K1.5e-06 | 1.419 | 1.00% | fail | 1.39484 | 1.39484 / 1.39484 | -1.70% | near; no second route | none given |
| sink_flow.H.K2.5e-06 | 1.53 | 1.32% | fail | 1.45722 | 1.45722 / 1.45722 | -4.76% | no second route | none given |
| sink_flow.H.K2.75e-06 | 1.54 | 1.00% | fail | 1.47059 | 1.47059 / 1.47067 | -4.51% | no second route | none given |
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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers f1a4d8423bf7949581256818bbc5b96b72fc388bcd515602f8f1a89e0902d0bd; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Reported rows, never counted: SSG/LRR-omega (SSGLRR-RSM-w2012) (wall-bounded 1-D)

> Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
> 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
> confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
> 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| cp_corenflos.Retau_fixed.couette_type.typcou4 | 114.84 | 1.00% | reported | 135.4 | 135.4 / 135.4 | +17.90% | no second route | none given |
| cp_corenflos.Retau_moving.couette_type.typcou4 | 114.84 | 1.00% | reported | 144.124 | 144.124 / 144.124 | +25.50% | no second route | none given |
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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers f1a4d8423bf7949581256818bbc5b96b72fc388bcd515602f8f1a89e0902d0bd; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d
