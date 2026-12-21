# 1-D data inventory (2026-12-21), verbatim

Subagent report (read-only) for the owner's order of 2026-12-21 05:13. Stored verbatim.

---

## 1-D benchmark data inventory (read-only; nothing run, nothing edited)

Basis: `data/*/README*`, `reports/turbmom_ops/progress_benchmark.json` (v7), `coverage.md`, `vault/heldout1.commit.json`, `src/turbmom/heldout.py`, `validation/turbmom_scorecard_k.log`, and `git show origin/claude/v8-su2-wall-rows:reports/turbmom_ops/v8/plan.md`. An earlier `reports/turbmom_ops/rubric_1d.md` (2026-12-21) already lists the bar rows and the unbarred 1-D data. This report adds per-directory parameters, quantities, solver paths and SU2 status.

### Key to the columns
- **Bar** = rows in the `progress_benchmark.json` family (wall / bl / free). "no" = not on the bar.
- **Other use**: HO = `coverage.md` held-out check. OLD = `src/turbmom/heldout.py`. VAULT = sealed `heldout1`. "scripts" = only validation scripts or results.
- **Solver** = in-house module under `src/turbmom/`. Where I say "script path" I found validation scripts using the data, but did not trace which solver code they call.
- **SU2** = only the wall rows have SU2 setups. Nothing for the other classes was found in `tools/` or `validation/`. The v8 branch plan, `tools/su2_*` and `validation/*su2*` cover only the wall rows plus TMR flat plate.

### Table A: fully developed parallel flows

| Directory | Flow | Source | Parameters | Integral / profile quantities | Stated spread | Bar | Other use | Solver | SU2 |
|---|---|---|---|---|---|---|---|---|---|
| `channel_dns` | plane channel | Hoyas & Jimenez 2006/08 DNS; Lozano-Duran & Jimenez 2014 DNS | Re_tau 180, 550, 950, 2000, 4200 | U_b+ (from the profile); U+, u'u', v'v', w'w', uv profiles; budgets of uv and k at 180, 550, 950, 2000; uu, vv, ww budgets at 550, 950, 2000 | none stated in the README; bar uses ±3% | yes: 5 rows (Re_tau 186, 550, 934, 2000, 4179) | VAULT has channel at Re_tau 8016 and 10000, not in `data/` | `rans1d.py`, `principle.py`, `komega.py`, `sa.py` | yes, v8 plan (G1/G2, 2-D and 3-D); plan only, not confirmed run |
| `wall_budget_dns/channel_lee_moser` | channel | Lee & Moser 2015 DNS | Re_tau 1000, 5200 | mean, fluctuations and k budget (mean, uv, k, eps, production) | none | no | scripts (D27/D33 dissipation tests) | none needed for scoring; not scored | no |
| `pipe_dns` | smooth pipe | Pirozzoli et al. 2021 DNS; the dir README says a 2024-25 release is available (not committed) | Re_tau about 500, 1140, 2000, 3000, 6000, 12000 | profiles in wall units; U_b+ | none; bar ±3% | yes: 6 rows (496 ... 12055) | scripts; old files are Pirozzoli 2021 | `rans1d.py` (pipe geometry), `komega.py`, `sa.py` | yes, but only the 3-D wedge (axisymmetric is refused by SU2) |
| `wall_budget_dns/pipe_pirozzoli2021`, `pipe_el_khoury` | pipe | Pirozzoli 2021, El Khoury 2013 DNS | Re_tau 180-6000; El Khoury 180, 360, 550, 1000 | profiles; reconstructed dissipation ratios | none | no | scripts | none | no |
| `superpipe_mckeon2004` | smooth pipe, experiment | McKeon et al. 2004 (Princeton Superpipe) | 18 surveys, Re_D 7.4e4 to 3.57e7, Re_tau 1825 to 530030 | lambda for every survey; 57-point U+ profiles | yes: lambda within 1%, kappa 0.421±0.002, B 5.60±0.08; surveys 22, 23, 26 flagged "possibly roughness-affected" | no | scripts (`turbmom_r118_pipe.py`, `turbmom_d88_superpipe.py`) | `rans1d.py`, `komega.py`, `sa.py` (via `turbmom_r118_pipe.py`) | no |
| `open_channel_dns` | open channel | Pirozzoli 2023 DNS | Re_tau 180, 550, 1000, 2000, 3000, 6000 plus 4 sensitivity runs | profiles in wall units (u, 4 stresses); flowprop (C_f, peaks) | none; sensitivity runs give a box and grid check | yes: 6 rows (181 ... 6010) | scripts | `rans1d.py` (open_channel geometry), `komega.py`, `sa.py` | yes (v8 plan) |
| `couette_dns` | plane Couette | Pirozzoli, Bernardini & Orlandi 2014 DNS; Hoyas & Oberlack 2024 DNS | Re_tau 171, 260, 507, 986 (P14); about 1000 and 1975 (HO24) | U+, u', v', w', uv | README notes the target-definition shift of 0.07 to 0.31 points; no stated error bar | yes: 6 rows (170, 258, 509, 989, 1033, 1975) | scripts | `rans1d.py` (Couette), `komega.py`, `sa.py` | yes (v8 plan) |
| `couette_dns_lee_moser2018` | plane Couette | Lee & Moser 2018 DNS | Re_tau 501 (100π box) and 503 (20π box) | mean, stresses, k budget, with sampling standard deviations (`*_stdev.txt`) | yes (stdev files) | no | scripts (R101, HUNT) | no scored path | no |
| `couette_budget_hoyas2024`, `wall_budget_dns/couette_pirozzoli` | Couette budgets | Hoyas & Oberlack 2024; Pirozzoli 2014 | Re_tau 1974; 171-986 | uu, vv, ww, uv budgets | the README lists known defects: vv/ww budgets do not close, and the uu y+ implies Re_tau 2013 | no | scripts | no | no |
| `couette_poiseuille_kkh` | Couette-Poiseuille | Kuroda, Kasagi & Hirata DNS (ERCOFTAC 046) | 3 cases, Re_tau fixed wall 148, 152, 154 and moving wall 79.0, 49.0, 17.7 | wall frictions on both walls, profiles | none | yes: 3 fixed-wall rows. The 3 moving-wall rows were removed in v3 | scripts | `cpflow.py`, `sigma.parallel_komega` | yes (KKH CP1-3, `kw06_CP*_2d_*` in the v8 data) |
| `couette_poiseuille_cpqs` | zero-friction Couette-Poiseuille | Coleman, Pirozzoli, Quadrio & Spalart 2017 DNS (NASA TMR case C) | Re 3000, 6000, 12000 (6 files); Re_tau,FPG 281, 526, 532, 979, 998 | profiles; wall-stress ratio | residual APG stress is about 1e-3 | no | scripts | `cpflow.py` | no |
| `couette_poiseuille` | zero-friction CP table | Coleman et al. 2017 Table 1 | 8 rows, Re 3000 to 12000, codes A, B, C | P, tau_APG (parameters only) | the 3 codes disagree | no | scripts | `cpflow.py` | no |
| `couette_poiseuille_cheng2023` | zero-friction CP | Cheng et al. 2023: DNS at Re ≤ 6000, wall-resolved LES at 1e4 and 2e4, wall-modelled LES above | Re 100 to 1e10 (Table 1) | Re_tau,top, theta_c | none | no | scripts (R89, R92, R93) | `cpflow.py`; the WMLES rows are a model, not data | no |
| `couette_poiseuille_zhang2024` | skewed CP | Zhang et al. 2024 DNS | Re 6000, theta 0-90 degrees, phi 0-90 degrees | max wall Re_tau only (7 rows) | none | no | scripts | no (3-D mean flow) | no |
| `couette_poiseuille_corenflos` | CP experiment | Corenflos et al. 1993 hot wire (ERCOFTAC 036) | Re_q about 5000, Re_w 0 to 9900 (4 cases) | both wall u_tau, U and uv profiles | none stated | no | scripts (R89/92/93) | `cpflow.py` | no |
| `channel_injection_suction` | channel with blowing and suction | Sumitani & Kasagi DNS | 1 case: Re_tau 150, v0/u_tau 0.05, Re_tau 122 (blown wall) and 174 (suction wall) | per-wall friction; profiles | none | no | none | none (grep finds no use) | no |
| `rotating_channel_dns` | spanwise-rotating channel | Brethouwer 2017 DNS | 37 rows, Re_b 5000 to 31600, Ro 0 to 2.7 | only Re_tau, Re_tau,u, Re_tau,s (table); no profiles | none | no | scripts (`turbmom_rotating_channel.py`) | `rotcurv.py` and `principle.py` (script path) | no |
| `rotating_pipe_dns` | axially rotating pipe | Xiao, Ceci, Orlandi & Pirozzoli 2024 DNS | Re_tau0 180, 500, 1137, 2000, 3000; N = 0 to 4; 35 runs (`summary_all_cases.dat`) | profiles and drag reduction | the README lists sensitivity runs (L=30R, grids) | no | scripts | `rans1d.py` with the principle and `rotcurv.py` | no |
| `curved_channel_dns` | curved channel | Porpora et al. 2026 DNS (25 cases); Soldati et al. 2025 table (18 rows) | Re_b 5000 to 87000, r_c/H 3 to 40.5; Re_tau up to about 1800 convex and 2300 concave | mean, stress and pressure profiles; both-wall friction | none | no | scripts (`turbmom_curved_*`) | `rotcurv.py` | no |
| `annulus_dns` | concentric annulus, axial and azimuthal (curved channel) | Orlandi, Soldati & Pirozzoli 2025 DNS | 16 axial and 8 azimuthal cases (r_i 0.025 to 95.5 gaps), R_b about 5000-7400 | C_f at inner and outer walls only | none | no | HO (coverage.md "annulus") | script path (`turbmom_annulus.py`) | no |
| `annulus_wang2026` | annulus | Wang, Zhang & Zhao 2026 DNS | eta 1.0, 0.5, 0.1; Re_f 2450 and 3062 | Re_tau on each wall (7 cases) | none | no | scripts | script path | no |
| `compressible_dns` | supersonic isothermal-wall channel and pipe | Modesti & Pirozzoli 2016 (channel); Modesti & Pirozzoli 2019 (pipe) DNS | M_b 1.5 and 3; Re_tau 215 to 1011 (channel), 229 to 1036 (pipe) | C_f, U, van Driest and Trettel-Larsson profiles, stresses | none | no | HO ("supersonic channel and pipe") | `compressible.py` | no |
| `rough_wall` | rough pipe and channel | Nikuradse 1933 (324 rows, OCR); Yang et al. 2022 DNS profiles | r/k 15 to 507 | lambda, k_s+; profiles | OCR-damaged rows dropped | no | scripts (R39, R49) | `rans1d.py` with the principle roughness option | no |
| `rough_wall_transitional` | transitional roughness | Thakkar 2017/18, Barros 2018, Macdonald 2016, Busse 2017 | k+ 3.75 to 120 | Delta U+, U_b+ | none | no | scripts (R49) | `rans1d.py` with the principle roughness option | no |

### Table B: free-shear, equilibrium BL, homogeneous shear

| Directory | Flow | Source | Parameters | Quantities | Stated spread | Bar | Other use | Solver | SU2 |
|---|---|---|---|---|---|---|---|---|---|
| `free_shear_agard` (SHL31, SHL30) | plane jet, round jet | AGARD AR-345 (Gutmark & Wygnanski 1976; Hussein et al. 1994) | plane jet; round jet | similarity profiles, U and stresses | none | yes: plane jet S and round jet S (bands 0.100-0.110, 0.086-0.102) | scripts | `freeshear.py`, `unify.py` | no |
| `round_jet_hcg1994` | round jet | Hussein, Capp & George 1994 LDA | Re_D 9.55e4, x/D 30-120 | S = 0.094 (LDA) / 0.102 (hot wire) / 0.086 (W&F 1969); U, uv, nu_t profiles | yes: gives S for each technique; enclosure effects noted | feeds the bar's round-jet band | OLD (a1-a3 profile tests) | `unify.py`, `freeshear.py` | no |
| `plane_jet_spatial_stanley2002`, `plane_jet_temporal` (vRH 2014, Cimarelli 2021), `plane_jet_temporal_er2023`, `plane_jet_coflow` | plane jets | DNS and Bradbury & Riley 1967 | Re_h 3000; Re 5000; PJ1-PJ5 | digitised stresses; growth A = 0.058; co-flow growth | digitised (about ±0.005 or ±0.03) | no | scripts | `unify.py` for plane jet; co-flow has no code and no script | no |
| `plane_wake_wygnanski1986`, `plane_wake_weygandt_mehta1989`, `plane_wake_moser1998`, `intermittency_free_shear` | plane wake | experiments and DNS | Re_theta 650-5900 (W86); 1750 (W&M); temporal DNS (M98) | S ranges 0.072-0.103 (W86), beta 0.12 / 0.21 / 0.58 (M98); peak stresses | S depends on initial conditions (a range, not an error bar) | yes: plane wake S (band 0.060-0.105) and marched wake | OLD (b1, b2) | `freeshear.py`, `unify.py`, `wake.py` (marched wake) | no |
| `round_wake_johansson2003` | round (axisymmetric) wake | Johansson, George & Gourlay 2003 | Re_theta 7300 (experiment), 1240 (DNS) | S 0.679 / 0.267, similarity fit | the two data sets differ by a factor of 2.5 | no | OLD (d1, d2) | `unify.py` (kind "round_wake") | no |
| `mixing_layer_mehta1991`, `mixing_layer_rogers_moser1994`, `free_shear_r85`, `free_shear_agard` (SHL01) | mixing layers | Mehta 1991; Bell & Mehta 1990; Rogers & Moser 1994 DNS; Oster & Wygnanski; Delville | r = 0, 0.5-0.9; r_m 0.014-0.022 (DNS 0.014) | profiles, thickness growth | the experiments depend on initial conditions | yes: r = 0, 0.6, 0.9 (S 0.06-0.11); r_m rows printed in the scorecard log are not in the 11 | OLD (c1) | `unify.py`, `sigma.py` (march) | no |
| `wall_jet_ercoftac`, `wall_jet_gupta2020` | plane wall jet | Karlsson, Eriksson & Persson (ERCOFTAC 055; LDV); Gupta et al. 2020 | Re_o 9600; Re_j 10244-21228 | profiles, C_f, y_1/2, U_m; oil-film u_tau (±2.5%) | yes (Gupta ±2.5%) | yes: wall jet S and y_m/y_1/2 | scripts | `walljet.py` | no |
| `sink_flow_spalart1986` | sink flow | Spalart 1986 DNS | K = 1.5e-6, 2.5e-6, 2.75e-6 | R_theta 690, 415, 393; H; C_f (derived) | digitisation about 2% (R_theta), about 2.5% (C_f) | no | VAULT has sink flow at K 5.39e-7 and 2.70e-7 (different K, so the repo data is not the sealed data) | `bl.py`, `sigma.py` via `turbmom_selfsimilar_r86.py` | no |
| asymptotic suction BL | none in `data/` | n/a | n/a | n/a | n/a | no | VAULT: Re_theta at Gamma = 3.10e-3 and 2.65e-3, H12 | none | none |
| radial free jet, radial wall jet | none in `data/` | n/a | n/a | n/a | n/a | no | VAULT | none | none |
| `homogeneous_shear_*`, `agard_ar345_homogeneous` | homogeneous shear (0-D) | Tavoularis & Corrsin 1981; Rogers & Moin 1987 DNS; AGARD HOM21/22/23 | 3 DNS runs (S 14-57) | stress growth, eps, length scales | none | no | scripts (d82, entry exam) | none found | no |
| `curved_shear_*` | sheared turbulence on curved streamlines | Holloway & Tavoularis 1992; Chebbi et al. 1998 | HOM27, HOM28 | streamwise-developing stresses | none | no | owner sandbox | none | no |

### On the bar but not strictly 1-D (marched BLs)
- `bl_dns` (Schlatter & Orlu 2010 DNS ZPG, Re_theta 670-3970): the 9 ZPG rows. Solvers `bl.py`, `sigma.py`, `klbl.py`. SU2 plate in the v8 plan.
- `apg_bl_dns` (Bobke 2017 LES, 5 cases): 25 rows (5 at x = 600, 20 at x = 1500-2300).
- The other APG, ZPG and PIV sets are not on the bar: `apg_kitsios2017`, `apg_bl_dns_rkein2023`, `bl_zpg_sillero2013`, `bl_zpg_les_eitelamor2014`, `bl_zpg_piv_knoop2025`, `bl_hrtf_vallikivi2015` (Re_tau 2600-72500) and `bl_zpg_oilfilm_nagib2007`. The scorecard log prints high-Re ZPG rows from the oil-film data, but `progress_benchmark.json` does not count them.

### Excluded: "3-D, excluded"
`rect_duct_dns`, `square_duct_dns`, `supduct_dns` (square and rectangular ducts). Square duct and annulus are HO checks. The in-house paths are `duct.py` and `compressible_duct.py`. Also excluded: hills, steps, humps, airfoils, `convdiv_channel_laval_dns`, `separation_bubble_coleman2018`, `cylinder_re3900_parnaudeau2008`, `periodic_hill_*`, `hump_*`, `backstep_*`, `curvedstep_*`, `gaussian_bump_*`, `naca4412_*`, `tmr_*`, and the hyptran JSONs.

## Gaps

### (1) Data exist, no solver path
- `channel_injection_suction`: no solver and no script.
- `plane_jet_coflow`: no solver and no script.
- Homogeneous shear (`homogeneous_shear_*`, `agard_ar345_homogeneous`): scripts only; no solver found.
- Rotating channel, rotating pipe, curved channel and annulus: the repo has validation scripts that call `rotcurv.py` or the principle, but none is on the bar or in SU2. Zhang 2024 skewed CP is a 3-D mean flow, so no path.
- Vault classes with no data directory and no solver path: radial free jet, radial wall jet, asymptotic suction BL. Plane channel at Re_tau 8016 and 10000 needs only the channel solver, but its data are sealed.
- SU2 covers the wall rows only. For every other class, SU2 is the declared solver of record (R11) with nothing set up: free shear, sink flow, rotation, curvature, injection and suction, compressible, rough, homogeneous shear. Note also that the v8 SU2 plan sets up the models "S-A and k-ω 2006", not the Principle; `principle_su2_port.md` is in the v8 directory (not read).

### (2) Quantities for profile-level scoring
Present as profiles (U+, uv, stresses; budgets where noted) for: channel (Re_tau 180, 550, 950, 2000, 4200; 5 profiles in `data/channel_dns`, Lee-Moser 1000, 5200), pipe (6 Re), superpipe (18 U+ profiles), open channel (6), Couette (171-986; 501; 1974-2000 budgets), CP (KKH 3, CPQS 6 files, Corenflos 4), rotating pipe (35 runs), curved channel (25 runs), compressible channel and pipe (4+4), sink flow (no, only integral numbers), free-shear similarity profiles (jets, wakes, mixing layers, wall jet), ZPG and APG BL. The scoring code compares only integrals today.

Only integrals: rotating channel (Brethouwer table), annulus (C_f only), sink flow, Zhang 2024, Cheng 2023, injection and suction (profile exists, no solver), Nikuradse (lambda).

Stated uncertainty exists for: superpipe (±0.3% velocity, ±0.57% U+ at 95%, 1% on lambda), Lee-Moser Couette (stdev), wall jet (Gupta ±2.5%), oil-film ZPG (±1.5%), and the free-shear S ranges. None for the main DNS channel, pipe and Couette sets beyond the bar's ±3%.

### (3) Distinct flows
I count the following as distinct 1-D flows, treating one flow at several Re or parameters as one:
- Wall-parallel, fully developed (13): channel, pipe, open channel, plane Couette, Couette-Poiseuille (KKH, CPQS, Corenflos, Cheng, Zhang as one class with 2-3 data lineages), injection/suction channel, spanwise-rotating channel, axially rotating pipe, curved channel, annulus (axial) and annulus (azimuthal, the same family as the curved channel), compressible channel, compressible pipe, rough wall. Without double counting the annulus: 12.
- Free shear (6): plane jet, round jet, plane wake, round wake, mixing layer, wall jet.
- Equilibrium BL (1 with data): sink flow. ASBL has no data.
- Homogeneous shear (1).
- Total about 20 flows with data in `data/`, of which 10 are on the bar (channel, pipe, open channel, Couette, CP fixed-wall, plane jet, round jet, plane wake, mixing layer, wall jet). Eight of those are rows with several parameter values each, so the 71 barred rows come from about 10 flows (plus 2 BL data sets).
- Rows per flow on the bar: channel 5, pipe 6, open 6, Couette 6, CP 3, ZPG 9, APG 25, free shear 11. The README and `coverage.md` already say these are not independent.

### Open points to resolve
- `reports/turbmom_ops/v8/plan.md` exists only on the branch. I did not check which SU2 runs completed (the CSVs `kw06_channel186_2d_G1.csv` etc. exist, so some did).
- The `coverage.md` text is older than the v7 bar: it says 76 rows, 5 separated, v5. `rubric_1d.md` says 71 + 5. Both agree.
- The vault's sink-flow rows (K 5.39e-7, 2.70e-7) are not the K values in `sink_flow_spalart1986/targets.csv`.
