# Temporal plane jet DNS (Er, Laval & Vassilicos 2023): intensity, shear stress and growth rate

**Source.** S. Er, J.-P. Laval & J. C. Vassilicos, "Length scales and the turbulent/non-turbulent interface of a
temporally developing turbulent jet", J. Fluid Mech. 970, A33 (2023), doi:10.1017/jfm.2023.654. Open accepted version
on HAL: https://hal.science/hal-04201069/file/Er-JFM-2023-Accepted-Version.pdf (downloaded 2026-12-12; kept as
`data/sources/Er_2023_JFM_temporal_planar_jet_DNS.pdf`, gitignored, not redistributed). Page numbers below are those of
the accepted version.

**Flow.** Temporal planar jet, pseudo-spectral DNS, ensemble of five runs (PJ1-PJ5), domain 8H_J × 12H_J × 8H_J,
1024 × 1536 × 1024; initial tanh profile with weak broadband noise (2.45% velocity fluctuation on the centreplane);
Re_λ 45-65 on the centreplane; self-similar for t/T_ref 30-100 with T_ref = H_J/(2U_J) (pp. 9-12). δ is the
half-width (U = U(0)/2), u₀ the centreline velocity, K₀ the centreplane turbulent kinetic energy, R₀ = ⟨u′v′⟩_max.

**File `fig4a.csv`** (from `make_fig4a.py`, fig. 4a, p. 13): K₀/R₀ (blue) and K₀/u₀² (red) against t/T_ref. Calibration
on the frame (the axis labels are an embedded image), the left-axis 2.5 tick, and t/T_ref 30-100 across the frame.
Reading error about ±0.03 in K₀/R₀ and ±0.003 in K₀/u₀².

**Values.**
| Quantity | Value | Where |
|---|---|---|
| K₀/u₀² (t/T_ref 30-80) | 0.0745 (0.071-0.079) | fig. 4a, digitised |
| K₀/R₀ (t/T_ref 30-80) | 2.54 | fig. 4a, digitised |
| R₀/u₀² | 0.029 | the two above |
| A in dδ²/dt = A U_J H_J | 0.058 (0.05777) | text pp. 6, 19-20 |
| check of A | slope of fig. 3a: δ²/H_J² from about 0.5 to 2.5 over t/T_ref 30-98, i.e. 0.0294 per T_ref = 0.0588 U_J H_J | fig. 3a, by eye |
| (u₀δ)/(U_J H_J/2) | 0.98 | fig. 4b |
| S_T = (1/u₀) dδ/dt = A U_J H_J/(2u₀δ) | 0.059 | derived |

**Consequence for scoring.** None directly. It is an independent temporal plane-jet DNS: k on the centreplane
(0.0745) sits with the spatial jets (GW76 0.076, Stanley DNS about 0.08) and with da Silva & Pereira (2008), below van
Reeuwijk & Holzner (2014) and Cimarelli et al. (2021) (0.107-0.110), while S_T (0.059) is below theirs (0.071). Used by
line `nonlocal`, reading R1 (screen-grade).
