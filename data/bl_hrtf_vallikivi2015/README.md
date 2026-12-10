# Princeton HRTF zero-pressure-gradient boundary layer, Re_tau 2600-72500 (Vallikivi, Hultmark & Smits 2015)

Source: M. Vallikivi, M. Hultmark & A. J. Smits, "Turbulent boundary layer statistics at very high Reynolds
number", J. Fluid Mech. 779, 371-389 (2015), doi:10.1017/jfm.2015.273. Data: Princeton Gas Dynamics Lab,
https://smits.princeton.edu/high-reynolds-number-boundary-layer-data (spreadsheet
BL_Data_Final_Vallikivi_etal_2015.xlsx, downloaded 2026-12-10 into data/sources/hrtf_vallikivi2015/, gitignored).
`make_hrtf.py` converts it to `properties.csv` (per case: U_inf, Re_tau, Re_theta, Re_delta, theta, delta, H,
C_f, ...) and `profiles.csv` (y+, U+ per case). Two independent profile sets in the same runs: NSTAP hot wire
(7 cases) and Pitot tube (7 cases); each set has its own u_tau and C_f.

Facility: High Reynolds number Test Facility (HRTF), compressed air up to about 220 bar, flat plate, ZPG.

| case | NSTAP Re_theta | NSTAP Re_tau | NSTAP C_f | Pitot Re_theta | Pitot Re_tau | Pitot C_f |
|---|---|---|---|---|---|---|
| 3k | 8402 | 2622 | 0.0026178 | 9378 | 2841 | 0.0025665 |
| 5k | 15121 | 4635 | 0.0023602 | 15974 | 4835 | 0.0023382 |
| 10k | 26884 | 8261 | 0.0021432 | 28444 | 8622 | 0.0021236 |
| 15k | 46732 | 14717 | 0.0019616 | 50696 | 15256 | 0.0019369 |
| 25k | 80579 | 25062 | 0.0018044 | 90569 | 26609 | 0.0017732 |
| 40k | 133040 | 40053 | 0.0016759 | 147330 | 43481 | 0.0016514 |
| 70k | 234670 | 72526 | 0.0015462 | 223280 | 65129 | 0.0015570 |

Caveat (not verified, the paper is paywalled): u_tau in this facility is not a direct wall-shear measurement
(no oil film or balance is mentioned on the data page); it is most likely inferred from a fit to the mean
profile. C_f is then partly a log-law-constant statement, and the profile test in wall units is not
independent of it. Spread: the two probes' C_f at matched Re_theta (interpolated in ln Re_theta) is the
in-facility spread recorded by the scoring script.

Consequence for scoring: C_f(Re_theta) with a 3% band, secondary to the Superpipe (whose u_tau is measured).
