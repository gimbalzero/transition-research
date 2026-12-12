# Discriminator DESIGN for the backward-step law test (D39, intended Result 104), stored verbatim

Requested by the parent 2026-12-11 on commit 13c3f11 (branch research/turbmom-d39-step-derivation; assumptions
P1-P4 later renumbered A18-A21 at d9247bf). Not yet reserved: waits on the judge DERIVATION ruling on D39.

---

DISCRIMINATOR REPORT  mode=DESIGN  commit=13c3f11

CLAIM: D39 (R61 + P1–P4, frozen primary choices) gives the D&S step x_r/H in 6.0–6.6 with rans2d, TMR levels 4/3. The derivation expects it to fail high (about 7–15). SA gives 6.19, so x_r alone does not separate this rule from SA.

DATA THAT EXISTS (committed): only bottom-wall C_f and C_p. There are no velocity or −uv profiles in the repo.
- data/tmr_backstep/cf.exp.dat (identical to data/backstep_driver1985/cf.exp.dat): x/H, cf, error. 20 points from −3.96 to 36.
- data/backstep_driver1985/cp.expnew.dat: x, cp (shifted), cp_orig (referenced near x/H = −4). Zones "bottom wall" (33 points) and "top wall" (19 points).
- data/tmr_backstep/backstep_cfl3d_cf_sa.dat: x, cf (CFL3D SA). There is no SA C_p file.

NEW FINDING (strains P3 beyond what §3 and §5 state): the clip is active upstream, not only "within 0.1H of the lip". From the experimental C_p, d0 = C_f/|dCp/dx| is 1.48H at x = −7.5, 1.20H at −5.5, 0.31H at −3.5 and 0.24H at −1.5, against δ ≈ 1.5H. So the outer part of the incoming boundary layer gets th = 0 and D = 0. Two consequences:
- The derivation says clip and abs "differ only inside the bubble's wall-owned layer under P1". That is false: a plain clip→abs run changes two things at once.
- In the bubble, the clip acts only where the reverse flow sees a favourable gradient (3.2 < x < 6.3). There d0 is 0.04–0.004H and d0+ < 20, so the wall layer there is effectively laminar. For 1 < x < 3, dCp/dx < 0, so th = 1.

RIVALS
- R1, slow free-rule shear layer (the claimed mechanism): the bubble is stretched but keeps its shape.
- R2, bubble clip (P3, x > 3.2): the near-wall reverse flow is laminarised.
- R3, upstream clip (P3, x < 0): the incoming layer's outer ν_t is cut, which changes the state of the separating layer.
- R4, inflow boundary layer from a uniform inflow at −110 under R61 itself: wrong θ or δ at the step.
- R5, grid, non-convergence or limit cycle (the ownership and front switches make ν_t non-smooth).
- R6, front artefact: numerical total-pressure loss in the core shifts U_I. A 1% error moves the 99% front by its whole margin.
- R7, lip and corner treatment: P2 fan; ν_t = 0 in corner averages next to the solid block.
- R8, detection: several floor zeros; the "last zero" rule picks a downstream secondary bubble.

What each outcome allows:
- High x_r: any of R1–R8.
- In band: the rule is right, or errors compensate (R1 against over-mixing in the P2 fan, where λ_E uses W ≈ δ ≈ 1.5H, or against level-3 numerical diffusion).
- Low x_r: over-mixing in the fan or the bubble core.

OBSERVABLES (measured, then SA, both C_f values in 1e-3)

| Observable | Measured | SA (CFL3D) | Does SA fail it? |
|---|---|---|---|
| O2: x_min/x_r | 0.61 ± 0.08 (min about 3.9 ± 0.5) | 0.46 (2.81) | yes |
| O2: C_f,min | −1.02 ± 0.16 | −1.68 (about 4σ) | yes |
| O2: C_f(4.8)/C_f,min | 0.80 | 0.42 | yes |
| O3: C_f at x − x_r = +5 | 1.55 ± 0.12 | 1.05 | yes |
| O3: C_f at x − x_r = +10 | 1.91 ± 0.13 | 1.45 (−3.6σ) | yes |
| O4: C_p,orig plateau | −0.076 | no committed file | – |
| O4: half-rise x_½/x_r | 0.78 | no committed file | – |
| O5: C_f(−4) | 2.88 ± 0.20 (referred to U_c) | 2.98 | no |
| O5: C_f(−0.8) | 3.11 ± 0.31 | 3.22 | no |

The rans2d SA log gives min C_f = −1.834e-3 by the inflow velocity (/U_c² gives about −1.64e-3).

DISCRIMINATING RUNS (one solver, rans2d level 3, with level 4 as the grid check)
- A: frozen rule. Dump O2–O5 plus the diagnostics below.
- B: SA in the same script. Like-for-like baseline for O2–O4.
- C: th = clip(r, 0, 1) if τ_w(f) ≥ 0, else min(|r|, 1). This removes R2 only.
- D: th = 1 if x_f < 0, else clip(r, 0, 1). This removes R3 only.

C and D are labelled diagnostics, not laws.

| Rival | Run A, shape | C vs A, Δx_r | D vs A, Δx_r |
|---|---|---|---|
| R1 dominant | O2 x_min/x_r 0.45–0.65; O4 collapses in x/x_r to ±0.08 | < 2% | < 2% |
| R2 dominant | x_min/x_r < 0.45; C_f(4.8)/C_f,min < 0.5 | shorter by > 5% | < 2% |
| R3 dominant | θ(−1)/θ(−4) and δ differ from R61's own ZPG march | < 2% | > 3% |

How the uncertainties were set:
- 2% is the SA level 4/3 change (1.8%).
- The thresholds are separation criteria, not derived magnitudes; the derivation gives no closed-form x_r.
- O2 measurement: ±0.16e-3 on C_f; ±0.5H on x_min from the 1H sampling.

What each comparison separates:
- C separates R2 from R1 and R3.
- D separates R3 from R1 and R2.
- O2 separates R2 from R1 without a rerun, but only at about 2σ.
- O3 tests the local equilibrium length (R61 ancestry) against SA's lag. A local rule should recover faster than SA, that is closer to the measured 1.55. Uncertainty ±0.2e-3.

CONTROLS AND BASELINE
- Run B must reproduce 6.19 ± 0.02 and SA min C_f −1.83e-3 (log). Otherwise the script changed.
- Inflow: C_f(−4)/U_c² against 2.88 ± 0.20; θ/H(−4) against 0.139 (Re_θ 5000) and δ99 against 1.5H (TMR text, about ±10%). Report against both data and SA. This tests R4.
- R6: max|1 − |u|/U_I| on the centreline at x = −4, 3, 10 should be < 0.002.
- R5: residual 1e-8; a level-4 x_r within 2%; ownership map identical between the last two hundred iterations (no limit cycle).
- R8: list every floor sign change.
- Report the channel bit-identity (check D) again.

SENSITIVITY POLICY
- C and D (and plain clip→abs, if wanted) are frozen in the reservation with the predictions above. The headline verdict comes from A only.
- A sensitivity run that lands in band is recorded as "Px implicated", never as a pass.
- Do not run O1 before the law test. Its two readings already bracket the band by construction, so they test the reading, not R61. If it is run, freeze the directions first (O1×clip longer than A, O1×abs shorter than A).

RESIDUAL AMBIGUITY
- R1 is supported only indirectly (shape collapse). Testing it directly needs shear-layer spreading, peak −uv and the backflow U profiles (D&S profiles, not committed; TMR/ERCOFTAC C.30 has them).
- No committed data separates P1 from O1 within the shear layer.
- R7 against R1 near the lip: the secondary-eddy crossing is pinned only between 0.48 and 1.80.

SEEN
- rans2d.md and turbmom_rans2d_backstep.log: SA x_r 6.304/6.193, min C_f −1.794/−1.834e-3, U_c 1.056.
- Reductions in the scratchpad: python3 -I on the committed sa.dat, exp.dat and cp.dat. They produced the observables table, the C_f values shifted and scaled by x_r, the d0 list and the C_p half-rise 4.88.
- The candidate was not run.

NOT CHECKED
- The front and chord code (not yet implemented in r61_2d.py).
- Whether rans2d writes wall pressure and θ.
- The top-wall C_p as an extra observable.
- No judge reports on R61 were found.
