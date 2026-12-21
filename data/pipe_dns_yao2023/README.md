# Turbulent pipe DNS of Yao et al. (2023): global values

J. Yao, S. Rezaeiravesh, P. Schlatter & F. Hussain (2023), Direct numerical simulations of turbulent pipe flow up to
Re_tau = 5200, J. Fluid Mech. 956, A18; read as arXiv:2207.06289v1 (open). Another group and another code
(pseudo-spectral, openpipeflow) than the Pirozzoli pipe rows.

`yao2023_table.csv`: Re_tau and Re_b = 2 U_b R / nu from table 1; lambda = 8 tau_w/(rho U_b^2) and its standard
deviation from table 3, transcribed by hand. Check: sqrt(8/lambda) = Re_b/(2 Re_tau) within 0.1% for Re_tau 2001.
Used by `validation/turbmom_b1d_bands.py` (independent source for one pipe row). The PDF is not redistributed.
