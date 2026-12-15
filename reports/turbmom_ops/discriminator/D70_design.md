# Discriminator DESIGN for D70 (rivals Z0-Z7 of the early-ramp APG deficit), commit 7d2f35d, stored verbatim

DISCRIMINATOR REPORT  mode=DESIGN  commit=7d2f35d

CLAIM: D70 rev 1. Started from a measured state, both closures fall 15-27% below the Bobke C_f at x=600 within about 6δ99. They are fine at x≥1500. The cause is Z0-Z3.

KEY SEEN FACT. `validation/turbmom_apg_bl_x0900.log` (d8fec90; older capped Principle, pre-F8) starts the march at x=900. About 8δ later (x=1200), on plateau or falling β at Re_θ ≈ 2050-2670:
- S-A: −8.5% to −13.1%.
- capped Principle: −17% to −41%.
So "fine at x≥1500" comes from 50+δ marches started at 347, while "deficit at 600" comes from short relaxations. That mixes march length with the rivals. It also undercuts D70's refutation of large local β, which used the long-march error at m18n x=1500.

RIVALS (each fits what has been seen):
- Z0t: Bobke trip/inflow artefact; memory counted from the trip. Fits because x=600 is only ≥30δ from the first station.
- Z0g: the same artefact behind any inflow, memory ≥32δ. Fits for the same reason.
- Z1: E = F(β, Re_θ), local, vanishing at Re_θ ≳ 2400. Fits because the Principle's D69 excesses line up on local β (b1n β 0.94 ≈ m18n β 0.98 ≈ −11).
- Z2s: rising β with a 6δ memory, E ≈ −27·Δβ₆, where Δβ₆ = β(x) − β(x − 6δ99(x)). This fits the m18n starts in D69. It already misses b1n x0=523, where Δβ₆ = 0.2 predicts −5.5 against about −13 seen. Z3 (outer-stress lag) predicts the same as Z2s on every row.
- Z5: baseline artefact. Any 6δ relaxation from a measured state, ZPG included, dips low. The scorecard ZPG offsets come from long marches, so they hide it (CRS 2018 §4).
- Z7: start-relaxation dip set by the local β at any Re_θ and any history. Fits the x0900 log.
- Z4: numerical (grid, step, start state). Handled by gates, not by prediction.

DISCRIMINATING RUNS. Every run uses one construction M(D, x0):
- Start profile: u = min(U_D(y,x0), U_e(x0)); σ0 = max(−uv,0); l0 = √σ0/(dU/dy); ν_t0 = −uv/(dU/dy); all set to 0 for y > 1.3δ99(x0). Grid: bl.make_grid with ymax = 77δ99(x0) (the Bobke 4e5ν).
- March, with the dataset's own U_e(x):
  - Principle: SG.march sigma path with `_inflow_kw(m, σ0, l0)`.
  - S-A: bl.march, nu_inf 3, dx_frac 0.005.
  - The code is `_apg_inflow` with x0 as a parameter.
- End and error: x_end = x0 + 6δ99(x0); Δ = 100(C_f,m/C_f,t − 1) at x_end, both C_f on the local U_e. Coleman uses δ99.5 and C_f/Ũ_e², with x_end ≤ x_sep − 0.5δ99.5(x0), x_sep = −1.439.
- Excess: E = Δ − Z_off6(model, Re_θ,t(x_end)).
- Classes: D if E ≤ −6 − u_x − 3σ_t; N if E > −3 + u_x + 3σ_t (overshoot counts as N); otherwise I.
  - σ_t: rms residual of the target C_f about a quadratic fit over [x0, x_end], in points.
  - u_x: |hold − ln-linear| extrapolation of Z_off6. It is 0 inside the range.

The runs:
- R0, baseline (also the Z5 test): ZPG M from the Schlatter-Örlü DNS at Re_θ 670, 1000, 1410, 2000, 3030 and the Eitel-Amor LES at 1376, 2241, 3739, 5095, 6381, 7001, 8183.
  - Target Re_θ,t solves ∫2/c_f,t dR = Δx/ν, with c_f,t ln-interpolated between the dataset's own stations.
  - Z_off6 is the DNS/LES mean. Where they differ by more than 2 points, the cell is I.
  - Z5 flag Y when Z_off6 ≤ (long-march offset − 6) at both 1000 and 1410. The long-march offsets are Principle −6.28/−5.34 and S-A −7.00/−4.37.
- R1: Bobke b1n and m18n at x0=200.7 (β about 0.1-0.24, Re_θ about 490-505, 0-6δ from the first station).
- R2: b1n and m18n at x0=600.6, ending at 718/734. b1n: Δβ₆ 0.09, Re_θ 1325. m18n: Δβ₆ 1.23, Re_θ 1578. The two are at equal distance from the inflow.
- R3: Rkein r91 (91.125→178.875, Δβ₆ 0.33, Re_θ 4499, 14δ from the inflow) and p179 (178.875→310.0, Δβ₆ 0.06, Re_θ 5503, 21δ). Both end on profile stations.
- R4: Coleman C at x0=−4.0, ending at −1.636 (Re_θ 4353→about 8500, rising toward separation, 43-48δ from the inflow).
- R5: b1n and m18n at x0=1500.

Predicted classes (columns: R0 flag | R1 b1n,m18n | R2 b1n,m18n | R3 r91,p179 | R4 | R5 b1n,m18n):

| Rival | R0 | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|---|
| Z0t | N | D,D | D,D | N,N | N | N,N |
| Z0g | N | D,D | D,D | D,D | ? | N,N |
| Z1 | N | N,N | D,D | N,N | N | N,N |
| Z2s/Z3 | N | N,N | N,D | D,N | D | N,N |
| Z7 | N | N,N | D,D | D,D | D | D,D |
| Z5 | Y | all N | | | | |

Every pair of rivals differs on at least 2 cells. Magnitudes come from the SEEN calibration, each about ±4:
- Z0 at R1: about −13 or lower, with b1n and m18n within 3 of each other.
- Z1/Z7 at R2: b1n −8 to −13; m18n (Principle) −15 to −25.
- Z2s: r91 about −9; R2 m18n about −33 ±8.
- Z7 at R5: −8 to −12.

VERDICT, per model:
- Fewer than 5 classified cells: NO VERDICT.
- Exactly one rival with zero misses: SUPPORTED.
- None with zero misses: NEGATIVE (none of the listed rivals as stated).
- Two or more with zero misses: UNSEPARATED (name the cells that came out I).
- A shared verdict needs both models.

CONTROLS AND BASELINE:
- C1: M at x0=347 reproduces the R115 F8 cells to within 0.01 points.
- C2: the start profile's own C_f is within 1% of the target at x0; otherwise the row is UNRESOLVED.
- C3: dx/2 and 2n agree within 2% of C_f; otherwise UNRESOLVED.
- No solver change, so the parallel flows stay bit-identical.
- Run k-ω 2006 with the same construction, reported only.

RESIDUAL AMBIGUITY:
- Z2s against Z3: needs the outer/inner stress split at x_end against the LES profiles.
- A rising-β memory longer than about 15δ is collinear with Z7 and Z0g on all committed data. Every APG starts near its inflow. Separating it needs a low-Re constant-β APG DNS with an APG inflow.
- Z0t against an LES subgrid bias at Re_θ < 700: no committed ZPG LES below Re_θ 1376.

SEEN:
- Bobke layout (x, β, Re_θ, δ99, distance from the first station, Δβ₆) and Rkein layout from npz/evolution.csv; Coleman A/C layout (Ũ_e, δ99.5, Re_θ, δ*/Ũ_e dŨ_e/dx). I did not print the Coleman C_f column.
- Rkein cases.csv, including u_τ.
- ZPG offsets: validation/turbmom_r106_R0.log, turbmom_r113_rescore.log.
- D69 log, x0900 log, D70 F8 table.
- My excess estimates: D69 minus about −6 to −7, an extrapolated offset.

NOT CHECKED:
- Bobke trip location.
- Coleman's inflow method.
- Whether the x0900 S-A equals today's S-A.
- Coleman β and its Δβ₆.
- Whether the ZPG profiles support ν_t0.
