# B1D v1: reference models on F1, F2, F6 (SU2, scored G2/G3 2-D; 3-D G1 check)

Reference models only: S-A (WITHFT2), k-omega 2006 (KLIM), SST-Vm (V1994m, VORTICITY). No rule of ours is run. Not blind; every w is a chosen floor (92 of 108 primaries not read). Pass = inside w, marginal (inside 2w) counts as fail; unconverged, 3-D mismatch and cannot-run rows count as fail and are listed below.

## Pass counts

| flow | rows | S-A | k-omega 2006 | SST-Vm |
|---|---|---|---|---|
| F1.channel | 5 | 1/5 | 0/5 | 0/5 |
| F1.pipe | 12 | 5/12 | 0/12 | 3/12 |
| F1.open_channel | 6 | 0/6 | 0/6 | 0/6 |
| F1.annulus_axial | 12 | 5/12 | 0/12 | 0/12 |
| F2.couette | 6 | 0/6 | 0/6 | 0/6 |
| F2.couette_poiseuille | 18 | 0/18 | 0/18 | 0/18 |
| F6.compressible_channel | 4 | 0/4 | 0/4 | 0/4 |
| F6.compressible_pipe | 3 | 0/3 | 0/3 | 0/3 |
| **F1 (mean of flows)** | 35 | 0.258 (11/35) | 0.000 (0/35) | 0.062 (3/35) |
| **F2 (mean of flows)** | 24 | 0.000 (0/24) | 0.000 (0/24) | 0.000 (0/24) |
| **F6 (mean of flows)** | 7 | 0.000 (0/7) | 0.000 (0/7) | 0.000 (0/7) |
| **all rows** | 66 | 11/66 | 0/66 | 3/66 |

Row outcomes: S-A pass 11, marginal 9, fail 39, 3-D mismatch 7; k-omega 2006 fail 8, unconverged 58; SST-Vm pass 3, marginal 5, unconverged 58

Sensitivity (rows passing at w/2, w, 2w): S-A 6/11/20; k-omega 2006 0/0/0; SST-Vm 1/3/8

Information only, not scored: unconverged rows whose finest-grid value is inside w: S-A 0; k-omega 2006 13; SST-Vm 5

By calibration label (passed/rows): S-A: source not read 11/66; k-omega 2006: not named in source read (source cited) 0/66; SST-Vm: source not read 3/66

## Rows

| row | centre | w | S-A value (err %) status | k-omega 2006 value (err %) status | SST-Vm value (err %) status |
|---|---|---|---|---|---|
| channel.Ub.Re186 | 15.711 | 0.50% | 15.946 (+1.49) fail [G3] | 15.339 (-2.37) unconverged [None] | 15.354 (-2.27) unconverged [None] |
| channel.Ub.Re547 | 18.401 | 0.50% | 18.4 (-0.00) pass [G3] | 18.449 (+0.26) unconverged [None] | 18.182 (-1.19) unconverged [None] |
| channel.Ub.Re934 | 19.827 | 0.50% | 19.675 (-0.77) marginal [G3] | 19.902 (+0.38) unconverged [None] | 19.549 (-1.40) unconverged [None] |
| channel.Ub.Re2004 | 21.748 | 0.50% | 21.522 (-1.04) fail [G3] | 21.912 (+0.75) unconverged [None] | 21.475 (-1.26) unconverged [None] |
| channel.Ub.Re4179 | 23.523 | 0.50% | 23.308 (-0.92) marginal [G3] | 23.807 (+1.20) unconverged [None] | 23.306 (-0.93) unconverged [None] |
| pipe.Ub.Re496 | 17.151 | 0.50% | 17.03 (-0.70) marginal [G3] | 17.034 (-0.68) unconverged [None] | 16.852 (-1.74) unconverged [None] |
| pipe.Ub.Re1132 | 19.431 | 0.50% | 19.056 (-1.93) fail [G3] | 19.334 (-0.50) unconverged [None] | 19.048 (-1.97) unconverged [None] |
| pipe.Ub.Re1972 | 20.918 | 0.50% | 20.419 (-2.39) fail [G3] | 20.818 (-0.48) unconverged [None] | 20.478 (-2.10) unconverged [None] |
| pipe.Ub.Re3027 | 21.967 | 0.50% | 21.461 (-2.30) fail [G3] | 21.935 (-0.14) unconverged [None] | 21.557 (-1.87) unconverged [None] |
| pipe.Ub.Re6008 | 23.719 | 0.50% | 23.136 (-2.46) fail [G3] | 23.703 (-0.07) unconverged [None] | 23.271 (-1.89) unconverged [None] |
| pipe.Ub.Re12055 | 25.385 | 0.50% | 24.826 (-2.20) fail [G3] | 25.465 (+0.32) unconverged [None] | 24.986 (-1.57) unconverged [None] |
| superpipe.lambda.4af | 0.019277 | 2.00% | 0.019665 (+2.01) marginal [G2] | 0.018902 (-1.95) unconverged [None] | 0.019536 (+1.34) unconverged [None] |
| superpipe.lambda.8f | 0.015255 | 2.00% | 0.015556 (+1.97) pass [G2] | 0.01481 (-2.91) unconverged [None] | 0.015355 (+0.66) unconverged [None] |
| superpipe.lambda.11f | 0.013223 | 2.00% | 0.013312 (+0.68) pass [G2] | 0.012638 (-4.42) unconverged [None] | 0.01313 (-0.71) unconverged [None] |
| superpipe.lambda.14f | 0.011283 | 2.00% | 0.011341 (+0.51) pass [G2] | 0.010749 (-4.74) fail [G3] | 0.01118 (-0.92) pass [G3] |
| superpipe.lambda.18f | 0.0093998 | 2.00% | 0.0093543 (-0.48) pass [G2] | 0.0088562 (-5.78) fail [G3] | 0.0092263 (-1.85) pass [G3] |
| superpipe.lambda.21f | 0.0082588 | 2.00% | 0.008252 (-0.08) pass [G2] | 0.0078056 (-5.49) fail [G3] | 0.008149 (-1.33) pass [G3] |
| open_channel.Ub.Re181 | 15.774 | 0.50% | 15.864 (+0.57) marginal [G3] | 15.334 (-2.79) unconverged [None] | 15.347 (-2.71) unconverged [None] |
| open_channel.Ub.Re541 | 18.499 | 0.50% | 18.389 (-0.60) marginal [G3] | 18.428 (-0.38) unconverged [None] | 18.195 (-1.64) unconverged [None] |
| open_channel.Ub.Re994 | 20.252 | 0.50% | 19.875 (-1.86) fail [G3] | 20.087 (-0.81) unconverged [None] | 19.77 (-2.38) unconverged [None] |
| open_channel.Ub.Re1996 | 21.871 | 0.50% | 21.547 (-1.48) fail [G3] | 21.897 (+0.12) unconverged [None] | 21.508 (-1.66) unconverged [None] |
| open_channel.Ub.Re3009 | 22.799 | 0.50% | 22.538 (-1.15) fail [G3] | 22.945 (+0.64) unconverged [None] | 22.52 (-1.22) unconverged [None] |
| open_channel.Ub.Re6010 | 24.625 | 0.50% | 24.232 (-1.60) fail [G3] | 24.723 (+0.40) unconverged [None] | 24.245 (-1.54) unconverged [None] |
| annulus_axial.Cf_i.alpha0.0244 | 0.0205 | 1.00% | 0.01746 (-14.83) fail [G3] | 0.019683 (-3.99) unconverged [None] | 0.019254 (-6.08) unconverged [None] |
| annulus_axial.Cf_i.alpha0.0476 | 0.0152 | 1.00% | 0.014073 (-7.41) fail [G3] | 0.015782 (+3.83) unconverged [None] | 0.015387 (+1.23) unconverged [None] |
| annulus_axial.Cf_i.alpha0.111 | 0.0112 | 1.00% | 0.011415 (+1.92) marginal [G3] | 0.012604 (+12.54) unconverged [None] | 0.012306 (+9.87) unconverged [None] |
| annulus_axial.Cf_i.alpha0.2 | 0.00988 | 1.00% | 0.010132 (+2.55) fail [G3] | 0.011116 (+12.51) unconverged [None] | 0.010912 (+10.44) unconverged [None] |
| annulus_axial.Cf_i.alpha0.5 | 0.00875 | 1.00% | 0.0088249 (+0.86) pass [G3] | 0.0095942 (+9.65) unconverged [None] | 0.0094933 (+8.50) unconverged [None] |
| annulus_axial.Cf_i.alpha0.99 | 0.0083 | 1.00% | 0.0082282 (-0.86) pass [G3] | 0.0088934 (+7.15) unconverged [None] | 0.0088602 (+6.75) unconverged [None] |
| annulus_axial.Cf_o.alpha0.0244 | 0.0069 | 1.00% | 0.0074819 (+8.43) fail [G3] | 0.0079042 (+14.55) unconverged [None] | 0.0080085 (+16.07) unconverged [None] |
| annulus_axial.Cf_o.alpha0.0476 | 0.00708 | 1.00% | 0.0075181 (+6.19) fail [G3] | 0.0079759 (+12.65) unconverged [None] | 0.0080647 (+13.91) unconverged [None] |
| annulus_axial.Cf_o.alpha0.111 | 0.00733 | 1.00% | 0.0075691 (+3.26) fail [G3] | 0.0080784 (+10.21) unconverged [None] | 0.0081434 (+11.10) unconverged [None] |
| annulus_axial.Cf_o.alpha0.2 | 0.00755 | 1.00% | 0.0076209 (+0.94) pass [G3] | 0.0081791 (+8.33) unconverged [None] | 0.008222 (+8.90) unconverged [None] |
| annulus_axial.Cf_o.alpha0.5 | 0.00788 | 1.00% | 0.0078537 (-0.33) pass [G3] | 0.008477 (+7.58) unconverged [None] | 0.0084771 (+7.58) unconverged [None] |
| annulus_axial.Cf_o.alpha0.99 | 0.00829 | 1.00% | 0.008214 (-0.92) pass [G3] | 0.0088772 (+7.08) unconverged [None] | 0.0088455 (+6.70) unconverged [None] |
| couette.Cf.Re170 | 0.0064559 | 1.00% | 0.0054883 (-14.99) fail [G3] | 0.0058395 (-9.55) unconverged [None] | 0.0060188 (-6.77) unconverged [None] |
| couette.Cf.Re258 | 0.005797 | 1.00% | 0.0049894 (-13.93) fail [G3] | 0.0052058 (-10.20) unconverged [None] | 0.0053759 (-7.26) unconverged [None] |
| couette.Cf.Re509 | 0.0050274 | 1.00% | 0.0042891 (-14.68) fail [G3] | 0.0044032 (-12.42) unconverged [None] | 0.0045502 (-9.49) unconverged [None] |
| couette.Cf.Re989 | 0.0043018 | 1.00% | 0.0037123 (-13.70) fail [G3] | 0.0037764 (-12.21) unconverged [None] | 0.0039072 (-9.17) unconverged [None] |
| couette.Cf.Re1033 | 0.004228 | 1.00% | 0.0036761 (-13.05) fail [G3] | 0.0037377 (-11.60) unconverged [None] | 0.0038676 (-8.52) unconverged [None] |
| couette.Cf.Re1975 | 0.0035725 | 1.00% | 0.0032153 (-10.00) fail [G3] | 0.0032499 (-9.03) unconverged [None] | 0.0033656 (-5.79) unconverged [None] |
| cp_kkh.Retau_fixed.CP1 | 148 | 0.50% | 146.79 (-0.82) marginal [G2] | 147.39 (-0.41) unconverged [None] | 147.2 (-0.54) unconverged [None] |
| cp_kkh.Retau_fixed.CP2 | 152 | 0.50% | 150.13 (-1.23) fail [G3] | 151.69 (-0.21) unconverged [None] | 151.8 (-0.13) unconverged [None] |
| cp_kkh.Retau_fixed.CP3 | 154 | 0.50% | 148.75 (-3.41) fail [G3] | 151.43 (-1.67) unconverged [None] | 151.93 (-1.34) unconverged [None] |
| cp_kkh.Retau_moving.CP1 | 79 | 0.50% | 81.09 (+2.65) fail [G2] | 79.988 (+1.25) unconverged [None] | 80.343 (+1.70) unconverged [None] |
| cp_kkh.Retau_moving.CP2 | 49 | 0.50% | 58.449 (+19.28) fail [G3] | 54.021 (+10.25) unconverged [None] | 53.706 (+9.60) unconverged [None] |
| cp_kkh.Retau_moving.CP3 | 17.7 | 0.50% | 42.998 (+142.92) fail [G3] | 31.787 (+79.59) unconverged [None] | 29.276 (+65.40) unconverged [None] |
| cp_corenflos.Retau_fixed.poiseuille_type | 143.55 | 1.00% | 148.28 (+3.30) fail [G3] | 154.2 (+7.42) unconverged [None] | 154.7 (+7.77) unconverged [None] |
| cp_corenflos.Retau_fixed.intermediate_type | 139.59 | 1.00% | 142.07 (+1.78) marginal [G2] | 147.91 (+5.96) unconverged [None] | 148.39 (+6.31) unconverged [None] |
| cp_corenflos.Retau_fixed.couette_type.typcou4 | 114.84 | 1.00% | 127.81 (+11.30) fail [G2] | 132.91 (+15.74) unconverged [None] | 135.19 (+17.72) unconverged [None] |
| cp_corenflos.Retau_moving.poiseuille_type | 82.17 | 1.00% | 76.814 (-6.52) fail [G3] | 80.337 (-2.23) unconverged [None] | 81.493 (-0.82) unconverged [None] |
| cp_corenflos.Retau_moving.couette_type.typcou4 | 114.84 | 1.00% | 136.69 (+19.02) fail [G2] | 140.81 (+22.61) unconverged [None] | 142.62 (+24.19) unconverged [None] |
| cp_cpqs.Retau_fpg.C3000a | 281.38 | 0.50% | 274.61 (-2.41) fail [G2] | 278.05 (-1.19) fail [G3] | 279.47 (-0.68) marginal [G3] |
| cp_cpqs.Retau_fpg.C6000a | 525.7 | 0.50% | 515.29 (-1.98) fail [G2] | 519.33 (-1.21) fail [G2] | 522.77 (-0.56) marginal [G3] |
| cp_cpqs.Retau_fpg.C6000b | 532.1 | 0.50% | 521.92 (-1.91) fail [G2] | 525.54 (-1.23) fail [G2] | 528.8 (-0.62) marginal [G3] |
| cp_cpqs.Retau_fpg.C12000a | 979.33 | 0.50% | 961.2 (-1.85) fail [G2] | 967.65 (-1.19) fail [G2] | 972.57 (-0.69) marginal [G2] |
| cp_cpqs.Retau_fpg.C12000b | 997.61 | 0.50% | 980.97 (-1.67) fail [G2] | 986.06 (-1.16) fail [G2] | 990.53 (-0.71) marginal [G2] |
| cp_cheng.Retau_top.Re4000 | 304 | 0.50% | 285.04 (-6.24) fail [G3] | 293.97 (-3.30) unconverged [None] | 298.03 (-1.96) unconverged [None] |
| cp_cheng.Retau_top.Re6000 | 433 | 0.50% | 411.06 (-5.07) fail [G3] | 421.27 (-2.71) unconverged [None] | 427.51 (-1.27) unconverged [None] |
| compressible_channel.Cf.CH15A | 0.0060798 | 1.00% | 0.0080281 (+32.05) 3-D mismatch [G3] | 0.0094494 (+55.42) unconverged [None] | 0.0094501 (+55.43) unconverged [None] |
| compressible_channel.Cf.CH15B | 0.0049863 | 1.00% | 0.0064646 (+29.65) 3-D mismatch [G3] | 0.0071095 (+42.58) unconverged [None] | 0.0072354 (+45.10) unconverged [None] |
| compressible_channel.Cf.CH15C | 0.004178 | 1.00% | 0.0054513 (+30.48) 3-D mismatch [G3] | 0.0057855 (+38.47) unconverged [None] | 0.0059589 (+42.62) unconverged [None] |
| compressible_channel.Cf.CH3 | 0.0098209 | 1.00% | 0.007536 (-23.27) 3-D mismatch [G2] | 0.010071 (+2.55) unconverged [None] | 0.010011 (+1.93) unconverged [None] |
| compressible_pipe.Cf.P15A | 0.0087329 | 1.00% | 0.0094669 (+8.41) 3-D mismatch [G3] | 0.011078 (+26.85) unconverged [None] | 0.010324 (+18.22) unconverged [None] |
| compressible_pipe.Cf.P15B | 0.0073784 | 1.00% | 0.0073979 (+0.26) 3-D mismatch [G3] | 0.0081808 (+10.88) unconverged [None] | 0.010931 (+48.15) unconverged [None] |
| compressible_pipe.Cf.P15C | 0.0062127 | 1.00% | 0.0061559 (-0.91) 3-D mismatch [G3] | 0.0065763 (+5.85) unconverged [None] | 0.013384 (+115.42) unconverged [None] |

## unconverged (116)

- channel.Ub.Re186 / k-omega 2006: 
- channel.Ub.Re547 / k-omega 2006: 
- channel.Ub.Re934 / k-omega 2006: 
- channel.Ub.Re2004 / k-omega 2006: 
- channel.Ub.Re4179 / k-omega 2006: 
- pipe.Ub.Re496 / k-omega 2006: 
- pipe.Ub.Re1132 / k-omega 2006: 
- pipe.Ub.Re1972 / k-omega 2006: 
- pipe.Ub.Re3027 / k-omega 2006: 
- pipe.Ub.Re6008 / k-omega 2006: 
- pipe.Ub.Re12055 / k-omega 2006: 
- superpipe.lambda.4af / k-omega 2006: 
- superpipe.lambda.8f / k-omega 2006: 
- superpipe.lambda.11f / k-omega 2006: 
- open_channel.Ub.Re181 / k-omega 2006: 
- open_channel.Ub.Re541 / k-omega 2006: 
- open_channel.Ub.Re994 / k-omega 2006: 
- open_channel.Ub.Re1996 / k-omega 2006: 
- open_channel.Ub.Re3009 / k-omega 2006: 
- open_channel.Ub.Re6010 / k-omega 2006: 
- annulus_axial.Cf_i.alpha0.0244 / k-omega 2006: 
- annulus_axial.Cf_i.alpha0.0476 / k-omega 2006: 
- annulus_axial.Cf_i.alpha0.111 / k-omega 2006: 
- annulus_axial.Cf_i.alpha0.2 / k-omega 2006: 
- annulus_axial.Cf_i.alpha0.5 / k-omega 2006: 
- annulus_axial.Cf_i.alpha0.99 / k-omega 2006: 
- annulus_axial.Cf_o.alpha0.0244 / k-omega 2006: 
- annulus_axial.Cf_o.alpha0.0476 / k-omega 2006: 
- annulus_axial.Cf_o.alpha0.111 / k-omega 2006: 
- annulus_axial.Cf_o.alpha0.2 / k-omega 2006: 
- annulus_axial.Cf_o.alpha0.5 / k-omega 2006: 
- annulus_axial.Cf_o.alpha0.99 / k-omega 2006: 
- couette.Cf.Re170 / k-omega 2006: 
- couette.Cf.Re258 / k-omega 2006: 
- couette.Cf.Re509 / k-omega 2006: 
- couette.Cf.Re989 / k-omega 2006: 
- couette.Cf.Re1033 / k-omega 2006: 
- couette.Cf.Re1975 / k-omega 2006: 
- cp_kkh.Retau_fixed.CP1 / k-omega 2006: 
- cp_kkh.Retau_fixed.CP2 / k-omega 2006: 
- cp_kkh.Retau_fixed.CP3 / k-omega 2006: 
- cp_kkh.Retau_moving.CP1 / k-omega 2006: 
- cp_kkh.Retau_moving.CP2 / k-omega 2006: 
- cp_kkh.Retau_moving.CP3 / k-omega 2006: 
- cp_corenflos.Retau_fixed.poiseuille_type / k-omega 2006: 
- cp_corenflos.Retau_fixed.intermediate_type / k-omega 2006: 
- cp_corenflos.Retau_fixed.couette_type.typcou4 / k-omega 2006: 
- cp_corenflos.Retau_moving.poiseuille_type / k-omega 2006: 
- cp_corenflos.Retau_moving.couette_type.typcou4 / k-omega 2006: 
- cp_cheng.Retau_top.Re4000 / k-omega 2006: 
- cp_cheng.Retau_top.Re6000 / k-omega 2006: 
- compressible_channel.Cf.CH15A / k-omega 2006: 
- compressible_channel.Cf.CH15B / k-omega 2006: 
- compressible_channel.Cf.CH15C / k-omega 2006: 
- compressible_channel.Cf.CH3 / k-omega 2006: 
- compressible_pipe.Cf.P15A / k-omega 2006: 
- compressible_pipe.Cf.P15B / k-omega 2006: 
- compressible_pipe.Cf.P15C / k-omega 2006: 
- channel.Ub.Re186 / SST-Vm: 
- channel.Ub.Re547 / SST-Vm: 
- channel.Ub.Re934 / SST-Vm: 
- channel.Ub.Re2004 / SST-Vm: 
- channel.Ub.Re4179 / SST-Vm: 
- pipe.Ub.Re496 / SST-Vm: 
- pipe.Ub.Re1132 / SST-Vm: 
- pipe.Ub.Re1972 / SST-Vm: 
- pipe.Ub.Re3027 / SST-Vm: 
- pipe.Ub.Re6008 / SST-Vm: 
- pipe.Ub.Re12055 / SST-Vm: 
- superpipe.lambda.4af / SST-Vm: 
- superpipe.lambda.8f / SST-Vm: 
- superpipe.lambda.11f / SST-Vm: 
- open_channel.Ub.Re181 / SST-Vm: 
- open_channel.Ub.Re541 / SST-Vm: 
- open_channel.Ub.Re994 / SST-Vm: 
- open_channel.Ub.Re1996 / SST-Vm: 
- open_channel.Ub.Re3009 / SST-Vm: 
- open_channel.Ub.Re6010 / SST-Vm: 
- annulus_axial.Cf_i.alpha0.0244 / SST-Vm: 
- annulus_axial.Cf_i.alpha0.0476 / SST-Vm: 
- annulus_axial.Cf_i.alpha0.111 / SST-Vm: 
- annulus_axial.Cf_i.alpha0.2 / SST-Vm: 
- annulus_axial.Cf_i.alpha0.5 / SST-Vm: 
- annulus_axial.Cf_i.alpha0.99 / SST-Vm: 
- annulus_axial.Cf_o.alpha0.0244 / SST-Vm: 
- annulus_axial.Cf_o.alpha0.0476 / SST-Vm: 
- annulus_axial.Cf_o.alpha0.111 / SST-Vm: 
- annulus_axial.Cf_o.alpha0.2 / SST-Vm: 
- annulus_axial.Cf_o.alpha0.5 / SST-Vm: 
- annulus_axial.Cf_o.alpha0.99 / SST-Vm: 
- couette.Cf.Re170 / SST-Vm: 
- couette.Cf.Re258 / SST-Vm: 
- couette.Cf.Re509 / SST-Vm: 
- couette.Cf.Re989 / SST-Vm: 
- couette.Cf.Re1033 / SST-Vm: 
- couette.Cf.Re1975 / SST-Vm: 
- cp_kkh.Retau_fixed.CP1 / SST-Vm: 
- cp_kkh.Retau_fixed.CP2 / SST-Vm: 
- cp_kkh.Retau_fixed.CP3 / SST-Vm: 
- cp_kkh.Retau_moving.CP1 / SST-Vm: 
- cp_kkh.Retau_moving.CP2 / SST-Vm: 
- cp_kkh.Retau_moving.CP3 / SST-Vm: 
- cp_corenflos.Retau_fixed.poiseuille_type / SST-Vm: 
- cp_corenflos.Retau_fixed.intermediate_type / SST-Vm: 
- cp_corenflos.Retau_fixed.couette_type.typcou4 / SST-Vm: 
- cp_corenflos.Retau_moving.poiseuille_type / SST-Vm: 
- cp_corenflos.Retau_moving.couette_type.typcou4 / SST-Vm: 
- cp_cheng.Retau_top.Re4000 / SST-Vm: 
- cp_cheng.Retau_top.Re6000 / SST-Vm: 
- compressible_channel.Cf.CH15A / SST-Vm: 
- compressible_channel.Cf.CH15B / SST-Vm: 
- compressible_channel.Cf.CH15C / SST-Vm: 
- compressible_channel.Cf.CH3 / SST-Vm: 
- compressible_pipe.Cf.P15A / SST-Vm: 
- compressible_pipe.Cf.P15B / SST-Vm: 
- compressible_pipe.Cf.P15C / SST-Vm: 

## 3-D mismatch (7)

- compressible_channel.Cf.CH15A / S-A: 3-D G1 differs from 2-D G1 by -7.23%; the 3-D run's measured wall shear is +6.1% off its force balance (not at steady state)
- compressible_channel.Cf.CH15B / S-A: 3-D G1 differs from 2-D G1 by -7.48%; the 3-D run's measured wall shear is +5.0% off its force balance (not at steady state)
- compressible_channel.Cf.CH15C / S-A: 3-D G1 differs from 2-D G1 by -7.42%; the 3-D run's measured wall shear is -11.9% off its force balance (not at steady state)
- compressible_channel.Cf.CH3 / S-A: 3-D G1 differs from 2-D G1 by -7.94%; the 3-D run's measured wall shear is -6.7% off its force balance (not at steady state)
- compressible_pipe.Cf.P15A / S-A: 3-D G1 differs from 2-D G1 by -7.28%; the 3-D run's measured wall shear is +2.4% off its force balance (not at steady state)
- compressible_pipe.Cf.P15B / S-A: 3-D G1 differs from 2-D G1 by -7.36%; the 3-D run's measured wall shear is -5.5% off its force balance (not at steady state)
- compressible_pipe.Cf.P15C / S-A: 3-D G1 differs from 2-D G1 by -7.75%; the 3-D run's measured wall shear is +5.0% off its force balance (not at steady state)

## 3-D failed (0)

none

## cannot run (0)

none
