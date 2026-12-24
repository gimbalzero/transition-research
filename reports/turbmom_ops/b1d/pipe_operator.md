# A pipe operator for non-local work, and why the first one biased the azimuthal stress

> **Standing check:** every statement about the rotating pipe is tested with the azimuthal shear A = r d(V/r)/dr in it before it is written.

2026-12-22. Made-up flows only: no pipe data, no N > 0 run, no candidate. Code: `screens/pipe_operator.py`; output: `screens/pipe_operator_output.txt`.
It is a tool, not a result. **Judge on d25ef3a: UPHELD WITH LIMITS** (a separately written operator agrees). Corrections are in the text.

## Answer
The azimuthal stress of `screen_v2_3.py` differed from homogeneous theory for **two reasons**:
1. **A solver error.** The finite-volume grid averages velocities between faces and centres. The averaging is second order and weakens the coupling between radial and azimuthal motion for eddies near the
   cell size. It always has the same sign, and it grows as eddies shrink on a given grid.
2. **A real effect.** Eddies of finite size feel the change of the mean flow across them, so they *should* differ from a point-by-point theory. This part falls roughly as the square of eddy size (for u_r u_theta about threefold per halving).

The new operator is spectral in r. It removes the first and keeps the second. **The test in the S-V2-3 plan was wrong to count the whole difference as error,** and so was the "5 to 10%" accuracy I drew from it.

## Evidence
Stresses at r = R/2 over the energy, minus homogeneous theory at the local gradients. All eddies in one octave about wavenumber K. Axial shear plus solid rotation.

| K R | solver | radial resolution | u_r u_theta | u_theta u_z | the two times (K R)^2 |
|---|---|---|---|---|---|
| 8 | finite volume | 40 cells | -0.0065 | -0.0209 | |
| 8 | finite volume | 80 cells | -0.0054 | -0.0184 | |
| 8 | spectral | 40 functions | -0.0055 | -0.0171 | -0.35, -1.09 |
| 16 | finite volume | 72 cells | -0.0036 | -0.0078 | |
| 16 | spectral | 60 functions | -0.0018 | -0.0047 | -0.46, -1.20 |
| 32 | finite volume | 112 cells | **-0.0039** | **-0.0070** | does not fall: grid error |
| 32 | spectral | 90 functions | -0.0006 | -0.0001 | -0.65, -0.12: not resolved |
| 32 | spectral | 120 functions | -0.0007 | -0.0013 | -0.71, -1.37 |

- *Prediction for the last row,* written before it was run, from the square law: -0.0004 and -0.0011. Found within 0.001 of both. The second was a resolution error: with 120 functions (run after the ruling) it is -0.0013, close to the prediction.
- The finite-volume rows: `screens/pipe_fv_rows.py`, output `screens/pipe_fv_rows_output.txt`. The operator is that of `screen_v2_3.py`, unchanged.
- The differences did not move with the number of k_z points or m values.

## Exact and published checks of the new operator
| Check | Result |
|---|---|
| inertial waves in a rotating cylinder, analytic: 36 frequencies, m from 0 to 8 | all within 1e-6. PASS |
| linear stability of rotating laminar pipe flow (axial shear, rotation, viscosity together): published critical Reynolds number 82.9 for fast rotation (Pedley 1969, Mackrodt 1976; value from the prior-art report) | 82.93 at wall speed 100 times the axial one. PASS (line 0.2%) |
| homogeneous limit for small eddies, swirl r and r^2 | approached roughly as the square of eddy size |

*Failures on the way, all in the checks or the settings and not in the equations:* the wave check first used functions that forbid slip, which inviscid waves have; the stability check first scanned too few wavenumbers and gave 101;
with too few radial functions the differences grew to 0.03.

## Rules for using it
- **Resolution.** Shear turns eddies to finer radial scales. **Double the number of functions every time and compare.** The earlier rule, 40 for wavenumbers to 32/R, was too few (changes of 0.002 from 40 to 60). Cost: a mode takes a few hundredths of a second.
- **Accuracy of the azimuthal stress:** 0.001 of the energy or better when resolved, about 1% of u_r u_z.
- The finite-volume operator in `screen_v2_3.py` should not be used again. It stays only as the record of a closed screen.

- **Allowed use (judge):** linear forced pipe calculations at moderate wavenumber, T(r) and g(r) included. Before any result rests on it: a committed second code, and near-wall resolution at high Reynolds number with real profiles.

## Not checked
A mean flow with both shears against a published result; varying lifetime T(r) (only its algebra is new); high Reynolds number near the wall; an independent second code. Whether the S-V2-3 control would come out the same with this operator is
not tested, since that screen is closed.
