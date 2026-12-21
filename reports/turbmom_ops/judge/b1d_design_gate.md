# Judge GATE: B1D 1-D benchmark design

JUDGE REPORT  mode=GATE  item=B1D (reports/turbmom_ops/benchmark_1d_design.md)  commit=766745d (read from the copy at /tmp/claude-0/s/755704392552/scratchpad/b1d)
VERDICT: NOT FROZEN
Reason: two people following this design could compute different T1 bands, different flow lists and different headline weights, and the sealed-set and solver plans conflict with the hard rules. Every one of these problems can be fixed in the file.

FINDINGS (most serious first)
1. BLOCKING. The band rule (design:128-137) cannot be computed as written.
   - It never says how a band's centre is chosen when there are several references.
   - (i) "twice the ... uncertainty (95%)" has two readings. If the stated value is a standard deviation, twice it is about 2σ. If it is already a 95% value, twice it is about 4σ.
   - (ii) can mean the full spread or half of it. It names Lee-Moser against Hoyas-Jiménez "at matched Re_τ", but the committed Reynolds numbers do not match (LM 1000 and 5200; HJ 950 and 2000), so some interpolation rule is needed and none is given.
   - (iii) gives floors only for drag and spreading rate. There is none for ΔU⁺, the N drag-reduction ratio, Re_θ, H, y_m/y_1/2, the k growth rate or P/ε.
   - "1% for DNS drag" does not say whether it applies to U_b⁺ or C_f. These differ by a factor of about 2.
   - "Marginal" is not assigned to pass or fail in the flow score (design:139 against 168).
2. BLOCKING. The row and flow list is not enumerated, so the weights are open to choice.
   - Pipe Re "180-12000" (El Khoury is in `wall_budget_dns/pipe_el_khoury`, not the `pipe_el_khoury` the design names).
   - The "fully rough range" has no k_s⁺ threshold (Nikuradse has 324 rows).
   - "Each wall-stress split" for Couette-Poiseuille: KKH, CPQS, Corenflos and Cheng (README: the Cheng rows are WMLES, i.e. a model, not data).
   - It is not said whether the Superpipe "separate flow" gives the pipe double weight, or whether compressible channel and pipe count as one flow or two.
   - The asymptotic suction BL appears under both F4 (design:76) and F8 (design:105).
   - The vault rows (channel Re_τ 8016/10000, radial free jet, radial wall jet) are in no family.
   - "One integral per row" (design:122) conflicts with T1 entries that carry two or three quantities: sink flow Re_θ, H and C_f, where C_f is derived from the other two (sink README); and both walls for the rotating channel, Couette-Poiseuille, the annulus and the curved channel.
3. BLOCKING. The sealed draw contradicts both publication and blindness.
   - Section 1 publishes data and results "together", while design:163-164 seals about 20% of flows. Nothing says whether the standard models are scored or published on the sealed rows.
   - "About 20%" gives no count, population, seed or RNG.
   - Every candidate directory is already public in git, and most are already read by scripts. This was checked with grep over validation/, src/ and lines/.
4. BLOCKING. The seen-marking is defined only as "a Principle variant" (design:153) and the listed seen rows are incomplete. Missing:
   - Couette-Poiseuille: R89, R92, R93 and `turbmom_cp_cheng.py`;
   - Superpipe: R118, R77, D88;
   - round wake: R72;
   - temporal jets: R79;
   - homogeneous shear: `turbmom_d82_host_constants.py`, the entry exam targets (which every foundation must predict), and `lines/wildcard/sketches/a35_constants.py`, which fits a line's constants on HOM23;
   - AGARD strain cases: line C battery.
   Rules from other lines are not covered at all.
5. BLOCKING. The design conflicts with hard rule R11 (requirements.md:22: every row in 1-D, 2-D and 3-D on SU2). F9 is "not SU2" (design:192). F7 and F8 have no 1-D or 3-D plan on SU2. No owner exception is cited.
6. BLOCKING. The SST option is a fork. The design uses `V1994m` (design:180). The committed verification used `V1994m, VORTICITY` (TMR SST-Vm, in `tools/su2_tmr_run.py:75` and `solver_audit/su2_tmr_flatplate.md`). Section 5 also cites "SST 1994/2003". Nothing says whether the S-A/SST rotation or curvature corrections (`SA_OPTIONS ROTATION`) are on for F3.
7. BLOCKING. T2 cannot be computed. For pipe Re_τ 180, the window "y⁺ 30 to 0.15 Re_τ" runs from 30 to 27, so it is empty. There are no windows for free shear, Couette or the asymmetric flows, and no rule for setting T2 bands.
8. NON-BLOCKING, but it must be declared: the order of freezing. S-A and k-ω 2006 have already been scored on all v7 rows (`rubric_1d.md` §1), so the band floors and the reference selection can be chosen knowing the outcomes. The design does not declare this. I could not run `git log` because the copy is not a repository.
9. NON-BLOCKING: SU2 feasibility has not been shown.
   - The rotating frame with streamwise periodicity: the centrifugal term Ω²(x−x0) is not periodic, and no treatment is stated.
   - The compressible solver lacks streamwise-periodic driving (`su2_source_build.md:183`), and whether a body force plus periodic markers works there is unverified.
   - Transpiration on inlet/outlet markers: nothing says which ν̃ or ω value is applied, against each model's wall condition.
   - The k-ω 2006 roughness option does not exist in SU2.
   - F7 leaves the inflow, the free-stream floors (which `su2_source_build.md` says move S), the "similar range", and how temporal targets map to spatial runs unspecified.
   - The 1% cross-check tolerance conflicts with the 0.5% referee level elsewhere.
10. NON-BLOCKING: the 1-D classification is inconsistent.
    - Taylor-Couette is excluded for "roll cells", yet the curved channel (Dean cells) and the rotating channel (roll cells) are included.
    - The wall jet and the co-flowing jet are not exactly self-similar.
    - For S-A, F9 is undefined because S-A has no k.
11. NON-BLOCKING: some rows cannot discriminate. The round-wake band is 0.27-0.68 (round_wake README). The sink flow at K 2.5e-6 has a 16% J&L spread. The rotating pipe and spanwise rotation are structural failures of linear eddy-viscosity models, stated in advance only for the homogeneous-shear anisotropy.
12. NON-BLOCKING: things an outside reviewer would call missing.
    - Decay of isotropic turbulence, and the strain and rotation cases already in `data/agard_ar345_homogeneous`.
    - No k-ε, Reynolds-stress or EARSM reference, and no mixing-length baseline (which the hard rules require candidates to beat).
    - Taylor-Couette, heat transfer, stratification and the Ekman layer.
    - The calibration lists in §5 are written from memory although the text says they are "read".

WHAT THE RESULT MAY CLAIM: a draft plan with a sound outline: family weighting, sources of band width, calibration marking, and the stated structural failures.
WHAT IT MAY NOT CLAIM: that it is frozen, blind, or computable by an independent implementer.
NOT CHECKED: `git log` of the design and data, because the copy has no .git. SU2 source for ROTATION_RATE in INC_RANS or for compressible body forcing. The survey citations. The individual READMEs beyond those quoted.

