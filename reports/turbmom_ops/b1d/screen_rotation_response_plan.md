# Screen S-ROT: why the published SSG/LRR-omega responds too strongly to rotation. Plan

**Screen-grade, written and committed before any check or run below prints a number.** Design: [v2_rotation_response_design](../discriminator/v2_rotation_response_design.md)
(not judged). Nothing here sets a constant of our own rule, no scored row is solved or tuned on, and no result of it is evidence. Order: check 3, check 4, run 2, run 1.

## 1. Predictions, copied unchanged from the design

### 1. RIVALS

| | Rival | Why it fits |
|---|---|---|
| H | Claim: cancelled share too small | pipe: measured u_θu_z is 0.04-0.08 of the EB-RSM value |
| B | Blending: F1 puts LRR constants near walls and at pipe/channel centres | homogeneous turbulence grows for Om/S -0.09 to +0.39 (LRR), -0.07 to +0.53 (SSG); a rotating core sits near 0.5 |
| S | Slow term too weak or blind to rotation | simulated slow term changes 0.24-1.69 times with rotation |
| W | Scale equation has no rotation term | needed Ce2 is 0.83 in the pipe, marginal |
| T | Transport | left out of the "95-105%" reading |
| L | Low-Re or laminar limit | worst plain rows are at low Re |
| R | Missing rolls | unstable wall only; cannot explain the pipe |
| M | Multiple or false states | coarse-grid holes are known; EB-RSM has no steady state near Ro 0.153 |
| N | No convergence is numerical: the omega variable is singular as k → 0 | both codes fail at Ro 2.5 and N 3 |
| Q | Constants, not the class, are wrong | see run 1 |

### 2. DISCRIMINATING RUNS

**Run 1. Equivalent-rotation sweep (published model, channel).**
- **Basis.** Ω enters the channel's stress equations only through F_ij and W. Multiplying the net rotational effect by κ is therefore exactly the published model at κ·Ro.
- **Do.** Solve Re_b 20000, 10000 and 5000 at Ro 0 to 1.5, up and down. Read κ = Ro_model/Ro_DNS separately on each wall, where the model equals Table I.

| | Ro 0.9-1.5 | Re_b 20000 → 5000 |
|---|---|---|
| H or Q (one missing fraction) | κ_u = κ_s = 0.75 ± 0.08 | change below 0.1 |
| B | walls differ by more than 0.15, or κ drifts with Ro | no firm prediction |
| L | no firm prediction | drifts by more than 0.15 |
| R | walls differ at Ro 0.15-0.65 only | - |
| M | up and down sweeps differ | - |

The 0.75 comes from the scored rows, so only its constancy is a prediction. A constant κ needs a share of 0.33-0.47, which a stress-only term can supply. **That outcome supports "too little" but not "stress alone".**

**Run 2. Constant swaps.** Set both columns of `COEF` equal for the named entries; leave the rest, F1 included, as published.
- **P-SSG, P-LRR:** C1, C1*, C2, C3, C3*, C4, C5.
- **RAP-SSG:** C3, C3*, C4, C5. **SLOW-SSG:** C1, C1*, C2.
- **SCALE-ε:** α, β.
- **Cases:** channel Re_b 20000, Ro 0, 0.45, 0.9, 1.2; pipe Re_b 44001, N 0, 0.5, 1. Each variant is read against its own unrotated solution.

Friction-velocity error, unstable wall, Ro 0.9 (published expected -35 ± 5%):

| | P-SSG | P-LRR | RAP-SSG | SLOW-SSG | SCALE-ε |
|---|---|---|---|---|---|
| H | -35% or lower | above -30% | as P-SSG | no change | within 5 points |
| B | **-5 to +25%** | -35 to -45% | most of the P-SSG shift | small | within 5 |
| S | shifts | shifts | small | most of the shift | within 5 |
| W | small | small | small | small | **above 15 points** |

Pipe N = 1, λ relative to own N = 0 (published expected about -40%):

| | P-LRR | P-SSG |
|---|---|---|
| H | -20 ± 15% | toward -59% |
| W, T | within 10 points | within 10 points |

H and B differ by at least 30 points in the channel, against 2.4 points of treatment noise. These ranges are my estimates from neighbouring rows and EB-RSM, not solves.

**Check 3. Rapid term alone, homogeneous rotating shear (data only).**
- Put Brethouwer's b and R into C3-C5, with both constant columns, with and without C1*P. Compare with his rapid part for St ≥ 4. Solve each state for its own C3, C4, C5.
- No wall, transport, scale equation or slow term enters.
- **H:** the 12 error is at least 0.05 S k and varies with R; C5 spreads by more than 0.3.
- **B, S, W, T, L:** at most 0.03 at every R.
- Reading error is below 0.01. Series A and B differ by up to about 0.02.
- An inventor screen gave a turning factor of 1.17 for spanwise and 0.54 for streamwise rotation, so H may hold in the pipe only.

**Check 4. Pipe moment (data only).**
- Integrate r² × the u_θu_z balance from axis to wall. Turbulent transport drops out exactly, since it is (1/r²)(r²⟨u_r u_θ u_z⟩)'. Pressure diffusion is zero.
- Report m, the factor on C1 needed once the published rapid term is subtracted, for both signs of u_θu_z.
- **H:** m above 5 (12-25 expected). **S:** m within 0.24-1.69. **T:** the moment differs from the local balance at r/R 0.3-0.7 by more than 20%.
- Print F1 there, because it sets whether the share is 0.20 or 0.44.

**Highest rates (N).** March in time from the last converged state.
- **Channel:** DNS at Ro 2.4-2.7 is within 2% of laminar Re_tau, so collapse there is nearly right.
- **Pipe:** DNS friction at N = 4 is about 11 times laminar, so collapse there is a real failure.

**CONTROLS**
- Ro 0 and N 0 for every variant. The unmodified path must be bit-identical.
- Both starts, up to 3200 cells, 400/800 within 0.1%, second code on the published cases.
- `check_not_a_row` must pass on every case.
- EB-RSM at the same points as the second baseline. S-A, k-omega and SST have no off-row values here that I found.

**COST**
- Logged: 4-5 s per start to 3200 cells on one core.
- Run 2 is 6 columns × 7 cases × 2 starts, about 7 minutes. Run 1 is similar. Stiff cases can take far longer, so cap them.
- Checks 3 and 4 only read data.

**Order:** 3, 4, 2, 1.

## 2. What cannot be done as written, and the change

1. **Two points of the design are scored rows.** The pipe at N = 0, Re_b 44001, is the plain pipe row at Re_b 44000. The rotating channel at Ro = 0, Re_b 10000 (Re_τ 544), is within 0.5% of the plain channel row at Re_τ 547.
   `check_not_a_row` does not see either, since the flow names differ. **Neither is solved.** Every case here is also checked against the plain flow's rows when Ro or N is 0.
   - Run 1, Re_b 10000: the sweep starts at Ro = 0.05. The raw κ does not need Ro = 0; the second reading below (which does) is left out at this Re_b.
   - Run 2, pipe: N = 0.5 and 1 are solved. The reading relative to N = 0 is **not run** unless the coordinator rules how N = 0 may be had. Proposed: published and swapped columns at N = 0 at Re_b 42000
     and 46000 (both more than 4% from the row), λ read at 44001 by a straight line in ln λ against ln Re_b. It gives the row's value by proxy, so it is the coordinator's call, not mine.
   - EB-RSM at N = 0 is read from the committed screen S-RSM log, not solved again.
2. **The data of check 4 have no dissipation.** `rotating_pipe_dns` does not hold ε and `rotating_pipe_ashton2019` only shear stresses. ε is estimated (section 4) and the reading is given with the factor on ε that would change it.
3. **Axes of check 3.** The data file uses 1 stream, 2 span, 3 gradient: the design's "12" component is the file's **13**. At R = -1 the absolute vorticity is zero, so C5 cannot be solved for there.

## 3. Check 3: rapid term alone (data only)

- Data: `shear.csv`, all R, series A and B kept apart, samples with St ≥ 4; b and rapid/(S k) as read; b22 from b.
- Model, over S k, a = 2b, S̃13 = 1/2, W̃13 = (1 + R)/2 = -W̃31 (absolute vorticity of the stress equation):
  `Π = (C3 - C3* sqrt(a:a)) S̃ + C4 (a S̃ + S̃ a - 2/3 (a:S̃) I) + C5 (a W̃ᵀ + W̃ aᵀ)`, and with C1*: `- C1* (P/(S k)) a`, `P/(S k) = -2 b13`.
  Columns: SSG and LRR constants of `COEF`, each with and without the C1* term (the LRR column has C1* = 0, so three distinct numbers).
- Printed per R and series: model, data and error of components 11, 33, 13; the largest and mean |13 error| over St ≥ 4.
- Solve each state: C4, C5 from components 11 and 33, then C3 - C3* sqrt(a:a) from 13. At R = -1, C4 alone by least squares and no C5. Both with the data as read and with 0.9 (P/(S k)) a added back.
- **"C5 spreads"**: largest minus smallest of the mean C5 per R (series pooled), R = -1 left out; the four C1*/no-C1* numbers both printed, the smaller spread decides.
- **Verdict.** One column (the same for all R) with every |13 error| ≤ 0.03 → B, S, W, T, L; H falls for the channel reason. Every column with some |13 error| ≥ 0.05, its per-R mean varying by more than
  0.02 across R, and C5 spread above 0.3 → H. Anything else → undecided, with the part that failed named.

## 4. Check 4: pipe moment (data only)

- Stationary, fully developed, components (r, θ, z), mean-motion frame at rest: `0 = P + Π_r + Π_s - ε_θz + D`, with
  `P_θz = -<u_r u_θ> U_z' - <u_r u_z> (V' + V/r)`, V = absolute azimuthal velocity. ∫₀¹ r² D dr = 0 (turbulent: exact form; viscous: R = R' = 0 at the wall; pressure diffusion: zero). ε_θz = 0 as published.
- Π_r = the published C3, C3*, C4, C5 and C1*P terms (absolute vorticity); Π_s = -C1 ε a_θz + C2 ε (a a - tr(aa) I/3)_θz. F1 from the data as published (needs ε); Π is given with F1-blended, pure SSG and pure LRR constants.
- **m = ∫r² (P + Π_r + Π_s,C2) dr / ∫r² C1 ε a_θz dr**, Π_s,C2 the C2 part at its published value. Beside: m with C2 = 0, and without C1*P in Π_r.
- Profiles: U_z, V, <u_r u_z>, normal stresses from the Rome files; <u_r u_θ> from the angular-momentum balance `<u_r u_θ> = ν r (W/r)'`; <u_θ u_z> from Ashton (their `uw`), both signs taken.
  Pairs: Re_b 5300 with Rome Re_τ0 180; Ashton 19000 with Rome 17000. N = 0.5 and 1 (N = 3 has no Rome profile).
- **ε**: main estimate E1 = production of k from the data, -Σ<u_i u_j> S_ij, held at its r/R = 0.3 value inside r/R 0.3 (production vanishes on the axis, dissipation does not). E2: E1 as it is, no holding.
  Reported: m with E1 and E2, and the factor on ε that would carry m across 5, and across 1.69 and 0.24.
- **"Local balance"**: m(r) = (P + Π_r + Π_s,C2)/(C1 ε a_θz) at r/R 0.3-0.7, its median; T if it differs from m by more than 20%.
- **Verdict**, per N and Re_b, for the sign of `uw` that gives m > 0 (both printed): H if m > 5 with E1 doubled as well as with E1; S if m within 0.24-1.69 with E1 halved as well as with E1; else undecided.

## 5. Run 2: constant swaps

- Variants (both columns of `COEF` set equal for the named entries, rest and F1 as published), by a context manager in `validation/turbmom_screen_rot.py`; `src/` is not changed. A test shows the residual is bit-identical
  inside and outside it for the published column. **P-SSG** C1, C1*, C2, C3, C3*, C4, C5 = outer values; **P-LRR** the same = inner values; **RAP-SSG** C3, C3*, C4, C5 = outer; **SLOW-SSG** C1, C1*, C2 = outer;
  **SCALE-ε** α, β = outer (this also changes the model's wall layer and log law; taken as written).
- Cases: channel Re_b 20000, Ro 0, 0.45, 0.9, 1.2 (U_b = 1, half gap 1); pipe Re_b 44001, N 0.5, 1 (N 0: section 2). Two starts (factors 1 and 10); grids 100 → 800, to 3200 if 400/800 differ by more than 0.1%.
  Cap 20 min per case; else **unconverged**. A converged value needs both starts within 0.1%, else both are printed as two states. Laminar state (k/(ω ν) < 1) is named.
- **Channel reading** (the predicted numbers): per wall, `E = (u(Ro)/u(0))_model / (u(Ro)/u(0))_DNS - 1`, u = friction velocity; each variant against its own Ro = 0. Beside: `u_model/u_DNS - 1`. Verdicts use E on the unstable wall at Ro 0.9.
- **Pipe reading**: the same with λ: `(λ(N)/λ(0))_model / (λ(N)/λ(0))_DNS - 1`, DNS λ of `summary_all_cases.dat` column 12.
- **Words in the table**, fixed now: a shift is a change of E from the published column. "No change", "small", "within 5 points": shift at most 5 points. "Shifts": more than 5. "Most of": more than half of the P-SSG shift.
  Each rival's column of the table is met or not met as a whole; if the published E itself is outside -35 ± 5% it is reported and the shifts are still read from the published column.
- **EB-RSM baseline** at the same points: committed S-RSM values where they exist, the rest (channel Ro 0 and 1.2) solved with `b1d_rsm` unchanged.

## 6. Run 1: rotation sweep (published column)

- Channel, Re_b 20000, 10000, 5000; model Ro 0 (not at 10000), 0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.9, 1.05, 1.2, 1.35, 1.5. Up (continuation from the lower Ro) and down (from the higher), 400 and 800 cells; the two starts at both ends.
- **κ = Ro_model/Ro_DNS**, each wall: the Ro_model at which the model's u_τ/U_b equals Table I's at Ro_DNS = 0.9, 1.2, 1.5 (straight line between solved Ro). Only crossings where the model falls with Ro count; several → all listed, the lowest
  taken; none up to 1.5 → "above 1.5". Beside it, the same with both sides divided by their own Ro = 0 value (not at 10000).
- **Verdicts**: H or Q: all κ (both walls, three Ro_DNS, Re_b 20000) within 0.75 ± 0.08 and every change from Re_b 20000 to 5000 below 0.1. B: walls differ by more than 0.15 at some Ro_DNS, or κ varies by more than 0.15 with Ro.
  L: a change above 0.15 with Re_b. M: up and down differ by more than 0.1% at any Ro. R reads Ro_DNS 0.15-0.65 (same method) for walls that differ by more than 0.15 there only. Several can hold.

## 7. Controls and second code

Ro 0 / N 0 where section 2 allows; published path bit-identical (test); both starts; 400/800 within 0.1%; second code (`b1d_ssglrr_tmr`, patched the same way) on every published case and, if it converges, on every swapped one, pass line 0.1%;
`check_not_a_row` on every case. A case without the second code says so.

## 8. What the outcomes mean together

- **Channel reason for P1** falls if P-SSG removes most of the unstable-wall deficit (E at Ro 0.9 from the published value to above half of it), or κ is constant (H or Q test met), or check 3 gives the B-type verdict.
- **Pipe reason** falls if check 4 gives S for both N, or a required rapid share below 0.655 (computed from check 4: share of P cancelled by Π_r needed for m = 1).
- Both fall → P1 has no friction argument left (HOM12 stands apart). P1 strengthened → check 3 gives H with C5 varying and check 4 gives H.
- Not run, unconverged and undecided are reported as such and count for neither side. Rolls, nonlinear stress-only terms and the stable wall are not tested by any of this. "Highest rates" (marching in time, design section 2) is not part of this screen.

## Amendment 1 (coordinator's ruling). Written AFTER runs 2 and 1 had been solved

The ruling was sent before the runs were made but reached me only after they had finished. So the order "amendment committed before any run" was **not** kept, and nothing below is blind.

1. **Pipe, run 2.** Ruling: no interpolation around a row; move the whole pipe reading (N = 0, 0.5, 1) to Re_b 82500, else 17000, if N = 0 there is more than 5% in Re from every plain pipe row. **Both are plain pipe rows themselves**
   (rows 17000, 44000, 82500, 133000, 285000, 612000), so the reading is **not run**. The design's pipe predictions were written for Re_b 44001 and stay as written. N = 0.5 and 1 at 44001, already solved, are shown beside only.
2. **Run 1, Re_b 10000.** Besides Ro = 0, the point Ro = 0.05 had been solved: its two-wall mean friction (Re_τ 550) is within 1% of the plain row at Re_τ 547, a proxy for that row. It is **removed** from the script, the saved solves
   and the log (its values remain in the history of this branch, commits ef06e6f and a09e14f). No κ used it. The sweep there now starts at Ro = 0.15.
3. **EB-RSM pipe values** of the committed screen S-RSM rest on an N = 0 solve on the 44000 row and are no longer quoted.
4. `check_not_a_row` compares flow names only. Open defect, not changed.

**Every case against the rows by hand, across flow names** (frozen_inputs.json; a rotating flow at zero rotation is the plain flow):

| Cases solved | Nearest row of the same physical flow | Distance |
|---|---|---|
| rotating channel Re_b 20000, Ro = 0 (published and 5 swaps, EB-RSM); Re_τ 958 to 1214 by variant | plain channel Re_τ 934 (by input: the simulation's Re_τ 1000) | 7% by input; model values 2.5% (SLOW-SSG) to 30% |
| rotating channel Re_b 5000, Ro = 0; Re_τ 304 | plain channel Re_τ 186, 547 | over 40% |
| rotating channel Re_b 5000 to 20000, Ro = 0.05 to 1.5 | rotating rows at Re_b 30000 and 31600 | over 30% in Re_b |
| low rotation, two-wall mean against plain rows: Re_b 20000 Ro 0.15 (Re_τ 960), Re_b 10000 Ro 0.15 (525) | plain channel Re_τ 934, 547 | 2.8%, 3.9% |
| rotating pipe Re_b 44001, N = 0.5, 1 | rotating pipe rows at Re_b 133000; plain pipe 44000 is another flow (N is not 0) | - |

At strong rotation some two-wall means happen to equal a plain row's friction (10000 at Ro 1.5, 5000 at Ro 0.75); the walls differ and the flow is not the plain one, so these stay.

**Correction after the audit (the table above is incomplete and its first line wrong).** The rotating channel at Re_b 20000, Ro = 0 is the same solution as the frozen row `open_channel` Re_b 19999.5 (distance 0, not "7%"), solved with the published set,
five swaps and EB-RSM; Re_b 20000 at Ro = 0.05 is within 1.0% of it. The table compared with plain-channel rows only. See [the report](screen_rotation_response.md), "Corrections after the audit", and `judge/v2_rotation_response_audit.md`.
