# LOOPC4 freeze: flow 3, plane strain with dominant mean rotation (elliptical flow, HOM14)

Line C sandbox, 2026-12-13. Screen-grade. Model, rate rules, numerics, scoring and what has been seen: sections 0 to
5 of `LOOPC2_FREEZE.md`, unchanged. Written and pushed before any solver exists and before the stresses are opened.

This is the database's case of strain combined with rotation of the mean flow. (The database holds no shear in a
rotating frame other than the curved flows HOM27 and HOM28 already used; mean rotation plus strain is the nearest
unseen kind. Mean rotation enters the exact operator through `A`; it is not the same as frame rotation, and the
difference is in the exact part, not in the closure.)

Leuchter, Benoit & Cambon (1991, 1992): `dU2/dx3 = D - Omega`, `dU3/dx2 = D + Omega`, all other gradients zero
(laboratory axes), `D = 31.4 /s`, `Omega = 62.8 /s = 2 D` (the sheet's geometry paragraph; its parameter list prints
62.4; the stated period of 1.16 m at 10 m/s fits both). Streamlines are ellipses; one period is covered by 22
stations, `t = x/U`.

- Initial state: I1 with the nominal `(u^2 - (v^2 + w^2)/2)/q^2 = 0.125`. Printed, not scored: isotropic start.
- Rate: Rule E, `sigma0 = 2.540 x 2 eps/q^2` from the file's `eps` and `q^2` (nominal `q^2/2 = 0.269`,
  `eps = 16.2`: `sigma0 = 153 /s`, about five times `D`). If the file's `eps` is zero or negative at a station,
  `sigma0 = 0` there. Rule S: not defined (the flow is not a shear).
- Scored (stations 2 to 22): `u^2/q^2`, `v^2/q^2`, `w^2/q^2`, `vw/q^2`.
- K2 in the form suited to an oscillating flow: for `vw/q^2` and for `(w^2 - v^2)/q^2`, the range (largest minus
  smallest value over the scored stations) of the model is within a factor between 0.5 and 2 of the measured range,
  and the correlation coefficient between the model and measured series over the stations is above 0.5. If a
  measured range is below 0.01 the model's must be below 0.02 and the correlation is not required.
