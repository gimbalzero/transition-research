Turbulent boundary layers with adverse pressure gradients
Bobke, Vinuesa, Orlu & Schlatter (2017) "History effects and near equilibrium in adverse-pressure-gradient
turbulent boundary layers", J. Fluid Mech. 820, 667-692, https://doi.org/10.1017/jfm.2017.236
(well-resolved LES). Source: KTH/FAU simulation database, https://www.lstm.tf.fau.de/database/simulation-database/
(Google Drive file linked as "data"), MATLAB file with structs b1n, b2n, m13n, m16n, m18n.

Extract here (one .npz per case): scalars at every station (x, nu, ut, delta99, deltas, theta, Ue, Ret, Reds,
Reth, Cf, beta) and profiles at every 10th station (idx; y, U, V, uv, uu, vv, ww; float32).
Cases: b1n, b2n = constant Clauser beta ~ 1, 2 (near-equilibrium); m13n, m16n, m18n = power-law free stream
U_e ~ x^m with m = -0.13, -0.16, -0.18. Units: inflow velocity 1, nu = 1/450 (inflow length scale).

KNOWN DEFECT (found in Result 67, 2026-12-10): in bobke2017_b2n.npz the field vv is not v'^2. At the middle station
its peak is 0.044 against uu 0.0044 and ww 0.0029 (b1n: vv 0.0019). It is not V^2 either (V peak 0.026). Do not use
b2n vv until it is re-extracted from the source MATLAB file; the other b2n fields and the other cases look consistent.
Result 73 (2026-12-10): the source MATLAB file (KTH/FAU Google Drive file, downloaded and read with python -I) was
re-read. Its b2n.vv equals this npz's vv (U, uu, uv also match the source to 1e-7), so the defect is in the
published file itself, not in the extraction. Its vv/uu peak ratio varies 2.7-11.3 along x (b1n: 0.32), so it is not
a constant scale error and cannot be repaired here. b2n vv stays unusable; ask the database authors if it is needed.
