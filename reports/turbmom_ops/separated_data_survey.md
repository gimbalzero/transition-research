# Separated and non-equilibrium flow data: what is open, what was committed, what it can grade

Data session, branch `data/turbmom-separated-budgets`, 2026-12-13. No solver was run and no model was tested.

**Why this survey.** Result 108 stopped because the cell-torque check was unreliable on the periodic-hill column
layout (columns about 0.2H apart; `reports/turbmom_results/R108.md`, `judge/R108_audit.md`). Carried fact 45 says the
Xiao "dissipation" column is undefined. This survey looked for open data with full-field (or densely spaced) mean
velocity, all Reynolds stresses and, preferably, budgets with a defined ε.

**Access.** Everything committed came from an unauthenticated HTTPS GET with no login, request form or token. NASA
TMR pages were read on the GitHub mirror https://tmbwg.github.io/turbmodels/ (turbmodels.larc.nasa.gov did not
answer). The data zips are on www.nasa.gov. TMR states no licence on any dataset page; the sets are NASA-hosted and
openly distributed, as for the TMR data already in `data/`. Downloads are kept in gitignored `data/sources/`. Each
committed directory has a README (citation, URL, terms, sha256, columns, spacing, what is missing), a generator, a
loader, a check script and its log.

Rows marked † were checked by a delegated search agent (landing pages and file headers) and not re-checked by this
session.

## Committed in this session

| Directory | Flow | Holds | Spacing in the separated region | Size |
|---|---|---|---|---|
| `data/convdiv_channel_laval_dns` | converging-diverging channel DNS, Re 12600 (Laval & Marquillie) | full lower-half field: U, V, the DNS's own ∂U/∂x, ∂U/∂y, ∂V/∂x, ∂V/∂y, uu, vv, ww, uv; full uv budget, k budget, ε_uu, ε_vv, ε_ww, Π_uu, Π_vv. ε = ν⟨∂u′_i/∂x_k ∂u′_i/∂x_k⟩ is computed at source (the stored value is half of it, without ν, which is corrected here) | Δx 0.0094h (89 columns in a 0.84h bubble); first point 2e-5h | 16 MB |
| `data/separation_bubble_coleman2018_budget` | flat-plate TSB DNS, Case C (Coleman, Rumsey & Spalart 2018) | dense field: U, V, Ψ, Ω_z, P, ⟨ω′ω′⟩, uu, vv, ww, uv; TKE budget (k, Dk/Dt, P_k, ε, T_k, D_k, Π_k) | Δx 0.0102Y (177 columns in the 1.84Y bubble; the earlier committed columns were 0.05Y) | 12 MB |
| `data/periodic_hill_balakumar2015_dns` | periodic hill DNS, Re_h 2800, M 0.2 (Balakumar) | full field: U, V, ρ, P_k, ε, k, −u′v′; all four stresses and full stress budgets at 6 stations | Δx 0.01125h uniform (468 columns in the 5.3h bubble) | 10 MB |
| `data/periodic_hill_les_temmerman_field` | periodic hill LES, Re_h 10595 (Temmerman, Leschziner et al.) | full 196 × 128 field: U, V, W, p, ν_t, all six resolved stresses, all stress budgets. **ε is a residual** | Δx 0.03-0.07h (95 cells in the bubble) | 6 MB |
| `data/gaussian_bump_uzun_malik_dns` | Gaussian (Boeing) bump DNS, Re_L 2M (Uzun & Malik) | field: ρ, U, V, p, uu, vv, ww, uv. No budgets, no ε | Δx 0.0005-0.0013L (255 columns in the 0.32L bubble) | 10 MB |

Checks that bear on use, all from the committed logs:
- **Conv-div:** second-order finite differences on the subset reproduce the DNS gradients to 0.2-0.4% rms. The k budget
  closes to 3.5% of rms ε and the uv budget to 1.9% of rms P_uv. The bubble is thin: at most 0.019h tall.
- **Coleman C:** the tabulated ε equals ν⟨ω′ω′⟩ to 0.04% (median), so it is the homogeneous dissipation, and the ε of
  carried fact 26 is the DNS's own. An independent closure (U·∇k by finite differences against the source Dk/Dt) holds
  to 0.6% of rms ε. P_k by finite differences matches to 0.3%.
- **Balakumar:** the field ε equals the closing Dissip of the station k balances, which close to 0.5-3%. P_k from the
  profile stresses and field gradients matches to 0.1%. **The field has no normal stresses.**
- **Temmerman LES:** the seven non-SGS terms sum to zero to 2e-7, so ε is that residual, and it has the wrong sign at
  some points. P_k by curvilinear finite differences matches to 1.4%.
- **Bump:** C_f from the subset is within 0.2% of the source; continuity residual 1e-4.

## Every candidate checked

(a) = could support a cell-torque or stress-divergence check. (b) = could support a matched-local-state anisotropy
check, which needs all stresses, the strain and an independent ε (or k/ε) at the same points.

| Candidate | Holds | Grid spacing | Open? | (a) | (b) |
|---|---|---|---|---|---|
| **NASA TMR: conv-div channel DNS Re 12600** (Laval & Marquillie) | full field, all stresses, gradients, all budgets, computed ε | 385 × 2304; Δx 0.003-0.008h | open; **committed** (lower half, every 3rd column) | **yes**: DNS gradients on a fine grid; but the bubble is thin and near-wall | **yes**: all stresses, strain and computed ε everywhere; attached, APG and reversed states in one flow |
| **TMR: Coleman-Rumsey-Spalart TSB, Case C** | field (U, V, Ψ, Ω, P, ω′ω′, 4 stresses) + TKE budget | 205 × 6499; Δx 0.0034Y | open; **committed** (x −6..4, every 3rd point) | **yes**: P in the file; the earlier 0.05Y columns were our choice | **yes**: ε = ν⟨ω′ω′⟩ (homogeneous dissipation); only the k budget |
| TMR: Coleman TSB, Cases A and B | field, no budgets (A has no P) | same grid | open; held as 0.05Y columns (`data/separation_bubble_coleman2018`), dense field not committed | yes (B; A lacks P for momentum but not for torque) | yes with ε = ν⟨ω′ω′⟩ (the identity; no tabulated ε) |
| TMR: Coleman Cases D, E (NASA TM-20210020762) | field, no budgets | same family | open (E zip 24 MB); not committed | yes | as A/B |
| TMR: Coleman swept TSB C35 (JFM 880, 2019) | field incl. W, Ω_x, all six stresses; no budgets | every 3rd DNS x point | open (90 MB); not committed | yes, but the mean flow is 3-D (sweep) | partly (ω′ω′ given) |
| TMR: Coleman flattened bump, Case F (Spalart, Jansen & Coleman 2024) | field incl. P, ω′ω′, 4 stresses; no budgets | not read (binary .plt) | open (3.3 MB); not committed | **no separation**: C_f min 0.0023 (Qofx.dat); a strong-gradient control | as Coleman A/B |
| **TMR: Balakumar periodic hill DNS Re 2800** | field: U, V, ρ, k, −uv, P_k, ε; stresses + budgets at 6 stations | 801 × 351; Δx 0.011h | open; **committed** | **mean-vorticity route yes** (U, V on a fine grid); the stress route needs uu − vv, at 6 stations only | only at 6 stations (field has k, −uv, ε, not the normal stresses) |
| TMR: Xiao et al. 29 parameterized hills DNS Re 5600 | full Cartesian fields per case: U, V, W, p, "dissipation", vorticity, six stresses, pp | **768 × 385; Δx 0.0117H, Δy 0.006-0.010H** (checked on alph10-9-3036) | open (1.2 GB); held as 21 derived columns per case (L/20 ≈ 0.2H apart) | **yes, if re-extracted from the source on its own grid** (immersed boundary: the first fluid points are unreliable, see that README); R108's spacing was the committed subset's, not the data's | **no**: ε undefined (fact 45) |
| **TMR: Temmerman periodic hill LES Re 10595** | full field, 6 stresses, all budgets | 196 × 128; Δx 0.03-0.07h | open; **committed** (was 12 columns) | **yes** (LES; resolved stresses) | **no**: ε is the residual (source; quoted explicit ε about 50-70% of it) |
| TMR: curved backward step LES Re 13700 (Bentaleb, Lardeau & Leschziner) | full field, 6 stresses; full budgets | 768 × 160 cells | open; held as columns every 0.1H (`data/curvedstep_bentaleb2012_les`) and budget stations | yes at 0.1H (about 35 columns in the 3.5H bubble); the full field is in the source | **no**: ε is the residual (source) |
| TMR: NASA hump LES (Uzun & Malik 2017) | field: ρ, U, V, p, 4 stresses (+ velocity-derivative zips) | fine grid 4971 × 45, coarse 2486 × 113 | open; held as 81 columns 0.01c apart (`data/hump_uzun2017_wrles`) | yes | no ε |
| TMR: NASA hump LES (Avdis, Lardeau & Leschziner 2009) | mean field (739 kB) + profiles; contents not opened | 768 × 96 | open; not committed | probably (not checked) | no budgets listed |
| TMR / CFDVAL2004: hump 2-D PIV (Greenblatt 2006) | experimental mean and stresses | PIV | held (`data/hump_greenblatt2006_2dpiv`) | doubtful (PIV noise in second derivatives) | no ε |
| **TMR: Gaussian bump DNS, Re_L 1M, 2M, 4M** (Uzun & Malik) | field: ρ, U, V, p, 4 stresses; no budgets | 2M: 15146 × 384; Δx 1.3e-4L in the bubble | open (209 MB-814 MB); **2M committed** (every 8th column) | **yes** | no ε |
| TMR: family of bumps LES (Matai & Durbin 2019) | 5 bumps, some separated; U, V, P, UU, VV, WW, UV | not read | open (35 MB); not committed | probably | no ε |
| TMR: conv-div channel LES Re 20580 (Schiavo et al. 2015) | statistics in CGNS | 50.6M points | open; not committed (CGNS reader not set up) | probably | not checked |
| ERCOFTAC Classic 031: BFS DNS (Le, Moin & Kim) | stations with stresses and budgets | 2 stations inside the bubble | open; held (`data/backstep_le_moin_kim1997`) | no (stations) | at 2 stations only |
| ERCOFTAC Classic 081 †: periodic hill LES (Temmerman) | 10 stations; y, U, V, uu, vv, uv, k | stations 0.5-1h | open, CC BY-NC-SA 4.0 (wiki) | no; superseded by the TMR full field | no |
| ERCOFTAC Classic 077 †: wavy wall DNS (Maaß & Schumann), Re 6760 | 10 stations over one wave; u, v, w, p, 4 stresses, p′p′; no budgets | 0.1λ | open, CC BY-NC-SA 4.0; not committed (no ε; the share-alike terms would bind derived files) | no (stations) | no ε |
| ERCOFTAC KB wiki UFR 3-30 †: periodic hill DNS/LES (Breuer, Peller), PIV (Rapp) | stations; y, U, V, uu, vv, uv, k; no ww, no budgets | 10-11 stations | open; KB licence "reuse with attribution; AI/ML-training & TDM reserved" | no | no |
| ERCOFTAC KB DNS 1-10 †: Uzun & Malik bump budgets | 9 stations, full budgets of 4 stresses, wall-normal coordinates | stations x/L −0.49..0.1 | open (2.2 MB), same KB licence (TDM reserved); not downloaded | no | **upstream of the bubble only** (last station at separation onset) |
| ERCOFTAC KB DNS 1-5 †: HiFi-TURB rounded step | mid-plane .vtk fields of U and all R_ij; 35 profiles | 0.25H profiles | open, KB licence; not downloaded | possibly (field) | no budgets |
| ERCOFTAC KB UFR 4-16 †: 3-D diffuser DNS (Ohlsson et al. 2010) | U, V, W, k, six stresses at 14 x × 4 z | stations | open, KB licence | no | no budgets; 3-D |
| KTH / Schlatter †, now FAU/LSTM database | ZPG TBL budgets (k, uu, vv, ww, uv); NACA4412, NACA0012, APG layers (.mat on Google Drive) | profiles | open ("free to use; please include a proper reference") | no separated case | attached controls only (the ZPG budgets are partly held: `data/wall_budget_dns`) |
| Krank, Kronbichler & Wall hill DNS | 10 profiles (U, V, W, 4 stresses, k) | 1H apart | open, CC BY 4.0; held (`data/periodic_hill_krank2018`). † No full field or budgets anywhere found (mediaTUM, Zenodo) | no | no ε |
| Gloerfelt & Cinnella hill LES † | per the FTC 2019 paper (HAL hal-02170563), data on ResearchGate | n/a | **blocked**: ResearchGate only (bot-checked; not attempted) | n/a | n/a |
| Balakumar hump DNS/LES † | none found on TMR or NTRS | n/a | **not found** | n/a | n/a |
| Abe (JAXA) TSB DNS † | 1-D files (C_f, C_p, θ, δ*, H) and stress profiles at 3 stations; 2-D files hold only U, k, ν_t | 3 stations | open ("users should clarify the source of the data"); not committed | no (no uv field) | no |
| Wu, Meneveau & Mittal 2020 TSB † | not in JHTDB; no open statistics found (preprint arXiv:1908.10473) | n/a | **not found** | n/a | n/a |
| Johns Hopkins Turbulence Database † | channel Re_τ 1000 profiles (no token); transitional BL time-averaged profiles (h5, 83 MB); raw fields via queries (more than 4096 points needs a token requested by email) | profiles | profiles open (ODC-By); bulk queries need a requested token, not attempted | no separated flow | controls only; channel budgets are already held (`data/wall_budget_dns`, `data/channel_dns`) |

## Judgement

1. **For the torque or stress-divergence check (a)**, the layout problem of Result 108 is solved by data that is
   open now. Five dense full fields are committed: conv-div, Coleman C, Balakumar, Temmerman LES and the Gaussian bump.
   The Xiao hills themselves are full fields at 0.012H. The 0.2H spacing was our derived subset; a re-extraction on
   the source grid is a data task, not a new dataset. The best case for a large recirculation is the Temmerman LES
   field (all six stresses) together with the Balakumar DNS field (vorticity route only, no normal stresses). The best
   DNS with exact gradients is the conv-div channel; its bubble is thin.
2. **For a matched-local-state anisotropy check (b)**, only two separated DNS give all stresses, strain and a defined
   ε at the same points over a field: **conv-div** (computed ε_ij) and **Coleman Case C** (ε = ν⟨ω′ω′⟩, k budget
   only). Balakumar adds six hill stations. Both full-field DNS bubbles are thin and near-wall (0.019h and 0.027Y
   tall). No open DNS was found with a computed ε over a large recirculation: the hill and step LES give ε as a
   residual, and Xiao's column is undefined.
3. **Blocked or not found:** Gloerfelt & Cinnella (ResearchGate only), Balakumar hump, Wu-Meneveau-Mittal 2020, any
   Krank full field. The obvious next request to the owner is an emailed request to the Gloerfelt & Cinnella or Krank
   groups; that is an outreach decision, not done here.
4. **Licences.** TMR states none. ERCOFTAC Classic is CC BY-NC-SA 4.0. The ERCOFTAC KB reserves text and data mining.
   KTH asks for a reference. JHTDB is ODC-By. Krank is CC BY 4.0. Nothing under NC-SA or a TDM reservation was
   committed.

## Register rows (for the coordinator to add to `papers.md`)

New: Marquillie2011, LavalMarquillie2011, Marquillie2008, TMRconvdiv (`data/convdiv_channel_laval_dns/README.md`);
Balakumar2015, Balakumar2013 (`data/periodic_hill_balakumar2015_dns/README.md`); UzunMalik2022, UzunMalik2021,
UzunMalik2025 (`data/gaussian_bump_uzun_malik_dns/README.md`). Existing rows that need the new directories added to
"Used for": Coleman2018, Temmerman2003, Froehlich2005 (and Jang2002 if registered). Open-access copies were not
searched for in this session, so every PDF column is "wanted".
