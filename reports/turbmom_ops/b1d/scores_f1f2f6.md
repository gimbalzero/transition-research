# B1D v1: reference models on F1, F2, F6 (SU2, scored G2/G3 2-D; 3-D G1 check)

Reference models only: S-A (WITHFT2), k-omega 2006 (KLIM), SST-Vm (V1994m, VORTICITY). No rule of ours is run. Not blind; every w is a chosen floor (92 of 108 primaries not read). Pass = inside w, marginal (inside 2w) counts as fail; unconverged, 3-D mismatch and cannot-run rows count as fail and are listed below.

## Pass counts

| flow | rows | S-A | k-omega 2006 | SST-Vm |
|---|---|---|---|---|
| F1.channel | 5 | 0/5 | 0/5 | 0/5 |
| F1.pipe | 12 | 0/12 | 0/12 | 0/12 |
| F1.open_channel | 6 | 0/6 | 0/6 | 0/6 |
| F1.annulus_axial | 12 | 0/12 | 0/12 | 0/12 |
| F2.couette | 6 | 0/6 | 0/6 | 0/6 |
| F2.couette_poiseuille | 18 | 0/18 | 0/18 | 0/18 |
| F6.compressible_channel | 4 | 0/4 | 0/4 | 0/4 |
| F6.compressible_pipe | 3 | 0/3 | 0/3 | 0/3 |
| **F1 (mean of flows)** | 35 | 0.000 (0/35) | 0.000 (0/35) | 0.000 (0/35) |
| **F2 (mean of flows)** | 24 | 0.000 (0/24) | 0.000 (0/24) | 0.000 (0/24) |
| **F6 (mean of flows)** | 7 | 0.000 (0/7) | 0.000 (0/7) | 0.000 (0/7) |
| **all rows** | 66 | 0/66 | 0/66 | 0/66 |

Row outcomes: S-A fail 2, 3-D failed 1, cannot run 63; k-omega 2006 unconverged 2, cannot run 64; SST-Vm unconverged 2, cannot run 64

Sensitivity (rows passing at w/2, w, 2w): S-A 0/0/0; k-omega 2006 0/0/0; SST-Vm 0/0/0

By calibration label (passed/rows): S-A: source not read 0/66; k-omega 2006: not named in source read (source cited) 0/66; SST-Vm: source not read 0/66

## Rows

| row | centre | w | S-A value (err %) status | k-omega 2006 value (err %) status | SST-Vm value (err %) status |
|---|---|---|---|---|---|
| channel.Ub.Re186 | 15.711 | 0.50% | 15.946 (+1.49) fail [G3] | 15.339 (-2.37) unconverged [None] | 15.354 (-2.27) unconverged [None] |
| channel.Ub.Re547 | 18.401 | 0.50% | cannot run | cannot run | cannot run |
| channel.Ub.Re934 | 19.827 | 0.50% | cannot run | cannot run | cannot run |
| channel.Ub.Re2004 | 21.748 | 0.50% | 21.522 (-1.04) fail [G3] | 21.912 (+0.75) unconverged [None] | 21.475 (-1.26) unconverged [None] |
| channel.Ub.Re4179 | 23.523 | 0.50% | 23.309 (-0.91) 3-D failed [G3] | cannot run | cannot run |
| pipe.Ub.Re496 | 17.151 | 0.50% | cannot run | cannot run | cannot run |
| pipe.Ub.Re1132 | 19.431 | 0.50% | cannot run | cannot run | cannot run |
| pipe.Ub.Re1972 | 20.918 | 0.50% | cannot run | cannot run | cannot run |
| pipe.Ub.Re3027 | 21.967 | 0.50% | cannot run | cannot run | cannot run |
| pipe.Ub.Re6008 | 23.719 | 0.50% | cannot run | cannot run | cannot run |
| pipe.Ub.Re12055 | 25.385 | 0.50% | cannot run | cannot run | cannot run |
| superpipe.lambda.4af | 0.019277 | 2.00% | cannot run | cannot run | cannot run |
| superpipe.lambda.8f | 0.015255 | 2.00% | cannot run | cannot run | cannot run |
| superpipe.lambda.11f | 0.013223 | 2.00% | cannot run | cannot run | cannot run |
| superpipe.lambda.14f | 0.011283 | 2.00% | cannot run | cannot run | cannot run |
| superpipe.lambda.18f | 0.0093998 | 2.00% | cannot run | cannot run | cannot run |
| superpipe.lambda.21f | 0.0082588 | 2.00% | cannot run | cannot run | cannot run |
| open_channel.Ub.Re181 | 15.774 | 0.50% | cannot run | cannot run | cannot run |
| open_channel.Ub.Re541 | 18.499 | 0.50% | cannot run | cannot run | cannot run |
| open_channel.Ub.Re994 | 20.252 | 0.50% | cannot run | cannot run | cannot run |
| open_channel.Ub.Re1996 | 21.871 | 0.50% | cannot run | cannot run | cannot run |
| open_channel.Ub.Re3009 | 22.799 | 0.50% | cannot run | cannot run | cannot run |
| open_channel.Ub.Re6010 | 24.625 | 0.50% | cannot run | cannot run | cannot run |
| annulus_axial.Cf_i.alpha0.0244 | 0.0205 | 1.00% | cannot run | cannot run | cannot run |
| annulus_axial.Cf_i.alpha0.0476 | 0.0152 | 1.00% | cannot run | cannot run | cannot run |
| annulus_axial.Cf_i.alpha0.111 | 0.0112 | 1.00% | cannot run | cannot run | cannot run |
| annulus_axial.Cf_i.alpha0.2 | 0.00988 | 1.00% | cannot run | cannot run | cannot run |
| annulus_axial.Cf_i.alpha0.5 | 0.00875 | 1.00% | cannot run | cannot run | cannot run |
| annulus_axial.Cf_i.alpha0.99 | 0.0083 | 1.00% | cannot run | cannot run | cannot run |
| annulus_axial.Cf_o.alpha0.0244 | 0.0069 | 1.00% | cannot run | cannot run | cannot run |
| annulus_axial.Cf_o.alpha0.0476 | 0.00708 | 1.00% | cannot run | cannot run | cannot run |
| annulus_axial.Cf_o.alpha0.111 | 0.00733 | 1.00% | cannot run | cannot run | cannot run |
| annulus_axial.Cf_o.alpha0.2 | 0.00755 | 1.00% | cannot run | cannot run | cannot run |
| annulus_axial.Cf_o.alpha0.5 | 0.00788 | 1.00% | cannot run | cannot run | cannot run |
| annulus_axial.Cf_o.alpha0.99 | 0.00829 | 1.00% | cannot run | cannot run | cannot run |
| couette.Cf.Re170 | 0.0064559 | 1.00% | cannot run | cannot run | cannot run |
| couette.Cf.Re258 | 0.005797 | 1.00% | cannot run | cannot run | cannot run |
| couette.Cf.Re509 | 0.0050274 | 1.00% | cannot run | cannot run | cannot run |
| couette.Cf.Re989 | 0.0043018 | 1.00% | cannot run | cannot run | cannot run |
| couette.Cf.Re1033 | 0.004228 | 1.00% | cannot run | cannot run | cannot run |
| couette.Cf.Re1975 | 0.0035725 | 1.00% | cannot run | cannot run | cannot run |
| cp_kkh.Retau_fixed.CP1 | 148 | 0.50% | cannot run | cannot run | cannot run |
| cp_kkh.Retau_fixed.CP2 | 152 | 0.50% | cannot run | cannot run | cannot run |
| cp_kkh.Retau_fixed.CP3 | 154 | 0.50% | cannot run | cannot run | cannot run |
| cp_kkh.Retau_moving.CP1 | 79 | 0.50% | cannot run | cannot run | cannot run |
| cp_kkh.Retau_moving.CP2 | 49 | 0.50% | cannot run | cannot run | cannot run |
| cp_kkh.Retau_moving.CP3 | 17.7 | 0.50% | cannot run | cannot run | cannot run |
| cp_corenflos.Retau_fixed.poiseuille_type | 143.55 | 1.00% | cannot run | cannot run | cannot run |
| cp_corenflos.Retau_fixed.intermediate_type | 139.59 | 1.00% | cannot run | cannot run | cannot run |
| cp_corenflos.Retau_fixed.couette_type.typcou4 | 114.84 | 1.00% | cannot run | cannot run | cannot run |
| cp_corenflos.Retau_moving.poiseuille_type | 82.17 | 1.00% | cannot run | cannot run | cannot run |
| cp_corenflos.Retau_moving.couette_type.typcou4 | 114.84 | 1.00% | cannot run | cannot run | cannot run |
| cp_cpqs.Retau_fpg.C3000a | 281.38 | 0.50% | cannot run | cannot run | cannot run |
| cp_cpqs.Retau_fpg.C6000a | 525.7 | 0.50% | cannot run | cannot run | cannot run |
| cp_cpqs.Retau_fpg.C6000b | 532.1 | 0.50% | cannot run | cannot run | cannot run |
| cp_cpqs.Retau_fpg.C12000a | 979.33 | 0.50% | cannot run | cannot run | cannot run |
| cp_cpqs.Retau_fpg.C12000b | 997.61 | 0.50% | cannot run | cannot run | cannot run |
| cp_cheng.Retau_top.Re4000 | 304 | 0.50% | cannot run | cannot run | cannot run |
| cp_cheng.Retau_top.Re6000 | 433 | 0.50% | cannot run | cannot run | cannot run |
| compressible_channel.Cf.CH15A | 0.0060798 | 1.00% | cannot run | cannot run | cannot run |
| compressible_channel.Cf.CH15B | 0.0049863 | 1.00% | cannot run | cannot run | cannot run |
| compressible_channel.Cf.CH15C | 0.004178 | 1.00% | cannot run | cannot run | cannot run |
| compressible_channel.Cf.CH3 | 0.0098209 | 1.00% | cannot run | cannot run | cannot run |
| compressible_pipe.Cf.P15A | 0.0087329 | 1.00% | cannot run | cannot run | cannot run |
| compressible_pipe.Cf.P15B | 0.0073784 | 1.00% | cannot run | cannot run | cannot run |
| compressible_pipe.Cf.P15C | 0.0062127 | 1.00% | cannot run | cannot run | cannot run |

## unconverged (4)

- channel.Ub.Re186 / k-omega 2006: 
- channel.Ub.Re2004 / k-omega 2006: 
- channel.Ub.Re186 / SST-Vm: 
- channel.Ub.Re2004 / SST-Vm: 

## 3-D mismatch (0)

none

## 3-D failed (1)

- channel.Ub.Re4179 / S-A: ------------------------------------- SU2 has diverged (Residual > 10^20 detected). ------------------------------ Error Exit -------------------------------   

## cannot run (191)

- channel.Ub.Re547 / S-A: no run result
- channel.Ub.Re934 / S-A: no run result
- pipe.Ub.Re496 / S-A: no run result
- pipe.Ub.Re1132 / S-A: no run result
- pipe.Ub.Re1972 / S-A: no run result
- pipe.Ub.Re3027 / S-A: no run result
- pipe.Ub.Re6008 / S-A: no run result
- pipe.Ub.Re12055 / S-A: no run result
- superpipe.lambda.4af / S-A: no run result
- superpipe.lambda.8f / S-A: no run result
- superpipe.lambda.11f / S-A: no run result
- superpipe.lambda.14f / S-A: no run result
- superpipe.lambda.18f / S-A: no run result
- superpipe.lambda.21f / S-A: no run result
- open_channel.Ub.Re181 / S-A: no run result
- open_channel.Ub.Re541 / S-A: no run result
- open_channel.Ub.Re994 / S-A: no run result
- open_channel.Ub.Re1996 / S-A: no run result
- open_channel.Ub.Re3009 / S-A: no run result
- open_channel.Ub.Re6010 / S-A: no run result
- annulus_axial.Cf_i.alpha0.0244 / S-A: no run result
- annulus_axial.Cf_i.alpha0.0476 / S-A: no run result
- annulus_axial.Cf_i.alpha0.111 / S-A: no run result
- annulus_axial.Cf_i.alpha0.2 / S-A: no run result
- annulus_axial.Cf_i.alpha0.5 / S-A: no run result
- annulus_axial.Cf_i.alpha0.99 / S-A: no run result
- annulus_axial.Cf_o.alpha0.0244 / S-A: no run result
- annulus_axial.Cf_o.alpha0.0476 / S-A: no run result
- annulus_axial.Cf_o.alpha0.111 / S-A: no run result
- annulus_axial.Cf_o.alpha0.2 / S-A: no run result
- annulus_axial.Cf_o.alpha0.5 / S-A: no run result
- annulus_axial.Cf_o.alpha0.99 / S-A: no run result
- couette.Cf.Re170 / S-A: no run result
- couette.Cf.Re258 / S-A: no run result
- couette.Cf.Re509 / S-A: no run result
- couette.Cf.Re989 / S-A: no run result
- couette.Cf.Re1033 / S-A: no run result
- couette.Cf.Re1975 / S-A: no run result
- cp_kkh.Retau_fixed.CP1 / S-A: no run result
- cp_kkh.Retau_fixed.CP2 / S-A: no run result
- cp_kkh.Retau_fixed.CP3 / S-A: no run result
- cp_kkh.Retau_moving.CP1 / S-A: no run result
- cp_kkh.Retau_moving.CP2 / S-A: no run result
- cp_kkh.Retau_moving.CP3 / S-A: no run result
- cp_corenflos.Retau_fixed.poiseuille_type / S-A: no run result
- cp_corenflos.Retau_fixed.intermediate_type / S-A: no run result
- cp_corenflos.Retau_fixed.couette_type.typcou4 / S-A: no run result
- cp_corenflos.Retau_moving.poiseuille_type / S-A: no run result
- cp_corenflos.Retau_moving.couette_type.typcou4 / S-A: no run result
- cp_cpqs.Retau_fpg.C3000a / S-A: no run result
- cp_cpqs.Retau_fpg.C6000a / S-A: no run result
- cp_cpqs.Retau_fpg.C6000b / S-A: no run result
- cp_cpqs.Retau_fpg.C12000a / S-A: no run result
- cp_cpqs.Retau_fpg.C12000b / S-A: no run result
- cp_cheng.Retau_top.Re4000 / S-A: no run result
- cp_cheng.Retau_top.Re6000 / S-A: no run result
- compressible_channel.Cf.CH15A / S-A: no run result
- compressible_channel.Cf.CH15B / S-A: no run result
- compressible_channel.Cf.CH15C / S-A: no run result
- compressible_channel.Cf.CH3 / S-A: no run result
- compressible_pipe.Cf.P15A / S-A: no run result
- compressible_pipe.Cf.P15B / S-A: no run result
- compressible_pipe.Cf.P15C / S-A: no run result
- channel.Ub.Re547 / k-omega 2006: no run result
- channel.Ub.Re934 / k-omega 2006: no run result
- channel.Ub.Re4179 / k-omega 2006: no run result
- pipe.Ub.Re496 / k-omega 2006: no run result
- pipe.Ub.Re1132 / k-omega 2006: no run result
- pipe.Ub.Re1972 / k-omega 2006: no run result
- pipe.Ub.Re3027 / k-omega 2006: no run result
- pipe.Ub.Re6008 / k-omega 2006: no run result
- pipe.Ub.Re12055 / k-omega 2006: no run result
- superpipe.lambda.4af / k-omega 2006: no run result
- superpipe.lambda.8f / k-omega 2006: no run result
- superpipe.lambda.11f / k-omega 2006: no run result
- superpipe.lambda.14f / k-omega 2006: no run result
- superpipe.lambda.18f / k-omega 2006: no run result
- superpipe.lambda.21f / k-omega 2006: no run result
- open_channel.Ub.Re181 / k-omega 2006: no run result
- open_channel.Ub.Re541 / k-omega 2006: no run result
- open_channel.Ub.Re994 / k-omega 2006: no run result
- open_channel.Ub.Re1996 / k-omega 2006: no run result
- open_channel.Ub.Re3009 / k-omega 2006: no run result
- open_channel.Ub.Re6010 / k-omega 2006: no run result
- annulus_axial.Cf_i.alpha0.0244 / k-omega 2006: no run result
- annulus_axial.Cf_i.alpha0.0476 / k-omega 2006: no run result
- annulus_axial.Cf_i.alpha0.111 / k-omega 2006: no run result
- annulus_axial.Cf_i.alpha0.2 / k-omega 2006: no run result
- annulus_axial.Cf_i.alpha0.5 / k-omega 2006: no run result
- annulus_axial.Cf_i.alpha0.99 / k-omega 2006: no run result
- annulus_axial.Cf_o.alpha0.0244 / k-omega 2006: no run result
- annulus_axial.Cf_o.alpha0.0476 / k-omega 2006: no run result
- annulus_axial.Cf_o.alpha0.111 / k-omega 2006: no run result
- annulus_axial.Cf_o.alpha0.2 / k-omega 2006: no run result
- annulus_axial.Cf_o.alpha0.5 / k-omega 2006: no run result
- annulus_axial.Cf_o.alpha0.99 / k-omega 2006: no run result
- couette.Cf.Re170 / k-omega 2006: no run result
- couette.Cf.Re258 / k-omega 2006: no run result
- couette.Cf.Re509 / k-omega 2006: no run result
- couette.Cf.Re989 / k-omega 2006: no run result
- couette.Cf.Re1033 / k-omega 2006: no run result
- couette.Cf.Re1975 / k-omega 2006: no run result
- cp_kkh.Retau_fixed.CP1 / k-omega 2006: no run result
- cp_kkh.Retau_fixed.CP2 / k-omega 2006: no run result
- cp_kkh.Retau_fixed.CP3 / k-omega 2006: no run result
- cp_kkh.Retau_moving.CP1 / k-omega 2006: no run result
- cp_kkh.Retau_moving.CP2 / k-omega 2006: no run result
- cp_kkh.Retau_moving.CP3 / k-omega 2006: no run result
- cp_corenflos.Retau_fixed.poiseuille_type / k-omega 2006: no run result
- cp_corenflos.Retau_fixed.intermediate_type / k-omega 2006: no run result
- cp_corenflos.Retau_fixed.couette_type.typcou4 / k-omega 2006: no run result
- cp_corenflos.Retau_moving.poiseuille_type / k-omega 2006: no run result
- cp_corenflos.Retau_moving.couette_type.typcou4 / k-omega 2006: no run result
- cp_cpqs.Retau_fpg.C3000a / k-omega 2006: no run result
- cp_cpqs.Retau_fpg.C6000a / k-omega 2006: no run result
- cp_cpqs.Retau_fpg.C6000b / k-omega 2006: no run result
- cp_cpqs.Retau_fpg.C12000a / k-omega 2006: no run result
- cp_cpqs.Retau_fpg.C12000b / k-omega 2006: no run result
- cp_cheng.Retau_top.Re4000 / k-omega 2006: no run result
- cp_cheng.Retau_top.Re6000 / k-omega 2006: no run result
- compressible_channel.Cf.CH15A / k-omega 2006: no run result
- compressible_channel.Cf.CH15B / k-omega 2006: no run result
- compressible_channel.Cf.CH15C / k-omega 2006: no run result
- compressible_channel.Cf.CH3 / k-omega 2006: no run result
- compressible_pipe.Cf.P15A / k-omega 2006: no run result
- compressible_pipe.Cf.P15B / k-omega 2006: no run result
- compressible_pipe.Cf.P15C / k-omega 2006: no run result
- channel.Ub.Re547 / SST-Vm: no run result
- channel.Ub.Re934 / SST-Vm: no run result
- channel.Ub.Re4179 / SST-Vm: no run result
- pipe.Ub.Re496 / SST-Vm: no run result
- pipe.Ub.Re1132 / SST-Vm: no run result
- pipe.Ub.Re1972 / SST-Vm: no run result
- pipe.Ub.Re3027 / SST-Vm: no run result
- pipe.Ub.Re6008 / SST-Vm: no run result
- pipe.Ub.Re12055 / SST-Vm: no run result
- superpipe.lambda.4af / SST-Vm: no run result
- superpipe.lambda.8f / SST-Vm: no run result
- superpipe.lambda.11f / SST-Vm: no run result
- superpipe.lambda.14f / SST-Vm: no run result
- superpipe.lambda.18f / SST-Vm: no run result
- superpipe.lambda.21f / SST-Vm: no run result
- open_channel.Ub.Re181 / SST-Vm: no run result
- open_channel.Ub.Re541 / SST-Vm: no run result
- open_channel.Ub.Re994 / SST-Vm: no run result
- open_channel.Ub.Re1996 / SST-Vm: no run result
- open_channel.Ub.Re3009 / SST-Vm: no run result
- open_channel.Ub.Re6010 / SST-Vm: no run result
- annulus_axial.Cf_i.alpha0.0244 / SST-Vm: no run result
- annulus_axial.Cf_i.alpha0.0476 / SST-Vm: no run result
- annulus_axial.Cf_i.alpha0.111 / SST-Vm: no run result
- annulus_axial.Cf_i.alpha0.2 / SST-Vm: no run result
- annulus_axial.Cf_i.alpha0.5 / SST-Vm: no run result
- annulus_axial.Cf_i.alpha0.99 / SST-Vm: no run result
- annulus_axial.Cf_o.alpha0.0244 / SST-Vm: no run result
- annulus_axial.Cf_o.alpha0.0476 / SST-Vm: no run result
- annulus_axial.Cf_o.alpha0.111 / SST-Vm: no run result
- annulus_axial.Cf_o.alpha0.2 / SST-Vm: no run result
- annulus_axial.Cf_o.alpha0.5 / SST-Vm: no run result
- annulus_axial.Cf_o.alpha0.99 / SST-Vm: no run result
- couette.Cf.Re170 / SST-Vm: no run result
- couette.Cf.Re258 / SST-Vm: no run result
- couette.Cf.Re509 / SST-Vm: no run result
- couette.Cf.Re989 / SST-Vm: no run result
- couette.Cf.Re1033 / SST-Vm: no run result
- couette.Cf.Re1975 / SST-Vm: no run result
- cp_kkh.Retau_fixed.CP1 / SST-Vm: no run result
- cp_kkh.Retau_fixed.CP2 / SST-Vm: no run result
- cp_kkh.Retau_fixed.CP3 / SST-Vm: no run result
- cp_kkh.Retau_moving.CP1 / SST-Vm: no run result
- cp_kkh.Retau_moving.CP2 / SST-Vm: no run result
- cp_kkh.Retau_moving.CP3 / SST-Vm: no run result
- cp_corenflos.Retau_fixed.poiseuille_type / SST-Vm: no run result
- cp_corenflos.Retau_fixed.intermediate_type / SST-Vm: no run result
- cp_corenflos.Retau_fixed.couette_type.typcou4 / SST-Vm: no run result
- cp_corenflos.Retau_moving.poiseuille_type / SST-Vm: no run result
- cp_corenflos.Retau_moving.couette_type.typcou4 / SST-Vm: no run result
- cp_cpqs.Retau_fpg.C3000a / SST-Vm: no run result
- cp_cpqs.Retau_fpg.C6000a / SST-Vm: no run result
- cp_cpqs.Retau_fpg.C6000b / SST-Vm: no run result
- cp_cpqs.Retau_fpg.C12000a / SST-Vm: no run result
- cp_cpqs.Retau_fpg.C12000b / SST-Vm: no run result
- cp_cheng.Retau_top.Re4000 / SST-Vm: no run result
- cp_cheng.Retau_top.Re6000 / SST-Vm: no run result
- compressible_channel.Cf.CH15A / SST-Vm: no run result
- compressible_channel.Cf.CH15B / SST-Vm: no run result
- compressible_channel.Cf.CH15C / SST-Vm: no run result
- compressible_channel.Cf.CH3 / SST-Vm: no run result
- compressible_pipe.Cf.P15A / SST-Vm: no run result
- compressible_pipe.Cf.P15B / SST-Vm: no run result
- compressible_pipe.Cf.P15C / SST-Vm: no run result
