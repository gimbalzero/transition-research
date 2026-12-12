# Data audit: Hoyas & Oberlack 2024 Couette budgets at Re_tau ~2000 (2026-12-12)

Commissioned by the coordinator after judge D52 report 2 (finding 2). The audit agent's report is below, verbatim; it audited origin/main 0076599 read-only, and its scripts lived in scratch and are not committed. Coordinator spot-checks (scratch, pinned env): (i) uu-budget production against -2uv dU/dy: ratio 0.998 at y/h 0.1, 0.820 at 0.5, 0.603 at 1.0; (ii) integral of phi22 over the full gap is -2.0016 times the integral of the stored eps22; (iii) the uv-budget production matches -(v'^2) dU/dy from the mean file within 0.3% at y/h 0.05, 0.3 and 0.7, and within 2.6% at 1.0. All three agree with the report.

## Verbatim report

## Audit of data/couette_budget_hoyas2024 (Hoyas & Oberlack 2024, Couette at Re_τ ≈ 2000)

Two things changed what I audited. Commit 4c6ee12 does not exist locally or on origin, so I audited origin/main HEAD 0076599. `i16_steps23.py` is not on main; it is on `origin/line/wildcard` (commit 26c2eee), and I read it there. I edited nothing in the repository. My scripts are `/tmp/claude-0/s/755704392552/scratchpad/hoyas_audit/a1.py` to `a13.py` (shared loader `load.py`), all run with `.venv/bin/python -I`.

**Bottom line:** the uu file's odd y⁺ column is a labelling slip, not a unit change, so no u_τ⁴ conversion belongs on any column. The real problem is that the uu production and the mean file disagree about the shear in the core, and the vv, ww and uv budgets do not close.

### 1. Is each file consistent?

**Normalisation (established)**
- The headers do not agree:
  - The budget files (uu lines 65–68, vv 79–82) say Re_τ = 1974, u_τ = 0.037950, created 06 Mar 2023.
  - The mean file (lines 78–81) says Re_τ = 2000, u_τ = 0.037987, created 20 Jan 2024.
- Re_τ = y⁺/(y/h), constant on every row:

| File | Re_τ | u_τ (Re × u_τ = Re_τ, Re = 52000) |
|---|---|---|
| mean | 1975.31 | 0.037987 |
| vv, ww, uv | 1976.25 | — |
| uu | 2013.18 | 0.038715 |

- All four budget files have the same y/h grid (633 points, full gap). It matches the mean file's grid (317 points, half gap) to within 4e-8.
- The full-gap versus half-gap convention cannot explain 2013/1976 = 1.019.
- The uu file comes from a different template from the other three: a different funding header, no box or nomenclature block, e-notation, and an extra BALANCE column.

**The uu y⁺ column is wrong, but the uu values are in the same wall units as the rest (established).** Two checks show it:
- **Near-wall production:** without conversion, the uu production matches 2(−uv)dU/dy from the mean file within 1–2% for y/h 0.005–0.2. A (2013/1976)⁴ factor would make it about 8% high.
- **Wall dissipation:** the paper gives (du′/dy)⁺ at the wall = 0.4653, so ε11 at the wall = 0.433.
  - The file's wall row (line 72) reads 0.4751, but that row is an end-point artefact: the next row (line 73, y⁺ = 0.32) reads 0.4384, about 1% from the paper.
  - The mean-file slopes give 0.416–0.422.
- So no u_τ⁴ factor should be applied to the uu file, and still less to vv and ww. Only the y⁺ column is off; use y/h × 1976.

**Balance column and component closure**
- uu BALANCE equals the sum of the other columns to 1e-8. The uu budget closes to within 3% of ε11 for y/h ≤ 0.1. In the core the residual is 7–28% of ε11 (centre, line 388: −2.72e-4 against ε11 = 0.984e-3).
- vv closes only for y⁺ < 40. For y/h 0.05–1 the residual is 1.0–1.4 × ε22 (centre, line 402: +1.47e-3 against ε22 = 1.06e-3). There, the tabulated φ22 is 1.9–2.4 times what the budget needs. Integrated over the gap, ∫φ22 dy⁺ = 24.94, which is exactly 2.00 × (−∫ε22 dy⁺ = 12.46).
- ww residual is −0.3 to −0.55 × ε33 at y/h 0.005–0.3, and +0.35 × ε33 at the centre.
- The uv T-diff column is broken:
  - y/h 0.01: −0.632 (line 102) in the lower half, +1.622 (line 700) in the upper half.
  - At the centre it is 2.5 times the production.
  - The uv budget residual reaches −0.64 near y⁺ 20.

**Pressure-strain trace**
- Centre values:

| Term | Value | File line |
|---|---|---|
| φ11 | −1.891e-3 | uu 388 |
| φ22 | +2.631e-3 | vv 402 |
| φ33 | +0.743e-3 | ww 401 |
| trace | +1.483e-3 | — |

- Half the trace is 48% of ε_k, which reproduces the judge's roughly 50%. The trace is under 4% of Σ|φ| for y/h < 0.03, and 14–28% of Σ|φ| for y/h 0.1–1.
- If each component's φ is replaced by the value its own budget needs, the trace at the centre is −0.09e-3, close to zero.

**k budget with the pressure-strain trace left out (φ_kk = 0 exactly)**
- With the uu-file production, the k budget closes within 3–9% of ε at y/h 0.6–1.0 and within 16% everywhere else.
- With the mean-file production it fails by 27–39% at y/h 0.6–1.0.
- No normalisation closes both. Scaling uu by (2013/1976)⁴ moves the residual by only 3–4%.

**uv production (established)**
- It matches −(v′²)dU/dy from the mean file within 0.1–1.3% for y/h 0.01–0.7, and within 1.4–2.6% at 0.8–1.0.

**The uu and uv files cannot come from the same steady sample (established)**
- Momentum forces −uv ≈ 0.999 at the centre in any converged sample.
- So the uu production implies dU⁺/dy⁺ at the centre ≈ 7.1e-4, while the uv production and the mean file give 1.17e-3.
- The uu-implied shear agrees with the mean file to within 1% up to y/h 0.25, then falls to 0.82 of it at y/h 0.5 and 0.60 at y/h 1.0. That smooth drift cannot be a constant unit factor.

**Global energy check**
- Over the half gap, ∫P_k from the mean file = 14.66 = U_c⁺ − ∫(dU⁺/dy⁺)² dy⁺ (14.61).
- The tabulated ∫ε_k = 14.42 (1.6% low). With uu × 1.077 it is 14.97. The uu-file ∫P/2 = 13.99.
- So the dissipation level is right to about ±2% overall.

**Mean file**
- The total stress −uv + dU⁺/dy⁺ rises from 1.000 at the wall to 1.0071 at the centre (rms deviation 0.0048). The paper states the L2 residual is below 3e-3.

**Hypotheses, not established**
- (H1) The budgets (March 2023) come from an earlier, shorter average with a weaker core shear than the January 2024 mean file. Their uu production, ε, T and pressure diffusion are mutually consistent, and the uv production was computed from the later mean shear.
- (H2) The uu production in the core is wrong, and ε and T happen to compensate.
- Either way, the vv and ww pressure-strain columns (about 2 times too large in the core) and the uv T-diff column contain processing errors.

### 2. Source page and paper
- The FDY page lists the six files only. It has no notes on normalisation, sample size, versions or errata.
- The JFM paper is open access (CC BY 4.0). Relevant points:
  - 85 000 samples, standard error "below 0.1% in every statistic".
  - Total-stress residual below 3e-3.
  - Only the uu budget (B11) is discussed; it says the B11 scaling is "perfect" above y⁺ ≈ 10.
  - (du′/dy)⁺ at the wall = 0.4653 for C2000.
  - Centreline slope Ψ = (h/U_w) dU/dy: 0.066 (C1000) and 0.097 (C2000). The authors say Ψ2000 > Ψ1000 may hint at "the difficulty of computing outer-flow statistics".
- The paper's Ψ2000 > Ψ1000 supports the mean file's high core shear:
  - The mean file gives 0.088 or 0.098, depending on which reading of U_w is used.
  - The uu-implied shear gives 0.053–0.059, which is below Ψ1000 under either reading.
- This settles nothing about the vv, ww and uv errors.

### 3. What can be trusted
- **Dissipation (all three components):** usable to about ±5% across the gap, with no unit conversion.
  - The two halves agree within 1%, and ε11 : ε22 : ε33 at the centre is 0.98 : 1.06 : 1.07 (×1e-3).
  - Do not use the uu wall row (line 72), which is about 8–10% high.
  - Caveat: the dissipation may belong to the weaker-shear sample (H1).
- **Production:**
  - uv production: trustworthy across the gap.
  - uu production: trustworthy for y/h ≤ 0.25. It is not consistent with the mean flow for y/h > 0.3.
- **Viscous diffusion:** fine for y⁺ above about 1.
- **Transport (T-diff, pressure diffusion), per component:**
  - uu: plausible.
  - vv and ww: cannot be checked, because those budgets do not close.
  - uv T-diff: garbage.
  - The k-level transport sum is consistent only with the uu production. It is not consistent with the mean-file shear for y/h ≳ 0.4.
- **Pressure-strain:** do not use the vv and ww columns beyond y⁺ ≈ 40, nor the trace.

### 4. Consequences for the committed users

**`validation/turbmom_hunt1_couette_ho2000.py`**
- Its log reproduces: Re_τ printed as 2013 (it reads the uu y⁺ column, line 32). Wall-route and centre-route flux disagree by +0.070 against max |q| = 0.855, i.e. 8%. Its balance check (φ excluded, uu production) gives max |res|/ε = 0.141 for y/h 0.3–0.9.
- Using y⁺ from vv instead changes σ_eff by at most 3%: 0.66–1.23 against 0.65–1.20 at y/h 0.6–0.95. The upper half gives 0.70–1.23.
- The result does not survive as established:
  - The 14% closure holds only with the uu production, which contradicts the mean file.
  - Building the flux from T = −(P_mean + ε + V) gives σ_eff = 1.6–3.0 at y/h 0.3–0.95. That is the same range as Lee & Moser at Re_τ 500 (1.4–2.8).
  - With ε × 1.077 it gives 1.1–2.25 at y/h 0.5–0.95.
- Minor: docstring line 6 says r = 1/σ_eff, but as computed r = q_GD/q_meas = σ_eff, which is how the ledger reads it.

**`validation/turbmom_d37_couette_ho2000.py`**
- Its conversion is wrongly justified. It applies (2013.2/1975.3)⁴ = 1.0789 to all three dissipation components, but vv and ww already agree with the mean file to 0.05%, and the evidence above says uu needs no conversion either.
- The conclusion survives under every normalisation: r = 1.033 / 1.069 / 1.105 unconverted against 1.014 / 1.049 / 1.084 converted. A9 passes and the 2h rival (R_2h) is still ruled out.
- It would still pass if the core dissipation were 11–33% higher, as the mean-shear reading would allow.
- The unconverted r should be the primary value.

**`reports/turbmom_ops/lines/wildcard/sketches/i16_steps23.py`, step 2** (kill if more than 2 of the 14 points fall outside [0.85, 1.2])

| Conversion | Points outside | Verdict | Ratios at y/h 0.85 / 0.90 / 0.95 |
|---|---|---|---|
| As committed, none (correct per §1) | 1 | pass | 0.912 / 0.877 / 0.839 |
| uu only × 1.0769 | 1 | pass | 0.890 / 0.856 / 0.819 |
| Both halves averaged | 1 | pass | — |
| All components × 1.0789 (d37 style, unjustified) | 3 | KILL | 0.845 / 0.812 / 0.778 |

- The pass survives with the correct conversion, but it is fragile. If the dissipation level is 7.3% higher, the 0.85 point drops out and the step is killed. That is inside the H1 uncertainty.

**`reports/turbmom_ops/discriminator/assumptions.md`, ledger row 1 (line 10)**
- Its Couette-2000 entries do not survive as evidence: "≈ 0.3–0.8 in the Couette mid-gap", "budget closes to 14%", and "0.65–1.2" at y/h 0.6–0.95.
- All three depend on the transport columns and the uu production, which conflict with the mean flow and with the paper's Ψ.
- Read with the mean-file production, Hoyas & Oberlack 2000 looks like Lee & Moser 500 (σ_eff > 1 in the core). So the open question "Re vs source not separated" now leans towards a source artefact; that is a hypothesis. The Couette-2000 σ_eff entry should be marked unreliable.

### Established versus hypothesis
**Established:**
- The uu y⁺ column is mislabelled, and the uu values are in common units.
- vv, ww and uv do not close; the uv T-diff column is broken.
- The vv pressure-strain integral is exactly twice the vv dissipation integral.
- The pressure-strain trace is nonzero beyond y⁺ ≈ 40.
- The uu and uv productions cannot come from one steady sample.
- The k budget closes only with the uu production.
- d37 survives, and i16 step 2 passes without conversion.

**Hypothesis:**
- Which core shear is right. The paper's Ψ favours the mean file.
- That the budgets come from an earlier, shorter sample.
- The cause of the factor-2 pattern in the vv and ww pressure-strain.

Sources: [FDY page](https://www.fdy.tu-darmstadt.de/fdyresearch/dns/turbulent_couette_flow_up_to_re____2000/dns_couette_2.en.jsp), [JFM 987 R9 open-access reader](https://www.cambridge.org/core/product/47B287D4A14108F9E1BEF64E56A9599B/core-reader).
