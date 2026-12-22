# Sink-flow (constant-K favourable-gradient) turbulent boundary layers: Spalart (1986) DNS

Source: P. R. Spalart, "Numerical study of sink-flow boundary layers", J. Fluid Mech. 172, 307-328 (1986); also NASA
TM-88220 (1986), "Numerical simulation of boundary layers. Part 3: Turbulence and relaminarization in sink flows",
https://ntrs.nasa.gov/citations/19880004901 (open; the TM was read, PDF not committed).

Acceleration parameter K = nu (dU_e/dx)/U_e^2, constant. Self-similar: R_theta, H and C_f do not change with x.
Relaminarization at K = 3.0e-6 (R_theta about 330). Wall pressure gradient at the threshold p+ = -0.025 (text).

`targets.csv` columns:
- R_theta for K = 1.5 and 2.5 x 10^-6: from the text (p. 14), 690 and 415.
- R_theta for K = 2.75e-6: digitized from Fig. 1 (log axis), 393. The same reading gives 700 and 422 for the
  two text values, so expect about 2% error.
- H: digitized from Fig. 2 (dots): 1.435, 1.544, 1.553. The digitization error is about 0.01.
- C_f from the momentum integral of the self-similar sink flow, C_f/2 = K R_theta (1 + H) (derivation below).
  The digitization uncertainty is about 2.5% in C_f.

Derivation. theta = R_theta nu/U_e, so d theta/dx = -R_theta K. The momentum integral is
d theta/dx + (2 + H)(theta/U_e) dU_e/dx = C_f/2, which gives C_f/2 = K R_theta (1 + H). The text says K R_theta is
about 1e-3 for every K. The threshold check gives C_f 4.87e-3, H 1.45 at K = 3e-6 from p+ = -0.025, R_theta 330.

Spread across sources: Jones & Launder (1972) agree at K = 1.5e-6. At 2.5e-6 they give a lower R_theta (about 346 from
Fig. 1), so C_f is about 4.4e-3, 16% below the DNS. Spalart notes this disagreement. Use the DNS as the target and quote
the J&L value as the spread.

`digitized.csv` (2026-12-22): both figures read again at 600 dpi by `digitize_jones_launder.py` (usage in its header), with
Jones & Launder's points: R_theta 679 and 341, H 1.428 and 1.549 at K = 1.5e-6 and 2.5e-6. It puts the DNS dots lower than
`targets.csv` where that file was digitized: R_theta 385 at 2.75e-6, H 1.418, 1.529, 1.538. `targets.csv` is
unchanged, because Result 86 used it. The B1D benchmark uses `targets_b1d.csv`, the judge's readings
(`reports/turbmom_ops/judge/b1d_sink_bands_gate.md`), by the owner's decision of 2026-12-22.
