# Result 108 (reservation): can the committed DNS torque grade a closure at all, and where?

Reservation text drafted by line `cleanslate`, 2026-12-12, for the coordinator to copy to `reports/turbmom_results/R108.md`
and take to the judge (GATE).
- Basis: the plan [PLAN_torque_reference.md](PLAN_torque_reference.md) at c4d0bf2, stage 1 only, and the
  discriminator's DESIGN report [torque_reference_design.md](../../discriminator/torque_reference_design.md),
  verbatim on main.
- That report's Re_t ranges used the Xiao "dissipation" column, which is undefined (data fact), and are ignored.
- **Nothing in this reservation has been run on DNS data.**
- Every script named below is committed before it runs and is run once. All outputs are screen-grade until the judge
  AUDIT and the replay.
- Tool: `reports/turbmom_ops/lines/cleanslate/torque_score/` at 0dd679c (validated, carried fact 37). New code goes in
  `reports/turbmom_ops/lines/cleanslate/r108/`.

## 1. Question

Before any published closure is scored, does the committed DNS data allow the cell-integrated turbulent torque
T (= ∇²ψ₃, Perot & Moin 1996 eq. 7) to grade a closure? If so, in which geometry, cluster and region, and to what
precision?

The answer is a **floor** F per region. A closure's torque error E is gradeable only where E ≥ 2F. No closure is
scored in this result, apart from four fixed control rows.

## 2. What is measured

1. **Consistency measure E_noise.** It compares two closure-free routes to the same cell integral.
   - The stress route, as in the tool: I_T,s = I_N + I_yy − I_xx.
   - The mean-vorticity route, from the exact identity for a steady 2-D mean flow, T = U·∇Ω − ν∇²Ω with
     Ω = V,x − U,y, so ∬T dA = ∮(ΩU − ν∇Ω)·n ds. This gives I_T,v from U and V only. Edge integrals use Simpson's
     rule in x (columns j, j+1, j+2) and the trapezoid in y on `linspace`; x-derivatives use the tool's three-point
     non-uniform stencil.
   - E_noise = rms_cells(I_T,s − I_T,v)/rms_cells(I_T,s), per case and region.
   - **Viscous-share rule** (plan §3b): a cell whose net viscous flux exceeds 10% of its net convective flux is
     excluded, and the coverage after exclusion is reported.
   - **Cancellation ratio** C = rms_cells(Σ_edges \|edge flux\|)/rms_cells(\|net\|), per region.
   - Following the discriminator, E_noise is a **consistency measure, not a noise floor**. It cannot see sampling
     error that is consistent within one finite average, and it is inflated by the cancellation of edge fluxes. It is
     called a floor only where R3 supports that.
2. **Code-to-code measure E_cc** (R3). It compares two independent DNS of the same hill.
3. **Floor F** per region and cluster. Rules as settled in §9 (C1, C2, C5, C6):
   - hills MAIN: F = max(the upper end of the 95% bootstrap interval of the median E_noise, E_cc), always. If R3
     stopped, F is the upper end alone, labelled "consistency only".
   - hills CREST: F = the upper end, labelled "consistency only".
   - Coleman: F = max(E_noise of B, E_noise of C), with no bootstrap, labelled "consistency only".
   - An F is formed only if the §9 C6 minimum is met.
4. **Gradeability classes:**
   - **gradeable** if F ≤ 0.15, so that the tool's 0.30 pass line is at least 2F;
   - **gross errors only** if 0.15 < F < 0.30, where only E ≥ 2F is resolved;
   - **not gradeable** if F ≥ 0.30.

## 3. Data, clusters and statistics

- **Hills: Xiao et al. (2020), 29 committed column sets.** Two clusters, reported separately and **never as one
  29-case median**:
  - **CREST:** the 8 α = 0.5 cases whose columns span the small crest bubble (L 0.52-0.68 H, columns 0.02-0.045 H
    apart), i.e. every alph05 case except alph05-10071-2024.
  - **MAIN:** the other 21 cases, main bubble, columns about 0.2 H apart.
  - Statistics: the median over cases, with a **cluster bootstrap** over α×L_x groups (12 groups in all, 3 CREST and 9 MAIN per §9 C7, resampled
    with replacement within a cluster, 2000 resamples, seed 108) and a 95% percentile interval.
- **Bubbles: Coleman, Rumsey & Spalart (2018), cases B and C.** These have P; case A has none and is not used.
  - The new loader is `r108/coleman_columns.py`, wrapping `read_crs.columns` into the tool's schema.
  - Region rule, from mean velocity and geometry only: the layer is 0 < y ≤ δ₉₉.₅(x) from the surface file. The
    regions are upstream (x < first C_f zero), recirculation (U < 0 at the cell centre, inside the bubble), separated
    shear layer (U ≥ 0, inside the bubble) and recovery (x > last C_f zero), as in T12.
  - Cells are δ₉₉.₅(x)/5 tall and two stations (≈ 0.1 Y) wide.
  - B and C share one geometry, so the bubbles count as one geometry at two Reynolds numbers.
- **Code-to-code: Krank et al. (2018), Re_H 5600.** Stations 03-06, at x/H 1, 2, 3 and 4, against Xiao
  alph10-9-3036, the standard hill at the same Re_H with the same normalisation (H, u_b at the crest).

## 4. Runs, in order, with predictions per rival and stop rules

### R1. Manufactured fields on the real layouts (script `r108/r1_manufactured.py`)

Fields are those of `torque_score/validate.py`, field 1 (exact Boussinesq stresses), at a = 3 and a = 8, on all 29
hill layouts and on the Coleman C layout (a manufactured flat-plate layer like T12's synthetic check):
- **E1:** the exact field.
- **E2:** U and V from ψ + δψ, with δψ = 0.01 sin(2π(x − x_sep)/L) sin(π(y − y_w)/(y_top − y_w)) on the hills
  (on Coleman, the same form over x ∈ [−4, 2] and 0 < y < δ). The stresses are left exact, so the mean field is wrong
  by about 1% while the stresses are right.
- **E3:** stresses × (1 + 0.05ξ), with ξ ~ N(0, 1) per point (seed 108) and U exact.
- **E4:** the a = 8 layer at s = 1 and s = 2.

Predictions:

| Rival | E1 | E2 | E3 | E4: E_noise(s=2)/E_noise(s=1) |
|---|---|---|---|---|
| Identity valid as a stress-consistency check | ≤ 0.02 | ≤ 0.02 | ≥ E1 + 0.02 | in [0.7, 1.3] |
| Rival E, cancellation (U precision dominates) | — | ≥ 0.05 (±2×, since an edge flux is about 10-20 × the net) | — | — |
| Truncation dominates | — | — | — | ≥ 2 |

**Stop rules** (settled in §9 C1 and C3):
- If any E1 median exceeds 0.02, stop. The median is over cases, per region and sharpness, plus the Coleman-layout
  regions.
- The one permitted fix may change only the identity code in `r108/common.py`; `torque_score` stays frozen at
  0dd679c. R1 prints each route's error against the exact cell integral of T, to show which code an excess comes
  from. If the excess is in the stress route, that is a null ("tool not fit"), not a fix.
- If E2 ≥ 0.05, every E_noise-based F is labelled **"limited by the precision of U"**. The F rule itself is unchanged
  (§9 C1).

### R2. E_noise on the committed data (script `r108/r2_consistency.py`)

- Hills, per case and region, at the base grid (s = 1), s = 2 and every other y point, together with C.
- The same at cell heights 0.1, 0.2 and 0.3 H. On Coleman: δ/7.5, δ/5 and δ/3.3.
- Coleman B and C: the same quantities. In addition, the committed Omega_z is compared with V,x − U,y:
  rms(difference)/rms(Ω) per region.

Predictions:

| Rival | E_noise(s=2)/E_noise(s=1) | Coleman Ω check | Coleman upstream (x < −2.5) against bubble |
|---|---|---|---|
| Truncation | 3-4 | — | — |
| Data inconsistency | 1 ± 0.3 | — | — |
| Differentiation and processing consistency (C4: this check cannot see the x-averaging commutator, rival L) | — | difference beyond max(2 × the R1 Ω truncation level, 0.02) is flagged | — |
| Control | — | — | E_noise(upstream) ≤ E_noise(bubble); a violation is flagged as a method artefact |

**Stop rule:** none. R2 is reported whatever it gives.

### R3. Code-to-code (script `r108/r3_code_to_code.py`)

- At x/H = 1, 2, 3 and 4, on 0.2 H cells from the wall + 0.05 H to the height of the U maximum in the lower half.
  Each dataset uses its own wall, y grid and U maximum.
- The jumps J_R = [R12,y] and J_N = [N] are taken across each cell's top and bottom edges. These are single-station
  quantities, so no x-derivative is needed.
- Xiao is interpolated linearly in x between columns to the Krank station.
- E_cc,R = rms(J_R,X − J_R,K)/rms(J_R,K), and likewise E_cc,N, per region (U sign at the cell centre).
- Discriminator's prior: E_cc 0.1-0.3.
- Predictions:
  - Valid floor (E_noise sees the relevant error): E_cc ≤ 1.5 × E_noise(alph10-9-3036).
  - **Rival C** (consistent finite-sample or code differences invisible to the identity): E_cc ≥ 2 × E_noise.
- **Stop rule:** R3 stops if the uv sign conventions differ; MAIN is then "consistency only" (§9 C5). F for MAIN is
  always max(upper bound, E_cc) (§9 C1); rival C shows as E_cc setting that maximum. CREST has no second DNS and is
  labelled **"consistency only"**.

### Controls, reported with R2 (script `r108/controls.py`; tool rows, clusters and bootstrap as above)

1. **Exact closure** (the DNS stresses): E = 0 by construction, which checks the plumbing.
2. **Zero stress:** E ≡ 1 and E_N ≡ 1, the scale of "no torque".
3. **Thin-layer row:** N = 0 with the DNS R12.
4. **Boussinesq oracle** with the mask-sensitivity table (0.1, 0.2, 0.3, 0.5). If its recirculation E exceeds 1, it
   is stated plainly that the oracle is **worse than no stress at all** there.

## 5. What will be stated, and what will not

**Stated**, per geometry, cluster and region:
- E_noise (median and bootstrap interval), C, the s = 2/s = 1 ratio, the cell-height dependence and the coverage;
- E_cc (MAIN cluster, x/H 1-4);
- the floor F and its gradeability class;
- the R1 classification of the identity;
- the four control rows.

**Not stated:**
- any score, ranking or ordering of SA, k-ω 2006, the EARSM or any other published closure (that is stage 2);
- the word "noise floor" for E_noise unless R3 supports it;
- a 29-case median;
- anything about the recovery region of the hills (not covered) or about mode O (ε undefined).

## 6. Nulls (each reported as such)

- **R1 fails E1** after one frozen fix: no data statement. The tool's identity code is not fit for purpose.
- **F ≥ 0.30 in every region of every geometry and cluster:** "the committed DNS torque cannot grade a closure." Stage
  2 is not proposed.
- **E_cc ≥ 0.30 in MAIN:** two DNS of the same hill differ in torque jumps by more than the tool's screen line. The
  floor is set there by code-to-code differences, whatever E_noise says.
- **Coleman Ω check flagged:** a differentiation or processing inconsistency is reported. Nothing is concluded about
  the x-averaging commutator (§9 C4).

## 7. Constants and choices declared here, none physical

- The 10% viscous-share rule, the 0.15 and 0.30 gradeability lines, the factor 2 in "E ≥ 2F", the 1.5 and 2 factors
  of R3, the ±0.3 band of R2, the 0.02 and 0.05 lines of R1, the 0.1-0.3 H and δ/7.5-δ/3.3 cell heights, and the
  bootstrap settings.
- No closure constant enters stage 1.

## 8. Clarifications made while writing the scripts (before the GATE; no run)

Scripts are in `r108/` ([README](r108/README.md)). None has been run on DNS data or on R1's manufactured fields; only a
crash test on a fake layout was run.

1. **R1 needs a correction.** The vorticity identity holds only for fields that satisfy the mean momentum equation,
   and manufactured fields do not. The exact cell integral of the manufactured residual,
   G = U·∇Ω − ν∇²Ω − T (sympy; 2-D Gauss-Legendre 20 × 20), is subtracted from the vorticity route. G is always taken
   from the **unperturbed** fields, so E2 and E3 perturb only the "data". R1 therefore tests the flux numerics and the
   sensitivities, as the discriminator intended.
2. **R1, the δψ bounds.** δψ uses the case's lowest first fluid point and highest column top as y_lo and y_hi, not a
   column-dependent y_w(x). This keeps δψ smooth; the discriminator's form needs a smooth y_w.
3. **R1's Coleman layout.** It uses a manufactured flat-plate layer with a recirculation:
   ψ = δ(x)[ln cosh(3η)/3 − 0.15 b(x)(1 − e^{−4η})], with the regions taken from the sign of its wall shear. R1 also
   reports the **Ω truncation level** (numerical V,x − U,y against exact). This is the "R1 truncation level" that
   R2's rival-L test needs: rival L is confirmed if the committed Ω_z differs from V,x − U,y by more than
   max(2 × that level, 0.02).
4. **The Coleman Ω_z sign convention** is not stated in the loader. R2 prints the check for both conventions and reads
   the smaller as the file's convention.
5. **R3 cells and floor.**
   - The cells are defined on the Krank geometry: the Krank wall, U maximum and U sign. Xiao is evaluated at the same
     absolute y. A geometry check confirms that both use absolute y: the Krank wall is at 0.448 at x/H 1 and at 0
     from x/H 2; the Xiao first fluid points are at 0.006 on the flat part.
   - The floor uses E_cc = max(E_cc,R, E_cc,N).
   - The script stops if the median uv signs differ between the datasets.
6. **The controls cover the hills only.** The tool's cell rule is the hill rule, so there are no Coleman control rows.
7. **The s = 2/s = 1 ratio** is computed on the cells both variants score, since the identity's wider stencil drops
   cells near the ends at s = 2.

## 9. Settlement of the GATE conditions C1-C7 (judge report `judge/R108_gate.md`, 2026-12-13)

Only C1-C7 are changed; scripts and text otherwise as at ba0bd2f.

- **C1. The floor rule is the one summary.py implements.**
  - hills MAIN: F = max(upper 95% bootstrap bound of the median E_noise, E_cc), always.
  - A U-limited R1 (E2 ≥ 0.05) adds the label "limited by the precision of U" and does not change F.
  - The §4 R1 and R3 sentences that said otherwise are replaced.
- **C2. Coleman.** F = max(E_noise of B, E_noise of C). There is no bootstrap, since two cases cannot form one.
  Labelled "consistency only".
- **C3. E1 is judged on the median** over the 29 layouts, per region and sharpness, and on each Coleman-layout region,
  as r1 implements.
  - The one fix may change only the identity code in `r108/common.py`; `torque_score` is frozen at 0dd679c.
  - r1 now also prints each route's median error against the exact cell integral of T. This shows which route an
    excess comes from. The tool's committed validate.log has stress-route errors of 0.026-0.038 at a = 8, so the
    stress route may be the cause.
  - An excess in the stress route is a null ("tool not fit"), not fixed here.
  - Scripts changed: `r1_manufactured.py` (a printed diagnostic only).
- **C4. Ω_z sign, fixed once from the source.** `README_source_cases_A_C.txt` defines Omega_z as the mean spanwise
  vorticity, ω̄_z = ∂V/∂x − ∂U/∂y. R2 compares the committed Ω_z with V,x − U,y under that sign only; the
  smaller-of-two reading is removed.
  - The check tests differentiation and processing only. It **cannot confirm or exclude** the x-averaging commutator
    (rival L). The null is renamed "differentiation/processing inconsistency" and is a flag, not a grade.
  - Scripts changed: `r2_consistency.py`, `summary.py`.
- **C5. R3 stop path.** If R3 stops (uv signs differ), it writes `{"stopped": true}`, and MAIN's F is the E_noise upper
  bound labelled "consistency only".
  - A region with fewer than 3 R3 cells is not evaluated, and MAIN's F there is the upper bound alone.
  - Scripts changed: `r3_code_to_code.py`, `summary.py`.
- **C6. Minimum for an F.**
  - Hills: at least 5 cases with a finite E_noise, **and** pooled coverage of at least 0.80 (accepted cells after the
    viscous-share rule, over all cells), per cluster and region.
  - Coleman: both cases finite, and pooled coverage of at least 0.80.
  - Otherwise "not evaluated".
  - Per case and region, E_noise needs at least 5 accepted cells (`common.region_stats`, unchanged).
  - summary.py prints the cases, groups and coverage behind each F. Script changed: `summary.py`.
- **C7. Groups and the 2% rule.**
  - As implemented there are **12** α×L_x groups: 3 in CREST and 9 in MAIN (alph05-10071-2024 sits in MAIN). The
    "11 groups" of §3 is corrected to 12.
  - The CREST interval comes from 3 groups (10 distinct resamples) and is **not a calibrated interval**; it is printed
    as such.
  - The project's 2% two-resolution rule applies to converged physical quantities. E_noise is a discretisation-
    dependent consistency measure whose change with resolution is what R2 measures, so the 2% rule is not applied to
    it. The resolution ratios are reported instead.
  - No number in R108 is a converged physical quantity. The DNS statistics are used as committed.

**Claims limits adopted from the GATE report:**
- No "noise floor" outside alph10-9-3036 at x/H 1-4.
- No gradeability class for excluded cells, or for any cell set other than the one F was measured on.
- Nothing about rival L as a commutator.
- Control 4's "worse than no stress" is already known (facts 32, 37) and is **not** a new finding.
- E_cc = max(E_cc,R, E_cc,N) is a proxy from single-station jumps, not the torque's code-to-code error. It includes
  the physical difference in reattachment between the two codes (4.39 against 5.03).
- No 29-case median, no hill recovery region, no mode O.

---

# Result 108: NULL. Stopped at R1 by the frozen stop rule (2026-12-13)

**Outcome.** R108 closes as a **null**. The coordinator ruled (b) on 2026-12-13. Screen-grade until the judge AUDIT.

**What ran.**
- Only `r108/r1_manufactured.py`, once, from the scripts at 6805b23 (cleared to run by the coordinator after diffing
  against ba0bd2f).
- Log: `r108/r1_manufactured.log`, committed as produced at e6efaa7. No `r1_manufactured.json` was written, because
  the script crashed after the stop condition had been reached (below).
- **Nothing else ran:** not R2, R3, the controls or the summary. No DNS value was read by any R108 script.

**E1, the exact manufactured field, median over the 29 hill layouts:**

| Sharpness | Region | Cases | E1 (E_noise) | Stress route vs exact (C3) | Vorticity route vs exact (C3) |
|---|---|---|---|---|---|
| a = 3 | shear | 29 | 0.104 | 0.005 | 0.106 |
| a = 3 | recirc | 28 | 0.114 | 0.009 | 0.113 |
| a = 8 | shear | 2 | 0.288 | 0.058 | 0.347 |
| a = 8 | recirc | 13 | 0.056 | 0.010 | 0.060 |

- Every E1 median exceeds the frozen 0.02 line, so the **stop rule fired**.
- The C3 diagnostic places the excess in the **vorticity route**, the new identity code. The stress route of the
  frozen tool is within 0.005-0.06 of the exact cell integral.
- Also printed before the stop:
  - E2 (1% δψ): 0.33-0.59.
  - E3 (5% stress noise): 0.50-0.83.
  - E4 (a = 8, s = 2): 3 recirculation cases and no shear cases, so no ratio is formed.
- These are not graded, because R1 stopped.

**Cause: a hypothesis, not a finding.**
- The convective edge fluxes of a cell are about 10-20 times its net torque (the discriminator's cancellation
  argument).
- Ω needs V,x from three columns about 0.2 H apart.
- A truncation error of 1-3% in Ω on the edges would therefore become 10-35% of the net.
- This is consistent with E1 on smooth fields and with the large E2, but **it was not tested**. A higher-order Ω or
  a finer layout would test it.

**A bug in the R1 script, after the stop.**
- The Coleman-layout manufactured field in r1 does not satisfy no-slip: U(0) = −0.6b(x). Its wall shear never
  changes sign, `coleman_cells` found no C_f zero, and the script ended with an IndexError.
- This is the line lead's error in r1, not in the identity code or the data.
- It did not affect the outcome, because the stop had already fired on the hills.

**What may be stated:**
- The mean-vorticity flux identity, as implemented here on the committed hill column layout (columns about 0.2 H
  apart), does not reproduce the exact cell torque of smooth manufactured fields to better than 5-35%.
- It therefore **cannot serve as a consistency floor** for the torque tool at this layout.
- The frozen tool's stress route is accurate to 0.005-0.06 on the same fields.

**What may not be stated:** anything about the DNS data, about the noise of the DNS torque, about Coleman, or about
any closure.

**Null class:** "identity not fit at this column spacing" (§6, first null).

